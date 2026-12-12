# P-012 · Capítulo VI · Metodologías de gestión

Versión 6 · 11/12/2026 · Propuesta para revisión del autor. Destino: capítulo VI del informe. Carga pendiente.

## Texto propuesto

### 6.1. Técnicas y prácticas de ingeniería de software

El relevamiento parte de una tarea del personal de redes: determinar si la configuración de un FortiGate satisface una cláusula de la normativa de la organización. Para diseñar una comprobación se identifica qué configuración permite evaluar la cláusula, qué dato se puede obtener con acceso de lectura y qué aspecto requiere interpretación profesional. Esta delimitación orienta tanto el diseño del control como la revisión posterior de su resultado.

El desarrollo se organiza en componentes que pueden comprobarse por separado. El generador recibe la normativa y produce un script. Antes de consultar el firewall, el ejecutor comprueba la integridad del script y vuelve a validarlo. Durante la ejecución solo están disponibles las operaciones de lectura autorizadas y las funciones que registran los resultados. La API local y la aplicación de escritorio permiten probar la consulta y presentación de un reporte con datos conocidos antes de integrar el recorrido completo.

### 6.2. Trazabilidad del proyecto

La interfaz de escritorio ilustra cómo se sigue una tarea desde el requisito hasta su aceptación. El equipo define qué debe permitir la interfaz y acuerda su aspecto antes de programarla. Luego prueba la versión implementada, revisa los requisitos a partir del resultado y vuelve a ajustar y probar la interfaz. Cuando las pruebas satisfacen al equipo, presenta la versión al profesor para validar que cumple los requisitos acordados. El cierre de la tarea reúne la comprobación funcional y la validación del profesor.

La trazabilidad vincula una necesidad con el componente que la atiende y con una comprobación que permite revisar el entregable. En cada auditoría, la cláusula citada y la evidencia de configuración permiten además examinar cómo se llegó al hallazgo.

| Necesidad | Decisión o entregable | Comprobación y alcance |
|---|---|---|
| Evaluar una normativa institucional | Generador de controles a partir del documento | En la prueba del 21 de noviembre se procesó el anexo I de la DA 641/2021. El anexo G del informe permite seguir los controles hasta las cláusulas citadas. |
| Limitar las consultas al firewall | Catálogo de consultas de lectura, validador y ejecutor | El motor incluye pruebas con scripts que deben rechazarse. En una auditoría se comprueban la integridad y la validez del artefacto antes de permitir su ejecución. |
| Permitir que el responsable examine la recomendación | Reporte, API local e interfaz de escritorio | La prueba local con un hallazgo conocido verificó sus filtros, el detalle de la recomendación y las exportaciones. La prueba productiva del 21 de noviembre aportó hallazgos para revisar su interpretación. |

*Tabla 6.1. Relación entre necesidades, entregables y comprobaciones de PostureGuard.*

### 6.3. Gestión de la configuración del proyecto

El repositorio Git conserva el código del motor, la API local, la interfaz de escritorio y la definición de infraestructura en Terraform. Un commit identifica la versión de desarrollo examinada. Por ejemplo, el registro de revalidación local del 16 de noviembre consigna el commit inicial 5b816e6, el entorno de ejecución y el comando de prueba. Estos datos permiten reconstruir qué componentes se probaron juntos.

Para una auditoría también se necesita identificar el script generado, que puede variar entre ejecuciones. El generador registra su huella SHA-256 y el ejecutor la verifica antes de usar el artefacto. El catálogo de consultas y las reglas del validador delimitan las operaciones admitidas. En AWS, los roles IAM separan el acceso al modelo del acceso a la credencial de lectura del firewall. La credencial se administra en Secrets Manager.

### 6.4. Testing del proyecto

Las pruebas del motor incluyen casos de rechazo de scripts, comprobaciones de los límites de ejecución y evaluaciones del generador con datos grabados. Las pruebas de integración local utilizan una API HTTP, una base SQLite temporal y la interfaz de escritorio. Una ejecución con el firewall incorpora otra comprobación: revisar si la configuración observada respalda la conclusión expresada en el reporte.

| Fecha y entorno | Prueba | Resultado y alcance |
|---|---|---|
| 15/11/2026 · organización | Auditoría productiva en la versión previa a la incorporación de la generación aumentada por recuperación (RAG) | El equipo comprobó la generación del script y la consulta a FortiGate, completó la auditoría y revisó el reporte. Por solicitud de la organización, el contenido interno del reporte se mantiene reservado. |
| 16/11/2026 · entorno local | Regresión conjunta de la API y la interfaz en modo de prueba de Qt | El registro consigna 86 pruebas aprobadas. En la comprobación funcional complementaria se importó un resultado sintético, se consultó la recomendación y se verificó que el resultado persistía tras reiniciar la API. |
| 21/11/2026 · AWS, estación Windows y FortiGate productivo | Generación con Bedrock, ejecución desde la estación con acceso al firewall e importación del reporte | La corrida registró 12 controles: 8 aprobados y 4 fallidos según la salida del prototipo. La revisión detectó problemas de interpretación, entre ellos el criterio aplicado a NTP. El procedimiento y las observaciones se desarrollan en el anexo G. |

*Tabla 6.2. Pruebas registradas y alcance de sus resultados.*

La revisión del control de NTP ilustra la diferencia entre obtener un dato y evaluar correctamente un requisito. El equipo debe contrastar qué exige la cláusula sobre sincronización horaria, qué configuración devuelve el firewall y qué condición utilizó el script para clasificarla. Por ese motivo, los ocho controles clasificados como aprobados describen la salida de esa ejecución. Para estimar el cumplimiento institucional se requiere revisar la suficiencia de la evidencia de cada control.

A partir de los casos observados el 21 de noviembre, el equipo amplió la base de conocimientos utilizada para generar los controles de auditoría. Según la revisión del equipo, este ajuste mejoró la respuesta del sistema al interpretar la sincronización horaria mediante FortiGuard y al evaluar la cobertura de antivirus e IPS en las políticas del firewall. El equipo contrastó las respuestas con casos de prueba cuyos resultados esperados ya conocía. Tras ampliar la base de conocimientos, observó que más casos coincidían con el resultado esperado. Esta comparación se refiere a los casos de prueba del equipo. La repetición de la auditoría productiva del 21 de noviembre queda sin confirmar.

---

**Integración editorial.** Sustituir el cuerpo del capítulo VI y corregir la numeración repetida de VI.I. La propuesta cubre los cuatro temas del art. 24.3.6 de RR 97/23. Las referencias a gobernanza IAM como producto, rollback, remediación automática y tiempo de respuesta a incidentes se retiran del texto. La planificación y sus riesgos se desarrollan en V. Aplicar a las dos tablas el formato acordado del informe.

**Fuentes para revisión.** [Requisitos del capítulo VI](../requisitos/06-metodologias-de-gestion.md), [registro de validación local](../../docs/context/handoffs/2026-11-15-local-functional-validation.md), [evidencia de la corrida del 21/11](../evidencia/E-002-primera-prueba-real.md) y [capítulo V aprobado](P-011-capitulo-v.md). Los resultados de pruebas se citan con sus fechas históricas.
