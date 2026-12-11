"""
Transporte LLM sobre Amazon Bedrock (API Converse).

Unico punto del pipeline que habla con el modelo. Reemplaza la llamada HTTP
cruda a api.anthropic.com: la autenticacion pasa a ser IAM (el rol de la
Lambda necesita `bedrock:InvokeModel`), por lo que ya no existe ninguna API
key que leer de Secrets Manager.

Contrato:
  - El modelo se resuelve con `resolve_model_id()`: variable de entorno
    `BEDROCK_MODEL_ID` o, en su defecto, `DEFAULT_MODEL_ID` (un perfil de
    inferencia cross-region; verificar disponibilidad en la cuenta con
    `aws bedrock list-inference-profiles`).
  - `converse()` envia SIEMPRE `maxTokens` explicito, un unico mensaje de
    usuario y el system prompt seguido de un `cachePoint` (prompt caching
    del lado de Bedrock -- el system prompt es identico entre llamadas de
    una misma fase, asi que es el prefijo cacheable natural).
  - Cualquier fallo (SDK, servicio, forma de respuesta inesperada) se
    traduce a `BedrockCallError`; el caller decide como reportarlo.
  - Cada llamada emite un evento `llm_call` y tres metricas EMF via
    `observability` (tokens de entrada/salida y latencia).
  - Guardrail opcional (decision 16): con `BEDROCK_GUARDRAIL_ID` y
    `BEDROCK_GUARDRAIL_VERSION` ambos definidos, la request lleva
    `guardrailConfig` y el texto no confiable del prompt viaja en bloques
    `guardContent` (ver `PromptSegment`). Ambos vacios = deshabilitado y la
    request es identica a la de siempre. Solo uno definido es un error de
    configuracion: se falla, nunca se corre sin proteccion en silencio. Una
    intervencion (`stopReason == "guardrail_intervened"`) levanta
    `GuardrailInterventionError`; ningun texto del trace ni de la respuesta
    bloqueada llega a eventos, mensajes de error ni al caller.

El cliente boto3 se crea de forma perezosa y se cachea a nivel de modulo
(`get_client`), con reintentos adaptativos del SDK para throttling.
"""

import logging
import os
import re
import time
from collections.abc import Sequence
from dataclasses import dataclass

import boto3
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError

import observability

logger = logging.getLogger(__name__)

DEFAULT_MODEL_ID = "us.anthropic.claude-sonnet-4-6"
MODEL_ID_ENV = "BEDROCK_MODEL_ID"
GUARDRAIL_ID_ENV = "BEDROCK_GUARDRAIL_ID"
GUARDRAIL_VERSION_ENV = "BEDROCK_GUARDRAIL_VERSION"
GUARDRAIL_INTERVENED_STOP_REASON = "guardrail_intervened"

# Version numerada del guardrail (nunca DRAFT: es mutable y no reproducible).
_GUARDRAIL_VERSION_PATTERN = re.compile(r"^[0-9]+$")
# Tope de largo de los textos del trace que se copian a eventos y errores.
_MAX_TRACE_TEXT_CHARS = 40

_CLIENT_CONFIG = Config(retries={"max_attempts": 5, "mode": "adaptive"}, read_timeout=120)

_client = None


class BedrockCallError(Exception):
    """La llamada a Bedrock fallo o la respuesta no tiene la forma esperada."""


class GuardrailConfigurationError(BedrockCallError):
    """Configuracion incompleta o invalida del guardrail (falla cerrada)."""


class GuardrailInterventionError(BedrockCallError):
    """El guardrail bloqueo el prompt (`stopReason == "guardrail_intervened"`).

    `filters` conserva solo tipo, confianza, accion y deteccion de cada filtro;
    nunca texto del prompt, de la respuesta bloqueada ni del trace.
    """

    def __init__(self, message: str, *, filters: list[dict] | None = None) -> None:
        super().__init__(message)
        self.filters = filters or []


@dataclass(frozen=True)
class GuardrailConfig:
    guardrail_id: str
    version: str


@dataclass(frozen=True)
class PromptSegment:
    """Tramo del prompt de usuario con su nivel de confianza.

    `untrusted=True` marca texto que proviene de documentos externos (la
    normativa subida, la documentacion de referencia): con el guardrail
    habilitado viaja como `guardContent` y se evalua. El texto propio del
    sistema (instrucciones, catalogos, pistas de correccion) queda sin marcar.
    """

    text: str
    untrusted: bool = False


@dataclass(frozen=True)
class ConverseResult:
    text: str
    input_tokens: int
    output_tokens: int
    cache_read_tokens: int
    cache_write_tokens: int
    latency_ms: float
    model_id: str
    stop_reason: str | None


def resolve_model_id() -> str:
    """Model id efectivo: `BEDROCK_MODEL_ID` si esta definido, si no el default."""
    return os.environ.get(MODEL_ID_ENV, "").strip() or DEFAULT_MODEL_ID


def resolve_guardrail() -> GuardrailConfig | None:
    """Guardrail efectivo, resuelto en el momento de la llamada.

    Ambas variables vacias o ausentes = deshabilitado (`None`). Solo una
    definida, o una version que no sea un numero, es un error de
    configuracion: el pipeline no debe correr sin la proteccion que se pidio.
    """
    guardrail_id = os.environ.get(GUARDRAIL_ID_ENV, "").strip()
    version = os.environ.get(GUARDRAIL_VERSION_ENV, "").strip()
    if not guardrail_id and not version:
        return None
    if ":" in guardrail_id or "/" in guardrail_id:
        # El trace usa el id simple como clave: con un ARN se perderia toda la
        # telemetria sin ningun error.
        raise GuardrailConfigurationError(
            f"{GUARDRAIL_ID_ENV} must be the bare guardrail id, not an ARN"
        )
    if not guardrail_id or not version:
        raise GuardrailConfigurationError(
            f"{GUARDRAIL_ID_ENV} and {GUARDRAIL_VERSION_ENV} must both be set or both be empty"
        )
    if not _GUARDRAIL_VERSION_PATTERN.match(version):
        raise GuardrailConfigurationError(
            f"{GUARDRAIL_VERSION_ENV} must be a numbered guardrail version, not DRAFT"
        )
    return GuardrailConfig(guardrail_id=guardrail_id, version=version)


def get_client():
    """Cliente `bedrock-runtime` cacheado a nivel de modulo (creacion perezosa)."""
    global _client
    if _client is None:
        _client = boto3.client("bedrock-runtime", config=_CLIENT_CONFIG)
    return _client


def reset_client() -> None:
    """Descarta el cliente cacheado (util en tests o tras cambiar credenciales)."""
    global _client
    _client = None


def _render_plain(user_prompt: "str | Sequence[PromptSegment]") -> str:
    if isinstance(user_prompt, str):
        return user_prompt
    return "".join(segment.text for segment in user_prompt)


def _guarded_content(segments: Sequence[PromptSegment]) -> list[dict]:
    """Bloques de contenido con el texto no confiable como `guardContent`.

    Se conserva el orden y el texto exacto. Los segmentos adyacentes con la
    misma confianza se unen; los vacios o solo con espacio en blanco se
    absorben en el bloque vecino porque Converse rechaza bloques en blanco.
    """
    merged: list[list] = []  # [untrusted, text]
    pending = ""
    for segment in segments:
        if not segment.text.strip():
            if merged:
                merged[-1][1] += segment.text
            else:
                pending += segment.text
            continue
        text = pending + segment.text
        pending = ""
        if merged and merged[-1][0] == segment.untrusted:
            merged[-1][1] += text
        else:
            merged.append([segment.untrusted, text])
    if pending:
        merged.append([False, pending])
    return [
        {"guardContent": {"text": {"text": text}}} if untrusted else {"text": text}
        for untrusted, text in merged
    ]


def build_request(
    system_prompt: str,
    user_prompt: "str | Sequence[PromptSegment]",
    *,
    max_tokens: int,
    model_id: str,
    guardrail: GuardrailConfig | None = None,
) -> dict:
    """Arma el payload exacto de `Converse` -- separado para poder testearlo.

    Sin `guardrail` el prompt (cadena o segmentos concatenados) viaja en un
    unico bloque de texto, byte a byte como siempre. Con `guardrail`, los
    segmentos no confiables pasan a `guardContent` (el guardrail evalua solo
    esos bloques) y se agrega `guardrailConfig` con el trace habilitado. Una
    cadena simple con guardrail es un unico bloque de texto: el guardrail
    evalua el mensaje completo.
    """
    if guardrail is None:
        content = [{"text": _render_plain(user_prompt)}]
    elif isinstance(user_prompt, str):
        content = [{"text": user_prompt}]
    else:
        content = _guarded_content(user_prompt)
    request = {
        "modelId": model_id,
        "system": [{"text": system_prompt}, {"cachePoint": {"type": "default"}}],
        "messages": [{"role": "user", "content": content}],
        "inferenceConfig": {"maxTokens": max_tokens},
    }
    if guardrail is not None:
        request["guardrailConfig"] = {
            "guardrailIdentifier": guardrail.guardrail_id,
            "guardrailVersion": guardrail.version,
            "trace": "enabled",
        }
    return request


def _clip(value) -> str:
    return str(value)[:_MAX_TRACE_TEXT_CHARS]


def _count(value) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def _mapping(value) -> dict:
    """`value` si es un dict; si no, un dict vacio. El trace lo produce un
    servicio externo: una forma inesperada nunca debe levantar una excepcion."""
    return value if isinstance(value, dict) else {}


def _summarize_assessment(response, guardrail_id: str) -> dict:
    """Resumen sin texto del `inputAssessment` del trace del guardrail.

    Solo copia tipo, confianza, accion y deteccion de los filtros de contenido,
    las unidades de uso y la cobertura en caracteres. El trace puede traer
    texto coincidente en otras politicas: nada de eso se lee. Es defensivo en
    cada nivel: un trace con otra forma produce un resumen vacio, nunca una
    excepcion (podria enmascarar una intervencion real).
    """
    trace = _mapping(_mapping(response).get("trace"))
    assessments = _mapping(_mapping(trace.get("guardrail")).get("inputAssessment"))
    assessment = _mapping(assessments.get(guardrail_id))
    raw_filters = _mapping(assessment.get("contentPolicy")).get("filters")
    filters = [
        {
            "type": _clip(f.get("type")),
            "confidence": _clip(f.get("confidence")),
            "action": _clip(f.get("action")),
            "detected": bool(f.get("detected")),
        }
        for f in (raw_filters if isinstance(raw_filters, list) else [])
        if isinstance(f, dict)
    ]
    metrics = _mapping(assessment.get("invocationMetrics"))
    raw_usage = _mapping(metrics.get("usage"))
    usage = {_clip(k): v for k, v in raw_usage.items() if _count(v) is not None}
    coverage = _mapping(_mapping(metrics.get("guardrailCoverage")).get("textCharacters"))
    return {
        "filters": filters,
        "usage": usage,
        "guarded_characters": _count(coverage.get("guarded")),
        "total_characters": _count(coverage.get("total")),
    }


def _log_guardrail_event(
    event: str,
    summary: dict,
    guardrail: GuardrailConfig,
    stage: str,
    attempt: int | None,
) -> None:
    observability.log_event(
        event,
        stage=stage,
        attempt=attempt,
        guardrail_id=guardrail.guardrail_id,
        guardrail_version=guardrail.version,
        **summary,
    )


def _check_guardrail(
    response: dict, guardrail: GuardrailConfig, stage: str, attempt: int | None
) -> None:
    """Interpreta el resultado del guardrail: levanta ante una intervencion y
    registra las detecciones sin bloqueo (filtro en modo detectar)."""
    intervened = (
        isinstance(response, dict)
        and response.get("stopReason") == GUARDRAIL_INTERVENED_STOP_REASON
    )
    summary = _summarize_assessment(response, guardrail.guardrail_id)
    if intervened:
        _log_guardrail_event("guardrail_intervention", summary, guardrail, stage, attempt)
        observability.emit_metric("GuardrailInterventions", 1, dimensions={"Stage": stage})
        types = ", ".join(sorted({f["type"] for f in summary["filters"]})) or "unknown"
        raise GuardrailInterventionError(
            f"guardrail intervened in stage {stage} (filters: {types})",
            filters=summary["filters"],
        )
    if any(f["detected"] and f["action"] == "NONE" for f in summary["filters"]):
        _log_guardrail_event("guardrail_detection", summary, guardrail, stage, attempt)


def _extract_text(response: dict) -> str:
    blocks = response["output"]["message"]["content"]
    texts = [b["text"] for b in blocks if isinstance(b, dict) and "text" in b]
    if not texts:
        raise BedrockCallError("unexpected response shape: no text blocks in output")
    return "".join(texts).strip()


def _build_result(response: dict, *, model_id: str, measured_latency_ms: float) -> ConverseResult:
    text = _extract_text(response)
    usage = response.get("usage") or {}
    metrics = response.get("metrics") or {}
    latency = metrics.get("latencyMs")
    return ConverseResult(
        text=text,
        input_tokens=int(usage.get("inputTokens", 0) or 0),
        output_tokens=int(usage.get("outputTokens", 0) or 0),
        cache_read_tokens=int(usage.get("cacheReadInputTokens", 0) or 0),
        cache_write_tokens=int(usage.get("cacheWriteInputTokens", 0) or 0),
        latency_ms=float(latency) if latency is not None else measured_latency_ms,
        model_id=model_id,
        stop_reason=response.get("stopReason"),
    )


def converse(
    system_prompt: str,
    user_prompt: "str | Sequence[PromptSegment]",
    *,
    max_tokens: int,
    model_id: str | None = None,
    client=None,
    stage: str = "unspecified",
    attempt: int | None = None,
) -> ConverseResult:
    """Una llamada sincronica a Bedrock Converse.

    `stage`/`attempt` solo alimentan el evento de observabilidad (map |
    reduce | nist, numero de intento de la fase reduce); no cambian la
    request (salvo el guardrail, si esta habilitado). Levanta `BedrockCallError`
    ante cualquier fallo y `GuardrailInterventionError` si el guardrail bloquea.
    """
    resolved_model_id = model_id or resolve_model_id()
    bedrock = client or get_client()

    started = time.perf_counter()
    try:
        guardrail = resolve_guardrail()
        request = build_request(
            system_prompt,
            user_prompt,
            max_tokens=max_tokens,
            model_id=resolved_model_id,
            guardrail=guardrail,
        )
        response = bedrock.converse(**request)
        if guardrail is not None:
            _check_guardrail(response, guardrail, stage, attempt)
        result = _build_result(
            response,
            model_id=resolved_model_id,
            measured_latency_ms=(time.perf_counter() - started) * 1000.0,
        )
    except ClientError as e:
        error = e.response.get("Error", {})
        code = error.get("Code", "ClientError")
        message = error.get("Message", str(e))
        logger.error("Error de Bedrock (%s) en fase %s: %s", code, stage, message)
        _log_failed_call(stage, attempt, resolved_model_id, started, f"{code}: {message}")
        raise BedrockCallError(f"{code}: {message}") from e
    except BotoCoreError as e:
        logger.error("Error de red/SDK llamando a Bedrock en fase %s: %s", stage, e)
        _log_failed_call(stage, attempt, resolved_model_id, started, f"network/sdk error: {e}")
        raise BedrockCallError(f"network/sdk error: {e}") from e
    except BedrockCallError as e:
        _log_failed_call(stage, attempt, resolved_model_id, started, str(e))
        raise
    except (KeyError, IndexError, TypeError, ValueError, AttributeError) as e:
        logger.error("Respuesta de Bedrock con forma inesperada en fase %s: %r", stage, e)
        _log_failed_call(stage, attempt, resolved_model_id, started, f"unexpected shape: {e!r}")
        raise BedrockCallError(f"unexpected response shape: {e!r}") from e

    observability.log_event(
        "llm_call",
        stage=stage,
        attempt=attempt,
        model_id=result.model_id,
        input_tokens=result.input_tokens,
        output_tokens=result.output_tokens,
        cache_read_tokens=result.cache_read_tokens,
        cache_write_tokens=result.cache_write_tokens,
        latency_ms=round(result.latency_ms, 1),
        stop_reason=result.stop_reason,
    )
    dimensions = {"Stage": stage}
    observability.emit_metric("LlmInputTokens", result.input_tokens, dimensions=dimensions)
    observability.emit_metric("LlmOutputTokens", result.output_tokens, dimensions=dimensions)
    observability.emit_metric(
        "LlmLatencyMs", round(result.latency_ms, 1), unit="Milliseconds", dimensions=dimensions
    )
    return result


def _log_failed_call(
    stage: str, attempt: int | None, model_id: str, started: float, error: str
) -> None:
    observability.log_event(
        "llm_call",
        stage=stage,
        attempt=attempt,
        model_id=model_id,
        latency_ms=round((time.perf_counter() - started) * 1000.0, 1),
        error=error,
    )
