# P-005 · Modelo de negocios del proyecto

Versión 2 · 23 de noviembre de 2026 · Presentada para revisión. Destino: IV.I a IV.III de la pestaña t.0 del [informe académico](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit?tab=t.0). La selección de texto para una eventual carga termina inmediatamente antes del encabezado «IV. IV. Mapeo de competencia».

## Estado de los requisitos

| Requisito | Google Docs al revisar | Cobertura en P-005 v2 | Fundamento |
|---|---|---|---|
| R-04-01 Actividades, mercado y tecnología | IV.I · Parcial | Cubierto | La oferta vigente describe supervisión multicloud y remediación automática. La propuesta delimita el servicio, los usuarios y la tecnología para auditar FortiGate. |
| R-04-02 Visión y misión | IV.II · Parcial | Cubierto | Las definiciones vigentes corresponden al proyecto cloud inicial. Se recuperan la misión y la visión aprobadas en I.II. |
| R-04-03 Rivalidad amplificada | IV.III · Parcial | Cubierto | Están las cinco categorías. Se revisan sus efectos sobre la adopción y el papel atribuido a la institución pública y a ZConsulting. |
| R-04-04 Mapeo de competencia | IV.IV | Fuera del alcance de esta revisión | El encabezado de IV.IV marca el límite de edición acordado. |

## Texto propuesto para revisión

### IV.I. Definición del negocio

PostureGuard se orienta a organizaciones que administran equipos FortiGate y deben justificar ante una revisión interna si su configuración satisface requisitos propios. El usuario directo es el personal de redes o ciberseguridad. Su tarea consiste en identificar la cláusula aplicable, localizar la configuración pertinente y explicar el resultado a quien revisa la auditoría.

La propuesta de valor consiste en que un segundo integrante del equipo pueda seguir el fundamento de un hallazgo desde la cláusula hasta la configuración observada. Para prestar ese apoyo, PostureGuard recibe la normativa, identifica controles verificables y utiliza Amazon Bedrock para generar un script de auditoría. El ejecutor valida el script y consulta el FortiGate con permisos de lectura. El operador recibe un reporte con el resultado y la evidencia disponible. Cuando corresponde una remediación, el responsable de la configuración decide cómo tratarla.

Una modalidad posible de adopción es el uso interno por un equipo que ya realiza estas revisiones. Podría comenzar por una normativa conocida y comparar el reporte con una revisión manual sobre la misma configuración. Esa comparación permitiría evaluar el esfuerzo del operador y la posibilidad de que otra persona reconstruya el hallazgo. Una consultora también podría utilizar el prototipo como apoyo a una auditoría autorizada por un cliente. La factibilidad de esta modalidad comercial queda por validar.

### IV.II. Definiciones estratégicas

La misión de PostureGuard es facilitar la revisión de configuraciones FortiGate mediante reportes que permiten rastrear cada hallazgo hasta la cláusula que lo origina.

Su visión es que equipos de redes y ciberseguridad de instituciones del nordeste argentino con normativas propias puedan reutilizar este método y revisar sus resultados de manera independiente. Para avanzar hacia esa visión, cada institución debería poder reconocer sus propios criterios de auditoría en el reporte y determinar si la evidencia basta para sustentar la conclusión.

### IV.III. Análisis de rivalidad amplificada

Competencia actual. Una organización que necesita revisar la configuración de su firewall puede recurrir a una auditoría profesional o a las comprobaciones disponibles en su entorno Fortinet. La conveniencia de cada alternativa depende de quién define los controles, qué evidencia conserva y quién interpreta las excepciones. Un equipo puede combinar el criterio profesional de un auditor con los reportes de una herramienta.

Competidores potenciales. Un proveedor de servicios administrados podría incorporar la verificación de normativas institucionales a su oferta. Un equipo interno con conocimiento de FortiOS también podría desarrollar scripts para sus propios controles. En ambos casos tendría que mantener las verificaciones ante cambios de versión y documentar cómo relaciona cada resultado con la cláusula de origen.

Sustitutos. La revisión manual ya se practica en la institución pública. El personal busca políticas por sus atributos y examina su configuración; puede conservar el resultado en una planilla. Este procedimiento permite incorporar contexto operativo cuando una regla admite excepciones. Su utilidad para una revisión posterior depende de que queden registrados el criterio aplicado y la evidencia examinada.

Proveedores. La generación y el almacenamiento dependen de servicios de AWS. Un cambio en su disponibilidad o en el costo por auditoría puede afectar la continuidad del uso institucional. Fortinet suministra la tecnología del dispositivo auditado. La versión de FortiOS y los permisos del perfil de lectura condicionan la evidencia que puede obtenerse para cada control. Durante el desarrollo, ZConsulting brindó el ámbito para formular la idea inicial y la institución pública facilitó el entorno de pruebas.

Clientes potenciales. El perfil con respaldo más directo es una organización con equipos FortiGate, normativa propia y personal autorizado para revisar la configuración. El área técnica utilizaría el reporte y el responsable de la configuración decidiría sobre las recomendaciones. La encuesta del capítulo II aporta un indicio sobre la necesidad: seis de diez participantes señalaron facilitar auditorías entre los beneficios esperados. La pregunta se refería a la propuesta inicial de seguridad en la nube. La disposición a pagar por PostureGuard y la demanda de una modalidad comercial siguen abiertas.

## Fuentes y decisiones

- La [ficha reglamentaria](../requisitos/04-modelo-de-negocios.md) orienta la revisión de la definición del negocio, la estrategia y la rivalidad amplificada.
- La misión y la visión proceden de [P-001](P-001-capitulo-i.md). El alcance de la encuesta y las alternativas de auditoría se desarrollan en [P-002](P-002-capitulo-ii.md). Los permisos y las responsabilidades institucionales se describen en [P-003](P-003-capitulo-iii.md).
- El uso interno y la prestación por una consultora se presentan como modalidades posibles. Queda por confirmar cuál prevé el equipo como modalidad principal.

## Aprobación y carga

Pendiente de aprobación editorial para los apartados IV.I, IV.II y IV.III.
