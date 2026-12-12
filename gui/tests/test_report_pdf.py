from datetime import datetime, timezone
import re

from PySide6.QtGui import QFontDatabase
from pypdf import PdfReader
import pytest

from pps_desktop.report_model import build_report_model
from pps_desktop.report_pdf import write_pdf
from report_fixtures import ACCOUNT_ID, FULL_S3_URI, minimal_result, rich_result


@pytest.fixture(autouse=True)
def _needs_fonts(qt_application):
    """Sin fuentes Qt dibuja recuadros y no hay texto que comprobar (p. ej. un CI sin fuentes)."""
    if not QFontDatabase.families():
        pytest.skip("Qt no encontró fuentes: no se puede comprobar el texto del PDF")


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


def test_redaction_in_every_field(tmp_path):
    from report_fixtures import KEPT, LEAK_NEEDLES, kept_result, leaky_result

    text = flat(page_lines(produce(tmp_path, leaky_result())))
    assert not [n for n in LEAK_NEEDLES if n in text]
    # Las líneas largas se parten donde haga falta: se compara sin espacios.
    kept = flat(page_lines(produce(tmp_path, kept_result()))).replace(" ", "")
    assert "serie123456789012delequipo" in kept and KEPT[3].replace(" ", "") in kept


def test_contents_keep_page_numbers_when_a_group_name_has_extra_spaces(tmp_path):
    from pps_desktop.domain import normalize

    manifest = {
        "run_id": "r",
        "checks": [{"check_id": "1", "title": "T", "category": "Acceso  e identidad "}],
    }
    report = {
        "run_id": "r",
        "status": "completed",
        "findings": [{"check_id": "1", "status": "pass"}],
    }
    pages = page_lines(produce(tmp_path, normalize(manifest, report)))
    toc = next(lines for lines in pages if "Contenido" in lines)
    assert any(line.isdigit() for line in toc)
    assert "No se pudieron calcular los números de página." not in toc


def test_finding_tables_that_fit_a_page_are_never_split(tmp_path):
    from pps_desktop.domain import normalize

    count = 40
    cli = "config system admin\n    edit admin\n    next\nend"
    checks = [
        {"check_id": f"S-{i:03d}", "title": f"Control {i}", "category": f"Grupo {i % 3}"}
        for i in range(count)
    ]
    findings = [
        {
            "check_id": c["check_id"],
            "status": "fail",
            "evidence": "evidencia " * 12,
            "remediation": {
                "summary": "Resumen",
                "steps": ["Paso uno", "Paso dos"],
                "fortigate_cli": cli,
            },
        }
        for c in checks
    ]
    result = normalize(
        {"run_id": "r", "checks": checks},
        {"run_id": "r", "status": "completed", "findings": findings},
    )
    pages = page_lines(produce(tmp_path, result))
    # Una tabla partida repite su fila de título en la página siguiente.
    titles = [line for page in pages for line in page if re.match(r"^S-\d{3} · Control", line)]
    assert len(titles) == count
    for page in pages:
        starts = [i for i, line in enumerate(page) if re.match(r"^S-\d{3} · Control", line)]
        for index in starts:
            assert any("Endpoints consultados" in line for line in page[index:])
