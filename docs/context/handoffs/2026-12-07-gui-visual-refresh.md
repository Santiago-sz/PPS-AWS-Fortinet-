# Renovación visual y de uso de la GUI (decisión 15)

- Fecha e identificador: 2026-12-07, gui-visual-refresh.
- Estado: implementado y documentado. **Verificado con tests y con capturas fuera de
  pantalla (`QT_QPA_PLATFORM=offscreen`) a 100 % y a `QT_SCALE_FACTOR=1.5`. No se
  probó en un monitor real, ni con lector de pantalla, ni en la aplicación
  empaquetada.**
- Rama: `feature/gui-visual-refresh`, creada desde `feature/gui-report-document`
  (`f2f686f`, ya publicada) por indicación expresa del encargo. AGENTS.md sección 11
  pide partir de `master`; como la rama base tiene 40 commits sin integrar y el botón
  de descarga vive ahí, esta rama los incluye. Registrado como desvío.
- Commits propios, en orden: tema central (`theme.py`, test de contraste, flecha de
  los desplegables); renovación visual con menú de descarga, acciones con motivo y
  estados vacíos; documentación.
- Revisión del desarrollador y merge: **pendientes**. Push: no realizado.

## Objetivo y aceptación

Pedido del dueño: decir dónde está el botón de descarga, mejorar el aspecto
(«cuadrado y feo») con la misma paleta y un toque moderno, y que ningún botón se
pueda usar sin que haya algo elegido («sin falsos clics»); nada oculto ni difícil.
Aceptación en la [decisión 15](../decisions/15-gui-acciones-y-aspecto.md).

## Restricciones y autorizaciones

Sin AWS, Terraform, FortiGate ni red; solo modo demostración y fixtures. No se tocó
el pipeline, la API local ni `report_model.py`, `report_docx.py`, `report_pdf.py`
(cambió solo el origen del import de `COLORS`, que sigue exportado por `widgets`).
La aplicación del dueño seguía en ejecución desde este árbol: no se cerró ni se
abrió otra instancia normal; las comprobaciones visuales se hicieron con scripts
fuera del repositorio. Commits convencionales sin atribución. Sin push, merge ni PR.

## Cambios

- Preexistentes: ninguno (árbol limpio al empezar).
- Propios: `gui/pps_desktop/theme.py` (nuevo), `gui/pps_desktop/widgets.py`,
  `gui/pps_desktop/app.py`, `gui/pps_desktop/assets/chevron-down.png` (nuevo),
  `gui/tests/test_theme.py` y `gui/tests/test_ui_actions.py` (nuevos), `gui/README.md`,
  decisión 15 y su índice, este handoff y su índice, y menciones de «Exportar…» en la
  decisión 14, el handoff anterior y `repository-layout.md`.
- No se modificó ningún test existente: los 139 originales pasan sin cambios.
  `SPEC_GUI_PPS_AWS_FORTINET.md` y `docs/base/` conservan «Exportar» a propósito
  (especificación y antecedentes originales).

## Decisiones y fuentes

Decisión 15. Skill del proyecto `pps-gui` (leída). Sin otras skills.

## Estado TDD

1. Tests escritos primero: `tests/test_theme.py` (contraste AA de los pares de
   texto y de las etiquetas, paleta conservada, escala de espaciado, hoja de estilos
   por tamaño y estados) y `tests/test_ui_actions.py` (estados de cada botón y su
   ayuda, reevaluación por selección/filtro/ocupado, manejadores sin efecto sin
   selección, menú de descarga, posición del botón, ausencia de «Exportar…»,
   columnas sin desplazamiento, estados vacíos, etiquetas de estado, formulario de
   carga, página sin desplazamiento horizontal al mínimo).
2. **Fallo inicial registrado** (`cd gui && QT_QPA_PLATFORM=offscreen
   ../.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider tests/test_theme.py
   tests/test_ui_actions.py`, antes de implementar): `test_theme.py` no se podía
   recolectar (`ImportError: cannot import name 'theme' from 'pps_desktop'`);
   `test_ui_actions.py`: 24 fallidos y 2 aprobados, p. ej.
   `AttributeError: 'Window' object has no attribute 'download_button'` o
   `result_detail_button`, y por comportamiento ausente, la ayuda estática de
   «Volver a analizar» y `export()` sin resultados que mostraba un diálogo de error.
3. Implementación por incrementos. El test de desplazamiento horizontal se agregó
   después de ver en una captura que «Políticas» se salía de la ventana mínima; falló
   (1 fallido) y se corrigió con encabezado que se reacomoda. Un segundo fallo del
   mismo test por el texto del marcador de un desplegable se resolvió acortándolo.
4. Resultado final: GUI 192 aprobados (139 previos + 22 de tema + 31 de acciones);
   API local 53 aprobados; `ruff check .` y `ruff format --check .` limpios en `gui/`;
   `python -m pps_desktop --smoke-test` fuera de pantalla, código 0.

## Capturas

En `C:\Users\santi\AppData\Local\Temp\claude\s\511912407204\scratchpad\ui\`: `antes\`
(las cinco páginas a 1420×960 y a 760×650, y el detalle de un hallazgo) y `despues\`
(lo mismo, más Resultados sin y con fila elegida, menú de descarga, foco de teclado,
estados vacíos de las cinco páginas y escala 1,5 a 1229×677 y 760×650). Los scripts
están ahí mismo (`shots.py`, `shots150.py`, `extra.py`).

## Pendientes y próximo paso

- Mirar la aplicación en un monitor real a 100 % y 150 %, con la tipografía de
  Windows; en particular el menú de descarga, el foco de teclado y el aspecto de las
  flechas de los desplegables.
- Probar con un lector de pantalla los nombres accesibles y las ayudas.
- Revisión del desarrollador y autorización de merge (la rama base también está
  pendiente de integración).
- Opcional: sustituir los iconos de texto de la barra lateral por iconos propios.
