import argparse
import atexit
import json
from pathlib import Path
import sys
from urllib.parse import quote
import uuid

from PySide6.QtCore import Qt, QDate, QSettings, QSize, QStandardPaths, QThread, QTimer, Signal
from PySide6.QtGui import QFont, QKeySequence, QShortcut, QPixmap, QIcon
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QMenu,
    QPushButton,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QListWidget,
    QStackedWidget,
    QScrollArea,
    QComboBox,
    QLineEdit,
    QDateEdit,
    QCheckBox,
    QProgressBar,
    QFileDialog,
    QMessageBox,
    QDialog,
    QFormLayout,
    QPlainTextEdit,
    QSpinBox,
)

from . import __version__, api, demo, local_server
from .domain import (
    ACTIONABLE,
    REMEDIATION_DISCLAIMER,
    STATUSES,
    RUN_STATUSES,
    TERMINAL,
    PHASES,
    local_time,
    newest_first,
    normalize,
    load_pair,
    inspect_policy,
    export_local,
    redact,
)
from .report_export import ReportExportError, export_report
from .storage import SecureCache
from . import theme
from .widgets import (
    Donut,
    label,
    button,
    card,
    row,
    table,
    fill_table,
    actions_row,
    fluid,
    set_action,
    set_tone,
)

# Texto del filtro del diálogo de guardado -> formato de exportación.
EXPORT_FORMATS = (("Word", "docx"), ("PDF", "pdf"), ("Markdown", "md"), ("JSON", "json"))
REPORT_FORMATS = {"docx", "pdf"}
EXPORT_EXTENSIONS = {"docx", "pdf", "md", "json"}
# Opciones del menú «Descargar informe»: texto visible -> formato.
DOWNLOAD_FORMATS = (("Word (.docx)", "docx"), ("PDF", "pdf"), ("JSON", "json"), ("Markdown", "md"))
FILTER_LABELS = {code: f"{name} (*.{code})" for name, code in EXPORT_FORMATS}

BUSY_REASON = "Hay una operación en curso. Esperá a que termine."
NO_CONNECTION_REASON = (
    "Requiere conexión al servicio: conectá la API local o iniciá sesión en Configuración."
)

# Texto del estado -> tono de la etiqueta. El texto siempre acompaña al color.
RESULT_TONES = {
    STATUSES["pass"]: "pass",
    STATUSES["fail"]: "fail",
    STATUSES["indeterminate"]: "indeterminate",
    STATUSES["not_applicable"]: "neutral",
    STATUSES["not_evaluated"]: "neutral",
    STATUSES["anomaly"]: "anomaly",
}
RUN_TONES = {
    "completed": "pass",
    "generation_failed": "fail",
    "could_not_audit": "fail",
    "truncated": "indeterminate",
    "no_verifiable_controls": "indeterminate",
    "awaiting_approval": "info",
    "pending": "info",
    "running": "info",
}
RUN_TONES_BY_TEXT = {RUN_STATUSES[code]: tone for code, tone in RUN_TONES.items()}
POLICY_TONES = {
    "lista": "pass",
    "error": "fail",
    "sin controles verificables": "indeterminate",
    "procesando": "info",
    "cargada": "neutral",
    "pendiente": "neutral",
}


def result_tone(text):
    return RESULT_TONES.get(text, "neutral")


def run_tone(text):
    return RUN_TONES_BY_TEXT.get(text, "neutral")


def policy_tone(text):
    return POLICY_TONES.get(text, "neutral")


def short_time(value):
    """Fecha y hora sin el nombre de la zona horaria, para columnas angostas."""
    text = local_time(value)
    return text[:16] if text[:2].isdigit() else text


def selected_row(widget, rows):
    """Índice de la fila elegida en `widget` si corresponde a una fila de datos; si no, None."""
    chosen = {index.row() for index in widget.selectedIndexes()}
    if len(chosen) != 1:
        return None
    index = chosen.pop()
    return index if 0 <= index < len(rows) else None


def export_target(path, selected):
    """Ruta y formato finales: manda una extensión conocida escrita por la persona.

    Si la extensión no es una de las cuatro conocidas (o falta), se usa el filtro
    elegido en el diálogo y se agrega su extensión.
    """
    typed = Path(path).suffix.lstrip(".").lower()
    if typed in EXPORT_EXTENSIONS:
        return path, typed
    fmt = next((code for name, code in EXPORT_FORMATS if name in selected), "json")
    return path + "." + fmt, fmt


class Worker(QThread):
    success = Signal(object)
    failure = Signal(object)

    def __init__(self, operation, parent):
        super().__init__(parent)
        self.operation = operation

    def run(self):
        try:
            self.success.emit(self.operation())
        except Exception as exc:
            self.failure.emit(exc)


class UploadDialog(QDialog):
    def __init__(self, session, parent):
        super().__init__(parent)
        self.setWindowTitle("Cargar política")
        self.resize(610, 610)
        self.setAcceptDrops(True)
        self.max_bytes = int(session.get("max_upload_bytes", 20 * 1048576))
        self.path = ""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(theme.SPACE_5, theme.SPACE_5, theme.SPACE_5, theme.SPACE_5)
        layout.setSpacing(theme.SPACE_3)
        layout.addWidget(label("Nueva política", "title"))
        layout.addWidget(
            label(
                "La carga solo guarda y valida el documento. El análisis se inicia con «Analizar».",
                "subtitle",
                True,
            )
        )
        self.file_label = label(
            f"Arrastrá un PDF o DOCX · máximo {self.max_bytes / 1048576:g} MB", "notice", True
        )
        layout.addWidget(self.file_label)
        layout.addWidget(button("Seleccionar &archivo…", self.choose))
        form = QFormLayout()
        self.name, self.version, self.scope = QLineEdit(), QLineEdit(), QLineEdit()
        self.description = QPlainTextEdit()
        self.description.setMaximumHeight(80)
        self.device = QComboBox()
        for device in session.get("devices", []):
            self.device.addItem(device["name"], device["id"])
        for text, widget in [
            ("Nombre", self.name),
            ("Versión", self.version),
            ("Descripción", self.description),
            ("Alcance", self.scope),
            ("FortiGate objetivo", self.device),
        ]:
            widget.setAccessibleName(text)
            form.addRow(text, widget)
        layout.addLayout(form)
        layout.addWidget(
            label(
                "Al analizar, el texto de la política se envía a Claude para proponer controles. "
                "Las propuestas de IA no implican aprobación humana. AWS realiza "
                "la validación final del documento y consulta FortiGate.",
                "warning",
                True,
            )
        )
        self.consent = QCheckBox("Confirmo que el documento está autorizado para este tratamiento.")
        layout.addWidget(self.consent)
        self.error = label("", "hint", True)
        layout.addWidget(self.error)
        self.submit = button("Cargar política", self.validate, True)
        layout.addWidget(row(button("Cancelar", self.reject), self.submit))
        for field in (self.name, self.version, self.scope):
            field.textChanged.connect(self.update_submit)
        self.device.currentIndexChanged.connect(self.update_submit)
        self.consent.toggled.connect(self.update_submit)
        self.update_submit()

    def missing(self):
        """Qué le falta al formulario, en el orden en que conviene completarlo."""
        missing = []
        if not self.path:
            missing.append("elegir un archivo")
        for text, field in (
            ("nombre", self.name),
            ("versión", self.version),
            ("alcance", self.scope),
        ):
            if not field.text().strip():
                missing.append("completar " + text)
        if not self.device.currentData():
            missing.append("elegir el FortiGate objetivo")
        if not self.consent.isChecked():
            missing.append("confirmar el tratamiento del documento")
        return missing

    def update_submit(self, *_):
        missing = self.missing()
        text = "Falta " + ", ".join(missing) + "." if missing else ""
        set_action(
            self.submit, not missing, text, "Sube y valida el documento, sin iniciar el análisis."
        )
        self.error.setText(text)

    def choose(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Seleccionar política", "", "Políticas (*.pdf *.docx)"
        )
        if path:
            self.set_file(path)

    def set_file(self, path):
        self.path = path
        self.file_label.setText(Path(path).name)
        if not self.name.text():
            self.name.setText(Path(path).stem)
        self.update_submit()

    def dragEnterEvent(self, event):
        urls = event.mimeData().urls()
        if len(urls) == 1 and urls[0].isLocalFile():
            event.acceptProposedAction()

    def dropEvent(self, event):
        urls = event.mimeData().urls()
        if len(urls) == 1 and urls[0].isLocalFile():
            self.set_file(urls[0].toLocalFile())

    def validate(self):
        # El botón ya está deshabilitado con datos incompletos; esto cubre un disparo
        # por teclado o por código.
        self.update_submit()
        if self.missing():
            return
        self.accept()


class Window(QMainWindow):
    def __init__(self, demo_mode=False, settings=None, local_server=None):
        super().__init__()
        self.setWindowTitle("PostureGuard")
        self.setWindowIcon(QIcon(str(Path(__file__).parent / "assets" / "FaviconPostureGuard.png")))
        self.setMinimumSize(760, 650)
        self.resize(self.default_size())
        self.settings = settings or QSettings("PPS", "Desktop")
        self.cache_root = (
            Path(
                QStandardPaths.writableLocation(
                    QStandardPaths.StandardLocation.AppLocalDataLocation
                )
            )
            / "cache"
        )
        self.cache = None
        self.client = None
        self.mode = "empty"
        self.online = False
        self.busy = False
        # Verdadero mientras se compone un informe en el hilo de la interfaz.
        self.exporting = False
        self._ready = False
        self.download_buttons = []
        self.page_headers = []
        self.pending_audit = None
        self.workers = set()
        self.generation = 0
        self.snapshot = {"session": {}, "policies": [], "audits": [], "results": {}}
        self.current = None
        self.backoff = 4000
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.refresh)
        # Proceso de la API local que administra la aplicación; None = no administrar.
        self.local_server = local_server
        self.local_server_attempts = 0
        self.local_server_timer = QTimer(self)
        self.local_server_timer.setInterval(300)
        self.local_server_timer.timeout.connect(self._poll_local_server)
        self._build()
        if demo_mode:
            self.load_demo()
        else:
            self.restore_cache()
            self.render()
        QShortcut(QKeySequence("Ctrl+O"), self, self.import_report)
        QShortcut(QKeySequence("F5"), self, self.refresh)

    @staticmethod
    def default_size():
        """1420x960, o lo que entre en la pantalla disponible (p. ej. con escala del 150 %)."""
        width, height = 1420, 960
        screen = QApplication.primaryScreen()
        if screen is not None:
            area = screen.availableGeometry()
            width, height = (
                min(width, int(area.width() * 0.96)),
                min(height, int(area.height() * 0.94)),
            )
        return QSize(max(width, 760), max(height, 650))

    def _build(self):
        root = QWidget()
        self.setCentralWidget(root)
        shell = QHBoxLayout(root)
        shell.setContentsMargins(0, 0, 0, 0)
        shell.setSpacing(0)
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(theme.SIDEBAR_WIDTH)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(theme.SPACE_4, theme.SPACE_5 + 4, theme.SPACE_4, theme.SPACE_5)
        logo = label("")
        logo.setAccessibleName("PostureGuard")
        logo.setToolTip("PostureGuard")
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setFixedHeight(68)
        logo.setPixmap(
            QPixmap(str(Path(__file__).parent / "assets" / "LogoPostureGuard.png")).scaled(
                148,
                56,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )
        side.addWidget(logo)
        side.addSpacing(theme.SPACE_5)
        self.navigation = QListWidget()
        self.navigation.setObjectName("navigation")
        self.navigation.setAccessibleName("Navegación principal")
        self.navigation.addItems(
            ["◫   Resumen", "▤   Políticas", "◎   Análisis", "≡   Resultados", "⚙   Configuración"]
        )
        self.navigation.currentRowChanged.connect(self.navigate)
        side.addWidget(self.navigation, 1)
        side.addWidget(label("AWS / FORTINET", "eyebrow"))
        side.addWidget(label("Evaluación de FortiGate\nSolo observación", wrap=True))
        side.addSpacing(theme.SPACE_3)
        side.addWidget(label(f"DESKTOP  /  {__version__}", "eyebrow"))
        shell.addWidget(sidebar)
        body = QVBoxLayout()
        body.setContentsMargins(theme.SPACE_5, theme.SPACE_4, theme.SPACE_5, theme.SPACE_3)
        body.setSpacing(theme.SPACE_2)
        shell.addLayout(body, 1)
        self.header = label("PPS · Sin organización autenticada", "cardTitle", True)
        self.connection = label("Sin conexión", "connection")
        self.refresh_button = button("↻  Actualizar", self.refresh)
        body.addWidget(row((self.header, 1), self.connection, self.refresh_button))
        self.context = label("", "subtitle", True)
        body.addWidget(self.context)
        self.mode_notice = label("", "notice", True)
        body.addWidget(self.mode_notice)
        body.addSpacing(theme.SPACE_1)
        self.pages = QStackedWidget()
        body.addWidget(self.pages, 1)
        self._dashboard_page()
        self._policies_page()
        self._audits_page()
        self._results_page()
        self._settings_page()
        self.statusBar().showMessage("Listo")
        self.navigation.setCurrentRow(0)
        self._ready = True

    def page(self, title, subtitle, actions=()):
        """Página con título a la izquierda y sus acciones principales arriba a la derecha."""
        content = QWidget()
        content.setObjectName("page")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(0, theme.SPACE_1, theme.SPACE_3, theme.SPACE_1)
        layout.setSpacing(theme.SPACE_4)
        heading = QWidget()
        titles = QVBoxLayout(heading)
        titles.setContentsMargins(0, 0, 0, 0)
        titles.setSpacing(theme.SPACE_1)
        titles.addWidget(label(title, "title"))
        titles.addWidget(label(subtitle, "subtitle", True))
        top = QGridLayout()
        top.setHorizontalSpacing(theme.SPACE_3)
        top.setVerticalSpacing(theme.SPACE_2)
        top.addWidget(heading, 0, 0)
        top.setColumnStretch(0, 1)
        if actions:
            buttons = row(*actions)
            top.addWidget(buttons, 0, 1, Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)
            if len(actions) > 1:
                self.page_headers.append((top, buttons))
        layout.addLayout(top)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setWidget(content)
        self.pages.addWidget(scroll)
        return layout

    def download_control(self, primary=True):
        """Botón «Descargar informe» con el menú de formatos; mismo control en cada página."""
        widget = QPushButton("Descargar informe  ▾")
        widget.setAccessibleName("Descargar informe")
        if primary:
            widget.setObjectName("primary")
        menu = QMenu(widget)
        menu.setAccessibleName("Formato del informe")
        for text, fmt in DOWNLOAD_FORMATS:
            action = menu.addAction(text)
            action.triggered.connect(lambda _checked=False, code=fmt: self.export(code))
        widget.setMenu(menu)
        self.download_buttons.append(widget)
        return widget

    def _dashboard_page(self):
        self.dashboard_download = self.download_control()
        layout = self.page(
            "Postura de seguridad",
            "Una vista trazable de las políticas y la configuración de tu FortiGate.",
            [self.dashboard_download],
        )
        self.audit_filter = QComboBox()
        self.audit_filter.setAccessibleName("Política, versión y ejecución")
        self.audit_filter.setPlaceholderText("Todavía no hay análisis")
        self.audit_filter.setMinimumContentsLength(12)
        self.audit_filter.setSizeAdjustPolicy(
            QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
        )
        self.audit_filter.currentIndexChanged.connect(self.select_audit)
        self.device_filter = QComboBox()
        self.device_filter.setAccessibleName("Filtrar por dispositivo")
        self.device_filter.currentIndexChanged.connect(self.filter_audits)
        self.use_dates = QCheckBox("Filtrar por fecha")
        self.use_dates.toggled.connect(self.filter_audits)
        self.from_date, self.to_date = QDateEdit(), QDateEdit()
        for date in (self.from_date, self.to_date):
            date.setDisplayFormat("dd/MM/yyyy")
            date.setCalendarPopup(True)
            date.setDate(QDate.currentDate())
        self.from_date.setAccessibleName("Desde")
        self.to_date.setAccessibleName("Hasta")
        self.from_date.setDate(QDate.currentDate().addMonths(-1))
        self.from_date.dateChanged.connect(self.filter_audits)
        self.to_date.dateChanged.connect(self.filter_audits)
        filters_card, box = card()
        filters = QGridLayout()
        filters.setHorizontalSpacing(theme.SPACE_3)
        filters.setVerticalSpacing(theme.SPACE_3)
        filters.addWidget(self.audit_filter, 0, 0, 1, 2)
        filters.addWidget(self.device_filter, 0, 2)
        filters.addWidget(self.use_dates, 1, 0)
        filters.addWidget(self.from_date, 1, 1)
        filters.addWidget(self.to_date, 1, 2)
        for column in range(3):
            filters.setColumnStretch(column, 1)
        box.addLayout(filters)
        layout.addWidget(filters_card)
        self.warning = label("", "warning", True)
        layout.addWidget(self.warning)
        self.cards = QGridLayout()
        self.cards.setSpacing(theme.SPACE_4)
        posture, box = card("Postura general")
        self.donut = Donut()
        box.addWidget(self.donut)
        self.ratio = label("Sin datos suficientes", "cardTitle", True)
        box.addWidget(self.ratio)
        self.legend = label("", "subtitle", True)
        box.addWidget(self.legend)
        self.metric_time = label("", "subtitle", True)
        box.addWidget(self.metric_time)
        sections, box = card("Resultados por sección")
        box.addWidget(label("Agrupación por cláusula de la política", "subtitle", True))
        self.sections = table(
            ["SECCIÓN", "FALLOS", "COBERTURA"],
            [fluid(110), 70, 105],
            name="Resultados por sección",
            empty="Sin datos por sección todavía.",
        )
        box.addWidget(self.sections)
        device, box = card("Dispositivo evaluado")
        box.addWidget(label("◈", "metric"))
        self.device_name = label("Sin dispositivo", "cardTitle", True)
        self.device_info = label("", "subtitle", True)
        self.device_failures = label("—", "metric")
        box.addWidget(self.device_name)
        box.addWidget(self.device_info)
        box.addStretch()
        box.addWidget(self.device_failures)
        box.addWidget(label("controles fallidos / previstos", "subtitle"))
        self.card_widgets = [posture, sections, device]
        for i, widget in enumerate(self.card_widgets):
            self.cards.addWidget(widget, 0, i)
            self.cards.setColumnStretch(i, 1)
        layout.addLayout(self.cards)
        findings, box = card("Hallazgos que requieren atención")
        box.addWidget(
            label(
                "Fallidos, indeterminados y anomalías · elegí una fila para investigar.",
                "subtitle",
                True,
            )
        )
        self.remediation_summary = label("Remediaciones propuestas: —", "cardTitle", True)
        self.remediation_summary.setAccessibleName("Remediaciones propuestas")
        box.addWidget(self.remediation_summary)
        self.dashboard_table = table(
            ["CONTROL", "RESULTADO", "DISPOSITIVO", "SECCIÓN", "TRAZABILIDAD"],
            [fluid(240), 150, 160, 150, 170],
            pills=(1,),
            name="Hallazgos que requieren atención",
            empty="Todavía no hay un análisis seleccionado.",
        )
        self.dashboard_table.cellDoubleClicked.connect(lambda *_: self.open_finding(True))
        self.dashboard_table.itemSelectionChanged.connect(self.update_permissions)
        box.addWidget(self.dashboard_table)
        self.dashboard_detail_button = button(
            "Ver evidencia y cláusula", lambda: self.open_finding(True)
        )
        box.addWidget(
            actions_row(
                self.dashboard_detail_button,
                hint="Elegí un hallazgo de la tabla para ver su evidencia y su cláusula.",
            )
        )
        layout.addWidget(findings)
        coverage, box = card("Cobertura de evaluación")
        self.coverage_text = label("Sin datos", "cardTitle", True)
        self.coverage_bar = QProgressBar()
        self.coverage_bar.setTextVisible(False)
        self.coverage_bar.setAccessibleName(
            "Cobertura de evaluación; no es progreso de la ejecución"
        )
        box.addWidget(self.coverage_text)
        box.addWidget(self.coverage_bar)
        self.exclusions = label("", "subtitle", True)
        box.addWidget(self.exclusions)
        layout.addWidget(coverage)
        self.provenance = label("", "subtitle", True)
        self.provenance.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        layout.addWidget(self.provenance)
        layout.addStretch()

    def _policies_page(self):
        self.upload_button = button("+  Cargar política", self.upload, True)
        self.import_policies_button = button("Abrir manifest + reporte…", self.import_report)
        layout = self.page(
            "Políticas de seguridad",
            "Documentos, versiones y controles propuestos por IA.",
            [self.import_policies_button, self.upload_button],
        )
        self.policy_search = QLineEdit()
        self.policy_search.setPlaceholderText("Buscar por nombre, versión o alcance…")
        self.policy_search.setAccessibleName("Buscar políticas")
        self.policy_search.textChanged.connect(self.render_policies)
        self.policy_status = QComboBox()
        self.policy_status.addItems(
            [
                "Todos los estados",
                "pendiente",
                "cargada",
                "procesando",
                "lista",
                "sin controles verificables",
                "error",
            ]
        )
        self.policy_status.setAccessibleName("Estado de la política")
        self.policy_status.setMinimumContentsLength(14)
        self.policy_status.setSizeAdjustPolicy(
            QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
        )
        self.policy_status.currentIndexChanged.connect(self.render_policies)
        self.policy_device = QComboBox()
        self.policy_device.setAccessibleName("Dispositivo de la política")
        self.policy_device.currentIndexChanged.connect(self.render_policies)
        self.policy_use_dates = QCheckBox("Filtrar por fecha")
        self.policy_use_dates.setAccessibleName("Filtrar políticas por fecha de carga")
        self.policy_from, self.policy_to = QDateEdit(), QDateEdit()
        for field in (self.policy_from, self.policy_to):
            field.setDisplayFormat("dd/MM/yyyy")
            field.setCalendarPopup(True)
            field.setDate(QDate.currentDate())
        self.policy_from.setDate(QDate.currentDate().addMonths(-1))
        self.policy_from.setAccessibleName("Políticas cargadas desde")
        self.policy_to.setAccessibleName("Políticas cargadas hasta")
        self.policy_use_dates.toggled.connect(self.render_policies)
        self.policy_from.dateChanged.connect(self.render_policies)
        self.policy_to.dateChanged.connect(self.render_policies)
        filters_card, box = card()
        box.addWidget(row((self.policy_search, 1), self.policy_status))
        box.addWidget(self.policy_device)
        box.addWidget(row(self.policy_use_dates, (self.policy_from, 1), (self.policy_to, 1)))
        layout.addWidget(filters_card)
        panel, box = card()
        self.policy_table = table(
            ["POLÍTICA / VERSIÓN", "ESTADO", "ALCANCE", "CARGADOR", "FECHA", "CONTROLES"],
            [fluid(220, 2), 190, fluid(140), 130, 150, 100],
            pills=(1,),
            name="Políticas cargadas",
            min_height=220,
        )
        self.policy_table.cellDoubleClicked.connect(lambda *_: self.open_policy())
        self.policy_table.itemSelectionChanged.connect(self.update_permissions)
        box.addWidget(self.policy_table)
        self.policy_open_button = button("Ver política y controles", self.open_policy)
        box.addWidget(
            actions_row(
                self.policy_open_button,
                hint="Elegí una política de la tabla para ver sus versiones y controles.",
            )
        )
        layout.addWidget(panel)
        layout.addWidget(
            label(
                "La carga no inicia la auditoría: usá «Analizar» en Análisis. "
                "La aprobación humana previa requiere "
                "separar generación y ejecución en el servicio AWS.",
                "notice",
                True,
            )
        )
        layout.addStretch()

    def _audits_page(self):
        layout = self.page(
            "Análisis del sistema",
            "Fases confirmadas por el servicio. La consulta a FortiGate se realiza desde AWS.",
        )
        new_card, box = card("Nuevo análisis")
        self.analyze_device = QComboBox()
        self.analyze_device.setAccessibleName("FortiGate a analizar")
        self.analyze_device.setPlaceholderText("Sin FortiGate")
        self.analyze_device.setMinimumContentsLength(8)
        self.analyze_device.setSizeAdjustPolicy(
            QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
        )
        self.analyze_policy = QComboBox()
        self.analyze_policy.setAccessibleName("Normativa a analizar")
        self.analyze_policy.setPlaceholderText("Sin normativas")
        self.analyze_policy.setMinimumContentsLength(10)
        self.analyze_policy.setSizeAdjustPolicy(
            QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
        )
        for choice in (self.analyze_device, self.analyze_policy):
            choice.currentIndexChanged.connect(lambda *_: self.update_permissions())
        self.analyze_button = button("Analizar", self.start_analysis, True)
        box.addWidget(row((self.analyze_device, 1), (self.analyze_policy, 2), self.analyze_button))
        self.analyze_notice = label("", "hint", True)
        box.addWidget(self.analyze_notice)
        layout.addWidget(new_card)
        runs_card, box = card("Ejecuciones")
        self.audit_table = table(
            ["POLÍTICA / VERSIÓN", "DISPOSITIVO", "ESTADO", "INICIO"],
            [fluid(220), 190, 190, 150],
            pills=(2,),
            name="Ejecuciones",
            min_height=170,
        )
        self.audit_table.itemSelectionChanged.connect(self.render_timeline)
        box.addWidget(self.audit_table)
        self.reaudit_button = button("Volver a analizar", self.reaudit)
        self.open_result_button = button("Abrir resultados", self.open_audit_result)
        box.addWidget(
            actions_row(
                self.reaudit_button,
                self.open_result_button,
                hint="Elegí una ejecución para ver sus fases, abrir sus resultados o repetirla.",
            )
        )
        layout.addWidget(runs_card)
        timeline_card, box = card()
        self.timeline_title = label("Elegí una ejecución", "cardTitle", True)
        box.addWidget(self.timeline_title)
        self.timeline = table(
            ["FASE", "HORA LOCAL", "DETALLE"],
            [200, 150, fluid(150)],
            name="Fases de la ejecución",
            empty="Elegí una ejecución de la lista para ver sus fases.",
            min_height=300,
        )
        box.addWidget(self.timeline)
        self.audit_error = label("", "warning", True)
        box.addWidget(self.audit_error)
        layout.addWidget(timeline_card)
        layout.addWidget(
            label(
                "Sin porcentajes estimados: una fase sin evento permanece sin confirmar. "
                "Una invocación asíncrona no equivale a una auditoría finalizada.",
                "subtitle",
                True,
            )
        )
        layout.addStretch()

    def _results_page(self):
        self.download_button = self.download_control()
        layout = self.page(
            "Resultados y evidencias",
            "Cada resultado conserva su control, evidencia y referencia a la política.",
            [self.download_button],
        )
        self.result_context = label("Elegí un análisis en Resumen o Análisis.", "notice", True)
        layout.addWidget(self.result_context)
        filters_card, box = card()
        self.result_audit = QComboBox()
        self.result_audit.setAccessibleName("Análisis a mostrar")
        self.result_audit.setPlaceholderText("Todavía no hay análisis")
        self.result_audit.setMinimumContentsLength(24)
        self.result_audit.setSizeAdjustPolicy(
            QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
        )
        self.result_audit.currentIndexChanged.connect(self.choose_result_audit)
        box.addWidget(row(label("Análisis a mostrar", "subtitle"), (self.result_audit, 1)))
        self.result_search = QLineEdit()
        self.result_search.setAccessibleName("Buscar controles")
        self.result_search.setPlaceholderText("Buscar control, requisito o evidencia…")
        self.result_search.textChanged.connect(self.render_findings)
        self.result_status = QComboBox()
        self.result_status.setAccessibleName("Resultado técnico")
        self.result_status.addItem("Todos los resultados", "")
        for code, text in STATUSES.items():
            self.result_status.addItem(text, code)
        self.result_status.currentIndexChanged.connect(self.render_findings)
        self.section_filter = QComboBox()
        self.section_filter.setAccessibleName("Sección de la política")
        self.section_filter.currentIndexChanged.connect(self.render_findings)
        self.result_filters = QGridLayout()
        self.result_filters.setSpacing(theme.SPACE_3)
        for widget in (self.result_search, self.result_status, self.section_filter):
            self.result_filters.addWidget(widget, 0, 0)
        self.reflow_result_filters(True)
        box.addLayout(self.result_filters)
        layout.addWidget(filters_card)
        panel, box = card()
        self.result_table = table(
            ["CONTROL", "RESULTADO", "SECCIÓN", "EVIDENCIA", "REMEDIACIÓN", "REFERENCIA"],
            [fluid(200, 3), 140, 150, fluid(150, 2), 120, 130],
            pills=(1,),
            name="Resultados de los controles",
            empty="Todavía no hay un análisis para mostrar.",
            min_height=240,
        )
        self.result_table.cellDoubleClicked.connect(lambda *_: self.open_finding())
        self.result_table.itemSelectionChanged.connect(self.update_permissions)
        box.addWidget(self.result_table, 1)
        self.result_detail_button = button("Ver detalle del hallazgo", self.open_finding)
        box.addWidget(
            actions_row(
                self.result_detail_button,
                hint="Elegí un hallazgo de la tabla para ver su evidencia y su cláusula. "
                "También podés hacer doble clic en la fila.",
            )
        )
        layout.addWidget(panel, 1)
        self.anomaly_detail = QPlainTextEdit()
        self.anomaly_detail.setReadOnly(True)
        self.anomaly_detail.setAccessibleName("Anomalías y observaciones fuera del manifest")
        self.anomaly_detail.setMaximumHeight(160)
        layout.addWidget(self.anomaly_detail)
        layout.addWidget(
            label(
                "Los resultados técnicos son inmutables. El seguimiento humano se registra "
                "por separado. No se comparan tendencias de universos diferentes.",
                "subtitle",
                True,
            )
        )

    def _settings_page(self):
        layout = self.page(
            "Configuración", "Conectá tu organización mediante su servicio autenticado en AWS."
        )
        frame, box = card("Conexión institucional")
        box.addWidget(
            label(
                "La API y el proveedor de identidad deben estar desplegados. "
                "No ingreses claves AWS, tokens FortiGate ni credenciales de Claude.",
                "notice",
                True,
            )
        )
        form = QFormLayout()
        form.setVerticalSpacing(theme.SPACE_3)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)
        self.config_fields = {}
        for key, text, placeholder in [
            ("api_url", "URL del servicio", "https://api.institucion.edu"),
            ("issuer", "Emisor OIDC", "https://identidad.institucion.edu"),
            ("client_id", "Client ID público", "Identificador de aplicación de escritorio"),
            ("scope", "Scopes", "openid profile"),
            ("audience", "Audience (opcional)", "Identificador de la API"),
        ]:
            field = QLineEdit(
                str(self.settings.value(key, "openid profile" if key == "scope" else ""))
            )
            field.setPlaceholderText(placeholder)
            field.setAccessibleName(text)
            field.textChanged.connect(lambda *_: self.update_permissions())
            self.config_fields[key] = field
            form.addRow(text, field)
        box.addLayout(form)
        self.login_button = button("Iniciar sesión en el navegador", self.sign_in, True)
        self.logout_button = button("Cerrar sesión", self.sign_out)
        box.addWidget(actions_row(self.logout_button, self.login_button))
        layout.addWidget(frame)
        frame, box = card("API local de desarrollo")
        box.addWidget(
            label(
                "Conectá el servicio local sin login. Las cargas quedan en cola hasta que "
                "se envían a AWS; no se generan resultados ficticios.",
                "notice",
                True,
            )
        )
        self.local_api_url = QLineEdit("http://127.0.0.1:8765")
        self.local_api_url.setAccessibleName("URL de API local de desarrollo")
        self.local_api_url.textChanged.connect(lambda *_: self.update_permissions())
        self.local_connect_button = button("Conectar API local", self.connect_local)
        box.addWidget(row((self.local_api_url, 1), self.local_connect_button))
        self.local_api_ca = QLineEdit()
        self.local_api_ca.setPlaceholderText("Archivo CA PEM para HTTPS local (opcional)")
        self.local_api_ca.setAccessibleName("Certificado CA de API local")
        box.addWidget(self.local_api_ca)
        self.local_server_status = label("", "subtitle", True)
        self.local_server_status.setAccessibleName("Estado de la API local")
        box.addWidget(self.local_server_status)
        layout.addWidget(frame)
        frame, box = card("Preferencias locales")
        self.font_size = QSpinBox()
        self.font_size.setRange(11, 19)
        self.font_size.setValue(int(self.settings.value("font_size", 13)))
        self.font_size.setAccessibleName("Tamaño de fuente")
        self.font_size.valueChanged.connect(self.change_font)
        self.font_size.setMaximumWidth(110)
        box.addWidget(row(label("Tamaño de texto"), self.font_size, (QWidget(), 1)))
        self.change_font(self.font_size.value())
        box.addWidget(
            label(
                "Caché cifrada: expira a las 24 horas. La clave permanece en el almacén "
                "seguro del sistema; si no está disponible, la caché se deshabilita. "
                "Los tokens de sesión solo permanecen en memoria.",
                "subtitle",
                True,
            )
        )
        self.clear_cache_button = button("Borrar caché local", self.clear_cache)
        box.addWidget(actions_row(self.clear_cache_button))
        layout.addWidget(frame)
        frame, box = card("Explorar sin conexión")
        box.addWidget(
            label(
                "La demostración usa datos ficticios identificados. También podés abrir "
                "un manifest y su reporte JSON del pipeline actual.",
                "subtitle",
                True,
            )
        )
        self.demo_button = button("Abrir demostración", self.load_demo)
        self.import_settings_button = button("Abrir reportes existentes…", self.import_report)
        box.addWidget(actions_row(self.import_settings_button, self.demo_button))
        layout.addWidget(frame)
        layout.addWidget(
            label(
                "Usuarios, conectores, retención y umbrales institucionales se administran "
                "en el servicio remoto. Esta versión no modifica infraestructura.",
                "subtitle",
                True,
            )
        )
        layout.addStretch()

    def navigate(self, index):
        self.pages.setCurrentIndex(index)

    def reflow_result_filters(self, wide):
        """Ancho: búsqueda y dos filtros en una fila; angosto: la búsqueda arriba, sola."""
        layout = self.result_filters
        widgets = (self.result_search, self.result_status, self.section_filter)
        for widget in widgets:
            layout.removeWidget(widget)
        if wide:
            for column, widget in enumerate(widgets):
                layout.addWidget(widget, 0, column)
            stretches = (2, 1, 1)
        else:
            layout.addWidget(widgets[0], 0, 0, 1, 2)
            layout.addWidget(widgets[1], 1, 0)
            layout.addWidget(widgets[2], 1, 1)
            stretches = (1, 1, 0)
        for column, stretch in enumerate(stretches):
            layout.setColumnStretch(column, stretch)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if not hasattr(self, "cards"):
            return
        wide = self.width() >= 1000
        if getattr(self, "_filters_wide", None) != wide:
            self._filters_wide = wide
            self.reflow_result_filters(wide)
            # Con varias acciones, en ventanas angostas bajan debajo del título.
            align = Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight
            for grid, buttons in self.page_headers:
                grid.removeWidget(buttons)
                if wide:
                    grid.addWidget(buttons, 0, 1, align)
                else:
                    grid.addWidget(buttons, 1, 0, 1, 2, align)
        columns = 3 if self.width() >= 1350 else (2 if self.width() >= 1050 else 1)
        for i, widget in enumerate(self.card_widgets):
            self.cards.removeWidget(widget)
            self.cards.addWidget(widget, i // columns, i % columns)
        for i in range(3):
            self.cards.setColumnStretch(i, 1 if i < columns else 0)

    def change_font(self, size):
        self.setStyleSheet(theme.build_stylesheet(size))
        self.settings.setValue("font_size", size)

    def run_task(self, operation, success, failure=None):
        if self.busy:
            return
        self.busy = True
        self.update_permissions()
        generation = self.generation
        worker = Worker(operation, self)
        self.workers.add(worker)

        def done(value):
            if generation == self.generation:
                self.busy = False
                try:
                    success(value)
                except Exception as exc:
                    self.show_error(exc)
                self.update_permissions()

        def failed(exc):
            if generation == self.generation:
                self.busy = False
                (failure or self.show_error)(exc)
                self.update_permissions()

        worker.success.connect(done)
        worker.failure.connect(failed)
        worker.finished.connect(lambda: self.workers.discard(worker))
        worker.finished.connect(worker.deleteLater)
        worker.start()

    def show_error(self, exc):
        if isinstance(exc, (api.ApiError, ValueError)):
            message = str(exc)
        else:
            message = "No se pudo completar la operación. Revisá el archivo o la configuración del servicio."
        correlation = getattr(exc, "correlation_id", "")
        if correlation:
            message += "\nReferencia de soporte: " + correlation
        QMessageBox.warning(self, "PPS · Operación no completada", message)

    def reset_source(self):
        self.generation += 1
        self.timer.stop()
        self.client, self.cache = None, None
        self.busy, self.online = False, False
        self.current = None

    def load_demo(self):
        if self.busy:
            return
        self.reset_source()
        self.mode = "demo"
        self.snapshot = demo.snapshot()
        self.render()
        self.navigation.setCurrentRow(0)

    def restore_cache(self):
        identity = self.settings.value("cache_identity", "")
        if not identity:
            return
        try:
            self.cache = SecureCache(self.cache_root, identity)
            cached = self.cache.load()
            if cached:
                self.snapshot = cached
                self.mode = "offline"
        except Exception:
            self.cache = None

    def save_cache(self):
        if self.cache and self.mode in {"connected", "offline"}:
            try:
                self.cache.save(redact(self.snapshot))
            except Exception:
                self.statusBar().showMessage(
                    "No se pudo guardar la caché cifrada; los datos siguen en memoria."
                )

    def clear_cache(self):
        if self.busy:
            return
        try:
            SecureCache.clear_all(self.cache_root)
            self.settings.remove("cache_identity")
            if self.mode == "offline":
                self.sign_out()
            self.statusBar().showMessage("Caché local borrada.")
            self.update_permissions()
        except OSError as exc:
            self.show_error(exc)

    def sign_out(self):
        self.clear_session_cache()
        self.reset_source()
        self.mode = "empty"
        self.snapshot = {"session": {}, "policies": [], "audits": [], "results": {}}
        self.render()

    def clear_session_cache(self):
        if self.cache:
            self.cache.clear()
        self.settings.remove("cache_identity")

    LOCAL_SERVER_MESSAGES = {
        "starting": "Iniciando la API local…",
        "external": "La API local ya estaba en ejecución; no se inició otra.",
        "running": "API local iniciada por la aplicación; se cierra al salir.",
        "running_without_bridge": "API local iniciada por la aplicación, sin envío automático: "
        "falta la configuración de AWS en .env.",
        "unavailable": "Esta instalación no puede iniciar la API local. Iniciala a mano con "
        "«python local-api/launch.py serve».",
        "failed": "La API local no pudo iniciarse. Comprobá que el puerto 8765 esté libre.",
    }

    def _show_local_server(self, state):
        if state == "running" and not self.local_server.bridge:
            state = "running_without_bridge"
        message = self.LOCAL_SERVER_MESSAGES.get(state, "")
        self.local_server_status.setText(message)
        self.statusBar().showMessage(message)

    def connect_local(self):
        """Conecta con la API local; si nadie responde en la dirección habitual, la inicia."""
        if self.busy:
            return
        managed = (
            self.local_server is not None
            and self.local_api_url.text().strip() == local_server.DEFAULT_URL
        )
        if managed:
            state = self.local_server.ensure_started()
            self._show_local_server(state)
            if state == "starting":
                self.local_server_attempts = 0
                self.local_server_timer.start()
                return
        self._connect_local_now()

    def _poll_local_server(self):
        state = self.local_server.poll()
        self.local_server_attempts += 1
        if state == "starting" and self.local_server_attempts < 100:
            return
        self.local_server_timer.stop()
        if state == "starting":
            # 30 segundos sin respuesta: se deja de esperar y se termina el proceso.
            self.local_server.stop()
            state = "failed"
        self._show_local_server(state)
        if state == "running":
            self._connect_local_now()

    def _connect_local_now(self):
        try:
            client = api.ApiClient(
                self.local_api_url.text().strip(),
                "",
                development=True,
                ca_file=self.local_api_ca.text().strip() or None,
            )
        except (ValueError, OSError) as exc:
            self.show_error(exc)
            return

        def connected(snapshot):
            self.clear_session_cache()
            self.reset_source()
            self.client, self.snapshot, self.online, self.mode = client, snapshot, True, "connected"
            self.render()
            self.refresh()

        self.run_task(client.snapshot, connected)

    def sign_in(self):
        if self.busy:
            return
        config = {key: field.text().strip() for key, field in self.config_fields.items()}
        try:
            api.https_url(config["api_url"])
            api.https_url(config["issuer"])
            if not config["client_id"]:
                raise ValueError("Ingresá el Client ID público de la aplicación.")
        except ValueError as exc:
            self.show_error(exc)
            return
        for key, value in config.items():
            self.settings.setValue(key, value)
        self.statusBar().showMessage(
            "Completá el inicio de sesión en el navegador (máximo 2 minutos)."
        )

        def operation():
            client = api.login(config)
            return client, client.snapshot()

        def connected(value):
            client, snapshot = value
            self.reset_source()
            self.client, self.snapshot, self.online, self.mode = client, snapshot, True, "connected"
            session = snapshot["session"]
            identity = "|".join(
                [config["api_url"], session["organization"]["id"], session["user"]["id"]]
            )
            try:
                self.cache = SecureCache(self.cache_root, identity)
                self.settings.setValue("cache_identity", identity)
            except Exception:
                self.statusBar().showMessage(
                    "Sesión iniciada. Caché deshabilitada: almacén seguro no disponible."
                )
            self.save_cache()
            self.render()
            self.schedule_poll()

        self.run_task(operation, connected)

    def refresh(self):
        if self.busy or not self.client:
            return
        client = self.client
        old_identity = (
            self.snapshot["session"]["organization"]["id"],
            self.snapshot["session"]["user"]["id"],
        )
        results = dict(self.snapshot["results"])
        selected = self.audit_filter.currentData()

        def operation():
            snapshot = client.snapshot()
            identity = snapshot["session"]["organization"]["id"], snapshot["session"]["user"]["id"]
            if identity != old_identity:
                raise api.ApiError("La identidad cambió. Iniciá sesión nuevamente.", "401")
            authorized = {audit["id"] for audit in snapshot["audits"]}
            snapshot["results"] = {
                key: value for key, value in results.items() if key in authorized
            }
            for audit in snapshot["audits"]:
                if audit["status"] in TERMINAL and (
                    audit["id"] == selected or audit["id"] not in results
                ):
                    payload = client.results(audit["id"])
                    snapshot["results"][audit["id"]] = self.remote_result(payload, audit)
            return snapshot

        def success(snapshot):
            self.snapshot, self.online, self.mode, self.backoff = snapshot, True, "connected", 4000
            self.save_cache()
            self.render()
            self.statusBar().showMessage("Datos actualizados desde el servicio.")
            self.schedule_poll()

        def failure(exc):
            self.online, self.mode = False, "offline"
            self.backoff = min(self.backoff * 2, 60000)
            if getattr(exc, "code", "") in {"401", "403", "404"}:
                self.sign_out()
                self.show_error(exc)
            else:
                self.render()
                self.statusBar().showMessage(
                    "Sin conexión o servicio no disponible. Reintento automático con espera progresiva."
                )
                self.timer.start(self.backoff)

        self.run_task(operation, success, failure)

    @staticmethod
    def remote_result(payload, audit):
        return normalize(
            payload["manifest"],
            payload["report"],
            {
                "audit_id": audit["id"],
                "source": "remote",
                "device": audit.get("device", {}),
                "policy_name": audit.get("policy_name", "Política"),
                "policy_version": audit.get("policy_version", "Sin versión"),
                "policy_version_id": audit["policy_version_id"],
            },
        )

    def schedule_poll(self):
        if self.client and any(a["status"] not in TERMINAL for a in self.snapshot["audits"]):
            self.timer.start(self.backoff)

    @property
    def action_buttons(self):
        """Todas las acciones de la ventana, por nombre, para evaluarlas en un solo lugar."""
        return {
            "refresh": self.refresh_button,
            "upload": self.upload_button,
            "import_policies": self.import_policies_button,
            "policy_open": self.policy_open_button,
            "analyze": self.analyze_button,
            "reaudit": self.reaudit_button,
            "open_result": self.open_result_button,
            "dashboard_detail": self.dashboard_detail_button,
            "result_detail": self.result_detail_button,
            "download_dashboard": self.dashboard_download,
            "download_results": self.download_button,
            "login": self.login_button,
            "logout": self.logout_button,
            "local_connect": self.local_connect_button,
            "clear_cache": self.clear_cache_button,
            "demo": self.demo_button,
            "import_settings": self.import_settings_button,
        }

    @staticmethod
    def _gate(button, reasons, hint):
        """Habilita `button` si ninguna precondición falla; si no, muestra el primer motivo."""
        reason = next((text for failed, text in reasons if failed), "")
        set_action(button, not reason, reason, hint)

    def has_cache_files(self):
        try:
            return self.cache_root.is_dir() and any(self.cache_root.iterdir())
        except OSError:
            return False

    def update_permissions(self):
        """Reevalúa cada botón: deshabilitado (con su motivo) o habilitado (con su ayuda)."""
        if not self._ready:
            return
        session = self.snapshot["session"]
        busy = (self.busy or self.exporting, BUSY_REASON)
        connected = bool(self.client) and self.online
        offline = (not connected, NO_CONNECTION_REASON)
        role = (
            session.get("role") not in {"admin", "analyst"},
            "Requiere un rol de analista o administrador.",
        )
        capability = (
            not session.get("capabilities", {}).get("reaudit", False),
            "El servicio no declara la función de reanálisis.",
        )
        audit_row = selected_row(self.audit_table, self.snapshot["audits"])
        no_audit = (audit_row is None, "Elegí una ejecución de la lista.")
        gate = self._gate
        gate(
            self.refresh_button,
            [
                busy,
                (
                    not self.client,
                    "Conectá la API local o iniciá sesión en Configuración para actualizar.",
                ),
            ],
            "Vuelve a consultar el servicio (F5).",
        )
        gate(
            self.upload_button,
            [busy, offline, role],
            "Sube un PDF o DOCX; el análisis se inicia después con «Analizar».",
        )
        gate(
            self.analyze_button,
            [
                busy,
                offline,
                role,
                capability,
                (not self.analyze_device.currentData(), "Elegí el FortiGate a analizar."),
                (not self.analyze_policy.currentData(), "Elegí una normativa ya cargada."),
            ],
            "Analiza la normativa elegida en el FortiGate elegido.",
        )
        gate(
            self.reaudit_button,
            [busy, offline, role, capability, no_audit],
            "Repite el análisis de la ejecución elegida.",
        )
        gate(
            self.open_result_button,
            [busy, (not self.snapshot["audits"], "Todavía no hay ejecuciones."), no_audit],
            "Muestra los resultados de la ejecución elegida en Resultados.",
        )
        policy_rows = getattr(self, "policy_rows", [])
        gate(
            self.policy_open_button,
            [
                busy,
                (not policy_rows, "No hay políticas en la lista."),
                (
                    selected_row(self.policy_table, policy_rows) is None,
                    "Elegí una política de la tabla.",
                ),
            ],
            "Muestra las versiones y los controles de la política elegida.",
        )
        for button_, widget, rows in (
            (self.dashboard_detail_button, self.dashboard_table, "dashboard_rows"),
            (self.result_detail_button, self.result_table, "result_rows"),
        ):
            data = getattr(self, rows, [])
            gate(
                button_,
                [
                    busy,
                    (not self.current, "Todavía no hay un análisis seleccionado."),
                    (not data, "No hay hallazgos en la tabla."),
                    (selected_row(widget, data) is None, "Elegí un hallazgo de la tabla."),
                ],
                "Muestra la evidencia, la cláusula y la remediación propuesta.",
            )
        has_results = bool(self.current and self.current.get("rows"))
        for button_ in self.download_buttons:
            gate(
                button_,
                [
                    busy,
                    (
                        not has_results,
                        "Elegí un análisis con resultados para descargar su informe.",
                    ),
                ],
                "Elegí el formato y guardá el informe del análisis mostrado.",
            )
        gate(
            self.login_button,
            [
                busy,
                (
                    not all(
                        self.config_fields[key].text().strip()
                        for key in ("api_url", "issuer", "client_id")
                    ),
                    "Completá URL del servicio, Emisor OIDC y Client ID público.",
                ),
            ],
            "Abre el navegador para iniciar sesión en tu organización.",
        )
        gate(
            self.logout_button,
            [
                busy,
                (
                    not (self.client or self.mode == "offline"),
                    "No hay una sesión o conexión activa.",
                ),
            ],
            "Cierra la sesión y borra los datos mostrados.",
        )
        gate(
            self.local_connect_button,
            [busy, (not self.local_api_url.text().strip(), "Escribí la URL de la API local.")],
            "Conecta con la API local (la inicia si no está en ejecución).",
        )
        gate(
            self.clear_cache_button,
            [busy, (not self.has_cache_files(), "No hay caché local guardada.")],
            "Borra la caché cifrada de este equipo.",
        )
        for button_ in (self.import_policies_button, self.import_settings_button):
            gate(button_, [busy], "Abre un manifest y su reporte JSON del pipeline.")
        gate(self.demo_button, [busy], "Carga datos ficticios para recorrer la aplicación.")

    def render(self):
        # Lo más reciente arriba en todas las listas, sea cual sea el origen de los datos.
        self.snapshot["audits"] = newest_first(self.snapshot["audits"], "started_at")
        self.snapshot["policies"] = newest_first(self.snapshot["policies"], "uploaded_at")
        session = self.snapshot["session"]
        organization = session.get("organization", {}).get("name", "Sin organización autenticada")
        user = session.get("user", {}).get("name", "Sesión local")
        roles = {"analyst": "Analista", "reader": "Lector / auditor", "admin": "Administrador"}
        self.header.setText(organization + "  /  " + session.get("environment", "LOCAL"))
        self.context.setText(
            f"{user} · {roles.get(session.get('role'), 'Solo lectura local')} · Hora local del equipo"
        )
        self.connection.setText("●  API conectada" if self.online else "○  Sin conexión a AWS")
        set_tone(self.connection, "pass" if self.online else "off")
        notices = {
            "demo": "DEMOSTRACIÓN · Datos ficticios. No hay conexión a AWS ni auditorías reales.",
            "import": "ARCHIVOS LOCALES · Reporte importado; identidad, dispositivo y permisos remotos no verificados.",
            "empty": "Sin datos · Iniciá sesión desde Configuración, abrí un reporte existente o explorá la demostración.",
            "offline": "DATOS SIN ACTUALIZAR · Vista local en caché. Carga, evaluación y seguimiento deshabilitados.",
            "connected": "Fuente: servicio AWS · Las métricas se vinculan a una política, versión y ejecución.",
        }
        notice = notices[self.mode]
        if session.get("development"):
            notice = "DESARROLLO LOCAL · Sin login. " + (
                (
                    "API conectada. Envío automático a AWS activo."
                    if session.get("capabilities", {}).get("automatic_dispatch")
                    else "API conectada; el procesamiento AWS requiere el comando de envío."
                )
                if self.online
                else "Sin conexión al servicio; datos sin actualizar."
            )
        self.mode_notice.setText(notice)
        previous_device = self.device_filter.currentData()
        self.device_filter.blockSignals(True)
        self.device_filter.clear()
        self.device_filter.addItem("Todos los dispositivos", "")
        devices = {
            a.get("device", {}).get("id"): a.get("device", {}) for a in self.snapshot["audits"]
        }
        for did, device in devices.items():
            if did:
                self.device_filter.addItem(device["name"], did)
        index = self.device_filter.findData(previous_device)
        self.device_filter.setCurrentIndex(max(index, 0))
        self.device_filter.blockSignals(False)
        previous_policy_device = self.policy_device.currentData()
        self.policy_device.blockSignals(True)
        self.policy_device.clear()
        self.policy_device.addItem("Todos los dispositivos", "")
        for device in session.get("devices", []):
            self.policy_device.addItem(device["name"], device["id"])
        self.policy_device.setCurrentIndex(
            max(0, self.policy_device.findData(previous_policy_device))
        )
        self.policy_device.blockSignals(False)
        self.fill_choice(
            self.analyze_device,
            [(device["name"], device["id"]) for device in session.get("devices", [])],
        )
        # Solo las normativas ya cargadas y confirmadas pueden volver a analizarse.
        self.fill_choice(
            self.analyze_policy,
            [
                (p.get("name", "Política") + " · v" + p.get("version_label", "—"), p["version_id"])
                for p in self.snapshot["policies"]
                if p.get("version_id") and p.get("status") != "pendiente"
            ],
        )
        notice = ""
        if not self.analyze_policy.count():
            notice = "Todavía no hay normativas cargadas. Subí una desde Políticas."
        elif not self.analyze_device.count():
            notice = "No hay un FortiGate disponible. Conectate al servicio desde Configuración."
        self.analyze_notice.setText(notice)
        self.analyze_notice.setVisible(bool(notice))
        self.fill_choice(
            self.result_audit,
            [
                (
                    " · ".join(
                        [
                            a.get("policy_name", "Política"),
                            "v" + a.get("policy_version", "—"),
                            local_time(a.get("started_at")),
                            RUN_STATUSES.get(a["status"], a["status"]),
                        ]
                    ),
                    a["id"],
                )
                for a in self.snapshot["audits"]
            ],
        )
        self.filter_audits()
        self.render_policies()
        selected_row = self.audit_table.currentRow()
        fill_table(
            self.audit_table,
            [
                [
                    a.get("policy_name", "Política") + " · " + a.get("policy_version", ""),
                    a.get("device", {}).get("name", "No informado"),
                    RUN_STATUSES.get(a["status"], a["status"]),
                    short_time(a.get("started_at")),
                ]
                for a in self.snapshot["audits"]
            ],
            {2: run_tone},
        )
        self.audit_table.set_empty_text(
            "Todavía no hay ejecuciones. Iniciá una con «Analizar» (arriba) o cargá "
            "una política en Políticas."
        )
        if self.snapshot["audits"]:
            self.audit_table.selectRow(max(0, min(selected_row, len(self.snapshot["audits"]) - 1)))
        else:
            self.render_timeline()
        self.update_permissions()

    def filter_audits(self, *_):
        previous = self.pending_audit or self.audit_filter.currentData()
        self.pending_audit = None
        self.audit_filter.blockSignals(True)
        self.audit_filter.clear()
        did = self.device_filter.currentData()
        for audit in self.snapshot["audits"]:
            if did and audit.get("device", {}).get("id") != did:
                continue
            if self.use_dates.isChecked():
                timestamp = local_time(audit.get("finished_at") or audit.get("started_at"))[:10]
                day = QDate.fromString(timestamp, "dd/MM/yyyy")
                if not day.isValid() or not self.from_date.date() <= day <= self.to_date.date():
                    continue
            title = f"{audit.get('policy_name', 'Política')} · v{audit.get('policy_version', '—')} · {audit['id']}"
            self.audit_filter.addItem(title, audit["id"])
        index = self.audit_filter.findData(previous)
        self.audit_filter.setCurrentIndex(max(0, index))
        self.audit_filter.blockSignals(False)
        self.select_audit()

    @staticmethod
    def fill_choice(choice, items):
        """Recarga un selector sin emitir señales y conserva la opción elegida si sigue."""
        previous = choice.currentData()
        choice.blockSignals(True)
        choice.clear()
        for text, data in items:
            choice.addItem(text, data)
        choice.setCurrentIndex(max(0, choice.findData(previous)) if choice.count() else -1)
        choice.blockSignals(False)

    def choose_result_audit(self, *_):
        """Muestra en Resultados el análisis elegido, aunque el resumen lo esté filtrando."""
        aid = self.result_audit.currentData()
        if not aid or aid == self.audit_filter.currentData():
            return
        index = self.audit_filter.findData(aid)
        if index != -1:
            self.audit_filter.setCurrentIndex(index)
            return
        # Quita los filtros del resumen en un solo paso, para que la selección
        # pase directo al análisis elegido sin detenerse en el anterior.
        for control in (self.device_filter, self.use_dates):
            control.blockSignals(True)
        self.device_filter.setCurrentIndex(0)
        self.use_dates.setChecked(False)
        for control in (self.device_filter, self.use_dates):
            control.blockSignals(False)
        self.pending_audit = aid
        self.filter_audits()

    def select_audit(self, *_):
        aid = self.audit_filter.currentData()
        self.result_audit.blockSignals(True)
        self.result_audit.setCurrentIndex(self.result_audit.findData(aid))
        self.result_audit.blockSignals(False)
        self.current = self.snapshot["results"].get(aid)
        self.render_dashboard()
        self.section_filter.blockSignals(True)
        self.section_filter.clear()
        self.section_filter.addItem("Todas las secciones", "")
        for name in (self.current or {}).get("groups", {}):
            self.section_filter.addItem(name, name)
        self.section_filter.blockSignals(False)
        self.render_findings()
        if self.client and self.online and not self.busy and aid and not self.current:
            audit = next(a for a in self.snapshot["audits"] if a["id"] == aid)
            if audit["status"] in TERMINAL:
                client = self.client

                def done(payload):
                    self.snapshot["results"][aid] = self.remote_result(payload, audit)
                    self.save_cache()
                    if self.audit_filter.currentData() == aid:
                        self.select_audit()

                self.run_task(lambda: client.results(aid), done)

    def render_dashboard(self):
        result = self.current or {}
        session = self.snapshot["session"]
        user = session.get("user", {}).get("name", "Sesión local")
        role = {"analyst": "Analista", "reader": "Lector / auditor", "admin": "Administrador"}.get(
            session.get("role"), "Solo lectura local"
        )
        self.context.setText(
            f"{user} · {role} · {result.get('device', {}).get('name', 'Sin dispositivo')} · "
            f"Último reporte: {local_time(result.get('timestamp'))}"
        )
        counts = result.get("counts", {})
        coverage, compliance = result.get("coverage_percent"), result.get("compliance_percent")
        pct = f"{compliance:.1f}%" if compliance is not None else "—"
        self.donut.set_data(counts, pct)
        self.ratio.setText(
            f"{counts.get('pass', 0)} / {counts.get('pass', 0) + counts.get('fail', 0)} aplicables aprobados"
            if compliance is not None
            else "Sin datos suficientes"
        )
        self.legend.setText(
            "   ·   ".join(f"{counts.get(s, 0)} {STATUSES[s].lower()}" for s in STATUSES)
        )
        self.metric_time.setText("Cumplimiento observado\n" + local_time(result.get("timestamp")))
        text = ""
        if not result:
            text = (
                "Sin resultados disponibles. Cargá una política en Políticas, iniciá un análisis "
                "en Análisis o abrí la demostración desde Configuración."
            )
        elif result.get("partial"):
            text = (
                "PARCIAL / NO CONFIABLE COMO POSTURA TOTAL · "
                + RUN_STATUSES.get(result.get("status"), result.get("status", ""))
                + ". "
                + result.get("failure_reason", "")
                + " No se interpreta como conformidad del sistema."
            )
        elif not counts.get("expected"):
            text = "Sin datos suficientes: el manifest no contiene controles previstos."
        self.warning.setText(text)
        self.warning.setVisible(bool(text))
        groups = []
        for name, values in result.get("groups", {}).items():
            expected = sum(values.values())
            evaluated = sum(
                values.get(s, 0) for s in ("pass", "fail", "indeterminate", "not_applicable")
            )
            groups.append([name, values.get("fail", 0), f"{evaluated}/{expected}"])
        fill_table(self.sections, groups)
        device = result.get("device", {})
        self.device_name.setText(device.get("name", "No informado"))
        self.device_info.setText(
            "FortiGate\nConector AWS → FortiGate: "
            + device.get("connector_status", "Sin sondeo informado")
            + "\nÚltimo sondeo: "
            + local_time(device.get("last_checked_at"))
        )
        self.device_failures.setText(f"{counts.get('fail', 0)} / {counts.get('expected', 0)}")
        self.dashboard_rows = [
            r for r in result.get("rows", []) if r["status"] in {"fail", "indeterminate", "anomaly"}
        ]
        fill_table(
            self.dashboard_table,
            [
                [
                    r["check_id"] + " · " + r["title"],
                    STATUSES[r["status"]],
                    device.get("name", "No informado"),
                    r["section"],
                    "Verificable" if r["traceable"] else "Sin referencia verificable",
                ]
                for r in self.dashboard_rows
            ],
            {1: result_tone},
        )
        self.dashboard_table.set_empty_text(
            "No hay hallazgos fallidos ni indeterminados en este análisis."
            if result
            else "Todavía no hay un análisis seleccionado. Elegí uno arriba o cargá una "
            "política en Políticas y analizala."
        )
        self.remediation_summary.setText(
            f"Remediaciones propuestas: {result.get('remediation_count', 0)}"
            if result
            else "Remediaciones propuestas: —"
        )
        self.coverage_bar.setValue(round(coverage or 0))
        self.coverage_text.setText(
            f"{counts.get('evaluated', 0)} / {counts.get('expected', 0)} controles evaluados"
            + (f" · {coverage:.1f}%" if coverage is not None else " · Sin datos")
        )
        self.exclusions.setText(
            f"Excluidos del cumplimiento: {counts.get('not_applicable', 0)} no aplicables, "
            f"{counts.get('indeterminate', 0)} indeterminados, {counts.get('not_evaluated', 0)} no evaluados "
            f"y {counts.get('anomaly', 0)} anomalías.\nReporte: {local_time(result.get('timestamp'))}"
        )
        self.provenance.setText(
            f"RUN  {result.get('run_id', '—')}   ·   VERSIÓN  {result.get('policy_version', '—')}\n"
            "Alcance: configuración de FortiGate consultada por el pipeline; no es un inventario AWS."
        )

    @staticmethod
    def has_proposal(finding):
        return bool(finding.get("remediation")) and finding["status"] in ACTIONABLE

    def render_policies(self, *_):
        search, status = self.policy_search.text().casefold(), self.policy_status.currentText()
        device = self.policy_device.currentData()

        def in_date_range(policy):
            if not self.policy_use_dates.isChecked():
                return True
            day = QDate.fromString(local_time(policy.get("uploaded_at"))[:10], "dd/MM/yyyy")
            return day.isValid() and self.policy_from.date() <= day <= self.policy_to.date()

        self.policy_rows = [
            p
            for p in self.snapshot["policies"]
            if (status == "Todos los estados" or p.get("status") == status)
            and (not device or p.get("device_id") == device)
            and in_date_range(p)
            and search
            in " ".join(str(p.get(k, "")) for k in ("name", "version_label", "scope")).casefold()
        ]
        fill_table(
            self.policy_table,
            [
                [
                    p["name"] + " · v" + p.get("version_label", "—"),
                    p.get("status", "—"),
                    p.get("scope", "—"),
                    p.get("uploaded_by", "—"),
                    short_time(p.get("uploaded_at")),
                    p.get("check_count", len(p.get("checks", []))),
                ]
                for p in self.policy_rows
            ],
            {1: policy_tone},
        )
        self.policy_table.set_empty_text(
            "Ninguna política coincide con los filtros. Cambiá la búsqueda o elegí "
            "«Todos los estados»."
            if self.snapshot["policies"]
            else "Todavía no hay políticas. Con una conexión activa (Configuración), cargá "
            "un PDF o DOCX con «Cargar política»."
        )
        self.update_permissions()

    def render_findings(self, *_):
        result = self.current or {}
        search, status, section = (
            self.result_search.text().casefold(),
            self.result_status.currentData(),
            self.section_filter.currentData(),
        )
        self.result_rows = [
            r
            for r in result.get("rows", [])
            if (not status or r["status"] == status)
            and (not section or r["section"] == section)
            and search in (r["check_id"] + " " + r["title"] + " " + str(r["evidence"])).casefold()
        ]
        fill_table(
            self.result_table,
            [
                [
                    r["check_id"] + " · " + r["title"],
                    STATUSES[r["status"]],
                    r["section"],
                    r["evidence"],
                    "Sí" if self.has_proposal(r) else "—",
                    "Verificable" if r["traceable"] else "Sin referencia verificable",
                ]
                for r in self.result_rows
            ],
            {1: result_tone},
        )
        if not result:
            empty = (
                "Todavía no hay un análisis para mostrar. Cargá una política en Políticas y "
                "analizala en Análisis, o abrí la demostración desde Configuración."
            )
        elif not result.get("rows"):
            empty = "El análisis elegido no tiene controles para mostrar."
        else:
            empty = (
                "Ningún hallazgo coincide con los filtros. Limpiá la búsqueda o elegí "
                "«Todos los resultados» y «Todas las secciones»."
            )
        self.result_table.set_empty_text(empty)
        self.result_context.setText(
            f"{result.get('policy_name', 'Política')} · "
            f"v{result.get('policy_version', '—')} · {result.get('run_id', '—')} · "
            f"{local_time(result.get('timestamp'))}"
            if result
            else "Todavía no hay un análisis seleccionado. Elegí uno en Resumen o Análisis."
        )
        anomalous = bool(result.get("anomalies"))
        self.anomaly_detail.setVisible(anomalous)
        self.anomaly_detail.setPlainText(
            "\n".join(result.get("anomalies", []))
            + "\n"
            + json.dumps(result.get("unknown_findings", []), ensure_ascii=False, indent=2)
        )
        self.update_permissions()

    def render_timeline(self):
        index = self.audit_table.currentRow()
        if not 0 <= index < len(self.snapshot["audits"]):
            fill_table(self.timeline, [])
            self.timeline_title.setText(
                "Elegí una ejecución" if self.snapshot["audits"] else "Sin ejecuciones"
            )
            self.audit_error.hide()
            self.update_permissions()
            return
        audit = self.snapshot["audits"][index]
        self.timeline_title.setText(
            f"{audit['id']} · {RUN_STATUSES.get(audit['status'], audit['status'])}"
        )
        events = audit.get("events", [])
        rows = [
            [
                e.get("phase", ""),
                short_time(e.get("timestamp")),
                e.get("message", "Evento confirmado"),
            ]
            for e in events
        ]
        confirmed = {e.get("phase") for e in events}
        missing = (
            "No completada"
            if audit["status"] in {"could_not_audit", "generation_failed", "no_verifiable_controls"}
            else "Sin evento confirmado"
        )
        rows.extend([phase, "—", missing] for phase in PHASES if phase not in confirmed)
        fill_table(self.timeline, rows)
        self.audit_error.setText(str(redact(audit.get("failure_reason", ""))))
        self.audit_error.setVisible(bool(audit.get("failure_reason")))
        self.update_permissions()

    def open_audit_result(self):
        index = selected_row(self.audit_table, self.snapshot["audits"])
        if index is not None and not self.busy:
            aid = self.snapshot["audits"][index]["id"]
            self.device_filter.setCurrentIndex(0)
            self.use_dates.setChecked(False)
            self.audit_filter.setCurrentIndex(self.audit_filter.findData(aid))
            self.navigation.setCurrentRow(3)

    def text_dialog(self, title, content):
        dialog = QDialog(self)
        dialog.setWindowTitle(title)
        dialog.resize(760, 600)
        layout = QVBoxLayout(dialog)
        layout.addWidget(label(title, "cardTitle", True))
        text = QPlainTextEdit()
        text.setReadOnly(True)
        text.setPlainText(content)
        layout.addWidget(text)
        layout.addWidget(button("Cerrar", dialog.accept))
        return dialog, layout

    def open_policy(self):
        index = selected_row(self.policy_table, self.policy_rows)
        if index is None or self.busy:
            return
        policy = self.policy_rows[index]

        def display(data):
            lines = [
                str(data.get("name", "Política")),
                "",
                "Versión: " + str(data.get("version_label", "No informada")),
                "Descripción: " + str(data.get("description", "—")),
                "Alcance: " + str(data.get("scope", "—")),
                "Cargador: " + str(data.get("uploaded_by", "—")),
                "Fecha: " + local_time(data.get("uploaded_at")),
                "Formato: " + str(data.get("mime_type", "—")),
                "Tamaño: " + str(data.get("size", "—")) + " bytes",
                "SHA-256: " + str(data.get("sha256", "—")),
                "Revisión: " + str(data.get("review_status", "Sin aprobación informada")),
                "",
                "CONTROLES PROPUESTOS POR IA",
                "No equivalen a aprobación humana.",
            ]
            for check in data.get("checks", []):
                ref = check.get("clause_ref") or {}
                lines.extend(
                    [
                        "",
                        f"{check.get('check_id')} · {check.get('title', '')}",
                        "Criterio: " + str(check.get("intent", "No informado")),
                        "Endpoints: " + ", ".join(check.get("endpoints", [])),
                        "Cláusula propuesta: " + str(ref.get("quote", "Sin referencia")),
                        "Página: " + str(ref.get("page", "No informada")),
                    ]
                )
            if data.get("versions"):
                lines.extend(
                    ["", "VERSIONES", json.dumps(data["versions"], ensure_ascii=False, indent=2)]
                )
            if data.get("preview_text"):
                lines.extend(["", "VISTA PREVIA DEL DOCUMENTO (TEXTO)", data["preview_text"]])
            else:
                lines.extend(["", "El servicio no proporcionó una vista previa del documento."])
            dialog, layout = self.text_dialog(
                "Política · versiones y controles propuestos", redact("\n".join(lines))
            )
            if self.online and self.client and data.get("original_download_available"):
                download = button(
                    "Guardar documento original…", lambda: self.download_original(data)
                )
                layout.insertWidget(2, download)
            dialog.exec()

        if self.online and self.client:
            client = self.client
            self.run_task(
                lambda: client.call("/api/policies/" + quote(policy["id"], safe="")), display
            )
        else:
            display(policy)

    def download_original(self, policy):
        if not self.client or not self.online:
            return
        extension = "pdf" if policy.get("mime_type") == "application/pdf" else "docx"
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar documento institucional sensible",
            "politica." + extension,
            f"Documento (*.{extension})",
        )
        if not path:
            return
        if (
            QMessageBox.question(
                self,
                "Documento sensible",
                "Se guardará el documento original en:\n" + path + "\n¿Continuar?",
            )
            != QMessageBox.StandardButton.Yes
        ):
            return
        pid, vid = quote(policy["id"], safe=""), quote(policy["version_id"], safe="")
        client = self.client
        self.run_task(
            lambda: client.call(f"/api/policies/{pid}/versions/{vid}/document", raw=True),
            lambda data: Path(path).write_bytes(data),
        )

    def open_finding(self, dashboard=False):
        widget, rows = (
            (self.dashboard_table, self.dashboard_rows)
            if dashboard
            else (self.result_table, self.result_rows)
        )
        index = selected_row(widget, rows)
        if index is None or not self.current or self.busy:
            return
        finding, result = rows[index], self.current
        dialog, layout = self.text_dialog(
            finding["check_id"] + " · " + finding["title"], self.finding_detail(finding, result)
        )
        self._finding_dialog(dialog, layout, finding)

    def finding_detail(self, finding, result):
        """Texto del detalle; separado del diálogo para poder verificarlo sin bloquear."""
        clause = finding["clause_ref"] if finding["traceable"] else "Sin referencia verificable"
        content = [
            "RESULTADO TÉCNICO · " + STATUSES[finding["status"]],
            "",
            "REQUISITO",
            finding["title"],
            "",
            "CRITERIO",
            str(finding["intent"]),
            "",
        ]
        # Presente solo cuando el executor fijó el estado por un dato ausente.
        if finding.get("status_reason"):
            content.extend(["MOTIVO DEL RESULTADO", str(finding["status_reason"])])
            reported = finding.get("reported_status")
            if reported:
                content.append(
                    "Estado informado por el script: " + STATUSES.get(reported, str(reported))
                )
            content.append("")
        content += [
            "EVIDENCIA",
            str(finding["evidence"]),
            "",
            "CLÁUSULA DE LA POLÍTICA",
        ]
        if isinstance(clause, dict):
            content.extend(
                [
                    str(clause.get("quote", "")),
                    "Página: " + str(clause.get("page", "No informada")),
                    "Sección: " + finding["section"],
                ]
            )
        else:
            content.append(clause)
        if self.has_proposal(finding):
            remediation = finding["remediation"]
            content.extend(["", "REMEDIACIÓN PROPUESTA"])
            if remediation["summary"]:
                content.append(remediation["summary"])
            content.extend(f"{i}. {step}" for i, step in enumerate(remediation["steps"], 1))
            if remediation["fortigate_cli"]:
                content.extend(["CLI FortiGate (no ejecutada):", remediation["fortigate_cli"]])
            content.append(REMEDIATION_DISCLAIMER)
        content.extend(
            [
                "",
                "PROCEDENCIA",
                "Endpoints consultados: " + ", ".join(finding["endpoints_used"]),
                "Endpoints previstos: " + ", ".join(finding["expected_endpoints"]),
                "Hash SHA-256: " + str(result.get("policy_sha256", "No informado")),
                "Dispositivo: " + result.get("device", {}).get("name", "No informado"),
                "run_id: " + result["run_id"],
                "Hora local: " + local_time(result.get("timestamp")),
            ]
        )
        if finding["status"] == "anomaly":
            content.extend(
                [
                    "",
                    "ENTRADAS CONSERVADAS PARA INVESTIGACIÓN",
                    json.dumps(
                        {
                            "observations": finding["observations"],
                            "definitions": finding["definitions"],
                        },
                        ensure_ascii=False,
                        indent=2,
                    ),
                ]
            )
        return redact("\n".join(content))

    def _finding_dialog(self, dialog, layout, finding):
        form = QFormLayout()
        owner, comment, state = QLineEdit(), QLineEdit(), QComboBox()
        state.addItems(["nuevo", "en revisión", "aceptado", "resuelto"])
        follow_up = finding.get("follow_up") or {}
        owner.setText(follow_up.get("owner_id", ""))
        comment.setText(follow_up.get("comment", ""))
        state.setCurrentText(follow_up.get("status", "nuevo"))
        for title, field in [
            ("Responsable (ID)", owner),
            ("Comentario", comment),
            ("Seguimiento humano", state),
        ]:
            field.setAccessibleName(title)
            form.addRow(title, field)
        layout.insertLayout(2, form)

        def save():
            if not self.client or not self.online:
                return
            client = self.client
            payload = {
                "owner_id": owner.text().strip(),
                "comment": comment.text().strip(),
                "status": state.currentText(),
            }
            fid = quote(finding["finding_id"], safe="")
            self.run_task(
                lambda: client.call(f"/api/findings/{fid}/follow-up", "PATCH", payload),
                lambda _: (dialog.accept(), self.refresh()),
            )

        save_button = button("Guardar seguimiento", save)
        enabled = (
            bool(finding.get("finding_id"))
            and self.online
            and self.client is not None
            and self.snapshot["session"].get("role") in {"admin", "analyst"}
            and self.snapshot["session"].get("capabilities", {}).get("follow_up", False)
        )
        set_action(
            save_button,
            enabled,
            "El seguimiento requiere autorización y soporte del servicio remoto.",
            "Guarda el responsable, el comentario y el estado de seguimiento.",
        )
        for field in (owner, comment, state):
            field.setEnabled(enabled)
        layout.insertWidget(3, save_button)
        if not enabled:
            layout.insertWidget(
                4,
                label(
                    "El seguimiento requiere autorización y soporte del servicio remoto.",
                    "subtitle",
                    True,
                ),
            )
        dialog.exec()

    def import_report(self):
        if self.busy:
            return
        manifest, _ = QFileDialog.getOpenFileName(
            self, "Seleccionar manifest.json", "", "JSON (*.json)"
        )
        if not manifest:
            return
        report, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar report.json de la misma ejecución",
            str(Path(manifest).parent),
            "JSON (*.json)",
        )
        if not report:
            return
        try:
            result = load_pair(manifest, report)
        except (ValueError, OSError) as exc:
            self.show_error(exc)
            return
        self.reset_source()
        self.mode = "import"
        aid = result["run_id"]
        self.snapshot = {
            "session": {},
            "policies": [],
            "results": {aid: result},
            "audits": [
                {
                    "id": aid,
                    "run_id": aid,
                    "policy_name": "Reporte importado",
                    "policy_version": "No informada",
                    "status": result["status"],
                    "device": result["device"],
                    "started_at": result.get("timestamp"),
                    "finished_at": result.get("timestamp"),
                    "events": [],
                    "failure_reason": result.get("failure_reason", ""),
                }
            ],
        }
        self.render()
        self.navigation.setCurrentRow(0)

    def upload(self):
        if (
            not self.online
            or not self.client
            or self.snapshot["session"].get("role") not in {"admin", "analyst"}
        ):
            return
        dialog = UploadDialog(self.snapshot["session"], self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        metadata = {
            "name": dialog.name.text().strip(),
            "version_label": dialog.version.text().strip(),
            "scope": dialog.scope.text().strip(),
            "description": dialog.description.toPlainText().strip(),
            "device_id": dialog.device.currentData(),
        }
        # A stable key for the entire transaction, including completion. The server
        # must expire abandoned uploads and reconcile S3 events with this record.
        key = str(uuid.uuid4())
        client = self.client

        def operation():
            document = inspect_policy(dialog.path, dialog.max_bytes)
            data = document.pop("data")
            return client.upload({**metadata, **document}, data, key)

        def success(_):
            self.statusBar().showMessage(
                "Política cargada, sin analizar. Iniciá la auditoría con «Analizar» en Análisis."
            )
            self.refresh()

        def failure(exc):
            self.show_error(exc)
            self.statusBar().showMessage(
                "Verificá Políticas antes de volver a cargar: el documento pudo haberse guardado."
            )
            self.refresh()

        self.run_task(operation, success, failure)

    def start_analysis(self):
        """Inicia un análisis de una normativa ya cargada sobre el FortiGate elegido."""
        device, version = self.analyze_device.currentData(), self.analyze_policy.currentData()
        if not self.analyze_button.isEnabled() or not self.client or not device or not version:
            return
        client = self.client
        key = str(uuid.uuid4())
        self.run_task(
            lambda: client.call(
                "/api/audits", "POST", {"policy_version_id": version, "device_id": device}, key
            ),
            lambda _: self.refresh(),
        )

    def reaudit(self):
        index = selected_row(self.audit_table, self.snapshot["audits"])
        if not self.reaudit_button.isEnabled() or not self.client or index is None:
            return
        audit = self.snapshot["audits"][index]
        client = self.client
        key = str(uuid.uuid4())
        self.run_task(
            lambda: client.call(
                "/api/audits",
                "POST",
                {
                    "policy_version_id": audit["policy_version_id"],
                    "device_id": audit["device"]["id"],
                },
                key,
            ),
            lambda _: self.refresh(),
        )

    def export(self, fmt=None):
        """Descarga el informe del análisis mostrado; `fmt` deja ese formato preseleccionado."""
        if not (self.current and self.current.get("rows")) or self.busy or self.exporting:
            # Sin resultados o con otra operación en curso no hay nada que descargar:
            # el botón ya está deshabilitado y explica por qué; no se abre ningún diálogo.
            return
        order = [code for _name, code in EXPORT_FORMATS]
        if fmt in order:
            order.remove(fmt)
            order.insert(0, fmt)
        path, selected = QFileDialog.getSaveFileName(
            self,
            "Exportar reporte · archivo sensible",
            "pps-informe." + order[0],
            ";;".join(FILTER_LABELS[code] for code in order),
        )
        if not path:
            return
        path, fmt = export_target(path, selected)
        if (
            QMessageBox.question(
                self,
                "Guardar archivo sensible",
                "El reporte puede contener información institucional.\n"
                "Destino: " + path + "\n\n¿Guardar en este destino?",
            )
            != QMessageBox.StandardButton.Yes
        ):
            return
        result, client = self.current, self.client
        if fmt in REPORT_FORMATS:
            # El informe se compone en el equipo con el resultado ya cargado: funciona
            # sin conexión y con datos de demostración, y no pide nada al servicio.
            # Corre en el hilo de la interfaz (los objetos de Qt no se comparten con otro hilo):
            # se muestra el cursor de espera y el estado para que la ventana no parezca colgada.
            self.exporting = True
            self.update_permissions()
            self.statusBar().showMessage("Generando informe…")
            QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
            QApplication.processEvents()
            try:
                export_report(result, fmt, path)
            except ReportExportError as exc:
                self.statusBar().clearMessage()
                self.show_error(exc)
                return
            finally:
                QApplication.restoreOverrideCursor()
                self.exporting = False
                self.update_permissions()
            self.statusBar().showMessage("Informe exportado a " + path)
            return

        def write(data):
            try:
                Path(path).write_bytes(data)
                self.statusBar().showMessage("Reporte exportado a " + path)
            except OSError as exc:
                self.show_error(exc)

        if self.online and client and result.get("source") == "remote":
            aid = quote(result["audit_id"], safe="")
            self.run_task(
                lambda: client.call(f"/api/audits/{aid}/export?format={fmt}", raw=True), write
            )
        else:
            # Offline cache and imported reports are never silently exported as
            # newly authorized remote artifacts.
            copy = {
                **result,
                "export_note": "Vista local; permisos remotos no revalidados.",
                "source": "demo" if self.mode == "demo" else "local",
            }
            write(export_local(copy, fmt))

    def closeEvent(self, event):
        if any(worker.isRunning() for worker in self.workers):
            self.statusBar().showMessage(
                "Esperá a que termine la operación activa antes de cerrar."
            )
            event.ignore()
            return
        self.timer.stop()
        self.local_server_timer.stop()
        if self.local_server is not None:
            self.local_server.stop()
        event.accept()


def main():
    parser = argparse.ArgumentParser(description="PPS · consola de auditoría FortiGate")
    parser.add_argument("--demo", action="store_true", help="Abrir datos ficticios sin red")
    parser.add_argument(
        "--no-local-api",
        action="store_true",
        help="No iniciar ni conectar la API local al abrir la aplicación",
    )
    parser.add_argument("--smoke-test", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    app = QApplication(sys.argv[:1])
    app.setApplicationName("PPS Desktop")
    app.setOrganizationName("PPS")
    app.setFont(QFont("Segoe UI", 10))
    temporary = None
    preferences = None
    if args.smoke_test:
        import tempfile

        temporary = tempfile.TemporaryDirectory(prefix="pps-smoke-")
        preferences = QSettings(
            str(Path(temporary.name) / "settings.ini"), QSettings.Format.IniFormat
        )
    server = None
    if not (args.demo or args.smoke_test or args.no_local_api):
        data = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.AppLocalDataLocation)
        server = local_server.LocalApiProcess(log_path=Path(data) / "local-api.log")
        # Red de seguridad si la ventana no llega a cerrarse por el camino normal.
        atexit.register(server.stop)
    window = Window(
        demo_mode=args.demo or args.smoke_test, settings=preferences, local_server=server
    )
    window.show()
    if server is not None and window.mode == "empty":
        # Con una sesión institucional guardada no se cambia de fuente al abrir.
        QTimer.singleShot(0, window.connect_local)
    if args.smoke_test:
        assert window.current["counts"]["expected"] == 12
        assert window.coverage_bar.value() == 75
        assert not window.upload_button.isEnabled()
        QTimer.singleShot(300, app.quit)
    status = app.exec()
    if temporary:
        preferences.sync()
        temporary.cleanup()
    sys.exit(status)
