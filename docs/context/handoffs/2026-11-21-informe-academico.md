# Organización del informe académico

## Hito — 27 de noviembre de 2026: revisión de OBS-03

- Pedido: revisar el punto rojo de inconsistencias, continuando el informe.
- Google Docs releído en t.0; P-008 v1 registra catorce grupos de contradicciones
  IV–VII y cruces con tablas de funciones/PERT/riesgos/contingencias, indicadores,
  marketing y encuesta inicial. Incluye primera redacción narrativa de IV.IV y
  matriz objetivo–funcionalidad–evidencia–estado. No contiene reemplazos completos
  de V–VII ni figura nueva; OBS-03 abierta y carga no autorizada por este pedido.
- Consultas pendientes: mes aproximado de conversación con Lapertosa, qué partes
  de IAM/Security Hub/FortiCNAPP/remediación llegaron a probarse, y vigencia de
  Gantt/PERT. No convertir estimaciones iniciales en fechas reales.
- Se conserva P-005 IV.I–III ya aplicada y P-007 XII. La corrección de cifras
  financieras se coordina con OBS-07/08; testing con OBS-04. Inspección textual
  de celdas, sin examen visual de figuras ni nuevas afirmaciones de competidores.
- Rama feature/informe-academico, HEAD bc90b72; índice inicialmente vacío.
  Cambios preexistentes en .gitignore, handoffs/índices, P-003/004/005/007,
  README/registro y revisiones conservados. Propios: P-008 y adiciones a índice,
  registro y este handoff. Skills: google-drive:google-docs, pages:write-page,
  pps-handoff y pps-review. Excepción documental TDD; sin suites del producto.
- Sin edición remota, push ni merge. Próximo paso: recibir precisiones del
  autor, revisar el diagnóstico y desarrollar los bloques completos por capítulo.
- Verificaciones ejecutadas: requisitos y estructura de P-008, once enlaces
  locales válidos, UTF-8 y formato correctos; diff sin errores de espacios.

## Hito — 27 de noviembre de 2026: P-007 v3 cargada y verificada

- Autorización vigente: «Ahora implementa esto en el informe de google docs».
  P-007 v3 aplicada en t.0 después de XI y antes de la conclusión. Se insertó
  solo el texto del capítulo: 56 párrafos, coincidencia exacta comprobada.
- Escritura protegida con requiredRevisionId. Revisión final:
  AHj4eMRHFuPbPtZ12OPsng1kR-G2ad3ANemtHDdvyQ2WseeVUP8saLZeqGyDFsegw7lwoi2uYvGBQiTodU8WJHnP9j3QGoT8vXh3gihrCso.
  Los 823 elementos exteriores conservan contenido y estilos, normalizados sus
  índices. PDF de 161 páginas: XII en 117–127, impresas 116–126. Inspección
  visual de PDF 117,124,127,128 y extracción de texto de las once páginas XII.
- TDD documental: contenido y formato verificados, sin pruebas del producto.
  Primera descarga PDF bloqueada por red; reintento escalado aprobado y correcto.
  Temporales fuera del repositorio. Skills: google-drive:google-docs,
  pps-handoff y pps-review.
- Mismos rama y HEAD bc90b72; cambios preexistentes conservados. Propios: estados
  de P-007 e índices, entradas de registro y este handoff. Sin push ni merge.
- OBS-01 subsanada en contenido; índice general pendiente al completar estructura.
  Próximo paso: preparar XIII (OBS-02) y corregir coherencia IV–VII (OBS-03).

## Hito — 27 de noviembre de 2026: P-007 v3, consultas resueltas

- El autor precisó harness engineering para desarrollar el repositorio, confirmó
  corridas realizadas en el laboratorio AWS y explicó que reunir información
  de calidad y validada para la Knowledge Base requería demasiado tiempo para
  sostener la incorporación prevista de Security Fabric; se descartó del alcance.
- P-007 v3 incorpora las tres precisiones y conserva la extensión de la propuesta.
  No asigna resultados, fechas ni componentes concretos a las corridas de AWS.
  Próximo paso: revisión editorial de v3; para ampliar evidencia de pruebas,
  obtener registros y condiciones. OBS-01 pendiente de aprobación y carga.
- Rama feature/informe-academico, HEAD bc90b72; cambios iniciales conservados.
  Propios: actualización de P-007, índice de propuestas, registro y este handoff.
- Skills: pages:write-page, pps-handoff y pps-review. Excepción documental TDD;
  controles de contenido, enlaces y diff; sin suites de código ni acciones AWS.
  Sin edición remota, push o merge; aprobación editorial pendiente.

## Hito — 27 de noviembre de 2026: P-007 v2 con experiencias confirmadas

- El autor respondió las seis preguntas y pidió conservar el detalle; autorizó
  completar el análisis de la primera prueba con la información disponible.
- P-007 v2 incorpora investigación por etapas, tareas individuales y conjuntas,
  coordinación semanal, desfase de Trello e informe, cambio de alcance y RAG,
  aprendizaje de harness, permisos y conectividad. Se utiliza el relato del
  autor para experiencias y E-002/anexo G para las observaciones de la corrida.
- Se solicitaron precisiones sobre «harness» y nuevas pruebas en AWS. Sigue
  sin detalle la limitación concreta de carga de la Knowledge Base. El cambio
  de entorno comunicado no se presenta como una corrida verificada ni una
  corrección de los hallazgos. No se confunde laboratorio con sandbox de scripts.
- Misma rama y HEAD de inicio que el hito previo. Todos los cambios de ese
  hito eran preexistentes en este turno; propios: ampliación de P-007 y entradas
  en índice de propuestas, registro y este handoff. Índice Git inicial vacío.
- Skills: pages:write-page, pps-handoff y pps-review. Excepción documental TDD;
  validación de contenido, enlaces, codificación y diff; sin tests del producto.
- P-007 v2 presentada para revisión; sin aprobación editorial, carga remota,
  push ni merge. Próximo paso: precisar las respuestas y revisar el texto antes
  de su carga. OBS-01 permanece abierta, igual que OBS-02 y OBS-03.
- Comprobaciones ejecutadas: 2.522 palabras en el texto, seis enlaces válidos,
  requisitos, nombres, UTF-8 y formato correctos; git diff --check de las rutas
  afectadas sin errores. Sin comprobación visual remota ni commit en este turno.

## Hito — 27 de noviembre de 2026: correcciones prioritarias ROJO

- Pedido: continuar el informe a partir de la revisión PIF, primero los rojos.
- Orden de trabajo: OBS-01 (XII), OBS-02 (XIII), OBS-03 (alcance IV–VII).
  P-007 v1 preparada y presentada para revisar XII; las otras dos continúan
  pendientes. No se declara cerrada ninguna observación.
- Lectura actual del Google Docs, pestaña t.0: XII/XIII siguen ausentes y
  persiste la promesa de acciones correctivas automáticas. Fuentes de XII:
  anexo G, E-002, validación local histórica y contrato/decisiones del proyecto.
- Pendiente respuesta del autor sobre aprendizajes de organización del equipo;
  no se inventaron experiencias personales ni responsabilidades individuales.
- Rama feature/informe-academico; HEAD inicial bc90b723c61f2a1cc42460aaa9c1ab63181237ac;
  base común con master 3d355bbfe6b67cd9c3fdc37191a42014751aa6a9.
  Índice inicial vacío. Preexistentes: .gitignore, este handoff y su índice,
  README del informe, P-003/P-004/P-005, registro, revisiones y plan de tres
  semanas. Propios: P-007 y adiciones en índice de propuestas, registro y handoff.
- Skills: pps-handoff, google-drive:google-docs, pages:write-page y pps-review.
  TDD documental: controles de contenido, enlaces y diff; sin suites de código.
- Google Docs sin editar. Aprobación editorial y merge pendientes; sin push.
  Próximo paso: revisar P-007 con el autor, incorporar sus precisiones y
  preparar XIII con inventario comprobado y revisión de entrega identificada.

## Hito — 26 de noviembre de 2026: reporte de revisión mediante skill PIF

- Pedido: ejecutar la skill que genera el reporte sobre el informe vigente.
- Estado: reporte y evidencia en [revisiones](../../../informe/revisiones/README.md).
  Son 18 observaciones (3 ROJO, 15 AMARILLO), con matriz de respuesta.
  Word local: `.harness/pif-2026-11-26/Reporte-revision-PostureGuard-2026-11-26.docx`.
- Fuente: Google Docs leído nuevamente y PDF exportado de 149 páginas.
  Modificación informada por Drive: 2026-11-25 22:43:56 UTC; hash y revisión
  de fuente registrados en el reporte y la evidencia JSON.
- Rama conservada: `feature/informe-academico`; HEAD `bc90b72`, base común
  `3d355bb`. Cambios anteriores de `.gitignore`, README del informe, propuestas
  P-003/P-004/P-005, registro, handoffs e índice preservados. Plan de tres semanas
  sin seguimiento ya existente. Propios: `informe/revisiones/` y enlaces/entradas
  añadidos en README, registro y este handoff.
- Hallazgos centrales: XII/XIII ausentes y contradicción de alcance IV–VII
  frente a auditoría FortiGate de lectura. 45 entradas bibliográficas, 40 obras
  (cinco pares duplicados); 27 entradas verificadas, 10 con discrepancias y
  8 parciales. Sin referencias clasificadas como fabricadas o no localizadas.
- Skills utilizadas: corregir-pif-ucp, pps-review, pps-handoff, google-docs y
  write-page (prosa local conforme al destino establecido en el repositorio).
  No se ejecutó el flujo Maker–Checker completo del harness ni subagentes.
- Verificación documental: extracción PDF, controles auxiliares de formato,
  coherencia y citas, consulta web de referencias y GitHub, inspección de muestras
  PDF y reglamento, recálculo financiero y coincidencia literal normalizada de
  las citas. El detector automático omitió Referencias; se descartó ese falso
  positivo y se hizo inventario manual. Primer intento de extracción afectado
  por salida CP1252; repetido con `-X utf8`, correcto. No hay TDD de código.
- Dependencias instaladas en `.venv-harness` para la revisión; fuentes y
  resultados intermedios en `.harness`, ambos ignorados. Sin pruebas del producto,
  operaciones AWS/FortiGate, edición del Google Docs, envío al docente ni push.
- Pendientes: revisión del autor, priorizar propuestas y obtener autorización
  específica antes de corregir el documento de entrega. El formato renderizado
  del Word no se comprobó por falta de LibreOffice; estructura y contenido sí.
  Reporte sin commit; revisión y merge pendientes, sin autorización vigente.

## Hito vigente — 25 de noviembre de 2026: carga parcial de P-006

- Pedido y autorización: aplicar solo X, XI, conclusión y anexo; preservar
  apartados ajenos a los cambios. Se cargaron los bloques 5–8 de P-006 v1.
- Estado: carga aprobada completada y verificada en Google Docs, pestaña t.0.
  Detalle, revisión y evidencia en [E-003](../../../informe/evidencia/E-003-carga-parcial-P-006.md).
- Rama: feature/informe-academico; HEAD inicial 9e34039, base común con master
  3d355bb. Misma tarea académica; sin cambio de rama.
- Se preservaron X.I–X.VI, XI.I–XI.IV, las nueve categorías del Canvas y A–F.
  G incluye ocho capturas originales y dos tablas nativas completas. El Word
  fuente y los capítulos I–IX no recibieron ediciones.
- Verificación: textos cotejados con P-006, 80 celdas del anexo cotejadas con
  el Word, ocho imágenes sin duplicados; inspección visual de imágenes y PDF.
  PDF final de 149 páginas; G.2 completa en dos páginas, leyendas sin cortes.
- Pendientes: resumen, III, VI, IX y precisiones del Word original; no aprobados
  por este pedido. Índice general por actualizar al cerrar las revisiones.
- Propios: estado de P-006, E-003, enlaces de índices y nuevas entradas de registro
  y handoff. Preexistentes sin incorporar: cambios previos del registro/handoff,
  índices generales, informe/README, P-003/P-004/P-005 y plan-tres-semanas.
- Skills: google-drive:google-docs, pps-handoff y pps-review. TDD documental;
  sin tests del producto, despliegues ni operaciones sobre AWS/FortiGate.
- Próximo paso: informar la carga y esperar instrucciones para los apartados
  restantes. Sin permiso de push o merge. Capturas y PDF en temporales, fuera de Git.

## Hito vigente — 25 de noviembre de 2026: P-006

- Estado: propuesta preparada y presentada para revisión editorial; sin carga
  en Google Docs. Continuar con [P-006 v1](../../../informe/propuestas/P-006-primera-prueba-real.md).
- Objetivo: incorporar la primera prueba productiva en los apartados señalados
  en la revisión previa, con texto completo, resultados, limitaciones y anexo.
- Rama comprobada: feature/informe-academico; HEAD de inicio 8a9aa87; base común
  con master 3d355bb. Se continúa la misma tarea; no se abrió otra rama.
- Preexistentes: modificaciones en este handoff, su índice, informe/README.md,
  P-003, P-004, P-005 y registro.md; plan-tres-semanas sin seguimiento. Se
  conservaron y no se incorporan a commits de esta propuesta.
- Propios: P-006, E-002, enlaces en los índices de propuestas y evidencia, y
  entradas añadidas en registro y este handoff. No se modificó código.
- Fuentes: informe principal y registro de la prueba del 21/11, reconsultados
  mediante Google Drive el 25/11. Detalle y límites en E-002.
- Decisiones: conservar 8 aprobados/4 fallidos como resultado histórico;
  distinguir ejecución híbrida, calidad semántica y cobertura del manifiesto.
  No afirmar corregidos los defectos. No se inspeccionaron las imágenes.
- Reproducibilidad pendiente: commit usado y versión FortiOS no consignados;
  run_executor_local.py no aparece en scripts del checkout local.
- Skills: google-drive:google-docs, pps-handoff y pps-review.
- TDD: excepción documental; no se ejecutan suites del producto. Validar
  enlaces, cifras, codificación y diff antes de registrar el cierre.
- Verificación final: cuatro archivos y 25 enlaces locales; nueve bloques y
  tres tablas; cifras, UTF-8 y espacios correctos. Diff propio sin errores.
  El diff global señala una línea vacía final preexistente en informe/README.md.
  El venv de raíz no existe; control repetido con Python 3.11 instalado.
- Próximo paso: revisión de P-006 por el autor, con alcance de aprobación
  separado para informe y documento de evidencia; después preparar la carga
  y cotejar imágenes y formato. Merge y push de este incremento no autorizados.

- Fecha e identificador: 2026-11-21, informe-academico.
- Estado: estructura y contexto inicial creados; revisión del autor pendiente.
- Estado vigente: base documental integrada en `master`; continuación en
  `feature/informe-academico` desde `3d355bb`, según autorización posterior.
- Objetivo: conservar requisitos, investigación, evidencia, propuestas y contexto
  del informe académico en `/informe`, vinculados con el desarrollo del proyecto.
- Contexto de detalle y siguiente paso: [informe/contexto.md](../../../informe/contexto.md).
- Aceptación: carpeta navegable con fuentes, acuerdos y trazabilidad inicial;
  cambios de Google Docs sujetos a presentación y aprobación previa del autor.
- Rama encontrada: `feature/local-functional-validation`; HEAD `5b50e8d`;
  `master` local `96a99f7`. Árbol e índice inicialmente limpios.
- Cambios propios: `informe/`, este handoff y enlaces en índices documentales.
  No hay cambios preexistentes sin commit. No se cambió de rama ni se incorporó
  este trabajo a commits de validación funcional. No se creó otra rama mientras
  la integración anterior sigue pendiente según AGENTS.md, sección 11.
- Fuentes: informe Google Docs y reglamento aportados por el autor; instrucciones,
  contexto y handoff de validación funcional del repositorio.
- Skills de esta organización: pps-handoff y pps-review. La lectura previa del
  informe utilizó google-drive:google-docs.
- TDD: excepción documental; no hay comportamiento ejecutable modificado.
  Comprobaciones ejecutadas: 11 archivos Markdown y 67 enlaces locales sin
  errores; sin caracteres de reemplazo UTF-8; contenido y diff revisados;
  `git diff --check` correcto. No se ejecutaron pytest, evals ni Terraform.
- Autorizaciones: crear la estructura local y conservar contexto. No se aprueban
  por inferencia las responsabilidades propuestas, cambios remotos o merges.
- Pendientes: confirmar responsabilidades, diagnóstico por capítulo y matriz
  completa; resolver integración anterior antes de abrir otra rama de trabajo.
- Revisión y merge pendientes; sin commit ni push de este incremento.

## Incremento: requisitos de capítulos — 2026-11-21

- Pedido explícito: definir requisitos para todos los capítulos dentro de
  `informe/requisitos/`.
- Se añadieron trece fichas y se actualizaron índice, contexto y registro.
  Fuente reconsultada: arts. 22.4 y 24.3 del reglamento adjunto, páginas 9 a 15
  del PDF. Se separan temario obligatorio y criterios específicos del proyecto.
- Los archivos sin commit de la organización inicial ya existían al comenzar
  este incremento y se conservaron. Rama y HEAD sin cambios; sin nuevas
  operaciones Git de escritura.
- Skills: pps-handoff y pps-review, ya consultadas para esta tarea.
- Cumplimiento de Google Docs todavía sin comprobar por requisito; no hay
  aprobación ni carga de cambios en el documento.
- Pendiente: revisión del autor y diagnóstico por capítulo. Se mantiene la
  excepción documental de TDD; no hay cambios de código ejecutable.
- Verificación: 13 fichas y 53 requisitos únicos, referencias reglamentarias,
  apartados e índice completos; 21 Markdown y 84 enlaces locales sin errores;
  `git diff --check` correcto. Primer comando afectado por acentos en stdin de
  PowerShell; repetición con escapes Unicode aprobada, sin modificar requisitos.

## Publicación autorizada — 2026-11-21

- Solicitud expresa del autor: subir los cambios al repositorio.
- Alcance: commit documental y push a `origin/feature/local-functional-validation`
  de `/informe`, los índices y este handoff. La rama actual conserva sus commits
  anteriores de validación; no se crea otra rama ni se reescribe el historial.
- Se sustituye el estado anterior de conservar este incremento sin commit ni
  push. Merge en `master` y cambios en Google Docs siguen sin autorización.
- Revisar el índice, verificar enlaces y `git diff --check`, y comprobar que la
  referencia remota coincida con HEAD después del push. Resultado aún pendiente
  al redactar esta entrada previa al commit.
- Verificación previa al commit: 24 archivos Markdown y 121 enlaces locales
  comprobados; 13 capítulos y 53 requisitos únicos; `git diff --check` correcto.
- Resultado: `266b402` creado y publicado correctamente en
  `origin/feature/local-functional-validation`; seguimiento remoto configurado.
  La comprobación del índice detectó líneas vacías finales en las trece fichas;
  se corrigieron antes del commit y `git diff --cached --check` quedó limpio.
  Este resultado se guarda en un commit documental de seguimiento. Merge en
  `master` pendiente de autorización; Google Docs sin cambios.

## Merge autorizado y continuidad — 2026-11-21

- Autorización explícita del autor: merge a `master` y nueva rama para el informe.
- Origen integrado: `feature/local-functional-validation`, último commit
  `286c172`; destino: `master`, merge `3d355bb`, publicado en `origin/master`.
- Nueva rama: `feature/informe-academico`, creada desde `master` en `3d355bb`.
  Reutilizarla para continuar el informe. No hay cambios preexistentes pendientes.
- Limpieza realizada: rama anterior eliminada localmente con `git branch -d` y
  en el remoto, después de comprobar que sus commits estaban integrados y que
  esa integración estaba publicada en `origin/master`.
- Skills: pps-review y pps-handoff. Comprobaciones: fetch, sincronización de
  ramas, diff documental, merge sin conflictos, árbol idéntico al origen y
  comprobación de ancestros antes de la limpieza. No se modificó código ni se
  ejecutaron suites del producto para esta operación documental/Git.
- Esta entrada y el contexto registran el resultado desde la nueva rama. Merge
  futuro de sus cambios pendiente de revisión y autorización. Google Docs intacto.
- Próximo paso académico: confirmar responsabilidades del agente y revisar
  cumplimiento de requisitos por capítulo con propuestas previas a su carga.

## Revisión del capítulo I

Estado vigente: P-001 v3 incorpora las confirmaciones del autor sobre cronología, alcance y contribuciones institucionales. Próximo paso: revisión editorial de la versión completa.

Desde la base limpia `b262cff` de la rama del informe se consultó el capítulo y su tabla de diferenciales con Google Docs. La [propuesta P-001](../../../informe/propuestas/P-001-capitulo-i.md) reúne los seis requisitos, sus hallazgos y el reemplazo propuesto. Próximo paso: resolver las consultas con los autores y revisar la propuesta antes de cualquier carga. El cambio es documental y el merge está pendiente.
El autor resolvió la consulta de alcance. Continuar con P-001 v2 en informe/propuestas y consultar las atribuciones institucionales pendientes antes de cerrar el capítulo.

Al retomar, usar P-001 v6, pendiente de aprobación editorial. Incluye la función opcional del RAG, el ejemplo de verificación manual, el Golden Circle y la tabla de diferenciales contextualizada. Emplear «reporte» para los resultados exportables de PostureGuard. Para nuevas propuestas, partir de la [plantilla acordada](../../../informe/propuestas/plantilla.md).

Por pedido del autor, I.I de P-001 incorpora el apartado «Contexto real del proyecto (institucional, social y empresarial)» antes de I.II. El texto recoge el papel de ZConsulting y de la institución pública en las pruebas. La carga del capítulo completo en Google Docs sigue en pausa. Se usó la guía pps-handoff.

El autor autorizó la carga completa de P-001 v6. Se verificaron en la pestaña t.0 los 34 párrafos de I.I a I.V, las 15 celdas de la tabla 1 y ambas entradas bibliográficas. La paginación queda pendiente de revisión visual.

Se presentó [P-002 v1](../../../informe/propuestas/P-002-capitulo-ii.md) tras revisar II.I a II.VI en Google Docs. La encuesta corresponde al planteo cloud inicial. Quedan pendientes el respaldo de las diez respuestas, las fechas de aplicación, el cotejo de las figuras y la revisión editorial antes de la carga.

P-002 v2 incorpora la convocatoria interuniversitaria y las consultas a operadores FortiGate confirmadas por el autor. Se cotejaron las diez respuestas con Google Forms y se corrigió en la propuesta la frecuencia de reducción del tiempo de corrección (3 de 10). Pendientes la revisión visual de las figuras y la aprobación editorial.

P-002 v3 recupera las fuentes secundarias identificadas en II.I del informe y su uso en II.V. La revisión editorial y la carga siguen pendientes.

P-002 v4 incorpora en II.V la comparación de ocho alternativas cloud, su relación con la revisión de FortiGate y seis segmentos de organizaciones potencialmente beneficiarias. Pendiente de revisión y carga.

P-002 v5 precisa la participación del personal FortiGate, documenta las fuentes de la comparación, incluye seis leyendas y amplía la conclusión. Se guardó la preferencia de atribución en la guía del informe. Pendientes la revisión visual de las figuras y la carga aprobada.

P-002 v6 precisa las citas institucionales, el alcance de la muestra y el reporte por auditoría. La nota metodológica documenta las selecciones adicionales en las preguntas 5 y 9. La matriz distingue el diagnóstico inicial del estado actual. Sigue pendiente el cotejo visual de las seis figuras y la aprobación de la carga.

Se cotejaron visualmente las seis figuras originales con las leyendas de P-002 v6. R-02-04 queda cubierto. La figura 5 ya muestra el 30 % para reducir el tiempo de corrección. La carga sigue pendiente de aprobación.

Se cargó P-002 v6 con la aprobación del autor. El texto y las cuatro tablas coinciden con la propuesta. Las seis imágenes originales se conservaron junto a sus leyendas y se verificó la referencia de Fortinet en la bibliografía.

Se verificaron los títulos inmediatamente encima de las cuatro tablas del capítulo II en Google Docs (2.1 a 2.4) y se actualizaron las menciones en el texto, P-002 y la guía del informe.

2026-11-22 · Se presentó [P-003 v1](../../../informe/propuestas/P-003-capitulo-iii.md) tras revisar el capítulo III en Google Docs con la guía de continuidad. Se contrastó el alcance con I, IX y el estado técnico de master en 19acf70. Pendientes la revisión editorial y la confirmación de las restricciones históricas de plazo y licencias.

2026-11-22 · P-003 v2 incorpora las cuatro precisiones sobre el trabajo y los entornos de prueba. Se documentó la validación conjunta de la recuperación en Bedrock, las consultas al FortiGate y el reporte frente a configuraciones conocidas. La carga en Google Docs sigue pendiente de aprobación.

2026-11-22 · P-003 v3 ordena la generación y la doble validación del script, vincula cláusula, control y evidencia mediante un ejemplo y precisa el contraste del reporte con políticas conocidas. El plazo y las licencias se presentan aparte del motivo para usar el sandbox. Pendiente de aprobación editorial.

P-003 v4 incorpora en III.II los actores del sistema. La tabla 3.1 reúne cuatro roles humanos y las interacciones con Amazon Bedrock y FortiGate. La propuesta sigue pendiente de aprobación para su carga.

2026-11-22 · Se aprobó y cargó P-003 v4 en el capítulo III de Google Docs. Se cotejaron las cuatro secciones, el subtítulo de actores y la tabla 3.1 con la copia de trabajo, incluido su encabezado y sus seis actores. Se comprobó el contenido que precede y sigue al capítulo.

2026-11-22 · Presentada [P-005 v1](../../../informe/propuestas/P-010-capitulo-iv.md#antecedente-p-005) para el capítulo IV. Se contrastaron los cuatro requisitos y el escenario financiero. Quedan pendientes la modalidad de adopción, el respaldo de los supuestos y el tratamiento de la figura 8 y de las tablas existentes antes de la carga.

2026-11-23 · P-005 v2 abarca IV.I a IV.III. El límite de una eventual carga es el inicio del título IV.IV. Se precisaron la propuesta de valor y las dependencias de proveedores. Pendientes la modalidad de adopción y la aprobación editorial.

2026-11-23 · P-005 v3 precisa la actividad y sus destinatarios en IV.I. IV.III distingue oferta a terceros, sustitutos internos y dependencias de licencias y API. Pendiente de aprobación para la carga hasta el final de IV.III.

2026-11-23 · P-005 v4 recupera los seis apartados de IV.III del Google Docs y actualiza el análisis al alcance FortiGate de solo lectura. F-005 documenta las fuentes primarias de FireMon y Fortinet. Control documental manual de alcance, enlaces locales, subtítulos y diff. Pendiente la revisión editorial antes de la carga.

## Integración del 12 de diciembre de 2026

Con autorización explícita del desarrollador, se publicó en master el merge 96bb560 de feature/informe-academico hasta b42bfa7. Se verificaron las exclusiones de ambas ramas, los enlaces del índice de handoffs, el JSON de evidencia y el diff preparado. Tras confirmar la integración en origin/master se eliminaron las ramas local y remota feature/informe-academico.
