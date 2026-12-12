# F-005 · Alternativas para la auditoría de políticas de firewall

Capítulo IV, apartado IV.III de [P-005](../propuestas/P-010-capitulo-iv.md#antecedente-p-005). Fuentes consultadas el 23 de noviembre de 2026. Estado editorial: propuesta en revisión.

La pregunta que orienta esta ficha es qué alternativas documentadas pueden cubrir la revisión de reglas y la evaluación de controles que el borrador inicial asociaba al monitoreo de infraestructura cloud. Los hallazgos siguientes son paráfrasis.

## FireMon Policy Manager

En los apartados «The solution» y «Results», FireMon describe el caso de un banco que utilizó Policy Manager para analizar reglas redundantes, ocultas o demasiado permisivas y generar reportes vinculados a PCI DSS y CIS. Sirve como ejemplo de competencia comercial en revisión de políticas. El proveedor describe una implementación sobre infraestructura Cisco. Este caso por sí solo no acredita resultados equivalentes con FortiGate, aceptación de documentos normativos propios ni superioridad de un producto.

Referencia APA: FireMon. (s. f.). *Visibility and control across 1.5 million firewall rules*. [Estudio de caso del fabricante](https://www.firemon.com/case-study/national-bank-1-5-million-firewall-rules).

## Fortinet Security Rating

El apartado «Security rating» de la guía de administración de FortiOS 7.4.9 describe cómo pasar de una puntuación agregada a resultados por control, recomendaciones y referencias a FSBP, PCI o CIS. La guía distingue controles básicos y sujetos a licencia. En particular, la vista agrupada por CIS requiere una licencia válida. La función constituye un sustituto parcial cuando el control incorporado coincide con la necesidad institucional. La guía corresponde a una versión concreta y no documenta que el equipo de la institución pública disponga de todas las funciones descritas.

Referencia APA: Fortinet. (s. f.). *Security rating*. En *FortiOS 7.4.9 administration guide*. [Guía del fabricante](https://docs.fortinet.com/document/fortigate/7.4.9/administration-guide/292634/security-rating).

## Decisión para el capítulo

FireMon ilustra una oferta comercial existente y Security Rating una alternativa que el administrador podría tener en su entorno. Las consultoras y los SOC se comparan por el servicio que efectivamente incluya su encargo. Los posibles nuevos oferentes se presentan como escenarios. Las dos fuentes son primarias y describen capacidades, sin aportar una medición independiente de demanda local, ahorro de tiempo o desempeño comparado de PostureGuard.
