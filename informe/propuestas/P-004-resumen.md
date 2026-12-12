# P-004 · Resumen del informe

Versión 1 · 22 de noviembre de 2026 · Aprobada y cargada en Google Docs. Destino: los seis párrafos entre la portada y el índice, en la pestaña t.0 del [informe académico](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit?tab=t.0).

## Estado de los requisitos

| Requisito | Google Docs al revisar | Cobertura en P-004 v1 | Fundamento |
|---|---|---|---|
| RR 97/23, art. 22.2 · Reflejar el trabajo realizado en hasta 600 palabras | Parcial, lectura del 22 de noviembre de 2026 | Cubierto en el texto propuesto (278 palabras) | El resumen describe el planteo inicial de CSPM e IAM, atribuye al sistema remediación autónoma y un puntaje global, y afirma una reducción de tiempos que las pruebas documentadas no midieron. |

## Texto propuesto para revisión

En una institución pública, el personal de redes y ciberseguridad debe determinar si la configuración del firewall cumple las condiciones establecidas en su normativa. Cuando las políticas carecen de una convención uniforme de nombres, localizar una regla puede exigir la revisión de rangos de direcciones IP, orígenes, destinos y servicios. En este Proyecto Final de Grado se desarrolló PostureGuard, un prototipo que asiste al personal en esa tarea y permite rastrear cada hallazgo hasta la cláusula que motivó la verificación.

El operador carga una normativa en PDF o DOCX desde una aplicación de escritorio. A partir del texto, el sistema identifica controles verificables y utiliza Amazon Bedrock para generar un script de auditoría. Cuando está habilitada la base de conocimientos, recupera documentación técnica de FortiGate para orientar la generación. Antes de ejecutarse, el script pasa por dos validaciones. El ejecutor consulta la configuración del firewall con permisos de solo lectura y genera un reporte que reúne, para cada control, la cláusula de origen, el resultado y la evidencia disponible. Cuando corresponde, incluye una propuesta de remediación cuya aplicación queda a criterio del responsable de la configuración.

Las pruebas incluyeron comprobaciones en el entorno productivo de la institución pública y ensayos en un entorno aislado. Se verificó la recuperación de documentación pertinente, se comprobaron las consultas a FortiGate y se contrastaron los hallazgos y las recomendaciones con configuraciones conocidas. Las pruebas también mostraron una limitación del prototipo: ante una respuesta vacía o un campo ausente, un control puede aparecer como aprobado o fallido con evidencia insuficiente. El vínculo entre cláusula, resultado y evidencia permite al operador revisar el fundamento de cada hallazgo antes de utilizarlo como conclusión de auditoría.

## Fuentes y decisiones

Se propone sustituir el resumen completo. El problema y el alcance proceden del [capítulo I](P-001-capitulo-i.md). El procedimiento de prueba, el entorno y los límites de la evidencia se describen en el [capítulo III](P-003-capitulo-iii.md). La extensión se comprobó sobre los tres párrafos propuestos conforme al [requisito del resumen](../requisitos/README.md).

## Aprobación y carga

El 22 de noviembre de 2026 se aprobó y cargó P-004 v1. Se cotejaron los tres párrafos (278 palabras) con la propuesta y se verificó el salto de página que precede al índice.
