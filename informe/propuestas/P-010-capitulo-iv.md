P-010 · Versión 5 · 10/12/2026 · Carga autorizada por el autor y verificada en Google Docs. El cotejo del capítulo confirmó los 16 títulos, el texto y las 16 celdas de la figura 8. El capítulo V comienza después de 4.9.

# MODELO DE NEGOCIOS DEL PROYECTO

## 4.1. Definición del negocio

### 4.1.1. Actividades

PostureGuard asiste a los equipos de redes y ciberseguridad que deben demostrar cómo la configuración de un firewall FortiGate responde a una cláusula de su normativa. La actividad consiste en identificar los controles verificables, consultar la configuración con permisos de lectura y reunir la evidencia en un reporte. El operador realiza la auditoría y quien revisa el hallazgo puede reconstruir su fundamento a partir de la cláusula y los datos observados.

### 4.1.2. Mercado general

El proyecto se ubica en el mercado de auditoría de configuraciones de firewall. La necesidad aparece cuando una organización debe justificar por qué una política satisface una cláusula, explicar una excepción o identificar qué configuración requiere revisión. El nicho comprende instituciones públicas y organizaciones privadas que administran FortiGate y aplican normas propias o adoptan criterios de un estándar externo.

Para estas organizaciones, el valor de una auditoría depende de que el criterio sea verificable con los datos del equipo. Una cláusula sobre autenticación, por ejemplo, puede contener exigencias técnicas y procedimientos administrativos. PostureGuard permite consultar la configuración accesible con permisos de lectura y asociar lo observado a la cláusula. La comprobación de un procedimiento administrativo requiere evidencia adicional y juicio profesional.

### 4.1.3. Tecnología

Amazon Bedrock apoya la generación del script de auditoría y la API de FortiGate proporciona los datos de configuración. Cuando el reporte incluye una recomendación, el responsable de la configuración decide cómo tratarla.

### 4.1.4. Suscripción institucional y precio de piloto

Se propone evaluar la adopción institucional mediante un piloto con una normativa y un equipo FortiGate acordados con la organización. Para cotizarlo se deberán definir el alcance de las auditorías y el acompañamiento requerido. El precio del piloto y la tarifa de suscripción quedan pendientes de definición.

## 4.2. Definiciones estratégicas

### 4.2.1. Misión

La misión de PostureGuard es facilitar la revisión de configuraciones FortiGate mediante reportes que permiten rastrear cada hallazgo hasta la cláusula que lo origina.

### 4.2.2. Visión

Su visión es que equipos de redes y ciberseguridad de instituciones del nordeste argentino con normativas propias puedan reutilizar este método y revisar sus resultados de manera independiente. Para avanzar hacia esa visión, cada institución debería poder reconocer sus propios criterios de auditoría en el reporte y determinar si la evidencia basta para sustentar la conclusión.

## 4.3. Análisis de rivalidad amplificada

El análisis parte de una decisión que enfrenta el responsable de una auditoría: cómo comprobar si las políticas de un FortiGate cumplen la normativa de la organización y cómo documentar el resultado. La respuesta depende tanto de las alternativas disponibles como de los recursos que cada organización puede dedicar a la revisión.

## 4.4. Jugadores clave de la competencia actual

Las consultoras de ciberseguridad y las empresas de auditoría informática compiten por el mismo encargo cuando revisan políticas de firewall y documentan su correspondencia con la normativa del cliente. El servicio profesional permite considerar excepciones, entrevistar a los responsables e interpretar cláusulas cuyo alcance necesita aclaración. La periodicidad y la profundidad de la revisión dependen del encargo.

Un centro de operaciones de seguridad (SOC) puede competir por ese trabajo cuando su servicio incluye revisiones de configuración. Para quien contrata, conviene distinguir dos preguntas: qué eventos se observaron en la red y qué reglas estaban configuradas para permitir determinado tráfico. Una auditoría de políticas necesita responder la segunda aun cuando durante el período analizado no se haya registrado un incidente.

Entre las plataformas comerciales, FireMon documenta un caso de uso de Policy Manager en el que un banco revisó reglas y obtuvo reportes vinculados a PCI DSS y CIS en infraestructura Cisco (FireMon, s. f.). El caso ilustra una oferta de análisis de políticas y cumplimiento. Para una institución con FortiGate y normativa propia, la comparación requiere examinar un reporte de muestra y determinar si permite reconstruir qué cláusula se evaluó, qué datos se consultaron y qué excepciones quedan a criterio del revisor.

## 4.5. Competidores potenciales

Un proveedor de servicios administrados que ya trabaja con FortiGate podría sumar revisiones normativas a su servicio. Su conocimiento de la topología, las reglas y las excepciones del cliente facilitaría la interpretación de los resultados. Para sostener esa oferta tendría que acordar los permisos de consulta, mantener los controles ante cambios de FortiOS y conservar evidencia que el cliente pueda revisar.

También podrían ingresar empresas emergentes especializadas en automatización de cumplimiento o equipos de desarrollo que integran seguridad en sus procesos (DevSecOps). El desafío para estos participantes sería traducir cláusulas de distintas organizaciones en verificaciones reproducibles y reconocer cuáles requieren intervención humana.

Un equipo interno de redes o ciberseguridad también podría desarrollar una solución adaptada a sus convenciones de nombres y a sus procedimientos. Esa capacidad reduce la necesidad de adoptar una herramienta externa, en especial si se repiten pocos controles. Cuando cambia la normativa o se reemplaza un equipo, la organización debe disponer de personal que pueda revisar las consultas y explicar cómo se obtuvo cada resultado.

## 4.6. Competidores sustitutos

La revisión manual ya se practica en la institución pública. El personal busca políticas por nombre, rango de direcciones IP u origen y examina sus atributos. Si los nombres siguen criterios distintos, localizar una regla puede requerir revisar varias entradas, incluso cuando la política buscada ya existe. Una planilla permite registrar la cláusula, la regla encontrada y el fundamento de una excepción. Su utilidad en la siguiente auditoría depende de que el registro identifique la configuración examinada y se mantenga actualizado.

Otra alternativa son los controles disponibles en el propio entorno. En FortiOS 7.4.9, Security Rating muestra resultados por control y recomendaciones, con referencias a marcos como PCI o CIS y condiciones de licencia para determinadas vistas (Fortinet, s. f.). Puede cubrir parte del trabajo si el criterio institucional coincide con uno de esos controles. Si la institución exige una excepción propia, el revisor debe documentar cómo afecta al resultado.

Los tableros de monitoreo y las plataformas de observabilidad ayudan a identificar actividad que merece investigación. Para responder a una cláusula específica, el operador todavía debe relacionar esa observación con la regla y el criterio aplicable. Los scripts internos ya disponibles ofrecen otra vía para repetir verificaciones puntuales. Al elegir entre estas alternativas y PostureGuard, la institución puede comparar el esfuerzo necesario para repetir una revisión y para que un segundo profesional reconstruya sus conclusiones.

## 4.7. Proveedores

Amazon Web Services aporta el almacenamiento de las normativas y los resultados en Amazon S3, el procesamiento con AWS Lambda y el acceso al modelo mediante Amazon Bedrock. La disponibilidad de estos servicios y el costo de procesar los documentos influyen en la viabilidad de repetir auditorías. El costo efectivo dependerá del volumen de normativas y de la frecuencia de uso.

Fortinet proporciona la plataforma cuya configuración se audita. La evidencia disponible depende de la versión de FortiOS, de las consultas admitidas por su API y de los permisos del perfil de lectura. Las licencias disponibles condicionaron las pruebas del proyecto. Además de las verificaciones en un entorno productivo, se utilizó un entorno de pruebas aislado para ensayar casos controlados.

ZConsulting brindó el ámbito en el que se formuló el tema y se dieron los primeros pasos conceptuales. La institución pública facilitó las herramientas FortiGate para realizar pruebas en un contexto real. Estas contribuciones explican el origen y la validación del proyecto. Las dependencias técnicas para su operación recaen en los servicios de AWS y en la compatibilidad con FortiGate.

## 4.8. Clientes

Los clientes potenciales son organizaciones que administran FortiGate, cuentan con personal autorizado para revisar su configuración y necesitan documentar el cumplimiento de una normativa. Este perfil puede encontrarse en organismos públicos, empresas privadas e instituciones financieras. Para evaluar su interés importa conocer qué controles deben repetir, con qué frecuencia y ante quién responden por las conclusiones.

Dentro de cada organización hay distintas responsabilidades. El personal de redes o ciberseguridad realiza las consultas y examina los hallazgos. Un auditor interno puede utilizar el reporte para contrastar la evidencia con la cláusula, y la autoridad técnica puede decidir si corresponde tratar la desviación. La propuesta de remediación sirve de insumo para esa decisión. La institución pública participó como ámbito de pruebas y su participación acredita ese uso, sin establecer una relación comercial.

Para un posible cliente, el beneficio esperado consiste en reducir la búsqueda repetida de reglas y disponer de un reporte que otro profesional pueda revisar. En la encuesta del capítulo II, seis de diez participantes incluyeron la facilitación de auditorías entre los beneficios esperados de la propuesta inicial de seguridad en la nube. El dato orienta la indagación sobre esa necesidad. Para estimar la demanda de la versión actual todavía habría que evaluar su uso con equipos FortiGate y relevar la disposición de las organizaciones a adoptarla o contratar el servicio.

## 4.9. Mapeo de competencia

El apartado 4.3 identifica las alternativas disponibles para el equipo de redes. La figura 8 compara tres maneras de responder a una misma pregunta de auditoría: ¿qué dato de la configuración permite justificar el cumplimiento de una cláusula?

En la institución, el equipo recurrió a la revisión manual para investigar la caída de un servicio. Al localizar la política asociada en FortiGate, comprobó que la dirección IP registrada difería de la dirección real del servicio. Esta discrepancia explicaba el bloqueo. El caso ilustra cómo el personal contrasta el valor configurado con el esperado durante un diagnóstico operativo.

En una auditoría normativa, PostureGuard vincula el hallazgo con la cláusula y presenta la evidencia obtenida mediante consultas de lectura. El responsable evalúa si esa evidencia sustenta la conclusión y decide cómo tratar la recomendación. La prueba documentada en el anexo G identificó interpretaciones que requirieron revisión. La diferencia de tiempo y precisión respecto del procedimiento manual queda pendiente de una prueba con la misma normativa y configuración.

**Figura 8. De la cláusula normativa al hallazgo en una revisión de FortiGate.**

| Método de revisión | Cómo se define el control | Cómo se obtiene la evidencia | Qué revisa el responsable |
|---|---|---|---|
| Revisión manual | El analista interpreta la cláusula y define qué dato necesita. | Localiza las políticas mediante filtros por IP de origen, IP de destino o servicio y examina sus parámetros. | El valor configurado en la política y su correspondencia con el valor esperado. |
| Script interno | El equipo traduce el requisito en una comprobación programada. | El script recoge los datos previstos en su implementación. | La salida del script y su correspondencia con la cláusula. El detalle depende de cómo se documentó la comprobación. |
| PostureGuard | A partir del PDF o DOCX, el generador identifica controles verificables y produce un script de auditoría. | El ejecutor valida el script y consulta los datos de configuración mediante operaciones de lectura autorizadas. | El hallazgo, la cláusula citada, la evidencia y la remediación propuesta. El responsable decide si la evidencia sustenta el resultado. |

*Nota.* Elaboración propia a partir de los métodos descritos en II.V y del recorrido documentado en el anexo G. La comparación describe cómo se obtiene y revisa un hallazgo. Para comparar tiempos o precisión se necesitaría evaluar los tres métodos con la misma normativa y configuración.

---

**Archivo editorial fuera del capítulo.** Se conserva la versión anterior para trazabilidad y para preservar el presupuesto.

<details><summary>Historial de P-010 y antecedente P-005</summary>

# P-010 · Capítulo IV · Modelo de negocios

Versión 4 · 10/12/2026 · Borrador para revisión independiente. Destino: capítulo IV del informe, pestaña t.0. Observación: OBS-03. IV.IV y IV.V pendientes de aprobación y carga. IV.I a IV.III aprobados y cargados el 23/11/2026.

## Texto propuesto para IV.IV y IV.V

**Correspondencia con la base de carga del 10/12/2026.** Los apartados aprobados IV.I a IV.III cubren la definición del negocio, la visión y misión y la rivalidad amplificada. IV.IV desarrolla el mapeo de competencia. El dimensionamiento por puntos de función y el escenario financiero se conservan por indicación del autor. La inclusión de COCOMO queda pendiente de confirmación con la cátedra.

**IV.IV. Mapeo de competencia**

El apartado IV.III identifica las alternativas disponibles para el equipo de redes. La figura 8 compara tres maneras de responder a una misma pregunta de auditoría: ¿qué dato de la configuración permite justificar el cumplimiento de una cláusula?

En la institución, el equipo recurrió a la revisión manual para investigar la caída de un servicio. Al localizar la política asociada en FortiGate, comprobó que la dirección IP registrada difería de la dirección real del servicio. Esta discrepancia explicaba el bloqueo. El caso ilustra cómo el personal contrasta el valor configurado con el esperado durante un diagnóstico operativo.

En una auditoría normativa, PostureGuard vincula el hallazgo con la cláusula y presenta la evidencia obtenida mediante consultas de lectura. El responsable evalúa si esa evidencia sustenta la conclusión y decide cómo tratar la recomendación. La prueba documentada en el anexo G identificó interpretaciones que requirieron revisión. La diferencia de tiempo y precisión respecto del procedimiento manual queda pendiente de una prueba con la misma normativa y configuración.

### Reemplazo propuesto para la figura 8

**Figura 8. De la cláusula normativa al hallazgo en una revisión de FortiGate.**

| Método de revisión | Cómo se define el control | Cómo se obtiene la evidencia | Qué revisa el responsable |
|---|---|---|---|
| Revisión manual | El analista interpreta la cláusula y define qué dato necesita. | Localiza las políticas mediante filtros por IP de origen, IP de destino o servicio y examina sus parámetros. | El valor configurado en la política y su correspondencia con el valor esperado. |
| Script interno | El equipo traduce el requisito en una comprobación programada. | El script recoge los datos previstos en su implementación. | La salida del script y su correspondencia con la cláusula. El detalle depende de cómo se documentó la comprobación. |
| PostureGuard | A partir del PDF o DOCX, el generador identifica controles verificables y produce un script de auditoría. | El ejecutor valida el script y consulta los datos de configuración mediante operaciones de lectura autorizadas. | El hallazgo, la cláusula citada, la evidencia y la remediación propuesta. El responsable decide si la evidencia sustenta el resultado. |

*Nota.* Elaboración propia a partir de los métodos descritos en II.V y del recorrido documentado en el anexo G. La comparación describe cómo se obtiene y revisa un hallazgo. Para comparar tiempos o precisión se necesitaría evaluar los tres métodos con la misma normativa y configuración.

**Integración editorial.** Usar las tres columnas de comparación como etapas de izquierda a derecha en la nueva figura. Reemplazar conjuntamente el gráfico anterior, su leyenda y los párrafos de IV.IV que lo interpretan. Mantener las alternativas comerciales en el análisis de IV.III, donde se identifican sus fuentes.

**Dimensionamiento.** Los puntos de función se conservan como estimación de planificación. La correspondencia entre las funciones valoradas y las funciones entregadas queda pendiente de verificación. Para identificar las capacidades disponibles se toma como referencia la descripción del prototipo en el capítulo IX.

**IV.V. Escenario financiero de referencia.** Para examinar la viabilidad económica bajo supuestos explícitos, se considera una inversión inicial de USD 18.540 y un flujo neto de USD 9.000 al cierre de cada uno de los tres años siguientes. El flujo representa el beneficio anual que se supone obtener después de cubrir los costos de operación. Se adopta una tasa de descuento anual del 15 %. Estos importes se utilizan como valores de planificación. El ahorro atribuible al uso de PostureGuard queda pendiente de medición.

Con esos flujos, el valor actual neto (VAN) es de USD 2.009,03, la tasa interna de retorno (TIR) es del 21,44 % y el retorno simple sobre la inversión (ROI) es del 45,63 % al cabo de tres años. La interpretación depende del flujo supuesto: para alcanzar un VAN igual a cero con el mismo plazo y tasa, se requiere un beneficio neto anual de aproximadamente USD 8.120. La conveniencia económica de adoptar el sistema depende de que la organización pueda alcanzar ese beneficio.

### Dimensionamiento y tablas financieras para la entrega

**Tabla 3. Base de planificación del esfuerzo.** Utilizar las columnas «Categoría de estimación» y «Puntos sin ajustar». Conservar entradas externas (14), salidas externas (16), consultas externas (12), archivos lógicos internos (25) e interfaces externas (20). Total: 87 puntos. Factor de ajuste: 1,18. Tamaño adoptado para presupuestar: 103 puntos ajustados (87 × 1,18 = 102,66). Sustituir la columna que enumera Security Score, plantillas IAM y Security Hub por esta nota: «La distribución corresponde al dimensionamiento de planificación. La descripción de las funciones entregadas se encuentra en el capítulo IX».

**Tabla 4. Supuestos de esfuerzo y costo de desarrollo.** El presupuesto adopta 12 horas por punto ajustado. Para 103 puntos se estiman 1.236 horas de trabajo. Una capacidad conjunta de 206 horas mensuales (dos integrantes a 103 horas por mes) equivale a seis meses estimados. A USD 15 por hora, el costo presupuestado asciende a USD 18.540.

**Tabla 5. Indicadores proyectados a tres años.** Utilizar VAN de USD 2.009,03, TIR anual del 21,44 % y ROI acumulado del 45,63 %. Presentar los valores como resultados del escenario cuya composición se detalla en la tabla 6.

**Tabla 6. Supuestos del escenario financiero.**

| Parámetro | Supuesto |
|---|---:|
| Inversión al inicio | USD 18.540 |
| Ahorro operativo bruto anual supuesto | USD 11.000 |
| Operación y licencias anuales estimadas | USD 2.000 |
| Flujo neto al cierre de cada año | USD 9.000 |
| Tasa de descuento anual adoptada | 15 % |
| Horizonte | 3 años |

**Tabla 7. Flujos proyectados en USD.**

| Año | Flujo nominal | Valor presente al 15 % |
|---|---:|---:|
| 0 | −18.540,00 | −18.540,00 |
| 1 | 9.000,00 | 7.826,09 |
| 2 | 9.000,00 | 6.805,29 |
| 3 | 9.000,00 | 5.917,65 |
| Total | 8.460,00 | 2.009,03 |

**Tabla 8. Interpretación de los resultados del escenario.**

| Indicador | Resultado | Interpretación |
|---|---:|---|
| VAN | USD 2.009,03 | Excedente proyectado una vez descontados los flujos al 15 % anual. |
| TIR | 21,44 % anual | Tasa que iguala el valor presente de los tres flujos con la inversión inicial. |
| ROI | 45,63 % en tres años | Los USD 8.460 de beneficio neto acumulado equivalen al 45,63 % de la inversión inicial. |
| Recupero simple | Cierre del año 3 | Al cierre del año 2 faltan USD 540. El tercer flujo anual cubre ese saldo. |

La convención de flujos al cierre del año se aplica también al recupero. La cifra de 2,06 años solo correspondería a interpolar un beneficio distribuido uniformemente dentro del tercer año. Al integrar, sustituir el desarrollo y las conclusiones anteriores de VAN, TIR, ROI y recupero por el escenario y las tablas anteriores, para que figure una única convención.

Fuente: [diagnóstico de OBS-03](P-008-coherencia-de-alcance.md) y [requisitos del capítulo](../requisitos/04-modelo-de-negocios.md).

## Antecedente P-005

Versión 4 · 23 de noviembre de 2026 · Aprobada y cargada en los apartados IV.I a IV.III de la pestaña t.0 del [informe académico](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit?tab=t.0).

## Estado de los requisitos

| Requisito | Google Docs al revisar | Cobertura en P-005 v4 | Fundamento |
|---|---|---|---|
| R-04-01 Actividades, mercado y tecnología | IV.I · Parcial | Cubierto | La oferta vigente describe supervisión multicloud y remediación automática. La propuesta delimita el servicio, los usuarios y la tecnología para auditar FortiGate. |
| R-04-02 Visión y misión | IV.II · Parcial | Cubierto | Las definiciones vigentes corresponden al proyecto cloud inicial. Se recuperan la misión y la visión aprobadas en I.II. |
| R-04-03 Rivalidad amplificada | IV.III · Parcial | Cubierto | Están las cinco categorías. Se revisan sus efectos sobre la adopción y el papel atribuido a la institución pública y a ZConsulting. |
| R-04-04 Mapeo de competencia | IV.IV | Fuera del alcance de esta revisión | El encabezado de IV.IV marca el límite de edición acordado. |

## Texto aprobado de IV.I a IV.III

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

Aprobada y cargada en Google Docs el 23 de noviembre de 2026. Se cotejaron los párrafos de IV.I a IV.III y los seis subtítulos de IV.III con esta versión. Se incorporó la referencia de FireMon a la bibliografía; la referencia de Fortinet Security Rating ya figuraba allí.

</details>
