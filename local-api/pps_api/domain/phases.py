"""Fases de una auditoría que un artefacto o el reporte final permiten confirmar.

El pipeline no informa avance a la PC: una fase se registra solo si el manifest
o el reporte prueban que la ejecución llegó hasta ella. Única fuente del mapeo,
usada al escribir los eventos y al leer auditorías anteriores a él.
"""

MANIFEST_PHASES = ("extrayendo", "generando controles", "validando")
REPORT_PHASES = ("recopilando evidencia", "elaborando reporte")
ORDER = (*MANIFEST_PHASES, *REPORT_PHASES)

FROM_MANIFEST = "Confirmado por el manifest generado"
FROM_REPORT = "Confirmado por el reporte recibido"

# Errores del generador posteriores a la extracción (`Tipo:detalle` o literal).
GENERATION_FAILURES = {
    "MapCallBudgetExceededError",
    "ClaudeCallError",
    "MapResponseParseError",
    "generation_failed",
    "no_verifiable_controls",
}


def proven(status, failure_reason, has_manifest):
    """`(fase, origen, mensaje)` de cada fase probada; `status` None si sigue en curso."""
    found = []
    if has_manifest:
        # El generador escribe el manifest solo tras extraer, generar y validar.
        found = [(phase, "manifest", FROM_MANIFEST) for phase in MANIFEST_PHASES]
    if status in {"completed", "truncated"}:
        found += [(phase, "report", FROM_REPORT) for phase in REPORT_PHASES]
    elif not has_manifest and status is not None:
        reason = str(failure_reason or status).split(":")[0]
        if reason == "extraction_error":
            found = [("extrayendo", "report", "El reporte indica que falló la extracción")]
        elif reason in GENERATION_FAILURES:
            found = [(phase, "report", FROM_REPORT) for phase in MANIFEST_PHASES[:2]]
    # `preparation_error`, `execution_error` y demás fallos del executor no prueban
    # que se haya consultado el equipo: quedan las fases que prueba el manifest.
    return found


def with_proven_phases(events, *, status, failure_reason, has_manifest, observed_at, stamps=None):
    """Copia de `events` con las fases probadas que faltan, antes de `finalizado`.

    `stamps` trae la fecha de cada artefacto (`manifest`, `report`); sin ella se
    usa `observed_at` y el mensaje lo aclara. Es idempotente.
    """
    stamps = stamps or {}
    present = {event["phase"] for event in events}
    added = []
    for phase, source, message in proven(status, failure_reason, has_manifest):
        if phase in present:
            continue
        stamp = stamps.get(source)
        suffix = "." if stamp else " (hora de recepción del reporte)."
        added.append(
            {
                "phase": phase,
                "timestamp": stamp or observed_at,
                "message": message + suffix,
            }
        )
    end = next(
        (i for i, event in enumerate(events) if event["phase"] == "finalizado"),
        len(events),
    )
    return [*events[:end], *added, *events[end:]]
