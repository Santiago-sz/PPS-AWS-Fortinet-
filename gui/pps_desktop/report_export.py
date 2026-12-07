"""Exportación del informe a Word y PDF con escritura atómica.

El archivo se genera primero en un temporal junto al destino y solo reemplaza
al destino cuando terminó bien: un fallo nunca deja un archivo a medias que
parezca válido, ni pisa un informe anterior.
"""

import os
from pathlib import Path
import tempfile

from .report_docx import write_docx
from .report_model import build_report_model
from .report_pdf import write_pdf

FORMATS = ("docx", "pdf")


class ReportExportError(Exception):
    """Error presentable al usuario."""


def export_report(result, fmt, path, generated_at=None, version=None):
    """Genera el informe en `path`. Distingue el fallo al componerlo del fallo al guardarlo."""
    if fmt not in FORMATS:
        raise ReportExportError(f"Formato de informe no soportado: {fmt}")
    target = Path(path)
    temp = None
    try:
        try:
            handle, name = tempfile.mkstemp(
                prefix=".informe-", suffix="." + fmt, dir=str(target.parent)
            )
            os.close(handle)
            temp = Path(name)
        except OSError as exc:
            raise ReportExportError(_destination_message(exc)) from exc
        try:
            model = build_report_model(result, generated_at=generated_at, version=version)
            (write_docx if fmt == "docx" else write_pdf)(model, temp)
            if not temp.is_file() or temp.stat().st_size == 0:
                raise RuntimeError("el generador no produjo contenido")
        except Exception as exc:
            raise ReportExportError(
                f"No se pudo generar el informe ({type(exc).__name__}). "
                "No se escribió ningún archivo; los datos de la auditoría no se modificaron."
            ) from exc
        try:
            os.replace(temp, target)
            temp = None
        except OSError as exc:
            raise ReportExportError(_destination_message(exc)) from exc
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def _destination_message(exc):
    return (
        "No se pudo guardar el archivo en el destino elegido "
        f"({type(exc).__name__}). Verificá que la carpeta exista, que tengas permiso de "
        "escritura y que el archivo no esté abierto en otro programa."
    )
