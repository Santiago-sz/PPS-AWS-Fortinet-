import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
if os.path.isdir("C:/Windows/Fonts"):
    os.environ.setdefault("QT_QPA_FONTDIR", "C:/Windows/Fonts")

from PySide6.QtWidgets import QApplication
import pytest


@pytest.fixture(scope="session", autouse=True)
def qt_application():
    """Qt necesita una aplicación para medir fuentes, también en los tests sin interfaz."""
    return QApplication.instance() or QApplication([])
