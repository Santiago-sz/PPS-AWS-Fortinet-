import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from docx import Document
from PySide6.QtWidgets import QApplication
import pytest

from pps_desktop import report_export
from pps_desktop.report_export import ReportExportError, export_report
from report_fixtures import rich_result


@pytest.fixture(scope="session", autouse=True)
def qt_app():
    return QApplication.instance() or QApplication([])


@pytest.mark.parametrize("fmt, magic", [("docx", b"PK"), ("pdf", b"%PDF")])
def test_export_writes_file(tmp_path, fmt, magic):
    target = tmp_path / f"informe.{fmt}"
    export_report(rich_result(), fmt, target)
    assert target.read_bytes().startswith(magic)
    assert [p.name for p in tmp_path.iterdir()] == [target.name]
    if fmt == "docx":
        Document(str(target))


def test_failed_export_leaves_no_half_written_file(tmp_path, monkeypatch):
    def broken(model, path):
        path.write_bytes(b"PK parcial")
        raise RuntimeError("falló")

    monkeypatch.setattr(report_export, "write_docx", broken)
    target = tmp_path / "informe.docx"
    with pytest.raises(ReportExportError) as error:
        export_report(rich_result(), "docx", target)
    assert "No se pudo generar el informe" in str(error.value)
    assert list(tmp_path.iterdir()) == []


def test_failed_export_keeps_previous_valid_file(tmp_path, monkeypatch):
    target = tmp_path / "informe.pdf"
    export_report(rich_result(), "pdf", target)
    before = target.read_bytes()
    monkeypatch.setattr(
        report_export, "write_pdf", lambda m, p: (_ for _ in ()).throw(RuntimeError("x"))
    )
    with pytest.raises(ReportExportError):
        export_report(rich_result(), "pdf", target)
    assert target.read_bytes() == before


def test_unknown_format_rejected(tmp_path):
    with pytest.raises(ReportExportError):
        export_report(rich_result(), "odt", tmp_path / "x.odt")
