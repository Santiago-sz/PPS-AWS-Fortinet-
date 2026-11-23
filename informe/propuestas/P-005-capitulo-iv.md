# P-005 · Modelo de negocios del proyecto

Versión 4 · 23 de noviembre de 2026 · Presentada para revisión. Destino: IV.I a IV.III de la pestaña t.0 del [informe académico](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit?tab=t.0). La selección de texto para una eventual carga termina inmediatamente antes del encabezado «IV. IV. Mapeo de competencia».

## Estado de los requisitos

| Requisito | Google Docs al revisar | Cobertura en P-005 v4 | Fundamento |
|---|---|---|---|
| R-04-01 Actividades, mercado y tecnología | IV.I · Parcial | Cubierto | La oferta vigente describe supervisión multicloud y remediación automática. La propuesta delimita el servicio, los usuarios y la tecnología para auditar FortiGate. |
| R-04-02 Visión y misión | IV.II · Parcial | Cubierto | Las definiciones vigentes corresponden al proyecto cloud inicial. Se recuperan la misión y la visión aprobadas en I.II. |
| R-04-03 Rivalidad amplificada | IV.III · Parcial | Cubierto | Están las cinco categorías. Se revisan sus efectos sobre la adopción y el papel atribuido a la institución pública y a ZConsulting. |
| R-04-04 Mapeo de competencia | IV.IV | Fuera del alcance de esta revisión | El encabezado de IV.IV marca el límite de edición acordado. |

## Texto propuesto para revisión

### IV.I. Definición del negocio

PostureGuard asiste a los equipos de redes y ciberseguridad que deben demostrar cómo la configuración de un firewall FortiGate responde a una cláusula de su normativa. La actividad consiste en identificar los controles verificables, consultar la configuración con permisos de lectura y reunir la evidencia en un reporte. El operador realiza la auditoría y quien revisa el hallazgo puede reconstruir su fundamento a partir de la cláusula y los datos observados.

El mercado potencial comprende instituciones públicas y organizaciones privadas que administran FortiGate, disponen de una normativa aplicable y necesitan justificar sus verificaciones. Amazon Bedrock apoya la generación del script de auditoría y la API de FortiGate proporciona los datos de configuración. Cuando el reporte incluye una recomendación, el responsable de la configuración decide cómo tratarla.

Una modalidad posible de adopción es el uso interno por un equipo que ya realiza estas revisiones. Podría comenzar por una normativa conocida y comparar el reporte con una revisión manual sobre la misma configuración. Esa comparación permitiría evaluar el esfuerzo del operador y la posibilidad de que otra persona reconstruya el hallazgo. Una consultora también podría utilizar el prototipo como apoyo a una auditoría autorizada por un cliente. La factibilidad de esta modalidad comercial queda por validar.

### IV.II. Definiciones estratégicas

La misión de PostureGuard es facilitar la revisión de configuraciones FortiGate mediante reportes que permiten rastrear cada hallazgo hasta la cláusula que lo origina.

Su visión es que equipos de redes y ciberseguridad de instituciones del nordeste argentino con normativas propias puedan reutilizar este método y revisar sus resultados de manera independiente. Para avanzar hacia esa visión, cada institución debería poder reconocer sus propios criterios de auditoría en el reporte y determinar si la evidencia basta para sustentar la conclusión.

### IV.III. Análisis de rivalidad amplificada

El análisis parte de una decisión que enfrenta el responsable de una auditoría: cómo comprobar si las políticas de un FortiGate cumplen la normativa de la organización y cómo documentar el resultado. La respuesta depende tanto de las alternativas disponibles como de los recursos que cada organización puede dedicar a la revisión.

#### Mercado

El proyecto se ubica en el mercado de auditoría de configuraciones de firewall. La necesidad aparece cuando una organización debe justificar por qué una política satisface una cláusula, explicar una excepción o identificar qué configuración requiere revisión. El nicho comprende instituciones públicas y organizaciones privadas que administran FortiGate y aplican normas propias o adoptan criterios de un estándar externo.

Para estas organizaciones, el valor de una auditoría depende de que el criterio sea verificable con los datos del equipo. Una cláusula sobre autenticación, por ejemplo, puede contener exigencias técnicas y procedimientos administrativos. PostureGuard permite consultar la configuración accesible con permisos de lectura y asociar lo observado a la cláusula. La comprobación de un procedimiento administrativo requiere evidencia adicional y juicio profesional.

#### Competencia actual de mercado

Las consultoras de ciberseguridad y las empresas de auditoría informática compiten por el mismo encargo cuando revisan políticas de firewall y documentan su correspondencia con la normativa del cliente. El servicio profesional permite considerar excepciones, entrevistar a los responsables e interpretar cláusulas cuyo alcance necesita aclaración. La periodicidad y la profundidad de la revisión dependen del encargo.

Un centro de operaciones de seguridad (SOC) puede competir por ese trabajo cuando su servicio incluye revisiones de configuración. Para quien contrata, conviene distinguir dos preguntas: qué eventos se observaron en la red y qué reglas estaban configuradas para permitir determinado tráfico. Una auditoría de políticas necesita responder la segunda aun cuando durante el período analizado no se haya registrado un incidente.

Entre las plataformas comerciales, FireMon documenta un caso de uso de Policy Manager en el que un banco revisó reglas y obtuvo reportes vinculados a PCI DSS y CIS en infraestructura Cisco (FireMon, s. f.). El caso ilustra una oferta de análisis de políticas y cumplimiento. Para una institución con FortiGate y normativa propia, la comparación requiere examinar un reporte de muestra y determinar si permite reconstruir qué cláusula se evaluó, qué datos se consultaron y qué excepciones quedan a criterio del revisor.

#### Competidores potenciales

Un proveedor de servicios administrados que ya trabaja con FortiGate podría sumar revisiones normativas a su servicio. Su conocimiento de la topología, las reglas y las excepciones del cliente facilitaría la interpretación de los resultados. Para sostener esa oferta tendría que acordar los permisos de consulta, mantener los controles ante cambios de FortiOS y conservar evidencia que el cliente pueda revisar.

También podrían ingresar empresas emergentes especializadas en automatización de cumplimiento o equipos de desarrollo que integran seguridad en sus procesos (DevSecOps). El desafío para estos participantes sería traducir cláusulas de distintas organizaciones en verificaciones reproducibles y reconocer cuáles requieren intervención humana.

Un equipo interno de redes o ciberseguridad también podría desarrollar una solución adaptada a sus convenciones de nombres y a sus procedimientos. Esa capacidad reduce la necesidad de adoptar una herramienta externa, en especial si se repiten pocos controles. Cuando cambia la normativa o se reemplaza un equipo, la organización debe disponer de personal que pueda revisar las consultas y explicar cómo se obtuvo cada resultado.

#### Competidores sustitutos

La revisión manual ya se practica en la institución pública. El personal busca políticas por nombre, rango de direcciones IP u origen y examina sus atributos. Si los nombres siguen criterios distintos, localizar una regla puede requerir revisar varias entradas, incluso cuando la política buscada ya existe. Una planilla permite registrar la cláusula, la regla encontrada y el fundamento de una excepción. Su utilidad en la siguiente auditoría depende de que el registro identifique la configuración examinada y se mantenga actualizado.

Otra alternativa son los controles disponibles en el propio entorno. En FortiOS 7.4.9, Security Rating muestra resultados por control y recomendaciones, con referencias a marcos como PCI o CIS y condiciones de licencia para determinadas vistas (Fortinet, s. f.). Puede cubrir parte del trabajo si el criterio institucional coincide con uno de esos controles. Si la institución exige una excepción propia, el revisor debe documentar cómo afecta al resultado.

Los tableros de monitoreo y las plataformas de observabilidad ayudan a identificar actividad que merece investigación. Para responder a una cláusula específica, el operador todavía debe relacionar esa observación con la regla y el criterio aplicable. Los scripts internos ya disponibles ofrecen otra vía para repetir verificaciones puntuales. Al elegir entre estas alternativas y PostureGuard, la institución puede comparar el esfuerzo necesario para repetir una revisión y para que un segundo profesional reconstruya sus conclusiones.

#### Proveedores

Amazon Web Services aporta el almacenamiento de las normativas y los resultados en Amazon S3, el procesamiento con AWS Lambda y el acceso al modelo mediante Amazon Bedrock. La disponibilidad de estos servicios y el costo de procesar los documentos influyen en la viabilidad de repetir auditorías. El costo efectivo dependerá del volumen de normativas y de la frecuencia de uso.

Fortinet proporciona la plataforma cuya configuración se audita. La evidencia disponible depende de la versión de FortiOS, de las consultas admitidas por su API y de los permisos del perfil de lectura. Las licencias disponibles condicionaron las pruebas del proyecto. Además de las verificaciones en un entorno productivo, se utilizó un entorno de pruebas aislado para ensayar casos controlados.

ZConsulting brindó el ámbito en el que se formuló el tema y se dieron los primeros pasos conceptuales. La institución pública facilitó las herramientas FortiGate para realizar pruebas en un contexto real. Estas contribuciones explican el origen y la validación del proyecto. Las dependencias técnicas para su operación recaen en los servicios de AWS y en la compatibilidad con FortiGate.

#### Clientes

Los clientes potenciales son organizaciones que administran FortiGate, cuentan con personal autorizado para revisar su configuración y necesitan documentar el cumplimiento de una normativa. Este perfil puede encontrarse en organismos públicos, empresas privadas e instituciones financieras. Para evaluar su interés importa conocer qué controles deben repetir, con qué frecuencia y ante quién responden por las conclusiones.

Dentro de cada organización hay distintas responsabilidades. El personal de redes o ciberseguridad realiza las consultas y examina los hallazgos. Un auditor interno puede utilizar el reporte para contrastar la evidencia con la cláusula, y la autoridad técnica puede decidir si corresponde tratar la desviación. La propuesta de remediación sirve de insumo para esa decisión. La institución pública participó como ámbito de pruebas y su participación acredita ese uso, sin establecer una relación comercial.

Para un posible cliente, el beneficio esperado consiste en reducir la búsqueda repetida de reglas y disponer de un reporte que otro profesional pueda revisar. En la encuesta del capítulo II, seis de diez participantes incluyeron la facilitación de auditorías entre los beneficios esperados de la propuesta inicial de seguridad en la nube. El dato orienta la indagación sobre esa necesidad. Para estimar la demanda de la versión actual todavía habría que evaluar su uso con equipos FortiGate y relevar la disposición de las organizaciones a adoptarla o contratar el servicio.

## Fuentes y decisiones

- La [ficha reglamentaria](../requisitos/04-modelo-de-negocios.md) orienta la revisión de la definición del negocio, la estrategia y la rivalidad amplificada.
- La misión y la visión proceden de [P-001](P-001-capitulo-i.md). El alcance de la encuesta y las alternativas de auditoría se desarrollan en [P-002](P-002-capitulo-ii.md). Los permisos y las responsabilidades institucionales se describen en [P-003](P-003-capitulo-iii.md).
- La [ficha F-005](../investigacion/F-005-rivalidad-amplificada.md) documenta los ejemplos de FireMon y Fortinet y sus referencias para la carga editorial.
- El uso interno y la prestación por una consultora se presentan como modalidades posibles. Queda por confirmar cuál prevé el equipo como modalidad principal.

## Aprobación y carga

Pendiente de aprobación editorial para los apartados IV.I, IV.II y IV.III.
