# E-003 · Carga parcial de P-006 v1

Fecha: 25 de noviembre de 2026. Estado: aplicada y verificada en el alcance
aprobado por el autor. Rama: feature/informe-academico; HEAD de inicio 9e34039.

## Autorización y destino

El autor solicitó aplicar solo X, XI, conclusión y anexo, conservando los
apartados que no reciben cambios. Corresponde a los bloques 5 a 8 de
[P-006 v1](../propuestas/P-006-primera-prueba-real.md).

Destino: [informe académico, pestaña t.0](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit?tab=t.0).
Referencia de la prueba: [documento de evidencia original](https://docs.google.com/document/d/1dCIBluIqedBGjXoJwVCUTvVG4CnC7lfM/edit).

## Cambios aplicados

- X.II, X.IV y X.VI: párrafos añadidos sin reemplazar los existentes.
- Tabla 10.1: dos filas añadidas a las siete filas de recursos previas; título
  trasladado encima. Diez filas contando encabezado.
- XI.I: segundo párrafo sustituido y celda de Recursos clave del Canvas
  actualizada; primer párrafo y restantes categorías conservados. Diez filas
  contando encabezado; título de tabla 11.1 trasladado encima.
- XI.II, XI.III y XI.IV: cuerpos sustituidos por el texto de P-006; títulos
  conservados. Se verificó el segundo párrafo de XI.I contra el bloque 6.1.
- Conclusión: texto sustituido; se mantuvo el título existente.
- Anexo G: introducción aprobada, ocho secciones de la evidencia, ocho imágenes
  originales con sus ocultamientos, tabla G.1 de cinco filas y tres columnas
  y tabla G.2 de trece filas y cinco columnas, incluidas las cabeceras.
- Referencias internas de figuras, tablas y sección G.7 adaptadas al anexo.
  Procedimiento con numeración nativa y tablas con celdas editables.

## Preservación y límites

Se conservaron los seis apartados de X, sus datos de costos y recursos previos,
los cuatro apartados de XI y las nueve categorías del Canvas. Se conservaron
los anexos A–F, sus imágenes, los enlaces existentes y la bibliografía.

No se emitieron operaciones de edición para resumen ni capítulos I–IX.
Tampoco se aplicó el bloque 9 de P-006 al documento fuente. El registro original
se incorporó como evidencia histórica con su resultado y observaciones; no se
reclasificaron controles ni se presentaron correcciones como implementadas.

El índice general se conserva por el límite de alcance del pedido. Sus números
de página deberán actualizarse al terminar las revisiones. No se hizo una nueva
prueba del sistema, una consulta a AWS ni una operación contra el FortiGate.

## Verificaciones ejecutadas

- Lectura nativa previa y comprobación de pestaña, rangos y tablas antes de editar.
- Escrituras protegidas por revisión del documento; se corrigieron solicitudes
  de formato rechazadas por validación antes de su aplicación. Esos rechazos
  no aplicaron cambios parciales.
- Una interrupción de conexión durante la inserción de imágenes obligó a releer
  el documento; se continuó desde las imágenes confirmadas, sin duplicados.
- Ocho imágenes extraídas sin modificación del Word y observadas visualmente
  antes de su carga; conservación de DATO OCULTO y del filtro de contraseñas.
- Lectura de verificación: coincidencia de las adiciones de X y los cuerpos
  propuestos de XI y conclusión; ocho imágenes y dos tablas en G; coincidencia
  exacta de las 80 celdas de las tablas del anexo con el documento original.
- Revisión visual de las páginas pertinentes de exportaciones PDF: imágenes
  dentro de márgenes, leyendas unidas a sus figuras, títulos encima de las
  tablas y tabla G.2 completa en dos páginas. PDF final de 149 páginas.
- Descargas, imágenes extraídas y renders permanecen en una carpeta temporal
  de trabajo; no se incluyen en Git.

Revisión final de Google Docs:
`AHj4eMRmRnAb4MLL8eHV6vQdTzOECTv6UdIcBgrwX6756_YsvQNOMSiYC3loBgVvUrginqW8He-ANttwlqefhCAQ72UZ4i3A0Lnf-3CL_tY`.

Skills: google-drive:google-docs, pps-handoff y pps-review. Excepción documental
de TDD; sin pytest, evals ni Terraform. La revisión visual y de contenido cubre
la carga aprobada, no la coherencia global de los capítulos pendientes.

## Próximo paso

Esperar indicación del autor para los apartados restantes de P-006. No cargar
el resto por inferencia. Merge y push de este incremento pendientes de permiso.
