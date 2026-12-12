from datetime import datetime, timezone

from docx import Document

from pps_desktop.report_docx import write_docx
from pps_desktop.report_model import build_report_model
from report_fixtures import ACCOUNT_ID, FULL_S3_URI, minimal_result, rich_result

NOW = datetime(2026, 12, 6, 15, 30, tzinfo=timezone.utc)


def produce(tmp_path, result):
    path = tmp_path / "informe.docx"
    write_docx(build_report_model(result, generated_at=NOW, version="9.9.9"), path)
    return path


def full_text(doc):
    parts = [p.text for p in doc.paragraphs]
    for table in doc.tables:
        for row in table.rows:
            parts.extend(cell.text for cell in row.cells)
    return "\n".join(parts)


def test_headings_cover_toc_bibliography_and_disclaimer(tmp_path):
    path = produce(tmp_path, rich_result())
    doc = Document(str(path))
    headings = [
        (p.style.name, p.text) for p in doc.paragraphs if p.style.name.startswith("Heading")
    ]
    level1 = [t for s, t in headings if s == "Heading 1"]
    assert level1 == ["Resumen ejecutivo", "Hallazgos", "Controles indeterminados", "Bibliografía"]
    level2 = [t for s, t in headings if s == "Heading 2"]
    assert "Acceso e identidad" in level2 and "Protección de red" in level2
    assert any(
        s == "Heading 3" and t.startswith("C-1 · Acceso administrativo") for s, t in headings
    )
    text = full_text(doc)
    for expected in (
        "Política institucional",
        "FortiGate Laboratorio",
        "9.9.9",
        "audit-7",
        "Parcial · límite alcanzado",
        "Documentos normativos",
        "Referencias técnicas (no normativas)",
        "politica-institucional.pdf",
        "NIST-SP-800-53.pdf",
        "notas-lab.md",
        "fortios-7.6-admin-guide.pdf",
        "Propuesta generada por IA. No se aplicó ningún cambio en el dispositivo.",
        "No disponible",
        "firewall_policy",
        "Se alcanzó el límite de tiempo.",
    ):
        assert expected in text, expected
    xml = doc.element.xml
    assert "TOC \\o" in xml and 'w:fldCharType="separate"' in xml
    # Entradas precargadas: legibles antes de que Word actualice el campo.
    toc_text = "\n".join(p.text for p in doc.paragraphs if p.style.name.startswith("TOC"))
    assert "Resumen ejecutivo" in toc_text and "Bibliografía" in toc_text


def test_footer_has_page_field_and_logo_is_embedded(tmp_path):
    doc = Document(str(produce(tmp_path, rich_result())))
    footer_xml = doc.sections[0].footer._element.xml
    assert "PAGE" in footer_xml
    assert doc.inline_shapes and len(doc.inline_shapes) >= 1


def test_empty_and_failed_audit_render(tmp_path):
    doc = Document(str(produce(tmp_path, minimal_result(status="generation_failed"))))
    text = full_text(doc)
    assert "Error de generación" in text
    assert "no registra documentos de referencia" in text.lower()


def test_no_account_id_or_s3_uri_leaks(tmp_path):
    path = produce(tmp_path, rich_result())
    import zipfile

    with zipfile.ZipFile(path) as archive:
        blob = b"".join(archive.read(n) for n in archive.namelist() if n.endswith(".xml")).decode()
    assert ACCOUNT_ID not in blob and "s3://" not in blob and FULL_S3_URI not in blob


def test_redaction_in_every_field(tmp_path):
    import zipfile

    from report_fixtures import KEPT, LEAK_NEEDLES, kept_result, leaky_result

    def blob_of(result):
        with zipfile.ZipFile(produce(tmp_path, result)) as archive:
            names = [n for n in archive.namelist() if n.endswith(".xml")]
            return b"".join(archive.read(n) for n in names).decode()

    assert not [n for n in LEAK_NEEDLES if n in blob_of(leaky_result())]
    kept = blob_of(kept_result())
    assert all(item in kept for item in KEPT)
