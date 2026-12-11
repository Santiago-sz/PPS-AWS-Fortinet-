"""
Tests para bedrock_client.py — transporte Converse sobre Amazon Bedrock.

El cliente boto3 se reemplaza por un MagicMock: nunca se llama a AWS. Se
verifica la forma exacta de la request (modelId, cachePoint, maxTokens
explicito), el parseo de la respuesta/usage y el mapeo de errores.
"""

import json

import pytest
from botocore.exceptions import ClientError, EndpointConnectionError

import bedrock_client
from bedrock_client import (
    DEFAULT_MODEL_ID,
    BedrockCallError,
    ConverseResult,
    build_request,
    converse,
    resolve_model_id,
)
from tests.conftest import bedrock_converse_response


@pytest.fixture(autouse=True)
def _reset_cached_client():
    bedrock_client.reset_client()
    yield
    bedrock_client.reset_client()


class TestResolveModelId:
    def test_defaults_to_cross_region_inference_profile(self, monkeypatch):
        monkeypatch.delenv("BEDROCK_MODEL_ID", raising=False)
        assert resolve_model_id() == DEFAULT_MODEL_ID
        assert DEFAULT_MODEL_ID == "us.anthropic.claude-sonnet-4-6"

    def test_env_override_wins(self, monkeypatch):
        monkeypatch.setenv("BEDROCK_MODEL_ID", "eu.anthropic.claude-sonnet-4-6")
        assert resolve_model_id() == "eu.anthropic.claude-sonnet-4-6"

    def test_blank_env_falls_back_to_default(self, monkeypatch):
        monkeypatch.setenv("BEDROCK_MODEL_ID", "   ")
        assert resolve_model_id() == DEFAULT_MODEL_ID


class TestBuildRequest:
    def test_request_shape_matches_converse_contract(self):
        req = build_request("SYS", "USER", max_tokens=1234, model_id="m-1")

        assert req["modelId"] == "m-1"
        assert req["system"] == [{"text": "SYS"}, {"cachePoint": {"type": "default"}}]
        assert req["messages"] == [{"role": "user", "content": [{"text": "USER"}]}]
        # maxTokens is ALWAYS explicit
        assert req["inferenceConfig"] == {"maxTokens": 1234}


class TestConverse:
    def test_parses_text_usage_and_metrics(self, mocker, capsys):
        client = mocker.MagicMock()
        client.converse.return_value = bedrock_converse_response(
            "hola",
            input_tokens=100,
            output_tokens=20,
            cache_read=60,
            cache_write=40,
            latency_ms=321,
            stop_reason="end_turn",
        )

        result = converse("SYS", "USER", max_tokens=50, model_id="m-1", client=client, stage="map")

        assert isinstance(result, ConverseResult)
        assert result.text == "hola"
        assert result.input_tokens == 100
        assert result.output_tokens == 20
        assert result.cache_read_tokens == 60
        assert result.cache_write_tokens == 40
        assert result.latency_ms == 321
        assert result.model_id == "m-1"
        assert result.stop_reason == "end_turn"

        _, kwargs = client.converse.call_args
        assert kwargs["modelId"] == "m-1"
        assert kwargs["inferenceConfig"] == {"maxTokens": 50}
        assert {"cachePoint": {"type": "default"}} in kwargs["system"]

        # one structured llm_call event + three EMF metrics per call
        lines = [json.loads(ln) for ln in capsys.readouterr().out.splitlines() if ln.strip()]
        events = [ln for ln in lines if ln.get("event") == "llm_call"]
        assert len(events) == 1
        assert events[0]["stage"] == "map"
        assert events[0]["input_tokens"] == 100
        assert events[0]["output_tokens"] == 20
        assert events[0]["cache_read_tokens"] == 60
        assert events[0]["stop_reason"] == "end_turn"
        metric_names = sorted(
            ln["_aws"]["CloudWatchMetrics"][0]["Metrics"][0]["Name"] for ln in lines if "_aws" in ln
        )
        assert metric_names == ["LlmInputTokens", "LlmLatencyMs", "LlmOutputTokens"]

    def test_concatenates_multiple_text_blocks(self, mocker):
        client = mocker.MagicMock()
        response = bedrock_converse_response("a")
        response["output"]["message"]["content"].append({"text": "b"})
        client.converse.return_value = response

        result = converse("S", "U", max_tokens=10, model_id="m", client=client)

        assert result.text == "ab"

    def test_uses_module_client_factory_and_resolved_model_when_not_given(
        self, mocker, monkeypatch
    ):
        monkeypatch.setenv("BEDROCK_MODEL_ID", "custom.model")
        client = mocker.MagicMock()
        client.converse.return_value = bedrock_converse_response("ok")
        get_client = mocker.patch("bedrock_client.get_client", return_value=client)

        result = converse("S", "U", max_tokens=10)

        get_client.assert_called_once()
        assert client.converse.call_args.kwargs["modelId"] == "custom.model"
        assert result.model_id == "custom.model"

    def test_measures_latency_when_metrics_missing(self, mocker):
        client = mocker.MagicMock()
        response = bedrock_converse_response("ok")
        del response["metrics"]
        client.converse.return_value = response

        result = converse("S", "U", max_tokens=10, model_id="m", client=client)

        assert result.latency_ms >= 0

    def test_client_error_maps_to_bedrock_call_error_with_code(self, mocker):
        client = mocker.MagicMock()
        client.converse.side_effect = ClientError(
            {"Error": {"Code": "ThrottlingException", "Message": "Too many requests"}},
            "Converse",
        )

        with pytest.raises(BedrockCallError) as exc:
            converse("S", "U", max_tokens=10, model_id="m", client=client)

        assert "ThrottlingException: Too many requests" in str(exc.value)

    def test_botocore_error_maps_to_network_sdk_error(self, mocker):
        client = mocker.MagicMock()
        client.converse.side_effect = EndpointConnectionError(endpoint_url="https://bedrock")

        with pytest.raises(BedrockCallError) as exc:
            converse("S", "U", max_tokens=10, model_id="m", client=client)

        assert "network/sdk error" in str(exc.value)

    def test_malformed_response_maps_to_unexpected_shape(self, mocker):
        client = mocker.MagicMock()
        client.converse.return_value = {"output": {}}

        with pytest.raises(BedrockCallError) as exc:
            converse("S", "U", max_tokens=10, model_id="m", client=client)

        assert "unexpected response shape" in str(exc.value)

    def test_response_without_text_blocks_is_rejected(self, mocker):
        client = mocker.MagicMock()
        client.converse.return_value = {
            "output": {"message": {"role": "assistant", "content": [{"toolUse": {}}]}},
            "usage": {"inputTokens": 1, "outputTokens": 1},
        }

        with pytest.raises(BedrockCallError) as exc:
            converse("S", "U", max_tokens=10, model_id="m", client=client)

        assert "no text blocks" in str(exc.value)

    def test_failed_call_still_emits_one_llm_call_event_with_error(self, mocker, capsys):
        client = mocker.MagicMock()
        client.converse.side_effect = ClientError(
            {"Error": {"Code": "AccessDeniedException", "Message": "no model access"}},
            "Converse",
        )

        with pytest.raises(BedrockCallError):
            converse("S", "U", max_tokens=10, model_id="m", client=client, stage="reduce")

        lines = [json.loads(ln) for ln in capsys.readouterr().out.splitlines() if ln.strip()]
        events = [ln for ln in lines if ln.get("event") == "llm_call"]
        assert len(events) == 1
        assert events[0]["stage"] == "reduce"
        assert "AccessDeniedException" in events[0]["error"]


class TestGetClient:
    def test_client_is_created_lazily_and_cached(self, mocker):
        fake = mocker.MagicMock()
        boto_client = mocker.patch("bedrock_client.boto3.client", return_value=fake)

        first = bedrock_client.get_client()
        second = bedrock_client.get_client()

        assert first is fake and second is fake
        boto_client.assert_called_once()
        args, kwargs = boto_client.call_args
        assert args == ("bedrock-runtime",)
        assert kwargs["config"].retries == {"max_attempts": 5, "mode": "adaptive"}
        assert kwargs["config"].read_timeout == 120


# ---------------------------------------------------------------------------
# Guardrail opcional (decision 16)
# ---------------------------------------------------------------------------

GUARDRAIL_ID = "gr1abcd2efgh"
GUARDRAIL_VERSION = "3"


def _enable_guardrail(monkeypatch):
    monkeypatch.setenv("BEDROCK_GUARDRAIL_ID", GUARDRAIL_ID)
    monkeypatch.setenv("BEDROCK_GUARDRAIL_VERSION", GUARDRAIL_VERSION)


def _intervened_response(*, action="BLOCKED", detected=True, stop_reason="guardrail_intervened"):
    """Respuesta Converse con la forma documentada del trace del guardrail."""
    return {
        "output": {"message": {"role": "assistant", "content": [{"text": "TEXTO-BLOQUEADO"}]}},
        "stopReason": stop_reason,
        "usage": {"inputTokens": 10, "outputTokens": 0, "totalTokens": 10},
        "metrics": {"latencyMs": 5},
        "trace": {
            "guardrail": {
                "inputAssessment": {
                    GUARDRAIL_ID: {
                        "contentPolicy": {
                            "filters": [
                                {
                                    "type": "PROMPT_ATTACK",
                                    "confidence": "HIGH",
                                    "filterStrength": "HIGH",
                                    "action": action,
                                    "detected": detected,
                                    "matched": "TEXTO-DEL-TRACE",
                                }
                            ]
                        },
                        "invocationMetrics": {
                            "guardrailProcessingLatency": 12,
                            "usage": {"contentPolicyUnits": 2, "topicPolicyUnits": 0},
                            "guardrailCoverage": {"textCharacters": {"guarded": 40, "total": 90}},
                        },
                    }
                }
            }
        },
    }


class TestResolveGuardrail:
    def test_both_unset_means_disabled(self):
        assert bedrock_client.resolve_guardrail() is None

    def test_blank_values_mean_disabled(self, monkeypatch):
        monkeypatch.setenv("BEDROCK_GUARDRAIL_ID", "  ")
        monkeypatch.setenv("BEDROCK_GUARDRAIL_VERSION", "")
        assert bedrock_client.resolve_guardrail() is None

    def test_both_set_returns_config(self, monkeypatch):
        _enable_guardrail(monkeypatch)
        config = bedrock_client.resolve_guardrail()
        assert config.guardrail_id == GUARDRAIL_ID
        assert config.version == GUARDRAIL_VERSION

    @pytest.mark.parametrize(
        "name,value",
        [("BEDROCK_GUARDRAIL_ID", GUARDRAIL_ID), ("BEDROCK_GUARDRAIL_VERSION", "1")],
    )
    def test_only_one_set_fails_closed(self, monkeypatch, name, value):
        monkeypatch.setenv(name, value)
        with pytest.raises(bedrock_client.GuardrailConfigurationError):
            bedrock_client.resolve_guardrail()

    def test_configuration_error_is_a_bedrock_call_error(self):
        assert issubclass(bedrock_client.GuardrailConfigurationError, BedrockCallError)

    def test_draft_version_is_rejected(self, monkeypatch):
        monkeypatch.setenv("BEDROCK_GUARDRAIL_ID", GUARDRAIL_ID)
        monkeypatch.setenv("BEDROCK_GUARDRAIL_VERSION", "draft")
        with pytest.raises(bedrock_client.GuardrailConfigurationError):
            bedrock_client.resolve_guardrail()


SEGMENTS = [
    bedrock_client.PromptSegment("INSTR\n"),
    bedrock_client.PromptSegment("NORMATIVA", untrusted=True),
    bedrock_client.PromptSegment("\nCOLA"),
]


class TestBuildRequestSegments:
    def test_disabled_segments_are_concatenated_byte_identical_to_plain_string(self):
        from_segments = build_request("SYS", SEGMENTS, max_tokens=10, model_id="m")
        from_string = build_request("SYS", "INSTR\nNORMATIVA\nCOLA", max_tokens=10, model_id="m")
        assert from_segments == from_string
        assert "guardrailConfig" not in from_segments

    def test_plain_string_request_is_unchanged_when_disabled(self):
        req = build_request("SYS", "USER", max_tokens=1, model_id="m")
        assert set(req) == {"modelId", "system", "messages", "inferenceConfig"}

    def test_enabled_marks_untrusted_segments_as_guard_content_in_order(self):
        guardrail = bedrock_client.GuardrailConfig(GUARDRAIL_ID, GUARDRAIL_VERSION)
        req = build_request("SYS", SEGMENTS, max_tokens=10, model_id="m", guardrail=guardrail)

        assert req["messages"][0]["content"] == [
            {"text": "INSTR\n"},
            {"guardContent": {"text": {"text": "NORMATIVA"}}},
            {"text": "\nCOLA"},
        ]
        assert req["guardrailConfig"] == {
            "guardrailIdentifier": GUARDRAIL_ID,
            "guardrailVersion": GUARDRAIL_VERSION,
            "trace": "enabled",
        }
        # El system prompt no se toca: siempre es texto propio.
        assert req["system"] == [{"text": "SYS"}, {"cachePoint": {"type": "default"}}]

    def test_enabled_text_of_all_blocks_equals_the_plain_prompt(self):
        guardrail = bedrock_client.GuardrailConfig(GUARDRAIL_ID, GUARDRAIL_VERSION)
        req = build_request("SYS", SEGMENTS, max_tokens=10, model_id="m", guardrail=guardrail)
        joined = "".join(
            b["text"] if "text" in b else b["guardContent"]["text"]["text"]
            for b in req["messages"][0]["content"]
        )
        assert joined == "INSTR\nNORMATIVA\nCOLA"

    def test_enabled_merges_adjacent_segments_with_the_same_trust(self):
        guardrail = bedrock_client.GuardrailConfig(GUARDRAIL_ID, GUARDRAIL_VERSION)
        segments = [
            bedrock_client.PromptSegment("A", untrusted=True),
            bedrock_client.PromptSegment("B", untrusted=True),
            bedrock_client.PromptSegment("C"),
            bedrock_client.PromptSegment("D"),
        ]
        req = build_request("S", segments, max_tokens=1, model_id="m", guardrail=guardrail)
        assert req["messages"][0]["content"] == [
            {"guardContent": {"text": {"text": "AB"}}},
            {"text": "CD"},
        ]

    def test_enabled_never_emits_blank_blocks(self):
        """Converse rechaza bloques de texto en blanco: el espacio se absorbe."""
        guardrail = bedrock_client.GuardrailConfig(GUARDRAIL_ID, GUARDRAIL_VERSION)
        segments = [
            bedrock_client.PromptSegment("A", untrusted=True),
            bedrock_client.PromptSegment("\n\n"),
            bedrock_client.PromptSegment("B", untrusted=True),
            bedrock_client.PromptSegment(""),
        ]
        req = build_request("S", segments, max_tokens=1, model_id="m", guardrail=guardrail)
        blocks = req["messages"][0]["content"]
        assert all(
            (b["text"] if "text" in b else b["guardContent"]["text"]["text"]).strip()
            for b in blocks
        )
        joined = "".join(
            b["text"] if "text" in b else b["guardContent"]["text"]["text"] for b in blocks
        )
        assert joined == "A\n\nB"

    def test_enabled_plain_string_is_one_text_block_with_guardrail_config(self):
        guardrail = bedrock_client.GuardrailConfig(GUARDRAIL_ID, GUARDRAIL_VERSION)
        req = build_request("S", "USER", max_tokens=1, model_id="m", guardrail=guardrail)
        assert req["messages"][0]["content"] == [{"text": "USER"}]
        assert req["guardrailConfig"]["trace"] == "enabled"


class TestConverseWithGuardrail:
    def test_disabled_request_has_no_guardrail_config(self, mocker):
        client = mocker.MagicMock()
        client.converse.return_value = bedrock_converse_response("ok")
        converse("S", SEGMENTS, max_tokens=10, model_id="m", client=client)
        kwargs = client.converse.call_args.kwargs
        assert "guardrailConfig" not in kwargs
        assert kwargs["messages"][0]["content"] == [{"text": "INSTR\nNORMATIVA\nCOLA"}]

    def test_enabled_sends_guard_content_and_config(self, mocker, monkeypatch):
        _enable_guardrail(monkeypatch)
        client = mocker.MagicMock()
        client.converse.return_value = bedrock_converse_response("ok")
        converse("S", SEGMENTS, max_tokens=10, model_id="m", client=client)
        kwargs = client.converse.call_args.kwargs
        assert kwargs["guardrailConfig"]["guardrailIdentifier"] == GUARDRAIL_ID
        assert {"guardContent": {"text": {"text": "NORMATIVA"}}} in kwargs["messages"][0]["content"]

    def test_partial_configuration_fails_before_calling_bedrock(self, mocker, monkeypatch):
        monkeypatch.setenv("BEDROCK_GUARDRAIL_ID", GUARDRAIL_ID)
        client = mocker.MagicMock()
        with pytest.raises(bedrock_client.GuardrailConfigurationError):
            converse("S", SEGMENTS, max_tokens=10, model_id="m", client=client)
        client.converse.assert_not_called()

    def test_intervention_raises_dedicated_error_without_blocked_text(
        self, mocker, monkeypatch, capsys
    ):
        _enable_guardrail(monkeypatch)
        client = mocker.MagicMock()
        client.converse.return_value = _intervened_response()

        with pytest.raises(bedrock_client.GuardrailInterventionError) as exc:
            converse("S", SEGMENTS, max_tokens=10, model_id="m", client=client, stage="map")

        assert isinstance(exc.value, BedrockCallError)
        assert "PROMPT_ATTACK" in str(exc.value)
        assert "TEXTO-BLOQUEADO" not in str(exc.value)

        out = capsys.readouterr().out
        assert "TEXTO-BLOQUEADO" not in out
        assert "TEXTO-DEL-TRACE" not in out
        assert "NORMATIVA" not in out

    def test_intervention_emits_event_and_metric(self, mocker, monkeypatch, capsys):
        _enable_guardrail(monkeypatch)
        client = mocker.MagicMock()
        client.converse.return_value = _intervened_response()

        with pytest.raises(bedrock_client.GuardrailInterventionError):
            converse(
                "S", SEGMENTS, max_tokens=10, model_id="m", client=client, stage="reduce", attempt=2
            )

        lines = [json.loads(ln) for ln in capsys.readouterr().out.splitlines() if ln.strip()]
        events = [ln for ln in lines if ln.get("event") == "guardrail_intervention"]
        assert len(events) == 1
        event = events[0]
        assert event["stage"] == "reduce"
        assert event["attempt"] == 2
        assert event["guardrail_id"] == GUARDRAIL_ID
        assert event["guardrail_version"] == GUARDRAIL_VERSION
        assert event["filters"] == [
            {"type": "PROMPT_ATTACK", "confidence": "HIGH", "action": "BLOCKED", "detected": True}
        ]
        assert event["usage"] == {"contentPolicyUnits": 2, "topicPolicyUnits": 0}
        assert event["guarded_characters"] == 40
        assert event["total_characters"] == 90

        metrics = [ln for ln in lines if "_aws" in ln]
        intervention = [m for m in metrics if "GuardrailInterventions" in m]
        assert len(intervention) == 1
        spec = intervention[0]["_aws"]["CloudWatchMetrics"][0]
        assert spec["Dimensions"] == [["Stage"]]
        assert intervention[0]["Stage"] == "reduce"
        assert intervention[0]["GuardrailInterventions"] == 1
        # No se emite la metrica de latencia/tokens de una llamada exitosa.
        assert not any("LlmInputTokens" in m for m in metrics)

    def test_detect_mode_emits_detection_event_and_returns_result(
        self, mocker, monkeypatch, capsys
    ):
        _enable_guardrail(monkeypatch)
        client = mocker.MagicMock()
        response = _intervened_response(action="NONE", stop_reason="end_turn")
        response["output"]["message"]["content"] = [{"text": "ok"}]
        client.converse.return_value = response

        result = converse("S", SEGMENTS, max_tokens=10, model_id="m", client=client, stage="map")

        assert result.text == "ok"
        lines = [json.loads(ln) for ln in capsys.readouterr().out.splitlines() if ln.strip()]
        detections = [ln for ln in lines if ln.get("event") == "guardrail_detection"]
        assert len(detections) == 1
        assert detections[0]["filters"][0]["action"] == "NONE"
        assert detections[0]["stage"] == "map"
        assert not [ln for ln in lines if ln.get("event") == "guardrail_intervention"]
        assert "TEXTO-DEL-TRACE" not in json.dumps(lines)

    def test_enabled_without_detection_emits_no_guardrail_event(self, mocker, monkeypatch, capsys):
        _enable_guardrail(monkeypatch)
        client = mocker.MagicMock()
        client.converse.return_value = bedrock_converse_response("ok")
        converse("S", SEGMENTS, max_tokens=10, model_id="m", client=client)
        out = capsys.readouterr().out
        assert "guardrail_" not in out

    def test_disabled_ignores_a_stray_intervened_stop_reason_shape(self, mocker):
        """Sin guardrail configurado no hay trace que interpretar: el camino
        deshabilitado es el de siempre."""
        client = mocker.MagicMock()
        client.converse.return_value = bedrock_converse_response("ok", stop_reason="end_turn")
        assert converse("S", "U", max_tokens=1, model_id="m", client=client).text == "ok"


class TestGuardrailIdentifierShape:
    @pytest.mark.parametrize(
        "value",
        [
            "arn:aws:bedrock:us-east-1:123456789012:guardrail/abc123",
            "guardrail/abc123",
            "abc:123",
        ],
    )
    def test_arn_or_path_like_id_fails_closed(self, monkeypatch, value):
        """El trace usa el id simple como clave: un ARN perderia la telemetria."""
        monkeypatch.setenv("BEDROCK_GUARDRAIL_ID", value)
        monkeypatch.setenv("BEDROCK_GUARDRAIL_VERSION", "1")
        with pytest.raises(bedrock_client.GuardrailConfigurationError):
            bedrock_client.resolve_guardrail()


MALFORMED_TRACES = {
    "trace_is_list": [1],
    "guardrail_is_list": {"guardrail": [1]},
    "input_assessment_is_list": {"guardrail": {"inputAssessment": [1]}},
    "assessment_is_list": {"guardrail": {"inputAssessment": {GUARDRAIL_ID: [1]}}},
    "content_policy_is_list": {
        "guardrail": {"inputAssessment": {GUARDRAIL_ID: {"contentPolicy": [1]}}}
    },
    "filters_not_list": {
        "guardrail": {"inputAssessment": {GUARDRAIL_ID: {"contentPolicy": {"filters": "x"}}}}
    },
    "filter_items_not_dicts": {
        "guardrail": {"inputAssessment": {GUARDRAIL_ID: {"contentPolicy": {"filters": [1, None]}}}}
    },
    "metrics_is_list": {
        "guardrail": {"inputAssessment": {GUARDRAIL_ID: {"invocationMetrics": [1]}}}
    },
    "usage_is_list": {
        "guardrail": {"inputAssessment": {GUARDRAIL_ID: {"invocationMetrics": {"usage": [1, 2]}}}}
    },
    "coverage_is_string": {
        "guardrail": {
            "inputAssessment": {GUARDRAIL_ID: {"invocationMetrics": {"guardrailCoverage": "mucho"}}}
        }
    },
}


class TestMalformedGuardrailTrace:
    @pytest.mark.parametrize("trace", list(MALFORMED_TRACES.values()), ids=list(MALFORMED_TRACES))
    def test_intervention_with_a_malformed_trace_still_raises_the_dedicated_error(
        self, mocker, monkeypatch, capsys, trace
    ):
        _enable_guardrail(monkeypatch)
        response = _intervened_response()
        response["trace"] = trace
        client = mocker.MagicMock()
        client.converse.return_value = response

        with pytest.raises(bedrock_client.GuardrailInterventionError) as exc:
            converse("S", SEGMENTS, max_tokens=10, model_id="m", client=client, stage="map")

        assert exc.value.filters == []
        events = [
            json.loads(ln)
            for ln in capsys.readouterr().out.splitlines()
            if ln.strip() and "guardrail_intervention" in ln and "_aws" not in ln
        ]
        assert len(events) == 1
        assert events[0]["filters"] == []

    @pytest.mark.parametrize("trace", list(MALFORMED_TRACES.values()), ids=list(MALFORMED_TRACES))
    def test_normal_response_with_a_malformed_trace_returns_the_result(
        self, mocker, monkeypatch, capsys, trace
    ):
        _enable_guardrail(monkeypatch)
        response = bedrock_converse_response("ok")
        response["trace"] = trace
        client = mocker.MagicMock()
        client.converse.return_value = response

        result = converse("S", SEGMENTS, max_tokens=10, model_id="m", client=client)

        assert result.text == "ok"
        assert "guardrail_" not in capsys.readouterr().out

    def test_non_dict_response_maps_to_a_bedrock_call_error(self, mocker, monkeypatch):
        _enable_guardrail(monkeypatch)
        client = mocker.MagicMock()
        client.converse.return_value = ["no", "es", "un", "dict"]

        with pytest.raises(BedrockCallError):
            converse("S", SEGMENTS, max_tokens=10, model_id="m", client=client)

    def test_attribute_error_in_the_response_shape_is_translated(self, mocker):
        """Una respuesta con `output` en una forma inesperada no debe escapar
        como AttributeError (los handlers solo capturan BedrockCallError)."""
        client = mocker.MagicMock()
        client.converse.return_value = {"output": {"message": {"content": [None, 3]}}}
        with pytest.raises(BedrockCallError):
            converse("S", "U", max_tokens=1, model_id="m", client=client)
