# Registro de trabajo del informe

## 2026-11-27 — Diagnóstico de inconsistencias OBS-03

Por pedido del autor se releyeron los pasajes vigentes de IV–VII en Google Docs,
pestaña t.0. Se preparó P-008 v1 con catorce grupos de inconsistencias, localizadores
y tratamiento, seis relaciones objetivo–funcionalidad–evidencia–estado y una
primera redacción para los párrafos de IV.IV anteriores a la estimación financiera.
Se distinguen IAM operativo e IAM como producto, automatización de auditoría y
aplicación de cambios, antecedentes y funciones actuales. V/VI/VII, figuras y
estimaciones requieren los siguientes incrementos; OBS-03 no se declara cerrada.

Se solicitaron el mes del cambio de alcance, el estado de las funciones cloud
iniciales y la vigencia de Gantt/PERT. Se utilizaron confirmaciones de P-007,
revisión PIF, requisitos y código de cliente/toolkit, sin ejecutar pruebas ni
consultar AWS/FortiGate. No se inspeccionaron visualmente las figuras en este
incremento. Skills: google-drive:google-docs, pages:write-page, pps-handoff y
pps-review. Google Docs sin cambios; revisión editorial y merge pendientes.
Cambios preexistentes conservados; sin push. Excepción documental de TDD.

Comprobaciones de P-008: requisitos y secciones presentes, once enlaces locales
válidos, UTF-8, espacios y formato de negrita correctos. Diff de las rutas
afectadas sin errores. Las comprobaciones son documentales, sin validar imágenes.

## 2026-11-27 — Carga autorizada de P-007 v3

El autor solicitó implementar la propuesta en Google Docs. Se insertó el texto
íntegro de P-007 v3 como XII, después de XI y antes de la conclusión, en t.0.
La operación usó requiredRevisionId; la lectura posterior comprobó los 56
párrafos y la coincidencia exacta con la propuesta. Los 823 elementos externos
conservan contenido y estilos, descontando el desplazamiento de índices.

Se verificó el PDF exportado de 161 páginas: XII ocupa PDF 117–127 (impresas
116–126); muestras visuales en 117, 124, 127 y la conclusión en 128, y texto
extraíble en las once páginas de XII. Títulos nativos y cuerpo justificado,
interlineado doble y sangría de 1,27 cm. La descarga inicial del PDF falló por
restricción de red; el reintento con aprobación del entorno fue correcto.
Archivos de verificación en temporales fuera de Git. Índice general pendiente
al completar la estructura, igual que XIII y coherencia IV–VII. Skills:
google-drive:google-docs, pps-handoff y pps-review. Excepción documental de TDD;
sin suites del producto ni operaciones AWS/FortiGate. Sin push ni merge.

## 2026-11-27 — Precisiones incorporadas en P-007 v3

El autor aclaró que harness refiere a harness engineering aplicado al desarrollo
del código del repositorio y confirmó corridas ya realizadas en el laboratorio
AWS. Precisó que reunir información de calidad y validada para la Knowledge
Base demandaba tiempo y llevó a descartar la incorporación de Security Fabric
para poder completar el proyecto en plazo. Se actualizaron los párrafos y el
estado de las consultas en P-007 v3. No se infieren resultados de las corridas,
componentes ejecutados ni correcciones de los defectos anteriores. La versión
ampliada conserva el resto de las experiencias. Revisión editorial y carga
pendientes; sin edición remota. Skills: pages:write-page, pps-handoff y pps-review.

## 2026-11-27 — Ampliación de P-007 con experiencias del autor

P-007 v2 incorpora las respuestas del autor sobre investigación por cuatrimestre,
responsabilidades individuales y compartidas, reuniones semanales, uso de Trello
y ramas, documentación posterior al software, intervención del Ing. Sergio
Lapertosa al precisar RAG, aprendizaje de harness y autorización institucional
para crear el acceso de lectura al firewall. Se mantiene el detalle solicitado.
El punto 5 se completa con las observaciones de la primera prueba registradas
en E-002 y el anexo G, sin atribuir quién las detectó ni declarar corregidos los
defectos. El paso al laboratorio AWS se atribuye al relato del autor, sin
afirmar una nueva corrida satisfactoria ni verificar el despliegue.

Se solicitó precisar «harness» y el estado de las pruebas en el laboratorio AWS;
falta precisar también el condicionante de la carga de la Knowledge Base.
Skills: pages:write-page, pps-handoff y pps-review. Aprobación editorial y carga
pendientes. Se conservan los cambios preexistentes; sin edición remota, push
ni merge. Excepción documental de TDD; no se ejecutan suites del producto.

Comprobaciones de v2: 2.522 palabras de texto propuesto, seis enlaces locales
válidos, requisitos y nombres presentes, UTF-8 y negrita limitada a títulos;
diff de las rutas afectadas sin errores. No se verificó presentación en Docs.

## 2026-11-27 — Inicio de correcciones de los puntos rojos

El autor pidió continuar el informe priorizando los puntos rojos de la revisión
PIF. Se cotejó el documento vigente en Google Docs, pestaña t.0: siguen sin
capítulos XII/XIII y continúa la descripción de acciones correctivas automáticas.
Se preparó [P-007 v1](propuestas/P-007-capitulo-xii.md) para OBS-01, con aspectos
positivos y mejoras derivados de registros del proyecto y del anexo G. Se
solicitó información sobre aprendizajes del equipo; pendiente de respuesta.
OBS-02 y OBS-03 quedan como siguientes incrementos. Ninguna observación se
declara subsanada por la existencia de un borrador.

Skills: pps-handoff, google-drive:google-docs, pages:write-page y pps-review.
Excepción documental de TDD: revisión de fuentes, contenido, enlaces y diff;
sin pruebas del producto. Google Docs sin cambios; aprobación editorial, merge
y push pendientes. Se conservaron todos los cambios preexistentes.

Verificación: P-007 con seis enlaces locales válidos, estructura de requisitos,
UTF-8 y espacios correctos; diff de las adiciones sin errores. El primer control
de contenido falló por la codificación del literal acentuado en stdin de
PowerShell; se repitió con escape Unicode y pasó. No fue un fallo del documento.

## 2026-11-25 — Carga parcial autorizada de P-006

El autor aprobó aplicar solo X, XI, conclusión y anexo, conservando los apartados
ajenos al cambio. Se cargaron los bloques 5 a 8 de P-006 en la pestaña t.0:
adiciones y dos filas en X, sustituciones acotadas en XI y su Canvas, conclusión
y anexo G con ocho capturas y dos tablas nativas. Se conservaron los apartados
de X y XI, los anexos A–F y la bibliografía. El resto de P-006 queda pendiente.

Se verificaron texto, celdas y cantidad de imágenes mediante lectura nativa y
las páginas pertinentes del PDF. Se corrigieron saltos de leyendas y la tabla
G.2 se presenta completa en dos páginas. Evidencia detallada en
[E-003](evidencia/E-003-carga-parcial-P-006.md). No se editó el documento fuente
ni los capítulos I–IX. El índice general queda sin cambios por el alcance
restringido y deberá actualizarse al cerrar el informe.

Skills: google-drive:google-docs, pps-handoff y pps-review. Excepción documental
de TDD. No se ejecutaron suites del producto. Archivos temporales y capturas
fuera de Git; cambios preexistentes conservados. Sin push ni merge.

## 2026-11-25 — Propuesta de incorporación de la primera prueba real

Se preparó [P-006 v1](propuestas/P-006-primera-prueba-real.md) por pedido del
autor, con texto para resumen, III, apartados seleccionados de VI, IX, X, XI,
conclusión y anexo G. Incluye instrucciones de figuras y precisiones separadas
para el documento fuente. Se releyeron ambos documentos conectados y se registró
la evidencia en [E-002](evidencia/E-002-primera-prueba-real.md).

Se conservan las cifras originales y los defectos como pendientes. No se repitió
la corrida ni se consultó AWS o el FortiGate. Faltan el commit de la prueba y la
inspección visual de capturas; el runner descrito no aparece en el checkout local.
No se editaron archivos remotos. Aprobación editorial y merge pendientes.

Skills: google-drive:google-docs, pps-handoff y pps-review. Se aplica la excepción
documental de TDD: controles de contenido, enlaces, codificación y diff. Los
cambios preexistentes de P-003/P-004/P-005 y la planificación se conservaron.

Verificación: cuatro archivos, 25 enlaces locales, nueve bloques y tres tablas
numeradas; cifras, UTF-8 y espacios correctos. Diff de rutas propias correcto;
el control global detecta una línea vacía final preexistente en informe/README.md.
Se repitió el control documental con Python instalado al no existir el venv de
raíz. Sin pruebas del producto ni comprobación del formato visual remoto.

Conservar entradas fechadas con trabajo realizado, fuentes, decisiones,
propuestas, aprobaciones, cargas y pendientes. No guardar transcripciones
completas. Este registro describe acciones; no concede autorizaciones nuevas.

## 2026-11-21 — Organización inicial

- El autor identificó el informe en Google Docs y el reglamento RR 97/23.
- Solicitó revisar, corregir y ampliar el informe, presentando los cambios
  antes de su carga. Solicitó además crear `/informe` y conservar allí el
  contexto relacionado con el proyecto, la investigación y el trabajo realizado.
- Se consultó el informe mediante Google Docs y se visualizaron las 17 páginas
  escaneadas del reglamento. No se modificó el documento remoto.
- Se identificaron contradicciones de alcance y ausencia aparente de capítulos
  XII/XIII. Son hallazgos preliminares pendientes de diagnóstico integral.
- Se creó el índice, el contexto y las áreas de requisitos, investigación,
  evidencia y propuestas, con información inicial y pautas de trazabilidad.
- Se vinculó la evidencia local GUI/API del proyecto sin presentarla como E2E.
- Configuración del agente: pendiente. Responsabilidades propuestas: pendientes
  de confirmación final. Propuestas de texto aprobadas: ninguna. Cargas: ninguna.
- Control documental ejecutado: 11 archivos Markdown y 67 enlaces locales
  comprobados sin errores; sin caracteres de reemplazo UTF-8. Diff revisado y
  `git diff --check` correcto. No corresponde TDD de código ni ejecutar suites
  de componentes en este incremento.
- Rama encontrada: `feature/local-functional-validation`; estos archivos quedan
  sin commit y sin cambio de rama. Merge y push no autorizados.

Próximo paso: confirmar el alcance del agente y preparar diagnóstico por capítulo
y matriz de cumplimiento antes de proponer correcciones de texto.

## 2026-11-21 — Requisitos de todos los capítulos

- Solicitud: definir dentro de requisitos el contenido de todos los capítulos.
- Se reconsultaron visualmente las páginas 9 a 15 del PDF escaneado, que incluyen
  los arts. 21 a 24 y el temario detallado de los capítulos I a XIII.
- Se crearon trece fichas con requisitos identificados, referencia reglamentaria,
  aplicación a PostureGuard, evidencia necesaria y criterio de cierre.
- Se amplió el índice con enlaces a cada ficha y el procedimiento de seguimiento.
- Se distinguió el temario obligatorio de las recomendaciones del proyecto:
  Gantt, PERT e indicadores financieros específicos no se atribuyen al reglamento
  como técnicas exigidas por nombre.
- Los requisitos quedan pendientes de contraste con el documento vigente.
  No se elaboraron propuestas de texto ni se modificó Google Docs.
- Se mantienen los archivos de organización preexistentes sin descartar ni
  incorporar cambios ajenos; misma rama y sin commit, merge ni push.
- Excepción TDD documental: comprobar cobertura del temario, enlaces, contenido
  y diff. No corresponde ejecutar suites del producto.
- Verificación final: 13 fichas, 53 requisitos reglamentarios con identificadores
  únicos, cuatro apartados por ficha e índice completo; 21 archivos Markdown y
  84 enlaces locales comprobados sin errores; `git diff --check` correcto.
  La primera comprobación se detuvo por codificación de acentos en stdin de
  PowerShell; se corrigió el comando con escapes Unicode y la repetición pasó.

Próximo paso: diagnóstico por capítulo y matriz de cumplimiento con evidencia,
una vez confirmado el alcance de trabajo del agente.

## 2026-11-21 — Publicación solicitada en el repositorio

- El autor solicitó subir los cambios documentales al repositorio.
- Se prepara un commit propio con `/informe`, los tres índices modificados y
  el handoff de esta tarea, en la rama actual `feature/local-functional-validation`.
- Se autoriza push a `origin` de esa rama; no se autoriza merge en `master`,
  reescritura del historial ni edición de Google Docs.
- La rama incluye los commits anteriores de validación funcional. No se cambia
  su historia ni se publican otras ramas por este pedido.
- Comprobar identidad del commit remoto y limpieza del árbol después del push.
- Resultado: commit documental `266b402`, 24 archivos y 962 líneas añadidas,
  publicado correctamente en `origin/feature/local-functional-validation`.
  Se configuró el seguimiento remoto de la rama. La comprobación del índice
  detectó líneas vacías extra al final de las trece fichas; se corrigieron y
  `git diff --cached --check` pasó antes del commit. Sin merge en `master`.

## 2026-11-21 — Merge y nueva rama del informe

- El autor pidió merge en `master` y una nueva rama para trabajar el documento.
- Se actualizaron referencias remotas y se comprobó árbol limpio, rama anterior
  sincronizada y ausencia de commits remotos pendientes en `master`.
- Merge sin conflictos de `feature/local-functional-validation` (`286c172`) a
  `master`: `3d355bb`. Se publicó correctamente en `origin/master`.
- El árbol del merge coincide con el de la rama integrada; se comprobó el diff
  documental sin errores de espacios. No se cambió código ni se repitieron tests
  del producto: el incremento integrado es exclusivamente documental.
- Se creó `feature/informe-academico` desde `master` en `3d355bb`.
- Se verificó la integración de la rama anterior tanto localmente como en
  `origin/master` antes de eliminarla localmente con `git branch -d` y en GitHub.
- Se mantiene la regla de presentar y aprobar cambios antes de editar Google
  Docs. El trabajo nuevo en esta rama no tiene autorización anticipada de merge.

## 2026-11-21 — Revisión del capítulo I

Actualización: P-001 v3 incorpora las cuatro respuestas del autor sobre origen, RAG, revisión manual de políticas y anonimización. La versión completa espera aprobación editorial.

Se presentó [P-001 v1](propuestas/P-001-capitulo-i.md) con seis requisitos parcialmente cubiertos, revisión de la tabla 1 y texto propuesto para I.I a I.V. Pendientes de respuesta el alcance académico aprobado y la descripción de los vínculos institucionales. Carga en Google Docs pendiente de aprobación.

El autor confirmó el alcance de auditoría FortiGate con permisos de solo lectura y propuestas de remediación. P-001 v2 incorpora la decisión en el objetivo general. Su carga sigue pendiente de revisión.

El autor adoptó el formato de P-001 para las próximas propuestas. La [plantilla](propuestas/plantilla.md) conserva el diagnóstico inicial, muestra la cobertura de la versión propuesta y registra la aprobación editorial y la carga.

P-001 v4 incorpora la denominación «reporte» para el resultado de la auditoría en todo el texto propuesto del capítulo I.

P-001 v6 incorpora las mejoras solicitadas sobre RAG, objetivos, necesidad y estilo. Conserva el Golden Circle y las cuatro filas de la tabla de v5, incorpora la referencia del PNUD y vincula los diferenciales con la revisión manual. La aprobación editorial y la carga están pendientes.

Por pedido del autor se actualizó el Golden Circle de I.III en Google Docs. Se incorporaron la atribución del modelo, la cita del PNUD en I.IV y ambas entradas en Referencias. El resto de P-001 continúa pendiente de carga.

El autor autorizó la carga completa de P-001 v6. Se verificaron en la pestaña t.0 los 34 párrafos de I.I a I.V, las 15 celdas de la tabla 1 y ambas entradas bibliográficas. La paginación queda pendiente de revisión visual.

Se presentó [P-002 v1](propuestas/P-002-capitulo-ii.md) tras revisar II.I a II.VI en Google Docs. La encuesta corresponde al planteo cloud inicial. Quedan pendientes el respaldo de las diez respuestas, las fechas de aplicación, el cotejo de las figuras y la revisión editorial antes de la carga.

P-002 v2 incorpora la convocatoria interuniversitaria y las consultas a operadores FortiGate confirmadas por el autor. Se cotejaron las diez respuestas con Google Forms y se corrigió en la propuesta la frecuencia de reducción del tiempo de corrección (3 de 10). Pendientes la revisión visual de las figuras y la aprobación editorial.

P-002 v3 recupera las fuentes secundarias identificadas en II.I del informe y su uso en II.V. La revisión editorial y la carga siguen pendientes.

P-002 v4 incorpora en II.V la comparación de ocho alternativas cloud, su relación con la revisión de FortiGate y seis segmentos de organizaciones potencialmente beneficiarias. Pendiente de revisión y carga.

P-002 v5 precisa la participación del personal FortiGate, documenta las fuentes de la comparación, incluye seis leyendas y amplía la conclusión. Se guardó la preferencia de atribución en la guía del informe. Pendientes la revisión visual de las figuras y la carga aprobada.

P-002 v6 precisa las citas institucionales, el alcance de la muestra y el reporte por auditoría. La nota metodológica documenta las selecciones adicionales en las preguntas 5 y 9. La matriz distingue el diagnóstico inicial del estado actual. Sigue pendiente el cotejo visual de las seis figuras y la aprobación de la carga.

Se cotejaron visualmente las seis figuras originales con las leyendas de P-002 v6. R-02-04 queda cubierto. La figura 5 ya muestra el 30 % para reducir el tiempo de corrección. La carga sigue pendiente de aprobación.

Se cargó P-002 v6 con la aprobación del autor. El texto y las cuatro tablas coinciden con la propuesta. Las seis imágenes originales se conservaron junto a sus leyendas y se verificó la referencia de Fortinet en la bibliografía.

Se verificaron los títulos inmediatamente encima de las cuatro tablas del capítulo II en Google Docs (2.1 a 2.4) y se actualizaron las menciones en el texto, P-002 y la guía del informe.

2026-11-22 · Se presentó [P-003 v1](propuestas/P-003-capitulo-iii.md) tras revisar el capítulo III en Google Docs con la guía de continuidad. Se contrastó el alcance con I, IX y el estado técnico de master en 19acf70. Pendientes la revisión editorial y la confirmación de las restricciones históricas de plazo y licencias.

2026-11-22 · P-003 v2 incorpora las cuatro precisiones sobre el trabajo y los entornos de prueba. Se documentó la validación conjunta de la recuperación en Bedrock, las consultas al FortiGate y el reporte frente a configuraciones conocidas. La carga en Google Docs sigue pendiente de aprobación.

2026-11-22 · P-003 v3 ordena la generación y la doble validación del script, vincula cláusula, control y evidencia mediante un ejemplo y precisa el contraste del reporte con políticas conocidas. El plazo y las licencias se presentan aparte del motivo para usar el sandbox. Pendiente de aprobación editorial.

P-003 v4 incorpora en III.II los actores del sistema. La tabla 3.1 reúne cuatro roles humanos y las interacciones con Amazon Bedrock y FortiGate. La propuesta sigue pendiente de aprobación para su carga.

2026-11-22 · Se aprobó y cargó P-003 v4 en el capítulo III de Google Docs. Se cotejaron las cuatro secciones, el subtítulo de actores y la tabla 3.1 con la copia de trabajo, incluido su encabezado y sus seis actores. Se comprobó el contenido que precede y sigue al capítulo.

2026-11-22 · Se presentó [P-004 v1](propuestas/P-004-resumen.md) para sustituir el resumen entre la portada y el índice. Pendiente de aprobación editorial.

2026-11-22 · P-004 v1 aprobada, cargada y verificada entre la portada y el índice. Se conservó el identificador de la propuesta.

2026-11-22 · Presentada [P-005 v1](propuestas/P-010-capitulo-iv.md#antecedente-p-005) para el capítulo IV. Se contrastaron los cuatro requisitos y el escenario financiero. Quedan pendientes la modalidad de adopción, el respaldo de los supuestos y el tratamiento de la figura 8 y de las tablas existentes antes de la carga.

2026-11-23 · P-005 v2 abarca IV.I a IV.III. El límite de una eventual carga es el inicio del título IV.IV. Se precisaron la propuesta de valor y las dependencias de proveedores. Pendientes la modalidad de adopción y la aprobación editorial.

2026-11-23 · P-005 v3 precisa la actividad y sus destinatarios en IV.I. IV.III distingue oferta a terceros, sustitutos internos y dependencias de licencias y API. Pendiente de aprobación para la carga hasta el final de IV.III.

2026-11-26 · A pedido del autor se aplicó la skill corregir-pif-ucp al informe vigente. El [reporte de revisión](revisiones/2026-11-26-reporte-revision-pif.md) y su evidencia reúnen 18 observaciones (3 ROJO y 15 AMARILLO), matriz de respuesta y verificación de las 45 entradas bibliográficas (40 obras). Se conservaron las fuentes en .harness; no se editó el informe de Google Docs ni se envió la devolución al docente. Revisión del autor pendiente.
2026-12-06 · Presentada [P-009 v1](propuestas/P-009-capitulo-xiii.md) para OBS-02. Pendientes revisión editorial, versión de entrega y acceso a la comparación.

2026-12-06 · Presentada P-009 v2 con modalidad de entrega y enlace al informe experimental confirmados. Pendientes la revisión de código definitiva y la aprobación editorial.

2026-12-06 · P-009 v2 aprobada y cargada en el informe. Verificados los apartados XIII.I–XIII.III y ambas tablas antes de la conclusión. Pendientes el enlace permanente al commit y el resultado de la prueba de instalación.
