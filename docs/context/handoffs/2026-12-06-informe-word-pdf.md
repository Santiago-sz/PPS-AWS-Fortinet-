# Informe de auditoría en Word y PDF (decisión 14)

- Fecha e identificador: 2026-12-06, informe-word-pdf.
- Estado: implementado y documentado. **Verificado con tests y con renders de
  muestra. El DOCX no se abrió en Word ni LibreOffice (no hay ninguno instalado);
  la aplicación empaquetada no se ejecutó.**
- Rama: `feature/gui-report-document`, creada desde `feature/gui-newest-first`
  (`7ef88bc`) por indicación expresa del encargo. AGENTS.md sección 11 pide
  partir de `master`; como `feature/gui-newest-first` tiene dos commits sin
  integrar, la rama los incluye. Registrado como desvío.
- Commits propios, en orden: modelo del informe y datos en `domain`; DOCX; PDF;
  exportación desde la ventana; dependencias y empaquetado; documentación.
- Revisión del desarrollador y merge: **pendientes**. Push: no realizado.

## Objetivo y aceptación

Descargar un informe Word y PDF estructurado con todo lo que la auditoría
obtuvo: portada, índice, resumen, hallazgos, indeterminados y bibliografía
(archivos usados, sin inventar datos). Funciona sin conexión y con datos de
demostración. Diseño en la [decisión 14](../decisions/14-informe-word-pdf.md).

## Restricciones y autorizaciones

Sin AWS, Terraform, FortiGate ni red. No se tocó `audit-engine/executor`, `lambda/`
ni `terraform/`. Commits convencionales sin atribución. Sin push, merge ni PR.

## Cambios

- Preexistentes: ninguno (árbol limpio al empezar).
- Propios: `gui/pps_desktop/report_model.py`, `report_docx.py`, `report_pdf.py`,
  `report_export.py`; `domain.py` (referencias, `data_gaps`, `notes`,
  `policy_file`, redacción de URI de S3 y de id de cuenta); `app.py` (diálogo
  «Exportar…»); `demo.py` (referencias, política y notas de ejemplo);
  `pyproject.toml` y `PPS-Desktop.spec`; tests en `gui/tests/`.

## Decisiones y fuentes

Decisión 14. Bibliografía por nombre de archivo: decidido por el dueño del
repositorio. Regla de tipo de referencia: `audit-engine/contracts/reference_kinds.py`
(copiada con test de paridad). Skills del proyecto: no se leyó `.agents/skills`;
se siguió AGENTS.md.

## Estado TDD

1. Tests escritos primero: `test_report_model.py`, `test_report_docx.py`,
   `test_report_pdf.py`, `test_report_export.py`, casos nuevos en
   `test_domain.py` y `test_ui.py`.
2. **Fallo inicial registrado** (`cd gui && QT_QPA_PLATFORM=offscreen
   ../.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider`, antes de
   implementar): 4 errores de recolección,
   `ModuleNotFoundError: No module named 'pps_desktop.report_model'` (y
   `report_docx`, `report_export`). Ejecutando solo `tests/test_domain.py
   tests/test_ui.py`: 4 fallidos (`rows` sin `references`/`data_gaps`, sin
   `notes` ni `policy_file`; el diálogo sin Word/PDF) y 37 aprobados.
3. Implementación por incrementos. Un test reveló un defecto real del PDF: el
   texto de un título que empieza justo en el borde se emitía, recortado, en la
   página anterior (el índice parecía correcto a la vista pero el texto del PDF
   lo situaba una página antes); se corrigió con un recorte de 2 px.
4. Resultado final: GUI 106 aprobados; API local 53 aprobados; `ruff check` y
   `ruff format --check` limpios en `gui/pps_desktop` y `gui/tests`.

## Cómo producir un informe a mano

1. `.venv/Scripts/python.exe gui/launch.py --demo` (datos
   ficticios, sin red).
2. En «Resultados», botón «Descargar informe» (arriba a la derecha; antes «Exportar…»,
   ver la decisión 15), elegir «Word (.docx)» o «PDF»,
   confirmar el aviso de archivo sensible.
3. Guardar fuera de carpetas con seguimiento de git. Con una auditoría real el
   procedimiento es el mismo, con la API local y los permisos habituales.
4. En Word, abrir el archivo y, si hace falta, actualizar el índice (clic derecho,
   «Actualizar campo») para ver los números de página.

## Correcciones tras la revisión independiente (2026-12-07)

Con test primero (18 fallidos antes de corregir), en commits `1f76f16`, `7422094` y
`184ab7c`: caracteres de control que detenían el Word; fugas del id de cuenta en
claves JSON (`"AccountId"`), nombres de bucket `prefijo-…-<cuenta>`, ARN de S3 y URL
prefirmadas, sin tocar series, hashes, marcas de tiempo ni UUID; `.capitalize()` que
alteraba nombres de campo; títulos con espacios repetidos que anulaban los números
del índice; `endpoints_used` como cadena; formato según la extensión escrita;
bibliografía con el mismo nombre en carpetas distintas; pasada de saltos de página
cuadrática; mensajes distintos para fallo de composición y de guardado.

Resultado tras las correcciones: GUI 139 aprobados, API local 53 aprobados, `ruff check .` y
`ruff format --check .` limpios en `gui/`.

Tiempos medidos tras la corrección, 150 controles con remediación, en el equipo de
desarrollo: PDF 0,9 s y Word 1,0 s (antes 7,9 s el PDF). La corrección del handoff
anterior: «cerca de un segundo con 12 controles» no estaba medido. Sigue en el hilo
de la interfaz, con cursor de espera.

Word muestra «¿actualizar los campos?» al abrir porque el índice está marcado como
pendiente (`w:dirty`). CI de Linux: se agregaron fuentes al workflow; **no verificado**
(no hay Linux acá).

## Pendientes y próximo paso

- Abrir el DOCX de muestra en Word y revisar el aspecto y el índice.
- Revisión del desarrollador y autorización de merge.
- Opcional: generar el informe en un hilo si las auditorías reales son muy grandes;
  evitar títulos sueltos al pie de página en el PDF.
