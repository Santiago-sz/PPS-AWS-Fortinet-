"""Modelo del informe de auditoría, independiente del formato.

Python puro: sin Qt ni python-docx. Se construye a partir del resultado ya
normalizado (`domain.normalize`) y lo consumen los dos generadores
(`report_docx`, `report_pdf`). Así el contenido, el orden y los textos son los
mismos en Word y en PDF. Todo texto pasa por `domain.redact`; un dato ausente
se muestra como «No disponible» y nunca se inventa.
"""

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from . import __version__
from .domain import ACTIONABLE, REMEDIATION_DISCLAIMER, RUN_STATUSES, STATUSES, local_time, redact

NOT_AVAILABLE = "No disponible"
REPORT_TITLE = "Informe de auditoría de postura de seguridad"
NO_CLAUSE_TEXT = "No disponible: el hallazgo no cita una cláusula verificable de la política."
NO_REFERENCES_TEXT = (
    "Esta auditoría no registra documentos de referencia de la base de conocimiento. "
    "El único documento utilizado es la política auditada."
)
SECTION_SUMMARY = "Resumen ejecutivo"
SECTION_FINDINGS = "Hallazgos"
SECTION_INDETERMINATE = "Controles indeterminados"
SECTION_BIBLIOGRAPHY = "Bibliografía"
STATUS_TEXT_COLORS = {"not_evaluated": "#5B6B7F"}  # el gris de la barra es ilegible como texto
SECTIONS = [SECTION_SUMMARY, SECTION_FINDINGS, SECTION_INDETERMINATE, SECTION_BIBLIOGRAPHY]
NORMATIVE_TITLE = "Documentos normativos"
TECHNICAL_TITLE = "Referencias técnicas (no normativas)"

# Misma regla que `audit-engine/contracts/reference_kinds.py`. La app de escritorio
# se empaqueta sola y no puede importar ese módulo; un test compara ambas listas.
TECHNICAL_PREFIXES = ("propio/", "fortinet/")
LOGO_PATH = Path(__file__).parent / "assets" / "LogoPostureGuard.png"

# Etiquetas de las lagunas de datos, alineadas con los textos del toolkit.
GAP_LABELS = {
    "unreadable": "el endpoint `{endpoint}` no pudo leerse",
    "empty_not_possible": "el endpoint `{endpoint}` devolvió una respuesta vacía que no es posible",
    "missing_field": "la respuesta de `{endpoint}` no trae el campo `{field}`",
    "not_read": "el endpoint declarado `{endpoint}` no se leyó",
}
MAIN_STATUSES = ("pass", "fail", "indeterminate", "not_applicable")


@dataclass
class Field:
    label: str
    value: str


@dataclass
class StatusRow:
    key: str
    label: str
    count: int


@dataclass
class Summary:
    status_rows: list
    expected: int
    evaluated: int
    coverage_text: str
    compliance_text: str
    partial: bool
    partial_text: str
    notes: list
    failure_reason: str
    anomalies: list


@dataclass
class Clause:
    heading_path: str
    page: str
    quote: str


@dataclass
class Remediation:
    summary: str | None
    steps: list
    cli: str | None


@dataclass
class FindingBlock:
    check_id: str
    title: str
    status: str
    status_label: str
    intent: str
    evidence: str
    clause: Clause | None
    endpoints: list
    remediation: Remediation | None


@dataclass
class Group:
    name: str
    findings: list


@dataclass
class IndeterminateItem:
    check_id: str
    title: str
    reason: str
    reported_status_label: str
    gaps: list


@dataclass
class Reference:
    file: str
    controls: list


@dataclass
class Bibliography:
    policy_file: str
    normative: list
    technical: list

    @property
    def empty(self):
        return not (self.normative or self.technical)


@dataclass
class ReportModel:
    title: str
    logo_path: Path | None
    cover: list
    summary: Summary
    groups: list
    indeterminate: list
    bibliography: Bibliography
    disclaimer: str
    version: str
    sections: list = field(default_factory=lambda: list(SECTIONS))


def reference_kind(source):
    key = source.strip().lstrip("/").lower() if isinstance(source, str) else ""
    return "technical" if key.startswith(TECHNICAL_PREFIXES) else "normative"


def _text(value, default=NOT_AVAILABLE):
    """Texto redactado; vacío o ausente se informa como no disponible."""
    if value is None or (isinstance(value, str) and not value.strip()):
        return default
    if isinstance(value, (dict, list)):
        import json

        value = json.dumps(value, ensure_ascii=False, indent=2)
    return redact(str(value))


def _percent(value):
    return NOT_AVAILABLE if value is None else f"{value:.0f} %"


def format_moment(moment):
    """«dd/mm/aaaa hh:mm (UTC±hh:mm)» en la hora local del equipo."""
    local = moment.astimezone()
    offset = local.strftime("%z")
    return local.strftime("%d/%m/%Y %H:%M") + f" (UTC{offset[:3]}:{offset[3:]})"


def _date(value):
    shown = local_time(value)
    if not (value and shown[:1].isdigit()):
        return NOT_AVAILABLE
    return format_moment(datetime.fromisoformat(str(value).replace("Z", "+00:00")))


def _clause(row):
    clause = row.get("clause_ref")
    if not isinstance(clause, dict):
        return None
    heading = clause.get("heading_path")
    path = " / ".join(map(str, heading)) if isinstance(heading, list) else heading
    return Clause(_text(path), _text(clause.get("page")), _text(clause.get("quote")))


def _remediation(row):
    proposal = row.get("remediation")
    if not proposal or row["status"] not in ACTIONABLE:
        return None
    return Remediation(
        proposal.get("summary"), list(proposal.get("steps") or []), proposal.get("fortigate_cli")
    )


def _gap_text(gap):
    if not isinstance(gap, dict):
        return _text(gap)
    template = GAP_LABELS.get(gap.get("kind"), "dato no disponible en `{endpoint}`")
    return template.format(
        endpoint=_text(gap.get("endpoint"), "?"), field=_text(gap.get("field"), "?")
    ).capitalize()


def _summary(result):
    counts = result.get("counts", {})
    rows = [
        StatusRow(key, STATUSES[key], counts.get(key, 0))
        for key in STATUSES
        if key in MAIN_STATUSES or counts.get(key, 0)
    ]
    partial = bool(result.get("partial"))
    if partial:
        partial_text = (
            "Auditoría parcial: el resultado no debe leerse como la postura total del dispositivo."
        )
    else:
        partial_text = "Auditoría completa: se evaluaron todos los controles esperados."
    anomalies = list(result.get("anomalies", []))
    return Summary(
        status_rows=rows,
        expected=counts.get("expected", 0),
        evaluated=counts.get("evaluated", 0),
        coverage_text=_percent(result.get("coverage_percent")),
        compliance_text=_percent(result.get("compliance_percent")),
        partial=partial,
        partial_text=partial_text,
        notes=[_text(n) for n in result.get("notes", [])],
        failure_reason=_text(result.get("failure_reason"), ""),
        anomalies=[_text(a) for a in anomalies],
    )


def _bibliography(result, rows):
    cited = {"normative": {}, "technical": {}}
    for row in rows:
        for ref in row.get("references") or []:
            source = ref.get("source") if isinstance(ref, dict) else None
            if not isinstance(source, str) or not source.strip():
                continue
            controls = cited[reference_kind(source)].setdefault(source.strip(), [])
            if row["check_id"] not in controls:
                controls.append(row["check_id"])

    def entries(kind):
        return [
            Reference(_text(key.rsplit("/", 1)[-1]), controls)
            for key, controls in cited[kind].items()
        ]

    return Bibliography(
        _text(result.get("policy_file")), entries("normative"), entries("technical")
    )


def build_report_model(result, generated_at=None, version=None, logo_path=LOGO_PATH):
    """Arma el modelo a partir de un resultado normalizado."""
    generated_at = generated_at or datetime.now().astimezone()
    rows = result.get("rows", [])
    groups = {}
    for row in rows:
        block = FindingBlock(
            check_id=row["check_id"],
            title=_text(row.get("title")),
            status=row["status"],
            status_label=STATUSES.get(row["status"], str(row["status"])),
            intent=_text(row.get("intent")),
            evidence=_text(row.get("evidence")),
            clause=_clause(row),
            endpoints=[_text(e) for e in row.get("endpoints_used") or []],
            remediation=_remediation(row),
        )
        groups.setdefault(_text(row.get("section"), "Sin sección"), []).append(block)
    indeterminate = [
        IndeterminateItem(
            check_id=row["check_id"],
            title=_text(row.get("title")),
            reason=_text(row.get("status_reason"), "El motivo no fue informado."),
            reported_status_label=STATUSES.get(row.get("reported_status"), NOT_AVAILABLE)
            if row.get("reported_status")
            else NOT_AVAILABLE,
            gaps=[_gap_text(g) for g in row.get("data_gaps") or []],
        )
        for row in rows
        if row["status"] == "indeterminate"
    ]
    device = result.get("device")
    cover = [
        Field("Política auditada", _text(result.get("policy_name"))),
        Field("Dispositivo", _text(device.get("name") if isinstance(device, dict) else None)),
        Field("Fecha de la auditoría", _date(result.get("timestamp"))),
        Field("Informe generado", format_moment(generated_at)),
        Field("Versión de PostureGuard", version or __version__),
        Field("ID de auditoría", _text(result.get("audit_id") or result.get("run_id"))),
        Field(
            "Estado de la auditoría",
            RUN_STATUSES.get(result.get("status"), _text(result.get("status"))),
        ),
    ]
    return ReportModel(
        title=REPORT_TITLE,
        logo_path=logo_path if logo_path and Path(logo_path).is_file() else None,
        cover=cover,
        summary=_summary(result),
        groups=[Group(name, findings) for name, findings in groups.items()],
        indeterminate=indeterminate,
        bibliography=_bibliography(result, rows),
        disclaimer=REMEDIATION_DISCLAIMER,
        version=version or __version__,
    )


SUBSECTION_AUDITED = "Documento auditado"
SUBSECTION_NOTES = "Notas del reporte"


def toc_entries(model):
    """Entradas del índice como `(nivel, título)`, en el orden del documento.

    Es la única fuente del índice: Word recompone el suyo a partir de los
    estilos de título y el PDF lo imprime desde esta lista.
    """
    entries = [(1, SECTION_SUMMARY), (2, SUBSECTION_NOTES), (1, SECTION_FINDINGS)]
    entries += [(2, group.name) for group in model.groups]
    entries += [(1, SECTION_INDETERMINATE), (1, SECTION_BIBLIOGRAPHY), (2, SUBSECTION_AUDITED)]
    if not model.bibliography.empty:
        entries += [(2, NORMATIVE_TITLE), (2, TECHNICAL_TITLE)]
    return entries
