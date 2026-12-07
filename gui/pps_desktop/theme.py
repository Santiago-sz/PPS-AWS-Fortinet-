"""Tema de la aplicación: colores, espaciado y hoja de estilos en un solo lugar.

La paleta es la de la marca (azul marino y verde); acá solo se nombran los valores y
se agregan los neutros y estados que la interfaz necesita. Los widgets y la ventana
no llevan cadenas de estilo propias: piden constantes o propiedades a este módulo.
"""

from pathlib import Path
from string import Template

# Marca
NAVY = "#17324D"
INK = "#172b44"
TEXT = "#22334b"
PRIMARY = "#167965"
PRIMARY_HOVER = "#116553"
PRIMARY_PRESSED = "#0d5243"
ACCENT = "#00857D"
ON_PRIMARY = "#ffffff"

# Superficies y bordes
BACKGROUND = "#f3f5f9"
SURFACE = "#ffffff"
SIDEBAR = "#D8E2ED"
SIDEBAR_HOVER = "#c9d9e6"
NAV_ACTIVE = "#ffffff"
BORDER = "#dde4ee"
BORDER_STRONG = "#b9c5d4"
HOVER = "#eef3f8"
PRESSED = "#e1e9f2"
SELECTION = "#d7ece6"
FOCUS = "#268bcd"

# Texto secundario: 5.6:1 sobre el fondo (el valor anterior no llegaba a 4.5:1).
MUTED = "#566678"
DISABLED_TEXT = "#5d6b7d"
DISABLED_BACKGROUND = "#e8ecf2"

INFO_TEXT = "#315d86"
INFO_BACKGROUND = "#eaf2fb"
WARNING_TEXT = "#815812"
WARNING_BACKGROUND = "#fff4df"
WARNING_BORDER = "#ecd3a0"

# Colores de los gráficos (el donut); no se usan como color de texto.
COLORS = {
    "pass": "#147d68",
    "fail": "#c3414b",
    "indeterminate": "#b57916",
    "not_applicable": "#6e7d91",
    "not_evaluated": "#b6bfcd",
    "anomaly": "#8b52b7",
}

# Etiquetas de estado: (texto, fondo). El texto siempre dice el estado: nunca solo color.
PILLS = {
    "pass": ("#0f5c4b", "#d8efe8"),
    "fail": ("#9a2a33", "#f9dfe1"),
    "indeterminate": ("#7a4f06", "#fbeacb"),
    "neutral": ("#44556a", "#e5eaf1"),
    "info": ("#24527d", "#dcebf8"),
    "anomaly": ("#64378a", "#eee1f7"),
}

# Escala de espaciado (px) y radios.
SPACE_1 = 4
SPACE_2 = 8
SPACE_3 = 12
SPACE_4 = 16
SPACE_5 = 24
RADIUS = 8
RADIUS_CARD = 12
ROW_HEIGHT = 46

SIDEBAR_WIDTH = 200

# Flecha de los desplegables (la propia de Qt se ve recortada con bordes redondeados).
CHEVRON = (Path(__file__).parent / "assets" / "chevron-down.png").as_posix()

# Tamaños tipográficos relativos al tamaño base elegido en Configuración.
TITLE_STEP = 12
CARD_TITLE_STEP = 2
METRIC_STEP = 15


def _sizes(base):
    return {
        "base": base,
        "small": max(base - 1, 10),
        "eyebrow": max(base - 2, 9),
        "card": base + CARD_TITLE_STEP,
        "title": base + TITLE_STEP,
        "metric": base + METRIC_STEP,
    }


STYLESHEET = Template(
    """
* { font-family: 'Segoe UI'; font-size: ${base}px; color: ${TEXT}; }
QMainWindow, QDialog { background: ${BACKGROUND}; }
QWidget#page { background: ${BACKGROUND}; }
QLabel { background: transparent; }
QStatusBar { background: ${BACKGROUND}; color: ${MUTED}; }

QFrame#sidebar { background: ${SIDEBAR}; border: none; }
QFrame#sidebar QLabel { color: ${NAVY}; }
QListWidget#navigation { background: transparent; border: none; color: ${NAVY}; outline: 0; }
QListWidget#navigation::item { padding: 12px 12px; margin: 2px 0; border-radius: ${RADIUS}px;
    border-left: 4px solid transparent; color: ${NAVY}; }
QListWidget#navigation::item:hover { background: ${SIDEBAR_HOVER}; }
QListWidget#navigation::item:selected { color: ${NAVY}; background: ${NAV_ACTIVE};
    border-left: 4px solid ${ACCENT}; font-weight: 700; }
QListWidget#navigation:focus { border: none; }

QFrame#card { background: ${SURFACE}; border: 1px solid ${BORDER}; border-radius: ${RADIUS_CARD}px; }
QLabel#eyebrow { font-size: ${eyebrow}px; font-weight: 700; color: ${MUTED}; }
QLabel#title { font-size: ${title}px; font-weight: 700; color: ${INK}; }
QLabel#subtitle { color: ${MUTED}; }
QLabel#cardTitle { font-size: ${card}px; font-weight: 600; color: ${INK}; }
QLabel#metric { font-size: ${metric}px; font-weight: 700; color: ${INK}; }
QLabel#hint { color: ${MUTED}; font-size: ${small}px; }
QLabel#warning { background: ${WARNING_BACKGROUND}; border: 1px solid ${WARNING_BORDER};
    color: ${WARNING_TEXT}; padding: ${SPACE_3}px; border-radius: ${RADIUS}px; }
QLabel#notice { background: ${INFO_BACKGROUND}; color: ${INFO_TEXT}; padding: 10px ${SPACE_3}px;
    border-radius: ${RADIUS}px; }
QLabel#empty { color: ${MUTED}; background: transparent; padding: ${SPACE_5}px; }
QLabel[tone="pass"] { color: ${PILL_PASS_FG}; font-weight: 600; }
QLabel[tone="off"] { color: ${MUTED}; font-weight: 600; }

QPushButton { background: ${SURFACE}; color: ${NAVY}; border: 1px solid ${BORDER_STRONG};
    border-radius: ${RADIUS}px; padding: 8px 16px; font-weight: 600; min-height: 20px; }
QPushButton:hover { background: ${HOVER}; border-color: ${NAVY}; }
QPushButton:pressed { background: ${PRESSED}; }
QPushButton:focus { border: 2px solid ${FOCUS}; padding: 7px 15px; }
QPushButton:disabled { background: ${DISABLED_BACKGROUND}; color: ${DISABLED_TEXT};
    border-color: ${DISABLED_BACKGROUND}; }
QPushButton#primary { background: ${PRIMARY}; color: ${ON_PRIMARY}; border: 1px solid ${PRIMARY}; }
QPushButton#primary:hover { background: ${PRIMARY_HOVER}; border-color: ${PRIMARY_HOVER}; }
QPushButton#primary:pressed { background: ${PRIMARY_PRESSED}; border-color: ${PRIMARY_PRESSED}; }
QPushButton#primary:focus { border: 2px solid ${FOCUS}; padding: 7px 15px; }
QPushButton#primary:disabled { background: ${DISABLED_BACKGROUND}; color: ${DISABLED_TEXT};
    border-color: ${DISABLED_BACKGROUND}; }
QPushButton::menu-indicator { image: none; width: 0px; }

QLineEdit, QComboBox, QDateEdit, QSpinBox, QPlainTextEdit { background: ${SURFACE};
    border: 1px solid ${BORDER_STRONG}; padding: 7px 10px; border-radius: ${RADIUS}px;
    min-height: 20px; selection-background-color: ${SELECTION}; selection-color: ${INK}; }
QLineEdit:hover, QComboBox:hover, QDateEdit:hover, QSpinBox:hover, QPlainTextEdit:hover {
    border-color: ${NAVY}; }
QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QSpinBox:focus, QPlainTextEdit:focus {
    border: 2px solid ${FOCUS}; padding: 6px 9px; }
QLineEdit:disabled, QComboBox:disabled, QDateEdit:disabled, QSpinBox:disabled,
QPlainTextEdit:disabled { background: ${DISABLED_BACKGROUND}; color: ${DISABLED_TEXT};
    border-color: ${DISABLED_BACKGROUND}; }
QComboBox, QDateEdit { padding-right: 30px; }
QComboBox::drop-down, QDateEdit::drop-down { subcontrol-origin: padding;
    subcontrol-position: center right; width: 30px; border: none; }
QComboBox::down-arrow, QDateEdit::down-arrow { image: url(${CHEVRON}); width: 12px; height: 12px; }
QComboBox QAbstractItemView { background: ${SURFACE}; border: 1px solid ${BORDER_STRONG};
    selection-background-color: ${SELECTION}; selection-color: ${INK}; outline: 0; padding: 4px; }
QCheckBox { spacing: 8px; }
QCheckBox:focus { color: ${INK}; }

QMenu { background: ${SURFACE}; border: 1px solid ${BORDER_STRONG}; padding: 6px; }
QMenu::item { padding: 8px 28px 8px 14px; border-radius: 6px; color: ${TEXT}; }
QMenu::item:selected { background: ${SELECTION}; color: ${INK}; }

QTableWidget { background: ${SURFACE}; border: 2px solid transparent; border-radius: ${RADIUS}px;
    gridline-color: ${BORDER}; selection-background-color: ${SELECTION}; selection-color: ${INK};
    outline: 0; }
QTableWidget:focus { border: 2px solid ${FOCUS}; }
QTableWidget::item { padding: 6px ${SPACE_3}px; border-bottom: 1px solid ${BORDER}; }
QTableWidget::item:hover { background: ${HOVER}; }
QTableWidget::item:selected { background: ${SELECTION}; color: ${INK}; }
QHeaderView::section { background: ${SURFACE}; padding: 10px ${SPACE_3}px; border: none;
    border-bottom: 2px solid ${BORDER}; color: ${MUTED}; font-size: ${small}px; font-weight: 700; }
QTableCornerButton::section { background: ${SURFACE}; border: none; }

QScrollArea { border: none; background: transparent; }
QScrollBar:vertical { background: transparent; width: 12px; margin: 2px; }
QScrollBar::handle:vertical { background: ${BORDER_STRONG}; min-height: 30px; border-radius: 4px; }
QScrollBar::handle:vertical:hover { background: ${MUTED}; }
QScrollBar:horizontal { background: transparent; height: 12px; margin: 2px; }
QScrollBar::handle:horizontal { background: ${BORDER_STRONG}; min-width: 30px; border-radius: 4px; }
QScrollBar::handle:horizontal:hover { background: ${MUTED}; }
QScrollBar::add-line, QScrollBar::sub-line { width: 0px; height: 0px; }
QProgressBar { border: none; background: ${BORDER}; border-radius: 4px; height: 8px; }
QProgressBar::chunk { background: ${PRIMARY}; border-radius: 4px; }
QToolTip { background: ${NAVY}; color: ${ON_PRIMARY}; padding: 6px 8px; border: none; }
"""
)


def build_stylesheet(base_size=13):
    """Hoja de estilos de toda la aplicación para el tamaño de texto base elegido."""
    values = {name: value for name, value in globals().items() if name.isupper()}
    values.update(_sizes(int(base_size)))
    values["PILL_PASS_FG"] = PILLS["pass"][0]
    return STYLESHEET.substitute(values)
