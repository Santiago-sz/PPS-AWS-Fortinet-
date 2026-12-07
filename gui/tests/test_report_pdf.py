from datetime import datetime, timezone
import re

from pypdf import PdfReader

from pps_desktop.report_model import build_report_model
from pps_desktop.report_pdf import write_pdf
from report_fixtures import ACCOUNT_ID, FULL_S3_URI, minimal_result, rich_result

NOW = datetime(2026, 12, 6, 15, 30, tzinfo=timezone.utc)


def produce(tmp_path, result):
    path = tmp_path / "informe.pdf"
    write_pdf(build_report_model(result, generated_at=NOW, version="9.9.9"), path)
    return path


def squash(text):
    """Qt separa las palabras con tabulaciones y espacios duros: se normalizan."""
    return re.sub(r"[\s\xa0]+", " ", text).strip()


def page_lines(path):
    """Renglones normalizados de cada página, sin renglones vacíos."""
    pages = []
    for page in PdfReader(str(path)).pages:
        lines = (squash(raw) for raw in (page.extract_text() or "").splitlines())
        pages.append([line for line in lines if line])
    return pages


def flat(pages):
    return " ".join(line for page in pages for line in page)


def test_pdf_is_valid_with_headings_and_bibliography(tmp_path):
    path = produce(tmp_path, rich_result())
    data = path.read_bytes()
    assert data.startswith(b"%PDF") and len(data) > 5000
    pages = page_lines(path)
    assert 4 <= len(pages) <= 15
    text = flat(pages)
    for expected in (
        "Resumen ejecutivo",
        "Hallazgos",
        "Controles indeterminados",
        "Bibliografía",
        "Documentos normativos",
        "Referencias técnicas (no normativas)",
        "NIST-SP-800-53.pdf",
        "notas-lab.md",
        "politica-institucional.pdf",
        "Política institucional",
        "9.9.9",
        "audit-7",
        "Propuesta generada por IA",
        "No disponible",
    ):
        assert expected in text, expected


def test_table_of_contents_page_numbers_match_real_pages(tmp_path):
    pages = page_lines(produce(tmp_path, rich_result()))
    toc_index = next(i for i, lines in enumerate(pages) if "Contenido" in lines)
    entries = {}
    previous = None
    for line in pages[toc_index]:
        if line.isdigit() and previous:
            entries[previous] = int(line)
        previous = line
    titles = [
        "Resumen ejecutivo",
        "Hallazgos",
        "Acceso e identidad",
        "Protección de red",
        "Controles indeterminados",
        "Bibliografía",
        "Documentos normativos",
    ]
    for title in titles:
        assert title in entries, (title, entries)
        real = next(i + 1 for i, lines in enumerate(pages) if i > toc_index and title in lines)
        assert entries[title] == real, (title, entries[title], real)


def test_body_pages_have_page_numbers_cover_does_not(tmp_path):
    pages = page_lines(produce(tmp_path, rich_result()))
    assert not any("Página 1 de" in line for line in pages[0])
    assert f"Página 2 de {len(pages)}" in pages[1]
    assert f"Página {len(pages)} de {len(pages)}" in pages[-1]


def test_empty_audit_renders(tmp_path):
    text = flat(page_lines(produce(tmp_path, minimal_result(status="no_verifiable_controls"))))
    assert "Sin controles verificables" in text
    assert "no registra documentos de referencia" in text.lower()


def test_no_account_id_or_s3_uri_leaks(tmp_path):
    text = flat(page_lines(produce(tmp_path, rich_result())))
    assert ACCOUNT_ID not in text and "s3://" not in text and FULL_S3_URI not in text
    assert "[OCULTO]" in text


def test_long_unbroken_values_wrap_instead_of_overflowing(tmp_path):
    # La CLI de la fixture trae una cadena de 400 caracteres sin espacios.
    text = flat(page_lines(produce(tmp_path, rich_result())))
    assert text.replace(" ", "").count("10.10.0.0/") >= 40
