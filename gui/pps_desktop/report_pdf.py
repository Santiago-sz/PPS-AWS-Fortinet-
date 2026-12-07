"""Generador del informe en PDF (Qt) a partir de `ReportModel`.

El documento se arma como HTML de Qt (`QTextDocument`) y se pagina a mano para
poder dibujar encabezado y pie en las páginas de cuerpo y calcular el índice:
los números de página del índice salen del propio diseño paginado y se
verifican repitiendo el diseño con esos números hasta que coinciden. Si no
convergen, el índice se imprime sin números antes que con números erróneos.
"""

from html import escape
import math
from pathlib import Path

from PySide6.QtCore import QMarginsF, QRectF, QSizeF, Qt, QUrl
from PySide6.QtGui import (
    QFont,
    QFontDatabase,
    QGuiApplication,
    QImage,
    QPageLayout,
    QPageSize,
    QPainter,
    QPdfWriter,
    QTextCursor,
    QTextDocument,
    QTextFormat,
    QTextFrame,
    QTextOption,
)

from .report_model import (
    NO_CLAUSE_TEXT,
    NO_REFERENCES_TEXT,
    NORMATIVE_TITLE,
    NOT_AVAILABLE,
    SECTION_BIBLIOGRAPHY,
    SECTION_FINDINGS,
    SECTION_INDETERMINATE,
    SECTION_SUMMARY,
    SUBSECTION_AUDITED,
    SUBSECTION_NOTES,
    STATUS_TEXT_COLORS,
    TECHNICAL_TITLE,
    toc_entries,
)
from .widgets import COLORS

DPI = 300
NAVY, TEAL, MUTED, PANEL = "#17324D", "#00857D", "#5B6B7F", "#F3F5F9"
LINE = "#D5DEEA"
TINTS = {
    "pass": "#E3F2EE",
    "fail": "#F9E6E7",
    "indeterminate": "#FBF0DC",
    "not_applicable": "#ECEFF3",
    "not_evaluated": "#ECEFF3",
    "anomaly": "#F0E8F6",
}
MARGIN_CM = {"left": 2.2, "right": 2.2, "top": 2.4, "bottom": 2.2}
SANS = ["Segoe UI", "Calibri", "Arial", "DejaVu Sans"]
MONO = "Consolas, 'Courier New', monospace"
MAX_PASSES = 6


def _cm(value):
    return value * DPI / 2.54


def _px(value):
    """Píxeles lógicos del HTML (96 ppp): Qt los escala al dispositivo de diseño."""
    return round(value)


def _esc(value):
    return escape(str(value), quote=True)


def _multiline(value):
    return _esc(value).replace("\n", "<br>")


def _mono(value):
    """Bloque monoespaciado: conserva espacios y saltos y deja envolver líneas largas."""
    return (
        f'<p style="white-space:pre-wrap; font-family:{MONO}; font-size:8.5pt; margin:0">'
        f"{_esc(value)}</p>"
    )


def _table_open(columns=None, header_bg=None):
    return (
        f'<table width="100%" border="1" cellspacing="0" cellpadding="{_px(5)}" '
        f'style="border-color:{LINE}">'
    )


def _kv_row(label, content_html, bg=None):
    background = f' bgcolor="{bg}"' if bg else ""
    return (
        f'<tr><td width="27%" bgcolor="{PANEL}"><b style="color:{NAVY}">{_esc(label)}</b></td>'
        f"<td{background}>{content_html}</td></tr>"
    )


def _title_row(text, status_html="", colspan=2):
    return (
        f'<thead><tr><th colspan={colspan} bgcolor="{NAVY}" align=left>'
        f'<span style="color:#FFFFFF; font-size:11pt">{_esc(text)}</span>{status_html}'
        "</th></tr></thead>"
    )


def _status_span(status, label):
    color = STATUS_TEXT_COLORS.get(status) or COLORS.get(status, MUTED)
    return f'<b style="color:{color}">{_esc(label)}</b>'


def _finding_html(model, finding):
    color = COLORS.get(finding.status, MUTED)
    rows = [
        _title_row(f"{finding.check_id} · {finding.title}"),
        _kv_row(
            "Estado", _status_span(finding.status, finding.status_label), TINTS.get(finding.status)
        ),
        _kv_row("Criterio", _multiline(finding.intent)),
        _kv_row("Evidencia", _mono(finding.evidence), "#FAFBFD"),
    ]
    clause = finding.clause
    if clause is None:
        clause_html = f'<i style="color:{MUTED}">{_esc(NO_CLAUSE_TEXT)}</i>'
    else:
        clause_html = (
            f"Sección: {_esc(clause.heading_path)}<br>Página: {_esc(clause.page)}<br>"
            f"<i>«{_esc(clause.quote)}»</i>"
        )
    rows.append(_kv_row("Cláusula de la política", clause_html))
    rows.append(
        _kv_row("Endpoints consultados", _esc(", ".join(finding.endpoints) or NOT_AVAILABLE))
    )
    remediation = finding.remediation
    if remediation:
        parts = [f'<b style="color:{TEAL}">Remediación propuesta</b>']
        if remediation.summary:
            parts.append(f"<p style='margin:2px 0'>{_multiline(remediation.summary)}</p>")
        steps = "".join(
            f"<p style='margin:1px 0 1px 12px'>{n}. {_multiline(step)}</p>"
            for n, step in enumerate(remediation.steps, 1)
        )
        parts.append(steps)
        if remediation.cli:
            parts.append(
                f'<p style="margin:6px 0 2px 0"><b style="color:{NAVY}">CLI de FortiGate (no ejecutada)</b></p>'
            )
            parts.append(
                f'<table width="100%" cellpadding="{_px(5)}"><tr><td bgcolor="{PANEL}">{_mono(remediation.cli)}</td></tr></table>'
            )
        parts.append(
            f'<p style="margin:6px 0 0 0; color:#815812"><i>{_esc(model.disclaimer)}</i></p>'
        )
        rows.append(f'<tr><td colspan=2 bgcolor="#FFFFFF">{"".join(parts)}</td></tr>')
    del color
    return _table_open() + "".join(rows) + "</table><p style='margin:0'>&nbsp;</p>"


def _summary_html(model):
    summary = model.summary
    rows = "".join(
        f'<tr><td bgcolor="{TINTS.get(item.key, PANEL)}">{_status_span(item.key, item.label)}</td>'
        f"<td align=right><b>{item.count}</b></td></tr>"
        for item in summary.status_rows
    )
    table = (
        _table_open()
        + f'<thead><tr><th align=left bgcolor="{NAVY}"><span style="color:#FFFFFF">Estado</span></th>'
        + f'<th align=right bgcolor="{NAVY}"><span style="color:#FFFFFF">Controles</span></th></tr></thead>'
        + rows
        + "</table>"
    )
    metrics = [
        ("Controles esperados", summary.expected),
        ("Controles evaluados", summary.evaluated),
        ("Cobertura", summary.coverage_text),
        ("Cumplimiento (sobre controles aplicables)", summary.compliance_text),
    ]
    metrics_html = (
        _table_open()
        + "".join(
            f'<tr><td width="60%" bgcolor="{PANEL}"><b style="color:{NAVY}">{_esc(k)}</b></td><td>{_esc(v)}</td></tr>'
            for k, v in metrics
        )
        + "</table>"
    )
    box_color, box_bg = ("#815812", "#FBF0DC") if summary.partial else ("#147D68", "#E3F2EE")
    lines = [f'<b style="color:{box_color}">{_esc(summary.partial_text)}</b>']
    if summary.failure_reason:
        lines.append("Motivo informado: " + _esc(summary.failure_reason))
    lines += ["Anomalía: " + _esc(a) for a in summary.anomalies]
    box = (
        f'<table width="100%" cellpadding="{_px(7)}"><tr><td bgcolor="{box_bg}">'
        + "<br>".join(lines)
        + "</td></tr></table>"
    )
    if summary.notes:
        notes = "".join(
            f"<p style='margin:2px 0 2px 12px'>• {_multiline(n)}</p>" for n in summary.notes
        )
    else:
        notes = "<p>El reporte no incluye notas.</p>"
    return (
        f'<h1 style="page-break-before:always">{SECTION_SUMMARY}</h1>'
        + table
        + "<p style='margin:0'>&nbsp;</p>"
        + metrics_html
        + "<p style='margin:0'>&nbsp;</p>"
        + box
        + f"<h2>{SUBSECTION_NOTES}</h2>"
        + notes
    )


def _findings_html(model):
    out = [f'<h1 style="page-break-before:always">{SECTION_FINDINGS}</h1>']
    if not model.groups:
        out.append("<p>No hay hallazgos registrados en esta auditoría.</p>")
    for group in model.groups:
        out.append(f"<h2>{_esc(group.name)}</h2>")
        out.extend(_finding_html(model, finding) for finding in group.findings)
    return "".join(out)


def _indeterminate_html(model):
    out = [f'<h1 style="page-break-before:always">{SECTION_INDETERMINATE}</h1>']
    if not model.indeterminate:
        out.append("<p>No hay controles indeterminados en esta auditoría.</p>")
        return "".join(out)
    out.append(
        "<p>Un control queda indeterminado cuando no hay datos suficientes para decidir su "
        "resultado. Se detalla el motivo y los datos que faltaron; nunca se infieren valores.</p>"
    )
    for item in model.indeterminate:
        rows = (
            _title_row(f"{item.check_id} · {item.title}")
            + _kv_row("Motivo", _multiline(item.reason))
            + _kv_row("Estado informado por el script", _esc(item.reported_status_label))
            + _kv_row("Datos no disponibles", _multiline("\n".join(item.gaps) or NOT_AVAILABLE))
        )
        out.append(_table_open() + rows + "</table><p style='margin:0'>&nbsp;</p>")
    return "".join(out)


def _bibliography_html(model):
    bib = model.bibliography
    out = [
        f'<h1 style="page-break-before:always">{SECTION_BIBLIOGRAPHY}</h1>',
        "<p>Se listan los nombres de archivo de los documentos utilizados en la auditoría. "
        "No se agregan títulos, autores ni direcciones que el sistema no registre.</p>",
        f"<h2>{SUBSECTION_AUDITED}</h2><p>{_esc(bib.policy_file)}</p>",
    ]
    if bib.empty:
        out.append(f"<p>{_esc(NO_REFERENCES_TEXT)}</p>")
        return "".join(out)
    for title, items in ((NORMATIVE_TITLE, bib.normative), (TECHNICAL_TITLE, bib.technical)):
        out.append(f"<h2>{_esc(title)}</h2>")
        if not items:
            out.append("<p>Ninguno en esta auditoría.</p>")
            continue
        rows = "".join(
            f"<tr><td>{_esc(i.file)}</td><td>{_esc(', '.join(i.controls))}</td></tr>" for i in items
        )
        out.append(
            _table_open()
            + f'<thead><tr><th align=left bgcolor="{NAVY}" width="60%"><span style="color:#FFFFFF">Documento</span></th>'
            + f'<th align=left bgcolor="{NAVY}"><span style="color:#FFFFFF">Controles que lo citan</span></th></tr></thead>'
            + rows
            + "</table><p style='margin:0'>&nbsp;</p>"
        )
    return "".join(out)


def _cover_html(model, logo_width_px):
    logo = f'<p><img src="logo" width={logo_width_px}></p>' if model.logo_path else ""
    fields = dict((f.label, f.value) for f in model.cover)
    rows = "".join(_kv_row(f.label, _esc(f.value)) for f in model.cover)
    return (
        logo + f'<p style="margin-top:{_px(70)}px; margin-bottom:0"><span style="font-size:26pt; '
        f'font-weight:bold; color:{NAVY}">{_esc(model.title)}</span></p>'
        + f'<p style="margin-top:{_px(6)}px"><span style="font-size:15pt; color:{TEAL}">'
        f"{_esc(fields.get('Política auditada', NOT_AVAILABLE))}</span></p>"
        + "<p style='margin:0'>&nbsp;</p>"
        + _table_open()
        + rows
        + "</table>"
        + f'<p style="margin-top:{_px(18)}px; color:{MUTED}"><i>Informe generado por PostureGuard a '
        "partir de una auditoría de solo lectura. Contiene información institucional: "
        "trátelo como confidencial.</i></p>"
    )


def _toc_html(model, pages):
    """`pages` es una lista paralela a `toc_entries` o None para omitir los números."""
    rows = []
    for index, (level, text) in enumerate(toc_entries(model)):
        indent = "&nbsp;" * 6 if level == 2 else ""
        weight = "bold" if level == 1 else "normal"
        color = NAVY if level == 1 else "#22334B"
        number = f"<b>{pages[index]}</b>" if pages else ""
        top = f' style="padding-top:{_px(6)}px"' if level == 1 else ""
        rows.append(
            f"<tr><td{top}>{indent}<span style='font-weight:{weight}; color:{color}'>{_esc(text)}</span></td>"
            f"<td align=right width=8%{top}>{number}</td></tr>"
        )
    note = (
        ""
        if pages
        else f'<p style="color:{MUTED}"><i>No se pudieron calcular los números de página.</i></p>'
    )
    return (
        f'<p style="page-break-before:always; margin:0 0 {_px(10)}px 0"><span style="font-size:20pt; '
        f'font-weight:bold; color:{NAVY}">Contenido</span></p>'
        + f'<table width="100%" border="0" cellspacing="0" cellpadding="{_px(3)}">'
        + "".join(rows)
        + "</table>"
        + note
    )


def _stylesheet():
    return (
        f"h1 {{ font-size: 20pt; font-weight: bold; color: {NAVY}; margin-top: 0; margin-bottom: {_px(12)}px; }}"
        f"h2 {{ font-size: 14.5pt; font-weight: bold; color: {TEAL}; margin-top: {_px(14)}px; margin-bottom: {_px(6)}px; }}"
        "p { margin-top: 0; margin-bottom: 6px; }"
    )


def _build_document(model, writer, pages):
    doc = QTextDocument()
    doc.documentLayout().setPaintDevice(writer)
    font = QFont()
    font.setFamilies(SANS)
    font.setPointSizeF(10)
    doc.setDefaultFont(font)
    option = QTextOption()
    option.setWrapMode(QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
    doc.setDefaultTextOption(option)
    doc.setDocumentMargin(0)
    doc.setDefaultStyleSheet(_stylesheet())
    content_w = _cm(21.0 - MARGIN_CM["left"] - MARGIN_CM["right"])
    content_h = _cm(29.7 - MARGIN_CM["top"] - MARGIN_CM["bottom"])
    doc.setPageSize(QSizeF(content_w, content_h))
    logo_width = round(6.2 / 2.54 * 96)
    if model.logo_path:
        doc.addResource(
            QTextDocument.ResourceType.ImageResource, QUrl("logo"), QImage(str(model.logo_path))
        )
    html = (
        "<html><body>"
        + _cover_html(model, logo_width)
        + _toc_html(model, pages)
        + _summary_html(model)
        + _findings_html(model)
        + _indeterminate_html(model)
        + _bibliography_html(model)
        + "</body></html>"
    )
    doc.setHtml(html)
    # setHtml reemplaza el tamaño de página en algunas versiones: se vuelve a fijar.
    doc.setPageSize(QSizeF(content_w, content_h))
    return doc, content_h


def _page_of(layout, top, page_h):
    return int(math.floor((top + 1) / page_h)) + 1


def _top_level_items(doc):
    """Bloques y tablas del primer nivel, en orden: `(posición, es_tabla, objeto)`."""
    items = []
    for frame in doc.rootFrame().childFrames():
        items.append((frame.firstPosition(), True, frame))
    block = doc.begin()
    while block.isValid():
        cursor = QTextCursor(block)
        if cursor.currentTable() is None:
            items.append((block.position(), False, block))
        block = block.next()
    return sorted(items, key=lambda item: (item[0], not item[1]))


def _keep_tables_together(doc, page_h):
    """Evita que una tabla que cabe en una página quede partida entre dos.

    Con un solo diseño del documento se simula en orden cuánto se corre todo lo que
    sigue a cada salto que hace falta, y recién entonces se aplican los saltos (antes
    del título que precede a la tabla, si lo hay). Reemplaza a un bucle que
    recomponía el documento entero después de cada salto: ese costo crecía con el
    cuadrado de la cantidad de controles. La simulación solo decide dónde cortar; los
    números de página del índice salen siempre del diseño final real.
    """
    layout = doc.documentLayout()
    shift = 0.0  # lo que se corrió el contenido por los saltos agregados hasta acá
    prev_bottom = 0.0
    previous = None
    breaks = []
    for _position, is_table, item in _top_level_items(doc):
        if is_table:
            rect = layout.frameBoundingRect(item)
            top, bottom = rect.top(), rect.bottom()
            anchor = top
            target = item
            if previous is not None and previous.blockFormat().headingLevel() > 0:
                anchor = layout.blockBoundingRect(previous).top()
                target = previous
            moved = anchor + shift
            start = _page_of(layout, top + shift, page_h)
            end = _page_of(layout, bottom + shift - 1, page_h)
            if start != end and rect.height() < page_h * 0.92:
                # Corre desde el título (o la tabla) hasta el inicio de la página siguiente.
                shift += (math.floor((top + shift + 1) / page_h) + 1) * page_h - (top + shift)
                shift += top - anchor if target is not item else 0
                breaks.append(target)
            del moved
            prev_bottom = max(prev_bottom, bottom)
            previous = None
            continue
        block = item
        rect = layout.blockBoundingRect(block)
        forced = (
            block.blockFormat().pageBreakPolicy() & QTextFormat.PageBreakFlag.PageBreak_AlwaysBefore
        )
        if forced:
            end = prev_bottom + shift
            shift = max(0.0, math.ceil(end / page_h) * page_h - rect.top())
        prev_bottom = max(prev_bottom, rect.bottom())
        previous = block
    # Todos los saltos dentro de una sola edición: cada cambio suelto recompone el documento.
    edit = QTextCursor(doc)
    edit.beginEditBlock()
    for target in breaks:
        if isinstance(target, QTextFrame):
            cursor = QTextCursor(doc)
            cursor.setPosition(target.firstPosition())
            table = cursor.currentTable()
            fmt = table.format()
            fmt.setPageBreakPolicy(QTextFormat.PageBreakFlag.PageBreak_AlwaysBefore)
            table.setFormat(fmt)
        else:
            cursor = QTextCursor(target)
            fmt = target.blockFormat()
            fmt.setPageBreakPolicy(QTextFormat.PageBreakFlag.PageBreak_AlwaysBefore)
            cursor.setBlockFormat(fmt)
    edit.endEditBlock()


def _heading_pages(doc, page_h):
    layout = doc.documentLayout()
    found = []
    block = doc.begin()
    while block.isValid():
        level = block.blockFormat().headingLevel()
        if level:
            top = layout.blockBoundingRect(block).top()
            found.append((level, block.text().strip(), _page_of(layout, top, page_h)))
        block = block.next()
    return found


def _layout(model, writer, pages):
    doc, page_h = _build_document(model, writer, pages)
    _keep_tables_together(doc, page_h)
    return doc, page_h, _heading_pages(doc, page_h)


def _paginate_with_toc(model, writer):
    """Devuelve el documento final y si los números del índice están verificados."""
    expected = [(level, text) for level, text in toc_entries(model)]
    pages = None
    doc, page_h, found = _layout(model, writer, pages)
    for _ in range(MAX_PASSES):
        if [(lvl, txt) for lvl, txt, _ in found] != expected:
            return doc, page_h, False
        computed = [page for _, _, page in found]
        if pages == computed:
            return doc, page_h, True
        pages = computed
        doc, page_h, found = _layout(model, writer, pages)
    # No convergió: sin números antes que con números erróneos.
    doc, page_h, _ = _layout(model, writer, None)
    return doc, page_h, False


def _draw_chrome(painter, writer, model, number, total):
    width, height = writer.width(), writer.height()
    left, right = _cm(MARGIN_CM["left"]), width - _cm(MARGIN_CM["right"])
    small = QFont()
    small.setFamilies(SANS)
    small.setPointSizeF(8.5)
    painter.setFont(small)
    painter.setPen(QColorFor(MUTED))
    y_head = _cm(1.55)
    painter.drawText(
        QRectF(left, y_head - _cm(0.6), right - left, _cm(0.6)),
        int(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignBottom),
        "PostureGuard · " + model.title,
    )
    painter.setPen(QColorFor(LINE))
    painter.drawLine(int(left), int(y_head + _cm(0.12)), int(right), int(y_head + _cm(0.12)))
    painter.setPen(QColorFor(MUTED))
    painter.drawText(
        QRectF(left, height - _cm(1.7), right - left, _cm(0.6)),
        int(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter),
        f"Página {number} de {total}",
    )


def QColorFor(hex_color):  # noqa: N802 - pequeño ayudante local
    from PySide6.QtGui import QColor

    return QColor(hex_color)


def write_pdf(model, path):
    """Escribe el informe en `path`. Lanza ante cualquier error."""
    if QGuiApplication.instance() is None:
        raise RuntimeError("Qt no está inicializado")
    if not QFontDatabase.families():
        raise RuntimeError("Qt no encontró ninguna fuente instalada")
    writer = QPdfWriter(str(Path(path)))
    writer.setResolution(DPI)
    writer.setPageSize(QPageSize(QPageSize.PageSizeId.A4))
    writer.setPageMargins(QMarginsF(0, 0, 0, 0), QPageLayout.Unit.Millimeter)
    writer.setTitle(model.title)
    writer.setCreator("PostureGuard")
    doc, page_h, _verified = _paginate_with_toc(model, writer)
    total = max(doc.documentLayout().pageCount(), 1)
    content_w = _cm(21.0 - MARGIN_CM["left"] - MARGIN_CM["right"])
    painter = QPainter(writer)
    if not painter.isActive():
        raise RuntimeError("No se pudo abrir el archivo PDF")
    try:
        for index in range(total):
            if index:
                writer.newPage()
            painter.save()
            painter.translate(_cm(MARGIN_CM["left"]), _cm(MARGIN_CM["top"]) - index * page_h)
            # Un renglón menos que la página: un bloque que empieza justo en el borde
            # (por ejemplo un título tras un salto) no debe dibujarse, ni invisible, en la anterior.
            clip = QRectF(0, index * page_h, content_w, page_h - 2)
            painter.setClipRect(clip)
            doc.drawContents(painter, clip)
            painter.restore()
            if index:  # la portada no lleva encabezado ni pie
                _draw_chrome(painter, writer, model, index + 1, total)
    finally:
        painter.end()
