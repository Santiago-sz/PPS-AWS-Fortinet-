# P-011 · Capítulo V · Planificación

Versión 6 · 10/12/2026 · Aprobada, cargada y verificada. Destino: capítulo V del informe, pestaña t.0. Observación: OBS-03. Carga autorizada por el autor. Se cotejaron los siete apartados y las tablas 5.1, 10 y 12. Se verificó la conservación del Gantt, el PERT y la escala de la tabla 11.

## Texto propuesto

### 5.1. Definición de las etapas del proyecto

El proyecto se encuadra en la modalidad 23.2, Diseño y Desarrollo de un Sistema de Información. El relevamiento identifica una necesidad concreta del personal de redes: justificar si una política del firewall satisface una cláusula de la normativa institucional. El diseño traduce esa necesidad en tres componentes que permiten generar las comprobaciones, ejecutarlas con permisos de lectura y revisar sus resultados.

La planificación se organiza alrededor del recorrido que sigue una normativa hasta que el personal técnico puede revisar los hallazgos. El relevamiento delimita qué datos de FortiGate permiten comprobar una cláusula. A partir de esa definición se desarrollan la generación del script, su ejecución con acceso de lectura y la presentación del reporte. La validación integra estos componentes y contrasta sus resultados con la configuración conocida del equipo.

### 5.2. Descripción de los entregables de cada etapa

| Etapa | Entregable | Criterio de revisión |
|---|---|---|
| Relevamiento | Alcance de la auditoría y catálogo de consultas autorizadas | Identificar qué datos se pueden obtener del equipo para revisar una política. |
| Generación | Generador de scripts a partir de normativas PDF o DOCX | Comprobar que el script generado cumple las reglas de validación estática. |
| Ejecución | Ejecutor de auditorías y reporte de hallazgos | Verificar la integridad del script y su validación independiente antes de consultar el firewall. Revisar la cláusula y la evidencia asociadas al resultado. |
| Consulta local | API local e interfaz de escritorio | Abrir la auditoría y examinar sus hallazgos y recomendaciones desde la interfaz. |
| Validación integrada | Registro de la prueba y de las discrepancias detectadas | Seguir un control desde la normativa hasta el reporte y contrastar la interpretación con los datos del equipo. |

*Tabla 5.1. Entregables y criterios de revisión por etapa.*

### 5.3. Organización del equipo

Jorge Santiago Suarez se especializó en la infraestructura de AWS. Hector Santiago Guglielmone trabajó sobre FortiGate y sus políticas, desarrolló la API local y la interfaz de escritorio y tuvo a su cargo la documentación. Ambos investigaron el uso de inteligencia artificial, realizaron las consultas de presupuesto a AWS y participaron en las pruebas de Bedrock, la API y la interfaz. Esta distribución se documenta en el capítulo XII.

### 5.4. Cronograma del proyecto

La generación requiere una normativa de entrada. La ejecución requiere un script validado y acceso de lectura al equipo. La revisión técnica requiere el reporte y una referencia que permita contrastar los hallazgos. Estas dependencias describen el orden de integración de los componentes.
El 15 de noviembre de 2026 el equipo realizó una prueba en el entorno productivo de la organización. El 21 de noviembre realizó la prueba documentada en el anexo G: generó el script en AWS, ejecutó la auditoría desde una estación Windows con acceso al FortiGate e importó el reporte para revisarlo en la aplicación de escritorio.

Los diagramas y las estimaciones de duración que siguen corresponden a la planificación original del proyecto.

### 5.5. Descripción del producto mínimo viable

El prototipo permite partir de una normativa, generar y validar un script, consultar la configuración de FortiGate con permisos de lectura y revisar un reporte que relaciona los hallazgos con sus cláusulas. El personal técnico evalúa la evidencia y decide el tratamiento de las recomendaciones. La prueba del 21 de noviembre permitió observar tanto el funcionamiento del recorrido como discrepancias en la interpretación de algunos controles.

En el anexo G se documenta cómo el equipo utilizó una normativa, obtuvo un reporte y revisó los resultados de sus controles. La cobertura depende de los datos que se pueden consultar en el FortiGate. Cuando una cláusula exige evidencia administrativa o la configuración admite más de una interpretación, el responsable debe completar la revisión antes de decidir si corresponde una corrección.

### 5.6. Identificación de riesgos

La planificación considera cinco situaciones que pueden afectar la entrega o la calidad de una auditoría. Los riesgos se identifican por el efecto observable sobre el trabajo del equipo. Estos mismos identificadores permiten localizar la respuesta prevista en la tabla 12.

| ID | Riesgo | Probabilidad | Impacto | Nivel de riesgo | Fundamento |
|---|---|---|---|---|---|
| R1 | Interpretación incorrecta de una cláusula | Alta (3) | Alto (3) | 9 · Alto | El anexo G registra discrepancias de interpretación. Un hallazgo puede parecer válido y orientar una decisión equivocada si se acepta sin revisar su evidencia. |
| R2 | Conectividad o permisos insuficientes | Media (2) | Alto (3) | 6 · Alto | La consulta depende de una ruta disponible al equipo y de permisos suficientes. Una interrupción de la conexión puede impedir completar la auditoría; un permiso faltante puede dejar un control sin evidencia. |
| R3 | Demora en la integración de componentes | Media (2) | Medio (2) | 4 · Medio | El reporte depende de la coordinación entre generación, ejecución y consulta local. Una incompatibilidad puede postergar la prueba integrada y requerir ajustes en más de un componente. |
| R4 | Costo de generación superior al previsto | Baja (1) | Medio (2) | 2 · Bajo | La estimación supone un volumen acotado de pruebas con servicios de pago. Un exceso puede limitar las nuevas corridas en AWS, aunque parte de las verificaciones puede continuar con datos locales. |
| R5 | Rechazo del script por el validador | Media (2) | Medio (2) | 4 · Medio | El código generado puede incumplir el contrato de ejecución. El rechazo detiene esa corrida antes de consultar el equipo y exige revisar la generación y repetir la validación. |

*Tabla 10. Valoración propuesta de los riesgos de planificación y ejecución de la auditoría.*

Nota. Los valores son estimaciones cualitativas de planificación. La probabilidad expresa la posibilidad estimada de ocurrencia y el impacto representa la consecuencia si el evento se materializa. El puntaje se obtiene al multiplicar ambos valores, de 1 a 3. Según la escala de la tabla 11, los puntajes de 1 a 2 son bajos, de 3 a 4 son medios y de 6 a 9 son altos. El equipo no registró frecuencias de ocurrencia para estas estimaciones.

### 5.7. Planes preventivos y contingentes

| ID | Medida preventiva propuesta | Respuesta si se materializa el riesgo |
|---|---|---|
| R1 | Seleccionar controles con una configuración esperada conocida y revisar su relación con la cláusula. | Documentar la discrepancia, revisar la interpretación con el responsable y repetir la verificación. |
| R2 | Comprobar la conectividad y el acceso de lectura a los datos requeridos antes de la auditoría. | Identificar la consulta afectada, dejar pendiente la conclusión y repetir la consulta una vez restablecido el acceso autorizado. |
| R3 | Integrar primero un recorrido completo con una normativa de prueba y revisar los resultados con ambos integrantes. | Priorizar los componentes necesarios para entregar el reporte y registrar los ajustes de alcance o plazo. |
| R4 | Estimar el consumo por documento y revisar el costo de las corridas de prueba. | Acotar las nuevas corridas con servicios de pago y utilizar datos de prueba ya registrados para las verificaciones locales que lo permitan. |
| R5 | Verificar el script antes de ejecutarlo y mantener casos de prueba para las operaciones permitidas. | Registrar el rechazo, revisar la generación y someter el nuevo artefacto a los mismos controles. |

*Tabla 12. Prevención y contingencia para los riesgos de la auditoría.*

---

**Alcance editorial de la carga.** En 5.4, sustituir únicamente la introducción general al cronograma. Conservar íntegros los bloques Gantt y PERT, sus explicaciones, las figuras 9 y 10, la tabla 9, los cálculos, las notas y los anexos H.1 y H.2. Mantener la escala de la tabla 11 junto a su explicación. Las medidas de la tabla 12 son propuestas de planificación. La tabla 10 aplica la escala de la tabla 11.

**Fuente reglamentaria.** RR 97/23, art. 23.2 (página 11 del PDF) y art. 24.3.5 (páginas 12–13 del PDF), cotejados el 10/12/2026. Los apartados 5.1 a 5.5 desarrollan el temario reglamentario. Los apartados 5.6 y 5.7 actualizan los contenidos complementarios de riesgos y contingencias presentes en el informe. El capítulo XII respalda el reparto de tareas. El autor confirmó las etapas, la prueba productiva del 15/11/2026 y la ausencia de valoraciones previas de riesgos. Los puntajes de esta versión son estimaciones propuestas a pedido del autor. El anexo G respalda el recorrido y los resultados del 21/11/2026.
