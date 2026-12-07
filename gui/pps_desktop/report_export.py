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
    if fmt not in FORMATS:
        raise ReportExportError(f"Formato de informe no soportado: {fmt}")
    target = Path(path)
    temp = None
    try:
        model = build_report_model(result, generated_at=generated_at, version=version)
        handle, name = tempfile.mkstemp(
            prefix=".informe-", suffix="." + fmt, dir=str(target.parent)
        )
        os.close(handle)
        temp = Path(name)
        (write_docx if fmt == "docx" else write_pdf)(model, temp)
        if not temp.is_file() or temp.stat().st_size == 0:
            raise ReportExportError("el generador no produjo contenido")
        os.replace(temp, target)
        temp = None
    except ReportExportError as exc:
        raise ReportExportError(f"No se pudo generar el informe: {exc}") from exc
    except Exception as exc:
        raise ReportExportError(
            f"No se pudo generar el informe ({type(exc).__name__}). "
            "No se escribió ningún archivo nuevo; verificá el destino y volvé a intentarlo."
        ) from exc
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)
