"""Generador del informe en Word (.docx) a partir de `ReportModel`.

Usa python-docx. El índice es un campo TOC real sobre los estilos de título
(Título 1 y 2), con las entradas precargadas para que se lea antes de que Word
lo actualice; los números de página los calcula Word al actualizar el campo.
"""

from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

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

NAVY = "17324D"
TEAL = "00857D"
MUTED = "5B6B7F"
PANEL = "F3F5F9"
HEADER_FILL = NAVY
FONT = "Calibri"
MONO = "Consolas"
CONTENT_WIDTH_CM = 16.6
TINTS = {
    "pass": "E3F2EE",
    "fail": "F9E6E7",
    "indeterminate": "FBF0DC",
    "not_applicable": "ECEFF3",
    "not_evaluated": "ECEFF3",
    "anomaly": "F0E8F6",
}


def _rgb(hex_color):
    return RGBColor.from_string(hex_color.lstrip("#").upper())


def _status_color(status):
    return (STATUS_TEXT_COLORS.get(status) or COLORS.get(status, MUTED)).lstrip("#").upper()


def _set_font(style_or_run, name, size=None, bold=None, color=None, italic=None):
    font = style_or_run.font
    font.name = name
    if size:
        font.size = Pt(size)
    if bold is not None:
        font.bold = bold
    if italic is not None:
        font.italic = italic
    if color:
        font.color.rgb = _rgb(color)
    element = style_or_run.element if hasattr(style_or_run, "element") else style_or_run._element
    rpr = element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.insert(0, fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(attr), name)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        fonts.attrib.pop(qn(attr), None)


def _shade(cell_or_par, fill):
    element = (
        cell_or_par._tc.get_or_add_tcPr()
        if hasattr(cell_or_par, "_tc")
        else (cell_or_par._p.get_or_add_pPr())
    )
    shading = OxmlElement("w:shd")
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:color"), "auto")
    shading.set(qn("w:fill"), fill)
    element.append(shading)


def _borders(
    element_pr, color="D5DEEA", sides=("top", "left", "bottom", "right"), size=4, tag="w:tblBorders"
):
    borders = OxmlElement(tag)
    for side in sides:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), str(size))
        node.set(qn("w:space"), "0")
        node.set(qn("w:color"), color)
        borders.append(node)
    element_pr.append(borders)


def _paragraph_border(paragraph, side, color, size=8, space=2):
    ppr = (
        paragraph._p.get_or_add_pPr()
        if hasattr(paragraph, "_p")
        else paragraph.element.get_or_add_pPr()
    )
    borders = OxmlElement("w:pBdr")
    node = OxmlElement(f"w:{side}")
    node.set(qn("w:val"), "single")
    node.set(qn("w:sz"), str(size))
    node.set(qn("w:space"), str(space))
    node.set(qn("w:color"), color)
    borders.append(node)
    ppr.append(borders)


def _field(paragraph, instruction, placeholder="1", size=9, color=MUTED):
    """Campo complejo (PAGE, NUMPAGES) con un valor de reserva."""

    def run(kind=None, text=None, instr=None):
        r = paragraph.add_run()
        _set_font(r, FONT, size, color=color)
        if kind:
            node = OxmlElement("w:fldChar")
            node.set(qn("w:fldCharType"), kind)
            r._r.append(node)
        if instr:
            node = OxmlElement("w:instrText")
            node.set(qn("xml:space"), "preserve")
            node.text = instr
            r._r.append(node)
        if text:
            r.text = text
        return r

    run("begin")
    run(instr=f" {instruction} ")
    run("separate")
    run(text=placeholder)
    run("end")


def _setup_styles(doc):
    styles = doc.styles
    normal = styles["Normal"]
    _set_font(normal, FONT, 10.5, color="22334B")
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.12

    h1 = styles["Heading 1"]
    _set_font(h1, FONT, 20, True, NAVY)
    h1.paragraph_format.page_break_before = True
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(14)
    h1.paragraph_format.keep_with_next = True
    _paragraph_border(h1, "bottom", TEAL, 12, 4)
    h2 = styles["Heading 2"]
    _set_font(h2, FONT, 14.5, True, TEAL)
    h2.paragraph_format.space_before = Pt(16)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.keep_with_next = True
    h3 = styles["Heading 3"]
    _set_font(h3, FONT, 12, True, NAVY)
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(4)
    h3.paragraph_format.keep_with_next = True

    title = styles["Title"]
    _set_font(title, FONT, 28, True, NAVY)
    title.paragraph_format.space_after = Pt(6)
    # Quita el borde inferior del estilo Title de la plantilla.
    ppr = title.element.get_or_add_pPr()
    for border in ppr.findall(qn("w:pBdr")):
        ppr.remove(border)
    subtitle = styles["Subtitle"]
    _set_font(subtitle, FONT, 15, False, TEAL, italic=False)

    contents = styles.add_style("Contents Title", WD_STYLE_TYPE.PARAGRAPH)
    contents.base_style = normal
    _set_font(contents, FONT, 20, True, NAVY)
    contents.paragraph_format.space_after = Pt(14)
    _paragraph_border(contents, "bottom", TEAL, 12, 4)
    for level, indent, bold in ((1, 0, True), (2, 0.6, False)):
        toc = styles.add_style(f"TOC {level}", WD_STYLE_TYPE.PARAGRAPH)
        toc.base_style = normal
        _set_font(toc, FONT, 11 if level == 1 else 10.5, bold, NAVY if level == 1 else "22334B")
        toc.paragraph_format.left_indent = Cm(indent)
        toc.paragraph_format.space_after = Pt(3 if level == 2 else 4)
        toc.paragraph_format.space_before = Pt(6 if level == 1 else 0)


def _setup_page(doc, model):
    section = doc.sections[0]
    section.orientation = WD_ORIENT.PORTRAIT
    section.page_width, section.page_height = Cm(21.0), Cm(29.7)
    section.left_margin = section.right_margin = Cm(2.2)
    section.top_margin, section.bottom_margin = Cm(2.4), Cm(2.2)
    section.header_distance = section.footer_distance = Cm(1.1)
    # La portada no lleva encabezado ni pie.
    section.different_first_page_header_footer = True
    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = header.add_run("PostureGuard · " + model.title)
    _set_font(run, FONT, 9, color=MUTED)
    _paragraph_border(header, "bottom", "D5DEEA", 4, 4)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("Página ")
    _set_font(run, FONT, 9, color=MUTED)
    _field(footer, "PAGE")
    run = footer.add_run(" de ")
    _set_font(run, FONT, 9, color=MUTED)
    _field(footer, "NUMPAGES")


def _table(doc, rows, widths_cm, header=None, fills=None):
    """Tabla con fila de encabezado repetible y anchos fijos."""
    count = len(rows) + (1 if header else 0)
    table = doc.add_table(rows=count, cols=len(widths_cm))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _borders(table._tbl.tblPr)
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    table._tbl.tblPr.append(layout)
    margins = OxmlElement("w:tblCellMar")
    for side in ("top", "bottom"):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), "60")
        node.set(qn("w:type"), "dxa")
        margins.append(node)
    for side in ("left", "right"):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), "110")
        node.set(qn("w:type"), "dxa")
        margins.append(node)
    table._tbl.tblPr.append(margins)
    for row in table.rows:
        for cell, width in zip(row.cells, widths_cm):
            cell.width = Cm(width)
    offset = 0
    if header:
        top = table.rows[0]
        trpr = top._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:tblHeader"))
        for cell, text in zip(top.cells, header):
            _shade(cell, HEADER_FILL)
            par = cell.paragraphs[0]
            par.paragraph_format.space_after = Pt(0)
            _set_font(par.add_run(text), FONT, 10, True, "FFFFFF")
        offset = 1
    return table, offset


def _cell_text(cell, text, bold=False, color=None, mono=False, size=10, italic=False):
    """Escribe en una celda: un párrafo por línea, con ajuste de línea natural."""
    first = True
    for line in str(text).split("\n"):
        par = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        par.paragraph_format.space_after = Pt(0)
        run = par.add_run(line)
        _set_font(run, MONO if mono else FONT, 9 if mono else size, bold, color, italic=italic)


def _spacer(doc, points=4):
    par = doc.add_paragraph()
    par.paragraph_format.space_after = Pt(0)
    par.paragraph_format.space_before = Pt(0)
    _set_font(par.add_run(), FONT, points)
    par.paragraph_format.line_spacing = Pt(points)


def _cover(doc, model):
    if model.logo_path:
        par = doc.add_paragraph()
        par.paragraph_format.space_before = Pt(30)
        par.add_run().add_picture(str(model.logo_path), width=Cm(6.2))
    top = doc.add_paragraph(style="Title")
    top.paragraph_format.space_before = Pt(70)
    top.add_run(model.title)
    fields = dict((f.label, f.value) for f in model.cover)
    doc.add_paragraph(fields.get("Política auditada", NOT_AVAILABLE), style="Subtitle")
    _paragraph_border(doc.paragraphs[-1], "bottom", TEAL, 12, 6)
    _spacer(doc, 18)
    table, _ = _table(doc, model.cover, [5.2, 11.4])
    for row, field in zip(table.rows, model.cover):
        _shade(row.cells[0], PANEL)
        _cell_text(row.cells[0], field.label, bold=True, color=NAVY)
        _cell_text(row.cells[1], field.value)
    note = doc.add_paragraph()
    note.paragraph_format.space_before = Pt(18)
    _set_font(
        note.add_run(
            "Informe generado por PostureGuard a partir de una auditoría de solo lectura. "
            "Contiene información institucional: trátelo como confidencial."
        ),
        FONT,
        9,
        color=MUTED,
        italic=True,
    )


def _toc(doc, model):
    first = doc.add_paragraph("Contenido", style="Contents Title")
    first.paragraph_format.page_break_before = True
    entries = toc_entries(model)
    for index, (level, text) in enumerate(entries):
        par = doc.add_paragraph(style=f"TOC {level}")
        if index == 0:
            for kind, instr in (
                ("begin", None),
                (None, ' TOC \\o "1-2" \\h \\z \\u '),
                ("separate", None),
            ):
                run = par.add_run()
                if kind:
                    node = OxmlElement("w:fldChar")
                    node.set(qn("w:fldCharType"), kind)
                    if kind == "begin":
                        # Word recompone el campo al abrir el archivo.
                        node.set(qn("w:dirty"), "true")
                    run._r.append(node)
                else:
                    node = OxmlElement("w:instrText")
                    node.set(qn("xml:space"), "preserve")
                    node.text = instr
                    run._r.append(node)
        par.add_run(text)
        if index == len(entries) - 1:
            end = par.add_run()
            node = OxmlElement("w:fldChar")
            node.set(qn("w:fldCharType"), "end")
            end._r.append(node)
    hint = doc.add_paragraph()
    hint.paragraph_format.space_before = Pt(14)
    _set_font(
        hint.add_run(
            "Los números de página se completan cuando Word actualiza el índice "
            "(clic derecho sobre el índice, «Actualizar campo»)."
        ),
        FONT,
        9,
        color=MUTED,
        italic=True,
    )


def _summary(doc, model):
    summary = model.summary
    doc.add_heading(SECTION_SUMMARY, level=1)
    table, offset = _table(doc, summary.status_rows, [9.6, 7.0], header=["Estado", "Controles"])
    for row, item in zip(table.rows[offset:], summary.status_rows):
        color = _status_color(item.key)
        _shade(row.cells[0], TINTS.get(item.key, PANEL))
        _cell_text(row.cells[0], item.label, bold=True, color=color)
        _cell_text(row.cells[1], str(item.count), bold=True)
    _spacer(doc, 10)
    metrics = [
        ("Controles esperados", str(summary.expected)),
        ("Controles evaluados", str(summary.evaluated)),
        ("Cobertura", summary.coverage_text),
        ("Cumplimiento (sobre controles aplicables)", summary.compliance_text),
    ]
    table, _ = _table(doc, metrics, [9.6, 7.0])
    for row, (label, value) in zip(table.rows, metrics):
        _shade(row.cells[0], PANEL)
        _cell_text(row.cells[0], label, bold=True, color=NAVY)
        _cell_text(row.cells[1], value)
    _spacer(doc, 10)
    box, _ = _table(doc, [0], [CONTENT_WIDTH_CM])
    cell = box.rows[0].cells[0]
    _shade(cell, "FBF0DC" if summary.partial else "E3F2EE")
    _cell_text(
        cell, summary.partial_text, bold=True, color="815812" if summary.partial else "147D68"
    )
    if summary.failure_reason:
        _cell_text_append(cell, "Motivo informado: " + summary.failure_reason)
    for anomaly in summary.anomalies:
        _cell_text_append(cell, "Anomalía: " + anomaly)
    doc.add_heading(SUBSECTION_NOTES, level=2)
    if summary.notes:
        for note in summary.notes:
            doc.add_paragraph(note, style="List Bullet")
    else:
        doc.add_paragraph("El reporte no incluye notas.")


def _cell_text_append(cell, text):
    par = cell.add_paragraph()
    par.paragraph_format.space_after = Pt(0)
    _set_font(par.add_run(text), FONT, 10)


def _finding(doc, model, finding):
    doc.add_heading(f"{finding.check_id} · {finding.title}", level=3)
    color = _status_color(finding.status)
    rows = [
        ("Estado", finding.status_label),
        ("Criterio", finding.intent),
        ("Evidencia", finding.evidence),
        ("Cláusula de la política", None),
        ("Endpoints consultados", ", ".join(finding.endpoints) or NOT_AVAILABLE),
    ]
    table, _ = _table(doc, rows, [3.6, 13.0])
    for row, (label, value) in zip(table.rows, rows):
        _shade(row.cells[0], PANEL)
        _cell_text(row.cells[0], label, bold=True, color=NAVY, size=9.5)
        cell = row.cells[1]
        if label == "Estado":
            _shade(cell, TINTS.get(finding.status, PANEL))
            _cell_text(cell, value, bold=True, color=color)
        elif label == "Evidencia":
            _shade(cell, "FAFBFD")
            _cell_text(cell, value, mono=True)
        elif label == "Cláusula de la política":
            clause = finding.clause
            if clause is None:
                _cell_text(cell, NO_CLAUSE_TEXT, italic=True, color=MUTED)
            else:
                _cell_text(cell, "Sección: " + clause.heading_path)
                _cell_text_append(cell, "Página: " + clause.page)
                _cell_text_append(cell, "«" + clause.quote + "»")
                _set_font(cell.paragraphs[-1].runs[0], FONT, 10, italic=True)
        else:
            _cell_text(cell, value)
    remediation = finding.remediation
    if remediation:
        label = doc.add_paragraph()
        label.paragraph_format.space_before = Pt(8)
        label.paragraph_format.keep_with_next = True
        _set_font(label.add_run("Remediación propuesta"), FONT, 10.5, True, TEAL)
        if remediation.summary:
            doc.add_paragraph(remediation.summary)
        for number, step in enumerate(remediation.steps, 1):
            par = doc.add_paragraph()
            par.paragraph_format.left_indent = Cm(0.9)
            par.paragraph_format.first_line_indent = Cm(-0.6)
            par.paragraph_format.space_after = Pt(2)
            par.add_run(f"{number}.  {step}")
        if remediation.cli:
            _set_font(
                doc.add_paragraph().add_run("CLI de FortiGate (no ejecutada)"),
                FONT,
                9.5,
                True,
                NAVY,
            )
            box, _ = _table(doc, [0], [CONTENT_WIDTH_CM])
            cell = box.rows[0].cells[0]
            _shade(cell, PANEL)
            _cell_text(cell, remediation.cli, mono=True)
        note = doc.add_paragraph()
        note.paragraph_format.space_before = Pt(4)
        _set_font(note.add_run(model.disclaimer), FONT, 9.5, color="815812", italic=True)


def _findings(doc, model):
    doc.add_heading(SECTION_FINDINGS, level=1)
    if not model.groups:
        doc.add_paragraph("No hay hallazgos registrados en esta auditoría.")
    for group in model.groups:
        doc.add_heading(group.name, level=2)
        for finding in group.findings:
            _finding(doc, model, finding)


def _indeterminate(doc, model):
    doc.add_heading(SECTION_INDETERMINATE, level=1)
    if not model.indeterminate:
        doc.add_paragraph("No hay controles indeterminados en esta auditoría.")
        return
    doc.add_paragraph(
        "Un control queda indeterminado cuando no hay datos suficientes para decidir su resultado. "
        "Se detalla el motivo y los datos que faltaron; nunca se infieren valores."
    )
    for item in model.indeterminate:
        doc.add_heading(f"{item.check_id} · {item.title}", level=3)
        rows = [
            ("Motivo", item.reason),
            ("Estado informado por el script", item.reported_status_label),
            ("Datos no disponibles", "\n".join(item.gaps) or NOT_AVAILABLE),
        ]
        table, _ = _table(doc, rows, [4.6, 12.0])
        for row, (label, value) in zip(table.rows, rows):
            _shade(row.cells[0], PANEL)
            _cell_text(row.cells[0], label, bold=True, color=NAVY, size=9.5)
            _cell_text(row.cells[1], value)


def _bibliography(doc, model):
    bib = model.bibliography
    doc.add_heading(SECTION_BIBLIOGRAPHY, level=1)
    doc.add_paragraph(
        "Se listan los nombres de archivo de los documentos utilizados en la auditoría. "
        "No se agregan títulos, autores ni direcciones que el sistema no registre."
    )
    doc.add_heading(SUBSECTION_AUDITED, level=2)
    doc.add_paragraph(bib.policy_file)
    if bib.empty:
        doc.add_paragraph(NO_REFERENCES_TEXT)
        return
    for title, items in ((NORMATIVE_TITLE, bib.normative), (TECHNICAL_TITLE, bib.technical)):
        doc.add_heading(title, level=2)
        if not items:
            doc.add_paragraph("Ninguno en esta auditoría.")
            continue
        table, offset = _table(
            doc, items, [9.6, 7.0], header=["Documento", "Controles que lo citan"]
        )
        for row, item in zip(table.rows[offset:], items):
            _cell_text(row.cells[0], item.file)
            _cell_text(row.cells[1], ", ".join(item.controls))


def write_docx(model, path):
    """Escribe el informe en `path`. Lanza ante cualquier error; no valida el destino."""
    doc = Document()
    _setup_styles(doc)
    _setup_page(doc, model)
    doc.core_properties.title = model.title
    doc.core_properties.author = "PostureGuard"
    doc.core_properties.subject = "Auditoría de postura de seguridad"
    _cover(doc, model)
    _toc(doc, model)
    _summary(doc, model)
    _findings(doc, model)
    _indeterminate(doc, model)
    _bibliography(doc, model)
    doc.save(str(Path(path)))
