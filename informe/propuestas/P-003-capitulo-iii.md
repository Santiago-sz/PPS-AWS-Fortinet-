# P-003 · Entorno y dominio del sistema de información

Versión 1 · 22 de noviembre de 2026 · Presentada para revisión. Destino: capítulo III de la pestaña t.0 del [informe académico](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit?tab=t.0).

## Estado de los requisitos

| Requisito | Google Docs al revisar | Cobertura en P-003 v1 | Resultado de la revisión |
|---|---|---|---|
| R-03-01 Entorno | III.I · Parcial | Cubierto | El texto identifica AWS y Fortinet, pero describe un entorno multicloud y usa «ENTIDAD». La propuesta identifica la institución pública, el equipo auditado y las interfaces del prototipo. |
| R-03-02 Dominio | III.II · Parcial | Cubierto | La tabla mezcla personas y servicios. El texto presenta remediación automática y supervisión de identidades cloud. Se precisan los roles, los datos y las operaciones de una auditoría. |
| R-03-03 Alcance | Primer III.IV · Parcial | Cubierto | El alcance promete un puntaje global, MTTR y correcciones automáticas. Se distinguen el recorrido del sistema y los entregables del proyecto en III.III. |
| R-03-04 Límites | Segundo III.IV · Parcial | Cubierto | Las restricciones se refieren al planteo inicial. Se explicitan permisos, conectividad, disponibilidad de evidencia y límites de las conclusiones. |

## Texto propuesto para revisión

**III.I. Entorno del sistema de información.** En la institución pública, el personal de redes y ciberseguridad revisa si la configuración del firewall FortiGate satisface las condiciones establecidas en la normativa aplicable. Para justificar una observación, necesita identificar la cláusula, localizar los datos pertinentes del equipo y explicar cómo esos datos sustentan el resultado. PostureGuard asiste al personal en ese recorrido.

El operador trabaja desde una aplicación de escritorio conectada a una API local. Desde allí carga la normativa y consulta los resultados sincronizados. Un componente de integración transfiere los documentos y recupera los reportes. AWS aloja los artefactos y proporciona los servicios de generación y ejecución. Amazon Bedrock interviene en la generación del script. Para consultar la configuración, el ejecutor necesita conectividad con la API del FortiGate y permisos de lectura sobre los datos requeridos por el control.

**III.II. Dominio del sistema de información.** La unidad de análisis es el control verificable. Una **normativa** contiene las cláusulas que establecen las condiciones que se deben cumplir. De una cláusula pueden surgir uno o más **controles**. Por ejemplo, si una cláusula restringe el acceso entre dos redes, el control debe precisar qué condición buscar en las reglas del firewall. El nombre de una regla por sí solo puede aportar poca información. El origen, el destino, el servicio y la acción permiten al personal interpretar su configuración.

Una **ejecución** corresponde a la aplicación de un script de auditoría validado. Para cada control evaluado, el **hallazgo** expresa el resultado y la **evidencia** recoge los datos observados que permiten revisarlo. Cuando corresponde, el reporte incluye una **propuesta de remediación** asociada al hallazgo. El responsable revisa la recomendación y decide su tratamiento dentro del procedimiento de la institución.

*Tabla 3.1. Roles y responsabilidades en la auditoría de configuraciones FortiGate.*

| Rol | Intervención |
|---|---|
| Operador de redes o ciberseguridad | Selecciona la normativa, consulta el reporte y contrasta los hallazgos con las cláusulas y la configuración observada. |
| Responsable técnico del entorno | Habilita el acceso de lectura y la conectividad necesarios. Cuando el flujo requiere aprobación previa, una persona autorizada habilita la ejecución. |
| Responsable de la configuración | Evalúa las propuestas de remediación y decide si corresponde tramitar un cambio mediante el procedimiento institucional. |

Una misma persona puede desempeñar más de un rol. La organización determina la normativa aplicable y los permisos concedidos. El equipo del proyecto define el catálogo de consultas admitidas, las reglas de validación y los límites de ejecución. La versión de FortiOS y la configuración del equipo condicionan qué datos puede recuperar una consulta autorizada.

**III.III. Alcance del sistema de información y del proyecto.** El sistema recibe una normativa en PDF o DOCX con texto extraíble, identifica controles verificables y conserva su referencia a la cláusula de origen. El generador produce un script de auditoría. Cuando se habilita la base de conocimientos, recupera documentación técnica para orientar la generación. La normativa institucional proporciona el criterio con el que se evalúa la configuración.

Antes de ejecutar el script, el ejecutor comprueba su integridad y repite la validación. Durante la auditoría, el entorno restringido permite consultar mediante GET los recursos del FortiGate incluidos en el catálogo autorizado. El resultado es un reporte por auditoría. El operador puede consultarlo desde la aplicación y exportarlo en Markdown o JSON.

El proyecto comprende el desarrollo del motor de auditoría, la infraestructura de ejecución, la API local y la aplicación de escritorio. También comprende pruebas de sus componentes y del recorrido de una normativa hasta el reporte. En las pruebas registradas con un equipo real, el ejecutor se corrió localmente con acceso al FortiGate y el reporte pudo consultarse desde la aplicación. La ejecución desde AWS requiere una ruta de red hacia el equipo institucional.

**III.IV. Límites y restricciones.** El objeto auditado es la configuración del firewall FortiGate accesible con el perfil de lectura y el catálogo de consultas del prototipo. La auditoría de identidades de AWS, la supervisión continua de recursos multicloud y la aplicación de cambios al firewall quedan fuera del alcance. Las remediaciones se entregan para revisión humana. Cada ejecución informa lo observado en el momento de la consulta.

La cobertura depende del contenido de la normativa y de los datos que expone el equipo. Un requisito sobre un procedimiento administrativo, por ejemplo, puede exigir evidencia que la API del firewall no proporciona. Una respuesta vacía o un campo ausente también pueden impedir que el operador fundamente una conclusión. En pruebas del prototipo se observaron controles marcados como aprobados o fallidos con evidencia insuficiente. Ante esa situación, corresponde revisar el hallazgo y registrar qué información falta antes de utilizarlo como conclusión de auditoría.

## Fuentes y decisiones

- [Requisitos del capítulo III](../requisitos/03-entorno-y-dominio.md), [alcance aprobado en P-001](P-001-capitulo-i.md) y [estudio de mercado en P-002](P-002-capitulo-ii.md). Security Hub y FortiCNAPP figuran en el estudio de mercado. La tabla 3.1 reemplaza la antigua tabla de actores y conserva el título encima de la tabla.
- En la lectura del 22 de noviembre se cotejaron III.I a III.IV y la descripción del sistema en IX, pestaña t.0. La propuesta corrige la repetición de III.IV y preserva el tratamiento de las variables internas y externas dentro del dominio.
- [Estado técnico en el commit publicado 19acf70](https://github.com/Santiago-sz/PPS-AWS-Fortinet-/blob/19acf70/docs/context/status.md) y [ejecución local](https://github.com/Santiago-sz/PPS-AWS-Fortinet-/blob/19acf70/docs/context/local-executor-run.md). Al revisar IX y XI, actualizar los pasajes que aún presentan las pruebas con equipo real como futuras. Distinguir esa evidencia de la conectividad entre el ejecutor de AWS y el firewall. El [tratamiento automático de datos ausentes](https://github.com/Santiago-sz/PPS-AWS-Fortinet-/blob/19acf70/docs/context/decisions/12-datos-ausentes-indeterminate.md) continúa como propuesta.
- El documento vigente menciona seis meses y licencias de Fortinet como restricciones. Para recuperarlas en el capítulo, confirmar si fueron condiciones efectivas del proyecto y qué período o licencia correspondió.

## Aprobación y carga

Pendiente de revisión editorial. La carga en Google Docs requiere aprobación de esta versión.
