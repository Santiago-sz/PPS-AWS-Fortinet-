from datetime import datetime, timezone

import pytest

from pps_desktop.report_model import NOT_AVAILABLE, build_report_model
from report_fixtures import ACCOUNT_ID, FULL_S3_URI, minimal_result, rich_result

NOW = datetime(2026, 12, 6, 15, 30, tzinfo=timezone.utc)


def build(result):
    return build_report_model(result, generated_at=NOW, version="9.9.9")


def test_cover_fields_and_sections():
    model = build(rich_result())
    cover = dict((f.label, f.value) for f in model.cover)
    assert cover["Política auditada"] == "Política institucional"
    assert cover["Dispositivo"] == "FortiGate Laboratorio"
    assert cover["Versión de PostureGuard"] == "9.9.9"
    assert cover["ID de auditoría"] == "audit-7"
    assert cover["Estado de la auditoría"] == "Parcial · límite alcanzado"
    assert "2026" in cover["Fecha de la auditoría"] and "2026" in cover["Informe generado"]
    assert model.sections == [
        "Resumen ejecutivo",
        "Hallazgos",
        "Controles indeterminados",
        "Bibliografía",
    ]


def test_summary_counts_partial_and_notes():
    summary = build(rich_result()).summary
    counts = {row.key: row.count for row in summary.status_rows}
    assert counts["pass"] == counts["fail"] == counts["indeterminate"] == 1
    assert counts["not_applicable"] == 1 and counts["not_evaluated"] == 1
    assert summary.partial and "parcial" in summary.partial_text.lower()
    assert summary.coverage_text == "80 %"
    assert summary.compliance_text == "50 %"
    assert summary.notes[0] == "Se alcanzó el límite de tiempo."
    assert summary.failure_reason == "Límite de tiempo alcanzado."


def test_findings_grouped_with_clause_remediation_and_missing_clause():
    model = build(rich_result())
    assert [g.name for g in model.groups] == [
        "Acceso e identidad",
        "Registro y monitoreo",
        "Protección de red",
    ]
    by_id = {f.check_id: f for g in model.groups for f in g.findings}
    fail = by_id["C-1"]
    assert fail.status_label == "Fallido"
    assert fail.clause.heading_path == "Acceso / Administración"
    assert fail.clause.page == "4" and "redes autorizadas" in fail.clause.quote
    assert fail.remediation.steps == ["Definir trusthost.", "Verificar acceso."]
    assert "trusthost1" in fail.remediation.cli
    assert by_id["C-3"].clause is None
    assert by_id["C-3"].remediation is None
    assert by_id["C-5"].status_label == "No evaluado"
    assert by_id["C-5"].evidence == "Sin evidencia registrada"
    assert "Aprobado" == by_id["C-2"].status_label
    assert (
        model.disclaimer
        == "Propuesta generada por IA. No se aplicó ningún cambio en el dispositivo."
    )


def test_indeterminate_section_explains_why():
    items = build(rich_result()).indeterminate
    assert [i.check_id for i in items] == ["C-4"]
    item = items[0]
    assert "no pudo leerse" in item.reason
    assert item.reported_status_label == "Aprobado"
    assert any("firewall_policy" in gap for gap in item.gaps)
    assert any("trusthost1" in gap for gap in item.gaps)
    # Sin evidencia no se muestra la propuesta del manifest.
    by_id = {f.check_id: f for g in build(rich_result()).groups for f in g.findings}
    assert by_id["C-4"].remediation is None


def test_bibliography_groups_by_kind_and_cites_controls():
    bib = build(rich_result()).bibliography
    assert bib.policy_file == "politica-institucional.pdf"
    normative = {r.file: r.controls for r in bib.normative}
    technical = {r.file: r.controls for r in bib.technical}
    assert normative == {"NIST-SP-800-53.pdf": ["C-1", "C-2"]}
    assert technical == {"notas-lab.md": ["C-1"], "fortios-7.6-admin-guide.pdf": ["C-2"]}
    assert not bib.empty


def test_no_references_is_explicit():
    model = build(minimal_result())
    assert model.bibliography.empty
    assert model.bibliography.policy_file == NOT_AVAILABLE
    assert model.bibliography.normative == [] and model.bibliography.technical == []


def test_empty_findings_and_failed_generation_do_not_crash():
    model = build(minimal_result(status="generation_failed", failure_reason="El modelo falló."))
    assert model.groups == [] and model.indeterminate == []
    assert model.summary.partial
    assert dict((f.label, f.value) for f in model.cover)["Estado de la auditoría"] == (
        "Error de generación"
    )
    assert model.summary.coverage_text == NOT_AVAILABLE
    assert model.summary.compliance_text == NOT_AVAILABLE
    assert model.summary.failure_reason == "El modelo falló."


def test_missing_fields_show_not_available():
    cover = dict((f.label, f.value) for f in build(minimal_result()).cover)
    assert cover["Política auditada"] == NOT_AVAILABLE
    assert cover["Dispositivo"] == NOT_AVAILABLE
    assert cover["Fecha de la auditoría"] == NOT_AVAILABLE


def test_model_never_carries_account_ids_or_s3_uris():
    model = build(rich_result())
    text = repr(model)
    assert ACCOUNT_ID not in text
    assert "s3://" not in text and FULL_S3_URI not in text


def test_reference_kind_rule_matches_the_audit_engine_contract():
    import importlib.util
    from pathlib import Path

    from pps_desktop import report_model

    path = Path(__file__).resolve().parents[2] / "audit-engine" / "contracts" / "reference_kinds.py"
    if not path.is_file():
        pytest.skip("audit-engine no está disponible junto a la app")
    spec = importlib.util.spec_from_file_location("reference_kinds_contract", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert report_model.TECHNICAL_PREFIXES == module.TECHNICAL_PREFIXES
    for source in ("propio/a.md", "/Fortinet/x.pdf", "nist/y.pdf", "", None, "otro/propio/z"):
        assert report_model.reference_kind(source) == module.classify(source)


def test_toc_entries_follow_the_document_order():
    from pps_desktop.report_model import toc_entries

    entries = toc_entries(build(rich_result()))
    assert entries[0] == (1, "Resumen ejecutivo") and entries[-1] == (
        2,
        "Referencias técnicas (no normativas)",
    )
    assert (2, "Acceso e identidad") in entries
    empty = toc_entries(build(minimal_result()))
    assert (2, "Documentos normativos") not in empty and empty[-1] == (2, "Documento auditado")
