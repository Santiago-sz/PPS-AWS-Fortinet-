# 14 — El informe en Word y PDF se arma en la aplicación de escritorio

- Fecha: 2026-12-06.
- Estado: **implementada el 2026-12-06** en la rama `feature/gui-report-document`
  (creada desde `feature/gui-newest-first` por indicación del encargo; AGENTS.md
  pide `master`, ver el [handoff](../handoffs/2026-12-06-informe-word-pdf.md)).
  Revisión del desarrollador y merge pendientes.
- No sustituye ninguna decisión. No toca el reporte `report.md` / `report.json`
  del executor, que sigue byte-idéntico.

## En una frase

Con una auditoría abierta, el botón «Descargar informe» (antes «Exportar…»; ver la
[decisión 15](15-gui-acciones-y-aspecto.md)) ofrece además un informe en Word (`.docx`)
y en PDF con todo lo que la auditoría obtuvo; ambos salen de un único modelo de
contenido y se generan en el equipo del usuario, sin red.

## Decisión

1. **Dónde.** En el paquete `gui/pps_desktop`, no en el executor. El executor es
   solo stdlib y sus funciones de reporte están congeladas; un documento
   estructurado necesita python-docx y Qt.
2. **Un modelo, dos generadores.** `report_model.py` (Python puro, sin Qt ni
   python-docx) convierte el resultado de `domain.normalize` en un
   `ReportModel`; `report_docx.py` (python-docx) y `report_pdf.py`
   (`QTextDocument` + `QPdfWriter`) solo dibujan. Contenido, orden y textos no
   pueden divergir entre formatos. `report_export.py` los une con escritura
   atómica.
3. **Estructura** (en español): portada (logo, título, política, dispositivo,
   fecha de la auditoría, fecha de generación, versión, id y estado), índice,
   Resumen ejecutivo, Hallazgos por grupo, Controles indeterminados,
   Bibliografía. Encabezado y pie con número de página en las páginas de
   cuerpo. Un dato ausente se muestra «No disponible»; no se inventa nada.
4. **Bibliografía.** Decidido por el dueño del repositorio: se listan los
   **nombres de archivo** de los documentos usados, primero la política
   auditada y después los documentos de la base de conocimiento que citan los
   hallazgos, sin repetir, en «Documentos normativos» y «Referencias técnicas
   (no normativas)», cada uno con los controles que lo citan. No se inventan
   títulos, autores, años ni URL. Sin referencias, la sección lo dice.
5. **Tipo de referencia.** La regla vive en
   `audit-engine/contracts/reference_kinds.py`, que la app (empaquetada sola)
   no puede importar. Se copian los dos prefijos en
   `report_model.TECHNICAL_PREFIXES` y un test compara la copia con el
   contrato (se omite si `audit-engine/` no está junto a la app). Alternativa
   descartada: que el manifest o el reporte traigan `kind` por referencia; el
   reporte de un hallazgo solo trae `{source, score}` y cambiar el executor
   queda fuera del alcance. Un prefijo técnico nuevo se agrega en ambos sitios.
6. **Datos que llegan al informe.** `domain.normalize` suma por fila
   `references` (solo la clave del objeto; un URI `s3://` se reduce a la clave)
   y `data_gaps`, y por resultado `notes` y `policy_file` (solo el nombre de
   archivo de `policy_key`).
7. **Redacción.** Todo texto pasa por `domain.redact`, ampliado para ocultar
   URI de S3 completos (`s3://…`), el id de cuenta dentro de un ARN y el de la
   forma «cuenta/account (id) 123456789012». No oculta cualquier número de 12
   dígitos: tendría falsos positivos en evidencia legítima. Esto también
   alcanza las exportaciones JSON y Markdown.
8. **Índice.** DOCX: campo `TOC \o "1-2"` real sobre los estilos de título, con
   las entradas precargadas (sin números de página) y marcado para que Word lo
   recomponga al abrir. PDF: la página «Contenido» imprime los números que
   salen del diseño paginado; se vuelve a componer con esos números hasta que
   coinciden con los reales y, si no convergen, se imprime sin números. Un test
   compara los números impresos con la página donde aparece cada título.
9. **Fallos.** El archivo se genera en un temporal junto al destino y solo lo
   reemplaza al terminar; ante un error se borra el temporal, se conserva el
   archivo anterior y la ventana muestra «No se pudo generar el informe…» (falla
   al componer) o «No se pudo guardar el archivo en el destino elegido…» (falla
   al escribir). Los caracteres de control inválidos en XML se quitan del texto
   en el modelo; el resto del dato no se altera (ni mayúsculas ni minúsculas).

## Límites

- El DOCX no se pudo abrir en Word ni LibreOffice en el equipo de desarrollo: su
  estructura está verificada con python-docx, su aspecto no.
- Al abrir el DOCX, Word pregunta si debe actualizar los campos: el índice está marcado
  como pendiente de actualización (`w:dirty`) para que Word calcule los números de
  página. Aceptar muestra el índice completo; rechazar deja los títulos sin números.
- En Word, los números de página del índice aparecen al actualizar el campo; hasta
  entonces se ven solo los títulos.
- Qt no ofrece «mantener con el siguiente»: cada tabla que cabe en una página se
  mantiene entera moviéndola a la siguiente, pero un título suelto al pie de una
  página es posible.
- Con `QT_QPA_PLATFORM=offscreen` en Windows Qt no tiene fuentes y el PDF sale con
  recuadros: los tests definen `QT_QPA_FONTDIR=C:/Windows/Fonts`.
- La generación corre en el hilo de la interfaz (los objetos de Qt no se comparten
  entre hilos) con el cursor de espera y «Generando informe…». Medido el
  2026-12-07 en el equipo de desarrollo con 150 controles: PDF 0,9 s y Word
  1,0 s. Antes de unificar el cálculo de saltos de página en una sola pasada, el
  PDF tardaba 7,9 s con esos mismos 150 controles.
- En el CI de Linux los tests de texto del PDF necesitan fuentes (`fonts-dejavu-core`
  en el workflow); sin ellas se omiten. No se pudo ejecutar el CI de Linux: esa
  parte no está verificada.
- La evidencia puede contener datos del equipo auditado: el informe es sensible y
  se conserva la confirmación de guardado.

## Consecuencias para una tarea

- Un campo nuevo en el informe se agrega primero a `report_model.py` y después a
  los dos generadores, con test para cada uno.
- No mover la generación al executor ni a la API local.
- `python-docx` está fijado en `gui/pyproject.toml` con la misma versión que
  `local-api`; `PPS-Desktop.spec` incluye la plantilla de python-docx
  (`default.docx`), comprobada en una compilación de PyInstaller.
