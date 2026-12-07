# 15 — Acciones de la GUI sin falsos clics, descarga en un solo lugar y tema central

- Fecha: 2026-12-07.
- Estado: **implementada el 2026-12-07** en la rama `feature/gui-visual-refresh`
  (creada desde `feature/gui-report-document` por indicación del encargo, porque
  la descarga del informe vive en esa rama; AGENTS.md pide `master`, ver el
  [handoff](../handoffs/2026-12-07-gui-visual-refresh.md)). Revisión del
  desarrollador y merge pendientes.
- No sustituye ninguna decisión. Es solo presentación e interacción de
  `gui/pps_desktop`: no toca el pipeline, la API local ni `report_model.py`,
  `report_docx.py` y `report_pdf.py`.

## En una frase

El informe se baja desde un único botón «Descargar informe» arriba a la derecha;
ningún botón de la ventana se puede usar sin que se cumpla su precondición (y su
ayuda dice por qué), y todo el aspecto sale de un módulo de tema.

## Decisión

1. **Descarga.** «Descargar informe ▾» es el botón principal de Resultados y de
   Resumen, arriba a la derecha de la página (visible sin desplazarse, también en
   la ventana mínima). Abre un menú con «Word (.docx)», «PDF», «JSON» y
   «Markdown»; la opción elegida queda primera en el diálogo de guardado. Se
   conserva `Window.export` (confirmación de dato sensible, la extensión escrita
   manda, estado «Generando informe…»). Se quitó el botón «Exportar…» del pie de
   Resultados y el del filtro del Resumen.
2. **Sin falsos clics.** `Window.update_permissions` evalúa en un solo lugar todas
   las acciones (`Window.action_buttons`). Cada una se deshabilita, con aspecto de
   deshabilitada, mientras su precondición no se cumple, y la ayuda (tooltip, ayuda
   de estado y descripción accesible) pasa a explicar el motivo; al habilitarse
   describe la acción. Todo se reevalúa al cambiar la selección de una tabla, un
   filtro, el análisis mostrado, al cargar o actualizar datos y al empezar o
   terminar una operación. Con una operación en curso (`busy`, o la composición del
   informe, `exporting`) todas quedan deshabilitadas. Los manejadores también
   comprueban la precondición: un disparo por teclado o por código sin selección
   no hace nada y no muestra ningún diálogo de error. Tabla completa más abajo.
3. **Nada oculto.** Las acciones principales de cada página están a la vista sin
   desplazarse en el tamaño por defecto; las que actúan sobre una fila están junto
   a su tabla, con una línea que dice qué elegir. El doble clic sigue como atajo
   adicional, nunca como único camino. Las tablas vacías explican qué hacer a
   continuación (`StateTable.set_empty_text`). Las columnas de Resultados se
   reparten el ancho (`fluid`) y entran sin desplazamiento horizontal en el
   tamaño por defecto.
4. **Tema central.** `theme.py` define colores, espaciado, radios y la hoja de
   estilos (`build_stylesheet(tamaño)`); `widgets.py` y `app.py` no llevan cadenas
   de estilo. Misma paleta (azul marino `#17324D`, verde `#167965`, barra lateral
   `#D8E2ED`, logo). Se oscureció el texto secundario (de `#6d7d91`, 3,9:1, a
   `#566678`, 5,6:1) y los estados de pastilla usan texto oscuro sobre fondo
   tenue. `tests/test_theme.py` exige 4,5:1 en los pares de texto, incluido el
   texto de los controles deshabilitados.
5. **Estados como etiquetas con texto.** Aprobado, Fallido, Indeterminado, No
   aplicable y los estados de ejecución y de política se dibujan como pastillas
   (`PillDelegate`) que conservan el texto en la celda; el color nunca es el único
   canal.
6. **Tamaño de ventana.** El tamaño inicial es 1420×960 o lo que entre en la
   pantalla disponible (con escala del 150 % en una pantalla de 1920×1080 ya no
   se sale del borde); el mínimo sigue en 760×650. A ese mínimo ninguna página
   necesita desplazamiento horizontal (hay un test).

## Botones, precondición y ayuda

| Botón | Se habilita cuando | Ayuda mientras está deshabilitado |
|---|---|---|
| Descargar informe (Resumen, Resultados) | hay un análisis con resultados y nada en curso | «Elegí un análisis con resultados para descargar su informe.» |
| Ver detalle del hallazgo / Ver evidencia y cláusula | hay una fila elegida en su tabla | «Elegí un hallazgo de la tabla.» (o «No hay hallazgos en la tabla.», «Todavía no hay un análisis seleccionado.») |
| Ver política y controles | hay una fila elegida | «Elegí una política de la tabla.» (o «No hay políticas en la lista.») |
| Abrir resultados | hay una ejecución elegida | «Elegí una ejecución de la lista.» (o «Todavía no hay ejecuciones.») |
| Volver a analizar | conexión, rol de analista o administrador, el servicio declara el reanálisis y hay una ejecución elegida | el primer motivo que falle: conexión, rol, «El servicio no declara la función de reanálisis.» o «Elegí una ejecución de la lista.» |
| Analizar | conexión, rol, función de reanálisis, FortiGate y normativa elegidos | «Elegí el FortiGate a analizar.» / «Elegí una normativa ya cargada.» más los motivos de conexión y rol |
| Cargar e iniciar (Políticas) | conexión y rol de analista o administrador | «Requiere conexión al servicio: conectá la API local o iniciá sesión en Configuración.» / «Requiere un rol de analista o administrador.» |
| Actualizar | hay un cliente conectado | «Conectá la API local o iniciá sesión en Configuración para actualizar.» |
| Abrir manifest + reporte…, Abrir reportes existentes…, Abrir demostración | nada en curso | «Hay una operación en curso. Esperá a que termine.» |
| Iniciar sesión en el navegador | URL del servicio, Emisor OIDC y Client ID completos | «Completá URL del servicio, Emisor OIDC y Client ID público.» |
| Cerrar sesión | hay conexión o datos en caché | «No hay una sesión o conexión activa.» |
| Conectar API local | la URL no está vacía | «Escribí la URL de la API local.» |
| Borrar caché local | hay archivos de caché | «No hay caché local guardada.» |
| Cargar e iniciar (diálogo de carga) | archivo, nombre, versión, alcance, FortiGate y confirmación | «Falta elegir un archivo, completar nombre, …» (lista lo que falta) |
| Guardar seguimiento (detalle del hallazgo) | hallazgo con id, conexión, rol y función de seguimiento | «El seguimiento requiere autorización y soporte del servicio remoto.» |

Todos, salvo los dos de diálogo (las dos últimas filas), también se deshabilitan con «Hay una operación
en curso. Esperá a que termine.». Siempre habilitados: «Seleccionar archivo»,
«Cancelar», «Cerrar». «Guardar documento original…» solo se agrega al detalle de
una política cuando el servicio lo ofrece y la sesión está conectada.

## Límites

- `Cerrar sesión` como manejador no comprueba `busy`: también lo usa la
  aplicación al perder la autorización y la prueba de «un trabajador tardío no
  restaura datos» lo llama durante una operación. El botón sí está deshabilitado.
- A 760 px de ancho la tabla de Resultados sigue necesitando desplazamiento
  horizontal propio (sus seis columnas no caben); las dos primeras, control y
  resultado, quedan a la vista.
- Con escala del 150 % se comprobó solo en capturas de `QT_SCALE_FACTOR=1.5`
  fuera de pantalla, no en un monitor real.
- La arista redondeada de los menús depende del sistema: el menú se dibuja con
  borde recto.

## Consecuencias para una tarea

- Una acción nueva se agrega a `Window.action_buttons` y a `update_permissions`
  con su precondición, su motivo y su ayuda, y su manejador repite la comprobación.
- Un color o espaciado nuevo se nombra en `theme.py`; no se escriben estilos en
  línea. Un par de texto nuevo se agrega a `tests/test_theme.py`.
- Una tabla nueva usa `widgets.table(...)` con `fluid()` y un texto de estado
  vacío que diga qué hacer.
