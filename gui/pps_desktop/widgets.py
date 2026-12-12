from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter, QPen
from PySide6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QStyle,
    QStyledItemDelegate,
    QStyleOptionViewItem,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from . import theme
from .theme import COLORS

# Dato del ítem que indica el tono de la etiqueta de estado (ver `theme.PILLS`).
TONE_ROLE = Qt.ItemDataRole.UserRole + 1


def label(text, name=None, wrap=False):
    widget = QLabel(str(text))
    widget.setTextFormat(Qt.TextFormat.PlainText)
    widget.setWordWrap(wrap)
    if name:
        widget.setObjectName(name)
    return widget


def button(text, callback, primary=False):
    widget = QPushButton(text)
    widget.setAccessibleName(text.replace("&", ""))
    if primary:
        widget.setObjectName("primary")
    widget.clicked.connect(callback)
    return widget


def set_action(widget, enabled, reason, hint=""):
    """Habilita o deshabilita una acción y deja dicho por qué (o qué hace) en su ayuda.

    Cuando la precondición se cumple, la ayuda pasa a describir la acción: así el texto
    del motivo nunca queda pegado a un botón que ya funciona.
    """
    widget.setEnabled(enabled)
    text = hint if enabled else reason
    widget.setToolTip(text)
    widget.setStatusTip(text)
    widget.setAccessibleDescription(text)


def set_tone(widget, tone):
    """Fija la propiedad `tone` que usa la hoja de estilos y vuelve a aplicar el estilo."""
    widget.setProperty("tone", tone)
    widget.style().unpolish(widget)
    widget.style().polish(widget)


def card(title=None):
    frame = QFrame()
    frame.setObjectName("card")
    layout = QVBoxLayout(frame)
    layout.setContentsMargins(theme.SPACE_4 + 4, theme.SPACE_4, theme.SPACE_4 + 4, theme.SPACE_4)
    layout.setSpacing(theme.SPACE_3)
    if title:
        layout.addWidget(label(title, "cardTitle"))
    return frame, layout


def row(*widgets):
    """Fila horizontal; un elemento puede ser `(widget, estiramiento)`."""
    container = QWidget()
    layout = QHBoxLayout(container)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(theme.SPACE_3)
    for item in widgets:
        widget, stretch = item if isinstance(item, tuple) else (item, 0)
        layout.addWidget(widget, stretch)
    return container


class PillDelegate(QStyledItemDelegate):
    """Dibuja el texto de la celda como etiqueta redondeada según su tono."""

    def paint(self, painter, option, index):
        tone = index.data(TONE_ROLE)
        if not tone:
            super().paint(painter, option, index)
            return
        opt = QStyleOptionViewItem(option)
        self.initStyleOption(opt, index)
        text, opt.text = opt.text, ""
        style = opt.widget.style() if opt.widget else QApplication.style()
        style.drawControl(QStyle.ControlElement.CE_ItemViewItem, opt, painter, opt.widget)
        foreground, background = theme.PILLS.get(tone, theme.PILLS["neutral"])
        font = QFont(opt.font)
        font.setBold(True)
        metrics = QFontMetrics(font)
        area = opt.rect.adjusted(theme.SPACE_3, 0, -theme.SPACE_2, 0)
        padding = theme.SPACE_3
        elided = metrics.elidedText(text, Qt.TextElideMode.ElideRight, area.width() - 2 * padding)
        height = metrics.height() + theme.SPACE_2
        pill = QRectF(
            area.left(),
            area.center().y() - height / 2 + 0.5,
            metrics.horizontalAdvance(elided) + 2 * padding,
            height,
        )
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        border = QColor(foreground)
        border.setAlpha(90)
        painter.setPen(QPen(border, 1))
        painter.setBrush(QColor(background))
        painter.drawRoundedRect(pill, height / 2, height / 2)
        painter.setPen(QColor(foreground))
        painter.setFont(font)
        painter.drawText(pill, Qt.AlignmentFlag.AlignCenter, elided)
        painter.restore()


def fluid(minimum=70, weight=1):
    """Columna que reparte el ancho libre según su peso, sin bajar de `minimum` px."""
    return ("fluid", minimum, weight)


class StateTable(QTableWidget):
    """Tabla que, sin filas, muestra un mensaje que dice qué hacer a continuación."""

    def __init__(self, columns):
        super().__init__(0, columns)
        self._specs = []
        self._empty_text = ""
        self.empty_label = QLabel(self.viewport())
        self.empty_label.setObjectName("empty")
        self.empty_label.setWordWrap(True)
        self.empty_label.setTextFormat(Qt.TextFormat.PlainText)
        self.empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.empty_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.empty_label.hide()

    def set_empty_text(self, text):
        self._empty_text = text
        self.empty_label.setText(text)
        self.setAccessibleDescription(text if self.rowCount() == 0 else "")
        self.refresh_empty()

    def empty_text(self):
        return self._empty_text

    def refresh_empty(self):
        self.empty_label.setGeometry(self.viewport().rect())
        self.empty_label.setVisible(self.rowCount() == 0 and bool(self._empty_text))

    def set_widths(self, specs):
        """Ancho por columna: entero fijo o `fluid(...)`; las fluidas se recalculan al cambiar de tamaño."""
        self._specs = list(specs)
        for column, spec in enumerate(self._specs):
            if isinstance(spec, int):
                self.setColumnWidth(column, spec)
        self.apply_widths()

    def apply_widths(self):
        fluids = [(c, s) for c, s in enumerate(self._specs) if not isinstance(s, int)]
        if not fluids:
            return
        fixed = sum(s for s in self._specs if isinstance(s, int))
        free = max(self.viewport().width() - fixed, 0)
        weight = sum(spec[2] for _column, spec in fluids)
        for column, spec in fluids:
            self.setColumnWidth(column, max(spec[1], int(free * spec[2] / weight)))

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.apply_widths()
        self.refresh_empty()


def table(headers, widths=None, pills=(), name="", empty="", min_height=190):
    """Tabla de solo lectura. `widths`: por columna un entero (px) o `fluid(mínimo, peso)`."""
    widget = StateTable(len(headers))
    widget.setHorizontalHeaderLabels(headers)
    widget.setAlternatingRowColors(False)
    widget.setShowGrid(False)
    widget.setWordWrap(False)
    widget.setTextElideMode(Qt.TextElideMode.ElideRight)
    widget.verticalHeader().hide()
    widget.verticalHeader().setDefaultSectionSize(theme.ROW_HEIGHT)
    widget.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    widget.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    widget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    widget.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
    header = widget.horizontalHeader()
    header.setStretchLastSection(False)
    header.setMinimumSectionSize(70)
    header.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
    header.setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
    widget.set_widths(
        [fluid() if spec == "stretch" else spec for spec in widths or ["stretch"] * len(headers)]
    )
    if pills:
        delegate = PillDelegate(widget)
        widget._delegate = delegate
        for column in pills:
            widget.setItemDelegateForColumn(column, delegate)
    if name:
        widget.setAccessibleName(name)
    widget.setMinimumHeight(min_height)
    widget.set_empty_text(empty)
    return widget


def fill_table(widget, rows, tones=None):
    """Llena la tabla. `tones`: {columna: función(valor) -> tono} para las etiquetas."""
    tones = tones or {}
    widget.setSortingEnabled(False)
    widget.setRowCount(len(rows))
    for index, values in enumerate(rows):
        for col, value in enumerate(values):
            item = QTableWidgetItem(str(value))
            item.setData(Qt.ItemDataRole.UserRole, index)
            item.setToolTip(str(value))
            if col in tones:
                item.setData(TONE_ROLE, tones[col](value))
            widget.setItem(index, col, item)
    if hasattr(widget, "refresh_empty"):
        widget.refresh_empty()


class Donut(QWidget):
    def __init__(self):
        super().__init__()
        self.counts = {}
        self.text = "—"
        self.setMinimumSize(170, 170)
        self.setMaximumHeight(190)

    def set_data(self, counts, text):
        self.counts, self.text = counts, text
        self.setAccessibleName("Cumplimiento observado " + text)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        size = min(self.width(), self.height()) - 30
        rect = QRectF((self.width() - size) / 2, (self.height() - size) / 2, size, size)
        painter.setPen(QPen(QColor(theme.BORDER), 14))
        painter.drawEllipse(rect)
        total = sum(self.counts.get(status, 0) for status in COLORS)
        angle = 90 * 16
        for status, color in COLORS.items():
            span = round(self.counts.get(status, 0) / total * 360 * 16) if total else 0
            painter.setPen(QPen(QColor(color), 14))
            painter.drawArc(rect, angle, -span)
            angle -= span
        painter.setPen(QColor(theme.INK))
        font = painter.font()
        font.setPointSize(25)
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, self.text)
        painter.end()


def actions_row(*buttons, hint=""):
    """Pie de un panel: ayuda a la izquierda y las acciones alineadas a la derecha."""
    container = QWidget()
    layout = QHBoxLayout(container)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(theme.SPACE_3)
    layout.addWidget(label(hint, "hint", True), 1)
    for widget in buttons:
        layout.addWidget(widget, 0, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
    return container
