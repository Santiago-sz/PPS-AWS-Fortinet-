"""Acciones sin falsos clics: cada botón explica por qué está deshabilitado."""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QSettings, Qt
from PySide6.QtGui import QAction
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QMenu, QPushButton
import pytest

from pps_desktop.app import Window


@pytest.fixture
def window(tmp_path):
    app = QApplication.instance() or QApplication([])
    settings = QSettings(str(tmp_path / "prefs.ini"), QSettings.Format.IniFormat)
    view = Window(demo_mode=True, settings=settings)
    view.resize(1420, 960)
    view.show()
    app.processEvents()
    yield view
    view.close()
    app.processEvents()


def go_to_results(window):
    window.navigation.setCurrentRow(3)
    QApplication.processEvents()


def select_first_result(window):
    window.result_table.selectRow(0)
    QApplication.processEvents()


def test_detail_button_needs_a_selected_finding_and_says_why(window):
    go_to_results(window)
    window.result_table.clearSelection()
    window.result_table.setCurrentCell(-1, -1)
    window.update_permissions()
    assert not window.result_detail_button.isEnabled()
    assert "Elegí un hallazgo" in window.result_detail_button.toolTip()
    select_first_result(window)
    assert window.result_detail_button.isEnabled()
    assert "Elegí un hallazgo" not in window.result_detail_button.toolTip()
    assert window.result_detail_button.toolTip()


def test_filter_that_empties_the_table_disables_the_detail_button(window):
    go_to_results(window)
    select_first_result(window)
    assert window.result_detail_button.isEnabled()
    window.result_search.setText("texto que no existe en ningún control")
    assert window.result_table.rowCount() == 0
    assert not window.result_detail_button.isEnabled()
    assert window.result_detail_button.toolTip()
    window.result_search.clear()
    assert not window.result_detail_button.isEnabled()  # el filtro limpió la selección


def test_dashboard_detail_button_follows_the_selection(window):
    window.dashboard_table.clearSelection()
    window.dashboard_table.setCurrentCell(-1, -1)
    window.update_permissions()
    assert not window.dashboard_detail_button.isEnabled()
    window.dashboard_table.selectRow(0)
    assert window.dashboard_detail_button.isEnabled()


def test_open_finding_with_nothing_selected_does_nothing(window, monkeypatch):
    go_to_results(window)
    window.result_table.clearSelection()
    window.result_table.setCurrentCell(-1, -1)
    opened = []
    monkeypatch.setattr(window, "text_dialog", lambda *a, **k: opened.append(a))
    errors = []
    monkeypatch.setattr(window, "show_error", errors.append)
    window.open_finding()
    window.open_finding(True)
    assert opened == [] and errors == []


def test_policy_and_audit_buttons_need_a_selection(window):
    window.policy_table.clearSelection()
    window.policy_table.setCurrentCell(-1, -1)
    window.update_permissions()
    assert not window.policy_open_button.isEnabled()
    assert "Elegí una política" in window.policy_open_button.toolTip()
    window.policy_table.selectRow(0)
    assert window.policy_open_button.isEnabled()
    window.audit_table.clearSelection()
    window.audit_table.setCurrentCell(-1, -1)
    window.update_permissions()
    assert not window.open_result_button.isEnabled()
    assert not window.reaudit_button.isEnabled()
    assert "Elegí una ejecución" in window.open_result_button.toolTip()
    window.audit_table.selectRow(0)
    assert window.open_result_button.isEnabled()


def test_disabled_buttons_explain_themselves_and_clear_when_enabled(window):
    for name in ("upload_button", "reaudit_button", "analyze_button", "refresh_button"):
        button = getattr(window, name)
        assert not button.isEnabled()
        assert "conect" in button.toolTip().lower() or "sesión" in button.toolTip().lower(), name
    window.client, window.online = object(), True
    window.snapshot["session"]["role"] = "analyst"
    window.snapshot["session"]["capabilities"]["reaudit"] = True
    window.update_permissions()
    assert window.upload_button.isEnabled()
    assert "conecte" not in window.upload_button.toolTip().lower()
    assert "Requiere" not in window.upload_button.toolTip()


def test_every_action_is_disabled_while_busy(window):
    window.client, window.online = object(), True
    window.snapshot["session"]["role"] = "analyst"
    window.snapshot["session"]["capabilities"]["reaudit"] = True
    go_to_results(window)
    select_first_result(window)
    window.audit_table.selectRow(0)
    window.policy_table.selectRow(0)
    window.dashboard_table.selectRow(0)
    window.update_permissions()
    assert all(button.isEnabled() for button in window.download_buttons)
    window.busy = True
    window.update_permissions()
    for name, button in window.action_buttons.items():
        assert not button.isEnabled(), name
        assert button.toolTip(), name
    window.busy = False
    window.update_permissions()
    assert window.result_detail_button.isEnabled()


def test_analyze_needs_device_and_policy_and_names_the_missing_one(window):
    window.client, window.online = object(), True
    window.snapshot["session"]["role"] = "analyst"
    window.snapshot["session"]["capabilities"]["reaudit"] = True
    window.render()
    assert window.analyze_button.isEnabled()
    window.analyze_policy.clear()
    window.update_permissions()
    assert not window.analyze_button.isEnabled()
    assert "normativa" in window.analyze_button.toolTip().lower()
    window.analyze_device.clear()
    window.update_permissions()
    assert "fortigate" in window.analyze_button.toolTip().lower()


def test_login_needs_the_connection_fields(window):
    assert not window.login_button.isEnabled()
    assert "URL" in window.login_button.toolTip()
    window.config_fields["api_url"].setText("https://api.example.edu")
    window.config_fields["issuer"].setText("https://id.example.edu")
    assert not window.login_button.isEnabled()
    window.config_fields["client_id"].setText("desktop")
    assert window.login_button.isEnabled()


def test_session_and_cache_buttons_need_something_to_act_on(window):
    assert not window.logout_button.isEnabled()
    assert window.logout_button.toolTip()
    window.client, window.online = object(), True
    window.update_permissions()
    assert window.logout_button.isEnabled()


def test_download_button_is_one_labelled_primary_action_at_the_top_right(window):
    go_to_results(window)
    button = window.download_button
    assert "Descargar informe" in button.text()
    assert button.accessibleName() == "Descargar informe"
    assert button.objectName() == "primary"
    assert button.menu() is not None
    texts = [a.text() for a in button.menu().actions()]
    assert texts == ["Word (.docx)", "PDF", "JSON", "Markdown"]
    page = window.pages.currentWidget()
    top_left = button.mapTo(page.viewport(), button.rect().topLeft())
    assert top_left.y() < 120
    assert (
        button.mapTo(page.viewport(), button.rect().topRight()).x() > page.viewport().width() * 0.6
    )
    assert page.verticalScrollBar().value() == 0 and button.isVisible()


def test_download_button_stays_visible_at_the_minimum_size(window):
    go_to_results(window)
    window.resize(window.minimumSize())
    QApplication.processEvents()
    page = window.pages.currentWidget()
    top_left = window.download_button.mapTo(
        page.viewport(), window.download_button.rect().topLeft()
    )
    bottom_right = window.download_button.mapTo(
        page.viewport(), window.download_button.rect().bottomRight()
    )
    assert 0 <= top_left.y() and bottom_right.y() < page.viewport().height()
    assert bottom_right.x() <= page.viewport().width()


def test_no_export_button_is_left_at_the_bottom_or_elsewhere(window):
    labels = [b.text() for b in window.findChildren(QPushButton)]
    assert not any(text.startswith("Exportar") for text in labels)
    assert sum("Descargar informe" in text for text in labels) == len(window.download_buttons) == 2


def test_results_page_needs_no_scrolling_at_the_default_size(window):
    go_to_results(window)
    page = window.pages.currentWidget()
    assert page.verticalScrollBar().maximum() == 0
    bottom = window.result_detail_button.mapTo(
        page.viewport(), window.result_detail_button.rect().bottomRight()
    )
    assert bottom.y() < page.viewport().height()


def test_results_table_shows_its_key_columns_without_horizontal_scrolling(window):
    go_to_results(window)
    table = window.result_table
    assert not table.horizontalScrollBar().isVisible()
    header = table.horizontalHeader()
    assert all(header.sectionSize(i) > 60 for i in range(table.columnCount()))
    assert (
        sum(header.sectionSize(i) for i in range(table.columnCount())) <= table.viewport().width()
    )


@pytest.mark.parametrize(
    "fmt, first", [("docx", "Word"), ("pdf", "PDF"), ("json", "JSON"), ("md", "Markdown")]
)
def test_download_menu_preselects_the_format_in_the_save_dialog(
    window, tmp_path, monkeypatch, fmt, first
):
    from PySide6.QtWidgets import QFileDialog, QMessageBox

    seen = {}

    def save(parent, caption, default, filters):
        seen["default"], seen["filters"] = default, filters
        return "", ""

    monkeypatch.setattr(QFileDialog, "getSaveFileName", staticmethod(save))
    action = {a.text(): a for a in window.download_button.menu().actions()}
    index = ["docx", "pdf", "json", "md"].index(fmt)
    window.download_button.menu().actions()[index].trigger()
    assert seen["filters"].startswith(first)
    assert seen["default"].endswith("." + fmt)
    assert action  # el menú ofrece las cuatro opciones
    monkeypatch.setattr(
        QMessageBox, "question", staticmethod(lambda *a, **k: QMessageBox.StandardButton.No)
    )


def test_download_needs_results_and_explains_why(window):
    assert all(button.isEnabled() for button in window.download_buttons)
    window.sign_out()
    for button in window.download_buttons:
        assert not button.isEnabled()
        assert "análisis" in button.toolTip().lower()


def test_export_without_results_is_a_silent_noop(window, monkeypatch):
    from PySide6.QtWidgets import QFileDialog

    window.sign_out()
    errors, dialogs = [], []
    monkeypatch.setattr(window, "show_error", errors.append)
    monkeypatch.setattr(
        QFileDialog, "getSaveFileName", staticmethod(lambda *a, **k: dialogs.append(a) or ("", ""))
    )
    window.export()
    window.export("pdf")
    assert errors == [] and dialogs == []


def test_empty_states_tell_the_user_what_to_do(window):
    window.sign_out()
    go_to_results(window)
    assert "política" in window.result_table.empty_text().lower()
    assert window.result_table.empty_label.isVisible()
    assert (
        "Políticas" in window.audit_table.empty_text()
        or "Analizar" in window.audit_table.empty_text()
    )
    assert window.policy_table.empty_text()
    assert window.dashboard_table.empty_text()


def test_filtered_empty_table_explains_the_filter(window):
    go_to_results(window)
    window.result_search.setText("sin coincidencias posibles")
    assert "filtro" in window.result_table.empty_text().lower()


def test_status_values_are_pills_with_text(window):
    go_to_results(window)
    table = window.result_table
    tones = {
        table.item(i, 1).text(): table.item(i, 1).data(Qt.ItemDataRole.UserRole + 1)
        for i in range(table.rowCount())
    }
    assert tones["Aprobado"] == "pass" and tones["Fallido"] == "fail"
    assert tones["Indeterminado"] == "indeterminate"


def test_upload_dialog_submit_follows_the_form(window):
    from pps_desktop.app import UploadDialog

    session = {"devices": [{"id": "d1", "name": "FGT"}]}
    dialog = UploadDialog(session, window)
    assert not dialog.submit.isEnabled()
    assert "archivo" in dialog.submit.toolTip().lower()
    dialog.set_file("C:/tmp/politica.pdf")
    dialog.version.setText("1")
    dialog.scope.setText("Perímetro")
    assert not dialog.submit.isEnabled()
    assert "confirm" in dialog.submit.toolTip().lower()
    dialog.consent.setChecked(True)
    assert dialog.submit.isEnabled()
    assert "falta" not in dialog.submit.toolTip().lower()
    dialog.name.clear()
    assert not dialog.submit.isEnabled()


def test_keyboard_can_open_the_download_menu(window, monkeypatch):
    go_to_results(window)
    shown = []
    monkeypatch.setattr(QMenu, "exec", lambda self, *a, **k: shown.append(self))
    window.download_button.setFocus()
    QTest.keyClick(window.download_button, Qt.Key.Key_Space)
    QApplication.processEvents()
    assert window.download_button.menu() is not None
    assert window.download_button.focusPolicy() != Qt.FocusPolicy.NoFocus
    assert isinstance(window.download_button.menu().actions()[0], QAction)


@pytest.mark.parametrize("index", range(5))
def test_no_page_needs_horizontal_scrolling_at_the_minimum_size(window, index):
    window.resize(window.minimumSize())
    window.navigation.setCurrentRow(index)
    QApplication.processEvents()
    QApplication.processEvents()
    assert window.pages.currentWidget().horizontalScrollBar().maximum() == 0
