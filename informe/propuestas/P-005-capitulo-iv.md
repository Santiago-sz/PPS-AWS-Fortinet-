# P-005 · Modelo de negocios del proyecto

Versión 3 · 23 de noviembre de 2026 · Presentada para revisión. Destino: IV.I a IV.III de la pestaña t.0 del [informe académico](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit?tab=t.0). La selección de texto para una eventual carga termina inmediatamente antes del encabezado «IV. IV. Mapeo de competencia».

## Estado de los requisitos

| Requisito | Google Docs al revisar | Cobertura en P-005 v3 | Fundamento |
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

Competencia actual. Las consultoras y empresas de auditoría que revisan configuraciones de firewall pueden atender la misma necesidad. Un centro de operaciones de seguridad (SOC) también puede prestar ese servicio si su oferta incluye contrastar las reglas del equipo con la normativa del cliente. Al comparar alternativas, la organización puede examinar una muestra del entregable y verificar si permite identificar el criterio aplicado, la evidencia obtenida y las excepciones que requieren interpretación profesional.

Competidores potenciales. Un proveedor de servicios administrados que ya trabaja con equipos FortiGate podría incorporar a su oferta auditorías basadas en las normativas de sus clientes. Para prestar ese servicio tendría que adaptar los controles a cada normativa, mantener las consultas ante cambios de FortiOS y entregar evidencia que el cliente pueda revisar.

Sustitutos. En la institución pública, el personal ya revisa manualmente las reglas y sus atributos. Una planilla puede servir para registrar la cláusula, la configuración examinada y el fundamento de las excepciones. Otra opción para una organización con capacidad técnica es desarrollar scripts de uso interno para sus controles recurrentes. En ese caso, el propio equipo asume el mantenimiento de las consultas y la documentación necesaria para que otra persona pueda reconstruir el resultado.

Proveedores. La generación y el almacenamiento dependen de servicios de AWS. Su disponibilidad y el costo por auditoría influyen en la posibilidad de sostener el uso del sistema. En el caso de Fortinet, las licencias disponibles condicionaron las pruebas del proyecto. Para verificar un control en otro equipo, el operador debe considerar la versión de FortiOS, la compatibilidad de la consulta con la API documentada y los datos accesibles con el perfil de lectura. ZConsulting brindó el ámbito para formular la idea inicial y la institución pública facilitó el entorno de pruebas.

Clientes potenciales. El perfil con respaldo más directo es una organización con equipos FortiGate, normativa propia y personal autorizado para revisar la configuración. El operador del área técnica utiliza la herramienta y el auditor interno puede recibir el reporte para revisar la evidencia. La decisión de adoptar el sistema o contratar una auditoría corresponde a la organización. En el proyecto, la participación de la institución pública está documentada como ámbito de pruebas. La encuesta del capítulo II aporta un indicio sobre la necesidad: seis de diez participantes señalaron facilitar auditorías entre los beneficios esperados. La pregunta se refería a la propuesta inicial de seguridad en la nube. La disposición a pagar por PostureGuard y la demanda de una modalidad comercial siguen abiertas.

## Fuentes y decisiones

- La [ficha reglamentaria](../requisitos/04-modelo-de-negocios.md) orienta la revisión de la definición del negocio, la estrategia y la rivalidad amplificada.
- La misión y la visión proceden de [P-001](P-001-capitulo-i.md). El alcance de la encuesta y las alternativas de auditoría se desarrollan en [P-002](P-002-capitulo-ii.md). Los permisos y las responsabilidades institucionales se describen en [P-003](P-003-capitulo-iii.md).
- El uso interno y la prestación por una consultora se presentan como modalidades posibles. Queda por confirmar cuál prevé el equipo como modalidad principal.

## Aprobación y carga

Pendiente de aprobación editorial para los apartados IV.I, IV.II y IV.III.
