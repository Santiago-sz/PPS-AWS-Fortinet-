# P-008 · Coherencia del alcance en los capítulos IV–VII

Versión 1 · 27 de noviembre de 2026 · Estado editorial: diagnóstico y primera redacción para revisión.

Destino: informe de Google Docs, pestaña t.0. Atiende OBS-03 de la revisión PIF. Lectura del documento vigente: 27/11/2026, revisión `AHj4eMTlbBpF3iJzEpbC38drXAJGAQKWOrEWFmer3afmy11YyKVWetiLpSDzDOATLp5QJOikzMtvHX-LbfE7TwXoztzUx0hKxjEO9cT9P8Y`.

Esta versión localiza las contradicciones, define su tratamiento y presenta una primera redacción para IV.IV. No contiene todavía el reemplazo completo de V, VI y VII, ni una figura competitiva nueva. No autoriza una carga parcial ni permite declarar cerrada OBS-03.

## Estado de los requisitos

| Requisito o control | Google Docs al revisar | Cobertura en P-008 v1 | Fundamento |
|---|---|---|---|
| OBS-03: capacidades coherentes | Contradicciones confirmadas en IV.IV, IV.V, V, VI y VII frente a I, III y IX | Diagnóstico completo de los bloques textuales y tablas; corrección integral pendiente | Se prometen cambios automáticos y auditoría IAM ajenos al alcance vigente |
| R-04-04: mapeo competitivo | Compara el producto por gobernanza IAM, supervisión continua y remediación automática | Primera redacción narrativa; figura y comparación documentada pendientes | Las conclusiones se apoyan en capacidades que el prototipo actual no ofrece |
| R-05-01 a R-05-05: planificación | Etapas, responsables, PERT y riesgos conservan el planteo cloud | Tratamiento propuesto; cronología y reemplazos pendientes | Se planifica construir un producto distinto del descrito en IX |
| R-06-01 a R-06-04: metodología | Prácticas, hitos e indicadores aplicados al alcance anterior | Tratamiento propuesto; redacción y evidencia de pruebas pendientes | Describe scripts de remediación, rollback y respuesta a incidentes |
| R-07-01 a R-07-04: marketing | Presenta CSPM/IAM y automatización de correcciones como oferta del producto | Tratamiento propuesto; reemplazo completo pendiente | El mensaje comercial y la demostración propuesta no coinciden con la experiencia implementada |

## Diagnóstico del documento vigente

Los índices siguientes son posiciones UTF-16 de la lectura indicada; cambian cuando se edita el documento. Los títulos de sección son los localizadores principales. Las citas se reproducen del informe para documentar el diagnóstico.

| Ubicación | Evidencia vigente | Problema y tratamiento necesario |
|---|---|---|
| IV.IV, índice 51106 | «monitoreo continuo, gobernanza IAM, cumplimiento normativo, remediación automática» | Replantear criterios competitivos alrededor de normativa, evidencia, trazabilidad y operación de lectura. Inspeccionar y actualizar también la figura 8 |
| IV.IV, índice 51470 | «el proyecto combina supervisión continua, gobernanza IAM […] y remediación automatizada» | Sustituir la conclusión de ventaja competitiva por una propuesta de valor delimitada, sin superioridad demostrada |
| IV.IV, dimensionamiento, índices 53188–53427 | «EventBridge, parámetros IAM», «Security Score, auditoría IAM», «APIs de Fortinet y AWS Security Hub» | Las funciones dimensionadas no describen el MVP actual. No presentar el tamaño funcional anterior como medición de la versión vigente |
| IV.V, índice 58534 | «la automatización integral de la postura de seguridad (CSPM) y la gestión de identidades (IAM) habrá devuelto íntegramente los recursos» | Revisar alcance y carácter hipotético del escenario. Los supuestos y cálculos financieros requieren el tratamiento separado de OBS-07/08 |
| V.I–V.II, índices 62562–70639 | Fases de línea base cloud, gobernanza de privilegios y acciones correctivas automáticas | Describir evolución de alcance, etapas del producto actual y entregable verificable de cada etapa |
| V.III, índices 70836–71468 | Suarez: «lógica de remediación en Python»; Guglielmone: «Auditoría de la gestión de identidades (IAM)» | Incorporar el reparto confirmado al preparar XII: AWS; FortiGate y políticas; API/interfaz; documentación; investigación y pruebas compartidas |
| V.IV, tabla 9, índices 74225–74609 | Actividades G–I sobre privilegios e IAM; J–L sobre remediación | Revisar actividades, dependencias y duraciones antes de rehacer PERT. No conservar tiempos solo porque ya estén calculados |
| V.V, tabla 10, índices 75502–76370 | Revocación de accesos por remediación, comunicación Security Hub/FortiCNAPP y puntajes mínimos NIST/ISO | Sustituir riesgos del producto anterior por riesgos de lectura, interpretación, generación, conectividad, información y recursos del alcance actual |
| V.VI, tabla 12, índices 76712–78543 | Activación de reglas, rollback de IAM, webhooks, escaneo en tiempo real y Security Score Global | Vincular prevención y contingencia con los riesgos revisados. Mantener coherencia entre los mismos identificadores en ambas tablas |
| VI.I, índices 78892–89865 | Requerimientos CSPM/IAM, Security Hub, Config, Access Analyzer, Audit Manager, FortiCNAPP y Security Fabric; pruebas de remediación y rollback | Describir las prácticas y componentes realmente utilizados. Security Fabric fue descartado según la confirmación del autor |
| VI.II, índices 98044–99091 | Hitos de supervisión continua y ejecución automática de acciones correctivas | Reemplazar por hitos de generación, validación, consultas de lectura, reporte e integración local |
| VI, indicadores, índices 99582–101270 | Tiempo hasta ejecutar remediación, optimización de recursos cloud y mejora de cumplimiento institucional | Proponer indicadores de la auditoría. Separar duración, cobertura de controles y calidad semántica; no afirmar mejoras medidas sin comparación |
| VII.I, índices 101488–102533 | Producto CSPM/IAM; «Las correcciones de bajo riesgo pueden automatizarse» | Presentar el recorrido normativa–auditoría–reporte y dejar toda recomendación a revisión humana |
| VII.II–VII.III, índices 103172–105344 | Administradores cloud; demostración de permiso excesivo; encuesta sobre automatizar correcciones | Revisar perfiles y demostración. La encuesta del planteo inicial aporta antecedentes, sin validar demanda del producto FortiGate ni prometer la función consultada |

La inspección de estas secciones fue textual, incluidos los textos extraídos de celdas. No se verificó visualmente la figura 8 ni las imágenes de Gantt/PERT en este incremento. No se afirma que un término aislado demuestre contradicción: se considera su función en cada pasaje.

## Criterios para corregir las inconsistencias

**Arquitectura de AWS y funciones del producto**

IAM puede describirse como el mecanismo utilizado para limitar los permisos de las funciones y del puente de AWS. Esto no convierte a PostureGuard en una herramienta de auditoría de identidades cloud. De igual manera, los registros operativos y las alarmas del pipeline permiten observar su funcionamiento, sin acreditar monitoreo continuo de la postura de una organización. El catálogo FortiGate incluye verificaciones de administradores del dispositivo; deben distinguirse de una auditoría de IAM de AWS.

**Automatización de la auditoría y tratamiento de remediaciones**

La generación del script, las consultas autorizadas y la elaboración del reporte forman parte de la automatización de la auditoría. Las remediaciones son propuestas. Una aprobación para ejecutar una auditoría tampoco equivale a aprobar ni aplicar cambios en el firewall. Los textos sobre escritura de configuración, activación de reglas o rollback no pueden presentarse como funciones vigentes.

**Historia del proyecto, producto vigente y alternativas futuras**

El planteo amplio de seguridad cloud pertenece a la evolución del proyecto y puede describirse como antecedente. La conversación que precisó RAG, la concentración en FortiGate y la exclusión de Security Fabric deben integrarse con las fechas que el autor pueda respaldar. No convertir una idea descartada en una función futura comprometida. Las oportunidades de ampliación se describirán en XI como hipótesis cuando corresponda.

**Alcance de los resultados y de la evidencia**

La primera prueba real documentada corresponde al recorrido híbrido del 21/11/2026, con observaciones de calidad pendientes en su registro. El autor confirmó corridas posteriores en el laboratorio de AWS. Esa confirmación permite describir la actividad, pero para actualizar resultados de testing se necesitan condiciones, versión y registros de esas corridas. Tampoco equivale a demostrar ahorro de tiempo, rentabilidad, mejora de la postura o superioridad competitiva.

Las redacciones vigentes se revisan por capítulo en el [índice de propuestas](README.md). Este archivo conserva el diagnóstico histórico de OBS-03.

## Matriz de objetivo, funcionalidad, evidencia y estado

Matriz de trabajo para mantener coherencia durante las próximas redacciones. Su numeración y ubicación dentro del informe se decidirán al integrar los capítulos; no se presenta como tabla ya cargada.

| Objetivo actual | Funcionalidad relacionada | Evidencia | Estado y límite |
|---|---|---|---|
| Utilizar una normativa como entrada | Carga PDF/DOCX y generación de controles/script | Código del generador, GUI/API y primera prueba documentada | Implementación y ejecución histórica; no implica cubrir todas las cláusulas de toda normativa |
| Consultar la configuración de forma acotada | GET sobre catálogo autorizado, validación estática y revalidación independiente | Contrato y cliente FortiGate/toolkit del checkout | Implementación inspeccionada; no habilita aplicar configuración |
| Explicar cada resultado | Relación entre cláusula, control y evidencia del reporte | Toolkit y anexo G | Recorrido documentado con defectos de interpretación señalados |
| Asistir al responsable del equipo | Consulta de hallazgos y propuestas de remediación | GUI/API, validación local y anexo G | Revisión humana necesaria; sin ejecución de recomendaciones |
| Evaluar el prototipo en distintos entornos | Integración local, prueba híbrida y corridas de laboratorio AWS | Registros históricos y confirmación del autor para las corridas posteriores | No confundir evidencia sintética, prueba productiva y laboratorio; faltan detalles de las últimas corridas |
| Delimitar el desarrollo viable | Exclusión de Security Fabric por el tiempo de preparación de información validada para RAG | Experiencia confirmada por el autor en P-007 | Decisión de alcance; no es una integración entregada ni una función futura prometida |

## Secuencia de corrección y datos pendientes

1. Precisar la cronología del cambio de alcance y qué partes del planteo inicial llegaron a probarse. No reconstruir hechos únicamente a partir del plan.
2. Corregir IV.IV y su figura. Coordinar dimensionamiento y escenario financiero con OBS-07/08 para no conservar una medición del producto anterior como si describiera el actual.
3. Reescribir V: etapas y entregables, MVP, reparto real de tareas, cronograma, dependencias, riesgos y contingencias. Confirmar si Gantt/PERT corresponden al plan inicial o a una revisión posterior; no inventar fechas ni duraciones.
4. Reescribir VI con prácticas aplicadas y trazabilidad. Vincular las pruebas con sus registros; aprovechar esta corrección para atender OBS-04 sin declarar resultados no consultados. Corregir también la numeración repetida «VI.I» del apartado de configuración.
5. Actualizar VII, conservando la estructura de producto, perfiles, promoción y canales. La demostración propuesta debe seguir la carga de normativa y revisión de hallazgos, con datos sintéticos o anonimizados.
6. Revisar las figuras, celdas y referencias cruzadas del conjunto; buscar contradicciones residuales en todo el informe antes de cerrar OBS-03.

Consultas realizadas al autor: mes aproximado de la conversación con el Ing. Lapertosa; estado real de las ideas de IAM, Security Hub/FortiCNAPP y remediación; vigencia y ubicación de Gantt/PERT actualizados. La redacción preliminar de IV.IV puede revisarse mientras llegan esas respuestas.

## Fuentes y decisiones

- [Revisión PIF](../revisiones/2026-11-26-reporte-revision-pif.md): OBS-03; intersecciones con OBS-04, 07 y 08.
- [P-005](P-010-capitulo-iv.md#antecedente-p-005): IV.I–IV.III ya corregidos; su autorización anterior no cubre IV.IV.
- [P-007](P-007-capitulo-xii.md): experiencia confirmada sobre alcance, trabajo del equipo, harness engineering y pruebas.
- Requisitos de [IV](../requisitos/04-modelo-de-negocios.md), [V](../requisitos/05-planificacion.md), [VI](../requisitos/06-metodologias-de-gestion.md) y [VII](../requisitos/07-marketing.md).
- [E-002](../evidencia/E-002-primera-prueba-real.md): registro de la primera corrida y sus límites.
- [Contrato](../../AGENTS.md), [cliente FortiGate](../../audit-engine/executor/fortigate_client.py) y [toolkit](../../audit-engine/executor/toolkit.py): restricciones y relación entre hallazgo y propuesta de remediación. Inspección local desde HEAD `bc90b72`; sin repetir pruebas.

No se investigaron nuevas capacidades ni precios de competidores en este incremento. La primera redacción propone criterios de comparación sin ampliar las afirmaciones de fabricantes ya tratadas en IV.III. Antes de construir un nuevo cuadro comparativo de productos será necesario verificar sus fuentes y versiones.

## Aprobación y carga

Revisión editorial pendiente. El pedido actual es revisar la inconsistencia; no se editó Google Docs. La autorización de carga de P-007 no se extiende a P-008. Presentar los bloques completos que se vayan a aplicar y registrar su aprobación antes de cargarlos. OBS-03 sigue abierta.
