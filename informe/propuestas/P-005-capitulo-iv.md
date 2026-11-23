# P-005 · Modelo de negocios del proyecto

Versión 1 · 22 de noviembre de 2026 · Presentada para revisión. Destino: capítulo IV, pestaña t.0 del [informe académico](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit?tab=t.0). Se revisaron IV.I a IV.V y las referencias a sus estimaciones en el capítulo X.

## Estado de los requisitos

| Requisito | Google Docs al revisar | Cobertura en P-005 v1 | Fundamento |
|---|---|---|---|
| R-04-01 Actividades, mercado y tecnología | IV.I · Parcial | Cubierto | La oferta vigente describe supervisión multicloud y remediación automática. La propuesta delimita el servicio, los usuarios y la tecnología para auditar FortiGate. |
| R-04-02 Visión y misión | IV.II · Parcial | Cubierto | Las definiciones vigentes corresponden al proyecto cloud inicial. Se recuperan la misión y la visión aprobadas en I.II. |
| R-04-03 Rivalidad amplificada | IV.III · Parcial | Cubierto | Están las cinco categorías. Se revisan sus efectos sobre la adopción y el papel atribuido a la institución pública y a ZConsulting. |
| R-04-04 Mapeo de competencia | IV.IV y figura 8 · Parcial | Cubierto en el texto y la tabla propuestos | El análisis de la figura concluye que el producto aplica correcciones automáticas. Se propone una comparación basada en el origen del control y en la evidencia que recibe el operador. |

## Texto propuesto para revisión

### IV.I. Definición del negocio

PostureGuard se orienta a organizaciones que administran equipos FortiGate y deben justificar ante una revisión interna si su configuración satisface requisitos propios. El usuario directo es el personal de redes o ciberseguridad. Su tarea consiste en identificar la cláusula aplicable, localizar la configuración pertinente y explicar el resultado a quien revisa la auditoría.

La propuesta de valor consiste en entregar un reporte que permita reconstruir ese recorrido. El operador carga una normativa y el sistema identifica los controles verificables. El generador utiliza Amazon Bedrock para producir un script de auditoría. Tras la validación del script, el ejecutor consulta el equipo con permisos de lectura. El reporte conserva la cláusula, el resultado y la evidencia disponible. Si corresponde una remediación, el responsable evalúa la recomendación y decide su tratamiento.

Una modalidad posible de adopción es el uso interno por un equipo que ya realiza estas revisiones. Podría comenzar por una normativa conocida y comparar el reporte con una revisión manual sobre la misma configuración. Esa comparación permitiría evaluar el esfuerzo del operador y la posibilidad de que otra persona reconstruya el hallazgo. Una consultora también podría utilizar el prototipo como apoyo a una auditoría autorizada por un cliente. La factibilidad de esta modalidad comercial queda por validar.

### IV.II. Definiciones estratégicas

La misión de PostureGuard es facilitar la revisión de configuraciones FortiGate mediante reportes que permiten rastrear cada hallazgo hasta la cláusula que lo origina.

Su visión es que equipos de redes y ciberseguridad de instituciones del nordeste argentino con normativas propias puedan reutilizar este método y revisar sus resultados de manera independiente. Para avanzar hacia esa visión, cada institución debería poder reconocer sus propios criterios de auditoría en el reporte y determinar si la evidencia basta para sustentar la conclusión.

### IV.III. Análisis de rivalidad amplificada

Competencia actual. Una organización que necesita revisar la configuración de su firewall puede recurrir a una auditoría profesional o a las comprobaciones disponibles en su entorno Fortinet. La conveniencia de cada alternativa depende de quién define los controles, qué evidencia conserva y quién interpreta las excepciones. Un equipo puede combinar el criterio profesional de un auditor con los reportes de una herramienta.

Competidores potenciales. Un proveedor de servicios administrados podría incorporar la verificación de normativas institucionales a su oferta. Un equipo interno con conocimiento de FortiOS también podría desarrollar scripts para sus propios controles. En ambos casos tendría que mantener las verificaciones ante cambios de versión y documentar cómo relaciona cada resultado con la cláusula de origen.

Sustitutos. La revisión manual ya se practica en la institución pública. El personal busca políticas por sus atributos y examina su configuración; puede conservar el resultado en una planilla. Este procedimiento permite incorporar contexto operativo cuando una regla admite excepciones. Su utilidad para una revisión posterior depende de que queden registrados el criterio aplicado y la evidencia examinada.

Proveedores. AWS suministra los servicios de almacenamiento, cómputo y generación que utiliza el prototipo. Fortinet proporciona la tecnología del equipo auditado y la documentación de su API. Para evaluar la adopción importan el consumo de servicios, las licencias disponibles, la versión de FortiOS y los permisos del perfil de lectura. ZConsulting brindó el ámbito para la formulación inicial del proyecto. La institución pública facilitó el contexto de pruebas.

Clientes potenciales. El perfil con respaldo más directo es una organización con equipos FortiGate, normativa propia y personal autorizado para revisar la configuración. El área técnica utilizaría el reporte y el responsable de la configuración decidiría sobre las recomendaciones. La encuesta del capítulo II aporta un indicio sobre la necesidad: seis de diez participantes señalaron facilitar auditorías entre los beneficios esperados. La pregunta se refería a la propuesta inicial de seguridad en la nube. La disposición a pagar por PostureGuard y la demanda de una modalidad comercial siguen abiertas.

### IV.IV. Mapeo de competencia

La tabla 4.1 compara alternativas que una organización podría considerar para verificar una configuración concreta. La revisión manual se describe en el capítulo III. Para Security Rating se tomó como referencia la guía de administración de FortiOS 7.4.9 (Fortinet, s. f.).

*Tabla 4.1. Alternativas de revisión de la configuración FortiGate y evidencia disponible.*

| Alternativa | Quién define el criterio | Qué recibe o puede revisar la organización |
|---|---|---|
| Revisión manual interna | El personal interpreta las cláusulas de la normativa institucional. | Las reglas examinadas y las observaciones que el equipo registre. El responsable puede documentar excepciones y su fundamento. |
| Auditoría profesional por encargo | La organización y el auditor acuerdan el alcance y los criterios. | Los resultados y respaldos definidos para el encargo. La comparación de ofertas requiere conocer los entregables pactados. |
| Fortinet Security Rating | El fabricante define las comprobaciones aplicables a Security Fabric. | Calificaciones, resultados por comprobación y recomendaciones que el personal puede consultar. |
| PostureGuard | La normativa que carga el operador establece la condición a evaluar. | Un reporte por auditoría con la cláusula de origen, el resultado y la evidencia disponible. El operador revisa si esa evidencia sustenta el hallazgo. |

La diferencia relevante para una institución con reglas propias es poder partir de una cláusula concreta y volver a ella al revisar el hallazgo. La comparación del capítulo II con plataformas cloud corresponde a la etapa inicial. Para elegir una alternativa de auditoría FortiGate, una prueba sobre la misma normativa y el mismo equipo permitiría comparar cobertura, calidad de la evidencia y esfuerzo de revisión.

### IV.V. Escenario de viabilidad económica

El estudio inicial estimó una inversión de USD 18.540, obtenida de 1.236 horas a USD 15 por hora. El dimensionamiento incluía funciones del diseño cloud inicial, como consultas de puntaje global y plantillas IAM. Para estimar el costo del prototipo FortiGate corresponde volver a medir sus funciones y contrastar la dedicación estimada con las horas registradas. Los seis meses representan el plazo estimado de desarrollo.

Como ejercicio de viabilidad, el cálculo original permite explorar qué ocurriría si la institución obtuviera un ahorro operativo anual de USD 11.000 y afrontara USD 2.000 anuales de mantenimiento y licencias. Con una inversión inicial de USD 18.540, tres flujos netos de USD 9.000 al cierre de cada año y una tasa de descuento anual del 15 %, el valor actual neto sería USD 2.009,03, la tasa interna de retorno sería 21,44 % y el retorno simple acumulado sería 45,63 %. Los valores expresan un escenario hipotético. Para estimar el beneficio institucional se necesitan el costo y la frecuencia de la revisión manual, el esfuerzo de revisar los reportes y el costo efectivo de operar el sistema. El capítulo X documenta por separado los recursos empleados durante el desarrollo.

## Fuentes y decisiones

- [Ficha reglamentaria](../requisitos/04-modelo-de-negocios.md), [misión y visión](P-001-capitulo-i.md), [encuesta y comparación de soluciones](P-002-capitulo-ii.md) y [alcance y roles](P-003-capitulo-iii.md). La referencia de [Fortinet Security Rating, FortiOS 7.4.9](https://docs.fortinet.com/document/fortigate/7.4.9/administration-guide/292634/security-rating) ya figura en la bibliografía del informe.
- Inventario para la revisión editorial: IV.IV contiene la figura 8. Las tablas 3 a 8 del texto vigente desarrollan y luego resumen el mismo escenario de dimensionamiento y viabilidad. La propuesta presenta el mapa como tabla 4.1 y concentra los cálculos en IV.V. La decisión sobre conservar o actualizar la figura y trasladar el detalle de las tablas a un anexo queda pendiente antes de sustituir esos elementos.
- Los supuestos provienen del capítulo IV vigente, sin planilla independiente de respaldo localizada en el repositorio. Para reproducir el cálculo, descontar los tres flujos a inicio del proyecto y restar la inversión para el VAN; buscar la tasa que lleva ese valor a cero para la TIR; dividir el beneficio acumulado de USD 8.460 por USD 18.540 para el ROI. La TIR indicada en Google Docs (21,6 %) difiere del cálculo con los flujos publicados. La guía de requisitos identifica estos indicadores como opcionales. La consulta del capítulo X distingue los costos del modelo de los gastos declarados del laboratorio.
- Para cerrar el capítulo, confirmar la modalidad de adopción prevista, la procedencia de las estimaciones de ahorro y mantenimiento y el tratamiento de los cuadros financieros y de la figura 8.

## Aprobación y carga

Presentada para revisión. La aplicación en Google Docs requiere aprobación expresa de la versión y del tratamiento de los elementos gráficos.
