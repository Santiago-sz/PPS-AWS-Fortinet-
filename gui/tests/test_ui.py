import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QSettings, Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication
import pytest

from pps_desktop.app import Window


@pytest.fixture(scope="session")
def app():
    return QApplication.instance() or QApplication([])


@pytest.fixture
def window(app, tmp_path):
    settings = QSettings(str(tmp_path / "prefs.ini"), QSettings.Format.IniFormat)
    view = Window(demo_mode=True, settings=settings)
    view.show()
    app.processEvents()
    yield view
    view.close()
    app.processEvents()


def test_demo_has_real_computed_metrics_and_no_remote_writes(window):
    assert "DEMOSTRACIÓN" in window.mode_notice.text()
    assert window.current["counts"]["expected"] == 12
    assert window.coverage_bar.value() == 75
    assert "PARCIAL" in window.warning.text()
    assert window.dashboard_table.rowCount() == 3
    assert not window.upload_button.isEnabled()
    assert not window.reaudit_button.isEnabled()


def test_local_connection_is_explicit_and_distinguished_from_aws(window, monkeypatch):
    from pps_desktop import api

    seen = []

    def snapshot(client):
        seen.append(client)
        return {
            "session": {
                "development": True,
                "role": "analyst",
                "environment": "LOCAL",
                "organization": {"id": "local", "name": "Desarrollo"},
                "user": {"id": "developer", "name": "Desarrollador"},
                "devices": [],
                "capabilities": {"reaudit": True},
            },
            "policies": [],
            "audits": [],
            "results": {},
        }

    monkeypatch.setattr(api.ApiClient, "snapshot", snapshot)
    monkeypatch.setattr(window, "run_task", lambda operation, success: success(operation()))
    monkeypatch.setattr(window, "refresh", lambda: None)
    window.connect_local()
    assert seen[0].development and not seen[0].token
    assert "DESARROLLO LOCAL" in window.mode_notice.text()
    assert window.upload_button.isEnabled()
    assert window.cache is None


def test_filter_results_and_keyboard_navigation(window, app):
    window.navigation.setFocus()
    QTest.keyClick(window.navigation, Qt.Key.Key_Down)
    assert window.pages.currentIndex() == 1
    window.navigation.setCurrentRow(3)
    window.result_status.setCurrentIndex(window.result_status.findData("fail"))
    assert window.result_table.rowCount() == 2
    window.result_search.setText("contraseñas")
    assert window.result_table.rowCount() == 1
    window.result_search.clear()
    window.result_status.setCurrentIndex(0)
    assert window.result_table.rowCount() == 12


def test_remediation_column_detail_and_dashboard_count(window):
    headers = [
        window.result_table.horizontalHeaderItem(i).text()
        for i in range(window.result_table.columnCount())
    ]
    assert headers == ["CONTROL", "RESULTADO", "SECCIÓN", "EVIDENCIA", "REMEDIACIÓN", "REFERENCIA"]
    window.navigation.setCurrentRow(3)
    cells = {
        window.result_rows[i]["check_id"]: window.result_table.item(i, 4).text()
        for i in range(window.result_table.rowCount())
    }
    assert cells["CHK-001"] == "Sí" and cells["CHK-006"] == "Sí" and cells["CHK-002"] == "—"
    assert window.remediation_summary.text() == "Remediaciones propuestas: 3"
    rows = {r["check_id"]: r for r in window.current["rows"]}
    detail = window.finding_detail(rows["CHK-001"], window.current)
    assert "REMEDIACIÓN PROPUESTA" in detail
    assert "1. Definir trusthost" in detail and "set trusthost1" in detail
    assert "Propuesta generada por IA. No se aplicó ningún cambio en el dispositivo." in detail
    assert detail.index("CLÁUSULA DE LA POLÍTICA") < detail.index("REMEDIACIÓN PROPUESTA")
    assert detail.index("REMEDIACIÓN PROPUESTA") < detail.index("PROCEDENCIA")
    assert "REMEDIACIÓN PROPUESTA" not in window.finding_detail(rows["CHK-002"], window.current)
    assert "REMEDIACIÓN PROPUESTA" not in window.finding_detail(rows["CHK-010"], window.current)
    window.sign_out()
    assert window.remediation_summary.text() == "Remediaciones propuestas: —"


def test_detail_explains_a_finding_degraded_by_missing_data(window):
    rows = {r["check_id"]: r for r in window.current["rows"]}
    plain = window.finding_detail(rows["CHK-002"], window.current)
    assert "MOTIVO DEL RESULTADO" not in plain
    degraded = {
        **rows["CHK-002"],
        "status": "indeterminate",
        "status_reason": "Datos no disponibles: el endpoint `admins` no pudo leerse.",
        "reported_status": "pass",
    }
    detail = window.finding_detail(degraded, window.current)
    assert "MOTIVO DEL RESULTADO" in detail
    assert "el endpoint `admins` no pudo leerse" in detail
    assert "Estado informado por el script: Aprobado" in detail
    assert detail.index("MOTIVO DEL RESULTADO") < detail.index("EVIDENCIA")


def test_narrow_window_reflows_cards(window, app):
    window.resize(790, 720)
    app.processEvents()
    assert window.cards.getItemPosition(window.cards.indexOf(window.card_widgets[2]))[:2] == (2, 0)
    window.resize(1420, 960)
    app.processEvents()
    assert window.cards.getItemPosition(window.cards.indexOf(window.card_widgets[2]))[:2] == (0, 2)


def test_reader_and_offline_modes_block_mutations(window):
    window.client = object()
    window.online = True
    window.snapshot["session"]["role"] = "reader"
    window.update_permissions()
    assert not window.upload_button.isEnabled()
    window.snapshot["session"]["role"] = "analyst"
    window.update_permissions()
    assert window.upload_button.isEnabled()
    window.online = False
    window.update_permissions()
    assert not window.upload_button.isEnabled()


def test_empty_after_logout_has_no_false_success(window):
    window.sign_out()
    assert window.current is None
    assert "Sin datos" in window.mode_notice.text()
    assert window.dashboard_table.rowCount() == 0
    assert window.ratio.text() == "Sin datos suficientes"


def wait_task(window, app):
    import time

    deadline = time.monotonic() + 3
    while window.workers and time.monotonic() < deadline:
        app.processEvents()
        QTest.qWait(10)
    assert not window.workers


def test_connection_loss_recovery_and_revocation(window, app):
    from copy import deepcopy
    from pps_desktop.api import ApiError

    remote = deepcopy(window.snapshot)
    remote["audits"][0]["status"] = "running"

    class Client:
        failure = True

        def snapshot(self):
            if self.failure:
                raise ApiError("Offline")
            return deepcopy(remote)

    client = Client()
    window.client, window.online, window.mode = client, True, "connected"
    window.refresh()
    wait_task(window, app)
    assert window.mode == "offline"
    assert "DATOS SIN ACTUALIZAR" in window.mode_notice.text()
    assert not window.upload_button.isEnabled()
    assert window.timer.isActive()

    client.failure = False
    window.refresh()
    wait_task(window, app)
    assert window.online
    assert window.mode == "connected"
    assert window.upload_button.isEnabled()
    window.timer.stop()

    def revoked():
        raise ApiError("Forbidden", "403")

    client.snapshot = revoked
    window.show_error = lambda exc: None
    window.refresh()
    wait_task(window, app)
    assert window.mode == "empty"
    assert window.snapshot["results"] == {}


def test_pending_audit_restored_from_encrypted_cache(window, app, tmp_path):
    from cryptography.fernet import Fernet
    from pps_desktop.storage import SecureCache

    window.mode = "connected"
    window.cache = SecureCache(tmp_path / "cache", "org|user", key=Fernet.generate_key())
    window.snapshot["audits"][0]["status"] = "running"
    window.save_cache()
    restored = Window(settings=QSettings(str(tmp_path / "second.ini"), QSettings.Format.IniFormat))
    restored.snapshot = window.cache.load()
    restored.mode = "offline"
    restored.render()
    assert restored.snapshot["audits"][0]["status"] == "running"
    assert "Sin evento confirmado" in [
        restored.timeline.item(i, 2).text() for i in range(restored.timeline.rowCount())
    ]
    assert not restored.upload_button.isEnabled()
    restored.close()


def test_late_worker_cannot_restore_data_after_logout(window, app):
    import time

    calls = []
    window.run_task(lambda: (time.sleep(0.05), "stale")[1], calls.append)
    window.sign_out()
    wait_task(window, app)
    assert calls == []
    assert window.mode == "empty"


def writable(window, monkeypatch, calls):
    """Deja la ventana de demostración con un cliente simulado y permisos de analista."""

    class Client:
        def call(self, path, method="GET", payload=None, key=None):
            calls.append((path, method, payload))
            return {}

    window.client = Client()
    window.online = True
    window.snapshot["session"]["capabilities"]["reaudit"] = True
    monkeypatch.setattr(window, "run_task", lambda operation, success: success(operation()))
    monkeypatch.setattr(window, "refresh", lambda: calls.append("refresh"))
    window.render()


def test_analysis_tab_starts_an_audit_for_the_chosen_device_and_policy(window, monkeypatch):
    calls = []
    window.snapshot["policies"].append(
        {
            **window.snapshot["policies"][0],
            "id": "other-policy",
            "name": "Norma interna",
            "version_label": "1.0",
            "version_id": "other-version",
            "uploaded_at": "2026-09-20T10:00:00Z",
        }
    )
    writable(window, monkeypatch, calls)
    assert window.analyze_device.count() == 1
    assert window.analyze_device.currentData() == "demo-fgt"
    assert [window.analyze_policy.itemData(i) for i in range(window.analyze_policy.count())] == [
        "demo-version",
        "other-version",
    ]
    assert window.analyze_button.isEnabled()
    window.analyze_policy.setCurrentIndex(1)
    window.analyze_button.click()
    assert calls == [
        ("/api/audits", "POST", {"policy_version_id": "other-version", "device_id": "demo-fgt"}),
        "refresh",
    ]


def test_upload_stores_the_policy_without_starting_or_awaiting_an_audit(
    window, monkeypatch, tmp_path
):
    from pps_desktop import app as module

    calls = []
    writable(window, monkeypatch, calls)
    monkeypatch.setattr(
        window, "run_task", lambda operation, success, failure=None: success(operation())
    )
    # Respuesta real del servicio: sin `audit_id`.
    window.client.upload = lambda metadata, data, key: {"policy_id": "p", "version_id": "v"}
    monkeypatch.setattr(module, "inspect_policy", lambda path, limit: {"data": b"x"})
    monkeypatch.setattr(
        module.UploadDialog, "exec", lambda self: module.QDialog.DialogCode.Accepted
    )
    window.navigation.setCurrentRow(1)
    window.upload()
    assert calls == ["refresh"]  # ninguna solicitud a /api/audits
    assert window.navigation.currentRow() == 1
    message = window.statusBar().currentMessage()
    assert "cargada" in message and "Analizar" in message


def test_upload_texts_do_not_promise_an_automatic_audit(window):
    from pps_desktop.app import UploadDialog

    dialog = UploadDialog(window.snapshot["session"], window)
    assert dialog.windowTitle() == "Cargar política"
    assert dialog.submit.text() == "Cargar política"
    assert "inicia" not in window.upload_button.text().lower()


def test_analysis_tab_offers_only_uploaded_policies_and_needs_permission(window, monkeypatch):
    window.snapshot["policies"].append(
        {**window.snapshot["policies"][0], "version_id": "pending-version", "status": "pendiente"}
    )
    window.render()
    assert window.analyze_policy.findData("pending-version") == -1
    assert not window.analyze_button.isEnabled()  # demostración: sin servicio conectado
    calls = []
    writable(window, monkeypatch, calls)
    window.snapshot["session"]["role"] = "reader"
    window.update_permissions()
    assert not window.analyze_button.isEnabled()
    window.analyze_button.click()
    window.start_analysis()
    assert calls == []


def test_results_tab_lets_you_choose_which_audit_to_show(window):
    first = window.snapshot["audits"][0]
    second = {**first, "id": "newer-audit", "started_at": "2026-09-29T09:00:00Z"}
    window.snapshot["audits"].append(second)
    window.snapshot["results"]["newer-audit"] = {
        **window.snapshot["results"]["demo-audit"],
        "audit_id": "newer-audit",
    }
    window.render()
    choices = [window.result_audit.itemData(i) for i in range(window.result_audit.count())]
    assert choices == ["newer-audit", "demo-audit"]  # la más reciente primero
    assert window.result_audit.currentData() == window.audit_filter.currentData()
    window.result_audit.setCurrentIndex(window.result_audit.findData("demo-audit"))
    assert window.audit_filter.currentData() == "demo-audit"
    assert window.current is window.snapshot["results"]["demo-audit"]
    window.audit_filter.setCurrentIndex(window.audit_filter.findData("newer-audit"))
    assert window.result_audit.currentData() == "newer-audit"


def test_results_selector_reaches_an_audit_hidden_by_the_summary_filters(window):
    window.snapshot["audits"].append(
        {
            **window.snapshot["audits"][0],
            "id": "old-audit",
            "started_at": "2020-01-01T00:00:00Z",
            "finished_at": "2020-01-01T00:05:00Z",
        }
    )
    window.render()
    window.use_dates.setChecked(True)  # el filtro de fechas del resumen deja afuera la de 2020
    assert window.audit_filter.findData("old-audit") == -1
    window.result_audit.setCurrentIndex(window.result_audit.findData("old-audit"))
    assert window.audit_filter.currentData() == "old-audit"


def _stub_export_dialogs(monkeypatch, path, selected):
    from PySide6.QtWidgets import QFileDialog, QMessageBox

    seen = {}

    def save(parent, caption, default, filters):
        seen["default"], seen["filters"] = default, filters
        return str(path), selected

    monkeypatch.setattr(QFileDialog, "getSaveFileName", staticmethod(save))
    monkeypatch.setattr(
        QMessageBox, "question", staticmethod(lambda *a, **k: QMessageBox.StandardButton.Yes)
    )
    return seen


def test_export_offers_word_and_pdf_and_writes_them(window, tmp_path, monkeypatch):
    import zipfile

    seen = _stub_export_dialogs(monkeypatch, tmp_path / "informe.docx", "Word (*.docx)")
    window.export()
    for label in ("Word (*.docx)", "PDF (*.pdf)", "JSON (*.json)", "Markdown (*.md)"):
        assert label in seen["filters"]
    assert zipfile.is_zipfile(tmp_path / "informe.docx")
    _stub_export_dialogs(monkeypatch, tmp_path / "informe.pdf", "PDF (*.pdf)")
    window.export()
    assert (tmp_path / "informe.pdf").read_bytes().startswith(b"%PDF")


def test_export_json_still_works(window, tmp_path, monkeypatch):
    _stub_export_dialogs(monkeypatch, tmp_path / "r.json", "JSON (*.json)")
    window.export()
    assert b'"run_id"' in (tmp_path / "r.json").read_bytes()


def test_export_failure_shows_message_and_leaves_no_file(window, tmp_path, monkeypatch):
    from pps_desktop import report_export

    _stub_export_dialogs(monkeypatch, tmp_path / "informe.docx", "Word (*.docx)")
    errors = []
    monkeypatch.setattr(window, "show_error", errors.append)
    monkeypatch.setattr(
        report_export, "write_docx", lambda m, p: (_ for _ in ()).throw(RuntimeError("x"))
    )
    window.export()
    assert errors and "No se pudo generar el informe" in str(errors[0])
    assert not (tmp_path / "informe.docx").exists()


@pytest.mark.parametrize(
    "path, selected, expected_path, expected_fmt",
    [
        ("x.docx", "PDF (*.pdf)", "x.docx", "docx"),
        ("x.PDF", "Word (*.docx)", "x.PDF", "pdf"),
        ("x.md", "JSON (*.json)", "x.md", "md"),
        ("x", "PDF (*.pdf)", "x.pdf", "pdf"),
        ("x.informe", "Word (*.docx)", "x.informe.docx", "docx"),
        ("x.txt", "Markdown (*.md)", "x.txt.md", "md"),
    ],
)
def test_export_format_follows_a_known_typed_extension(path, selected, expected_path, expected_fmt):
    from pps_desktop.app import export_target

    assert export_target(path, selected) == (expected_path, expected_fmt)


def test_typed_docx_extension_with_pdf_filter_writes_a_word_file(window, tmp_path, monkeypatch):
    import zipfile

    _stub_export_dialogs(monkeypatch, tmp_path / "x.docx", "PDF (*.pdf)")
    window.export()
    assert zipfile.is_zipfile(tmp_path / "x.docx")


def test_export_shows_a_busy_state_and_restores_it(window, tmp_path, monkeypatch):
    from PySide6.QtWidgets import QApplication

    _stub_export_dialogs(monkeypatch, tmp_path / "x.pdf", "PDF (*.pdf)")
    seen = []
    from pps_desktop import app as app_module

    real = app_module.export_report

    def spy(*args, **kwargs):
        seen.append(
            (QApplication.overrideCursor() is not None, window.statusBar().currentMessage())
        )
        return real(*args, **kwargs)

    monkeypatch.setattr(app_module, "export_report", spy)
    window.export()
    assert seen[0][0] and "Generando informe" in seen[0][1]
    assert QApplication.overrideCursor() is None


def test_timeline_separates_failed_phases_from_pending_ones(window):
    audit = window.snapshot["audits"][0]
    events = [
        {"phase": "extrayendo", "timestamp": "2026-09-28T12:38:00Z", "message": "Confirmado."}
    ]

    def details(status):
        audit.update(status=status, events=events)
        window.render()
        window.audit_table.selectRow(0)
        window.render_timeline()
        table = window.timeline
        return {table.item(i, 0).text(): table.item(i, 2).text() for i in range(table.rowCount())}

    running = details("running")
    assert running["extrayendo"] == "Confirmado."
    assert running["validando"] == "Sin evento confirmado"
    for status in ("could_not_audit", "generation_failed", "no_verifiable_controls"):
        failed = details(status)
        assert failed["extrayendo"] == "Confirmado."
        assert failed["validando"] == "No completada"
