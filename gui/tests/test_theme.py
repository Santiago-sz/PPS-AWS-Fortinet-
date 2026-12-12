"""Contrato del tema: constantes con nombre y contraste legible (WCAG AA)."""

import pytest

from pps_desktop import theme


def luminance(color):
    channels = [int(color.lstrip("#")[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def ratio(foreground, background):
    light, dark = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


TEXT_PAIRS = {
    "texto sobre fondo": (theme.TEXT, theme.BACKGROUND),
    "texto sobre tarjeta": (theme.TEXT, theme.SURFACE),
    "texto secundario sobre fondo": (theme.MUTED, theme.BACKGROUND),
    "texto secundario sobre tarjeta": (theme.MUTED, theme.SURFACE),
    "boton primario": (theme.ON_PRIMARY, theme.PRIMARY),
    "boton primario al pasar": (theme.ON_PRIMARY, theme.PRIMARY_HOVER),
    "boton deshabilitado": (theme.DISABLED_TEXT, theme.DISABLED_BACKGROUND),
    "aviso informativo": (theme.INFO_TEXT, theme.INFO_BACKGROUND),
    "aviso de advertencia": (theme.WARNING_TEXT, theme.WARNING_BACKGROUND),
    "navegacion": (theme.NAVY, theme.SIDEBAR),
    "navegacion activa": (theme.NAVY, theme.NAV_ACTIVE),
    "fila seleccionada": (theme.TEXT, theme.SELECTION),
}


@pytest.mark.parametrize("name", sorted(TEXT_PAIRS))
def test_text_pairs_meet_wcag_aa(name):
    foreground, background = TEXT_PAIRS[name]
    assert ratio(foreground, background) >= 4.5, name


@pytest.mark.parametrize("tone", sorted(theme.PILLS))
def test_status_pills_are_readable(tone):
    foreground, background = theme.PILLS[tone]
    assert ratio(foreground, background) >= 4.5, tone


def test_brand_palette_is_kept():
    assert theme.NAVY.lower() == "#17324d"
    assert theme.PRIMARY.lower() == "#167965"
    assert theme.SIDEBAR.lower() == "#d8e2ed"


def test_spacing_scale_is_ordered():
    scale = [theme.SPACE_1, theme.SPACE_2, theme.SPACE_3, theme.SPACE_4, theme.SPACE_5]
    assert scale == sorted(scale) and len(set(scale)) == len(scale)


def test_stylesheet_follows_the_chosen_font_size():
    assert "font-size: 15px" in theme.build_stylesheet(15)
    assert "font-size: 11px" in theme.build_stylesheet(11)


def test_stylesheet_styles_every_interactive_state():
    sheet = theme.build_stylesheet(13)
    for state in (":hover", ":pressed", ":focus", ":disabled"):
        assert "QPushButton" in sheet and state in sheet
    assert "QPushButton#primary" in sheet and "QMenu" in sheet
