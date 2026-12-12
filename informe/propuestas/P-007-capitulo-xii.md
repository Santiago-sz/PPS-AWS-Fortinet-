# P-007 · Capítulo XII — Lecciones aprendidas

Versión 3 · 27 de noviembre de 2026 · Estado editorial: aprobada, aplicada y verificada.

Destino: informe de Google Docs, pestaña t.0, después del capítulo XI. El capítulo XIII deberá quedar entre XII y la conclusión. Lectura de referencia: 27/11/2026, cotejada mediante el conector con el documento vigente. Atiende OBS-01 de la revisión PIF del 26/11/2026.

## Estado de los requisitos

| Requisito | Google Docs al revisar | Cobertura en la propuesta v3 | Fundamento del diagnóstico inicial |
|---|---|---|---|
| R-12-01: aspectos positivos | Sin capítulo XII; G.7 documenta observaciones técnicas de una corrida | Cubierto mediante experiencia laboral, investigación conjunta, especialización, reuniones, adaptación técnica y revisión de resultados | La conclusión y el anexo G no desarrollan una retrospectiva del proceso |
| R-12-02: aspectos a mejorar | Sin apartado específico de lecciones aprendidas | Cubierto mediante validación temprana del alcance, formación en harness, seguimiento, documentación, consultas, accesos y calidad de hallazgos | Las funciones futuras de XI no sustituyen el análisis del trabajo realizado |

La cobertura fue comprobada tras cargar el capítulo XII el 27/11/2026. Se subsana la ausencia de contenido señalada por OBS-01; queda pendiente incorporar el capítulo al índice general cuando se complete la estructura. Esta versión incorpora las respuestas del autor del 27/11/2026 sobre responsabilidades, organización y dificultades, junto con sus precisiones sobre harness engineering, corridas realizadas en el laboratorio de AWS y exclusión de Security Fabric. Los resultados específicos de esas corridas no se detallan porque todavía no fueron aportados.

## Texto propuesto para revisión

**XII. Lecciones aprendidas del proyecto**

El desarrollo de PostureGuard comprendió una etapa de investigación inicial, la profundización del problema y de las herramientas disponibles, la construcción de los componentes y su evaluación en distintos entornos. A lo largo de ese recorrido, el equipo debió revisar el alcance, distribuir responsabilidades y adaptar decisiones técnicas a los requisitos académicos y a las condiciones de acceso a la infraestructura. Estas experiencias permitieron identificar prácticas que favorecieron el avance y aspectos que convendría abordar de otra manera en futuros proyectos.

Las lecciones aprendidas se relacionan tanto con el producto como con el proceso de trabajo. Incluyen la vinculación con el ámbito profesional de los integrantes, la coordinación entre especialidades, el aprendizaje de herramientas de inteligencia artificial y la necesidad de contrastar los resultados con configuraciones reales. También comprenden dificultades de planificación y documentación que se hicieron visibles a medida que el sistema evolucionó.

**XII.I. Aspectos positivos del proyecto**

**Elección temprana de un área vinculada con la experiencia laboral**

Uno de los aspectos positivos fue definir tempranamente el área de interés del proyecto y relacionarla con actividades que los integrantes realizan en sus trabajos fuera de la universidad. La cercanía con tareas de infraestructura y seguridad aportó un contexto para reconocer problemas y orientar la investigación. Esta vinculación permitió trabajar sobre una necesidad conectada con la práctica profesional y sostener el interés durante el desarrollo.

La experiencia muestra el valor de seleccionar un dominio conocido y utilizar ese conocimiento como punto de partida para formular preguntas, consultar a operadores y evaluar la utilidad de la solución. Al mismo tiempo, el conocimiento del área debe complementarse con pruebas que permitan determinar qué parte del problema puede resolverse con los recursos y el tiempo disponibles.

**Investigación conjunta y especialización progresiva**

Durante el primer cuatrimestre, ambos integrantes comenzaron la investigación de manera conjunta, mientras Jorge Santiago Suarez realizó pruebas iniciales en AWS. En el segundo cuatrimestre se profundizó el estudio de las herramientas y del estado del mercado, junto con la elaboración y realización de encuestas. Esa investigación compartida proporcionó una base para discutir el problema y las alternativas antes de concentrar el trabajo en componentes específicos.

A medida que avanzó la implementación, Jorge Santiago Suarez se especializó en AWS. Hector Santiago Guglielmone se concentró en FortiGate, la investigación de políticas y la información técnica del equipo, y desarrolló la API local y la interfaz de escritorio. La documentación del proyecto también estuvo a su cargo. La investigación sobre inteligencia artificial y las solicitudes de presupuesto a AWS se trabajaron en conjunto. Ambos participaron en pruebas sobre AWS, modelos de IA, Bedrock y el funcionamiento de la API y la interfaz.

Esta distribución permitió profundizar en áreas diferentes y mantener espacios de revisión compartida. La lección es combinar responsabilidades identificables con oportunidades de intercambio, de modo que las decisiones de cada componente puedan evaluarse por su efecto sobre el sistema completo.

**Reuniones semanales y decisiones compartidas**

Las reuniones semanales fueron el mecanismo de coordinación que resultó más útil para el equipo. En ellas se revisaban los avances de cada integrante, el estado del sistema, los errores encontrados y las posibilidades de mejora. Estos encuentros permitieron revisar el trabajo del otro y discutir ajustes cuando una decisión afectaba a más de un componente.

Entre los temas resueltos conjuntamente estuvieron la utilización de Bedrock, el consumo previsto de AWS, la elección de los entornos de prueba, los ámbitos de convocatoria para las encuestas y la decisión entre una aplicación de escritorio y una solución web. La experiencia permite conservar las reuniones como práctica de seguimiento, acompañándolas con un registro actualizado de las decisiones y las tareas que surgen de ellas.

**Adaptación de la arquitectura ante la revisión del alcance**

Al comenzar a implementar el sistema, el equipo advirtió que el planteo inicial era demasiado amplio para las herramientas de inteligencia artificial que debía incorporar. La conversación con el Ing. Sergio Lapertosa, en la que se precisó el requerimiento de utilizar generación aumentada por recuperación, o RAG, fue un punto relevante para revisar la propuesta. A partir de ese intercambio se replantearon las conexiones con AWS y el modelo de IA que se utilizaría.

La arquitectura que ya se había planteado en AWS pudo aprovecharse como base para los ajustes. La incorporación de una solución de RAG administrado mediante Bedrock permitió resolver la adaptación con rapidez. Sin embargo, reunir información de calidad y validada para cargar en la base de conocimientos exigía un tiempo que debía contemplarse dentro del desarrollo. El alcance previsto incluía la utilización de Security Fabric, pero ampliar la información de referencia para sostener esa incorporación comprometía la posibilidad de terminar el proyecto dentro del plazo disponible. Por ese motivo, el equipo descartó esa incorporación y concentró el trabajo en el alcance de auditoría FortiGate.

Esta experiencia dejó como aprendizaje que la viabilidad de una solución con RAG también depende de la disponibilidad de información adecuada y del esfuerzo necesario para seleccionarla y validarla. La planificación debe considerar ese trabajo junto con la implementación de la recuperación y la integración del modelo. Disponer de un servicio administrado permite resolver parte de la infraestructura, mientras que la preparación del contenido sigue requiriendo tiempo y criterio técnico.

**Elección de herramientas que el equipo pudiera comprender**

La incorporación de harness engineering al desarrollo del código del repositorio requirió una etapa de aprendizaje. En esta experiencia, el término se refiere a la preparación de instrucciones, contexto y mecanismos de trabajo y verificación para orientar el desarrollo asistido por IA. El equipo no estaba familiarizado con este enfoque y consultó materiales, videos y asistentes de IA para comprender su funcionamiento. Se realizaron distintos intentos para identificar una alternativa adecuada; algunas opciones ofrecían capacidades amplias, pero su complejidad dificultaba comprenderlas en su totalidad.

Frente a esa situación, el equipo optó por definir una alternativa propia más simple y comprensible. La experiencia permitió reconocer que la selección de una herramienta también debe considerar la capacidad de entender su comportamiento, mantenerla y reconocer sus límites. Para el proyecto resultó valioso priorizar una solución que pudiera explicarse y revisarse durante el desarrollo.

**Incorporación de restricciones de seguridad en el diseño**

La arquitectura separa la generación del script de su ejecución. El código generado se somete a validación estática y el ejecutor vuelve a comprobarlo antes de utilizarlo. Las consultas al FortiGate se limitan a operaciones de lectura sobre un catálogo definido, mientras que las remediaciones se presentan para revisión humana. Estas decisiones establecen condiciones concretas para utilizar código generado por IA dentro del sistema.

La experiencia con los permisos institucionales reforzó la importancia de explicar estas condiciones. Para habilitar el acceso de auditoría era necesaria la intervención de un perfil administrativo que pudiera crear el usuario de API con permisos de solo lectura. El equipo no disponía inicialmente de ese perfil y tuvo que tramitar solicitudes dentro de la institución pública. La primera solicitud no fue aprobada; después de explicar cómo funcionaría el acceso por API, se obtuvo la autorización. El aprendizaje comprende tanto el diseño de permisos acotados como la comunicación de su finalidad a quienes administran la infraestructura.

**Validación gradual de la integración**

Las pruebas locales de noviembre de 2026 permitieron comprobar la comunicación entre la aplicación de escritorio, la API y la persistencia con resultados sintéticos. Ese recorrido incluyó carga de documentos, recuperación y exportación de resultados y reconexión del cliente. Posteriormente, la prueba del 21 de noviembre incorporó la generación con Bedrock y la consulta a un equipo productivo mediante ejecución local, según se documenta en el anexo G. La secuencia permitió distinguir problemas de integración de problemas en el contenido de los hallazgos. Conviene conservar esta validación por etapas, indicando qué componentes y condiciones cubre cada prueba.

**Revisión crítica de los resultados obtenidos**

La primera corrida produjo doce resultados, ocho aprobados y cuatro fallidos. La revisión del reporte, desarrollada en el anexo G, permitió identificar situaciones que requerían un análisis adicional: controles sobre administradores aprobados con datos vacíos, un criterio de NTP que no contemplaba la sincronización con FortiGuard y diferencias entre la evaluación de la cobertura de antivirus e IPS. También apareció una propuesta de longitud mínima de contraseña inferior a la configuración que ya tenía el equipo.

Estos casos permiten distinguir la finalización de una ejecución de la validez de sus conclusiones. Un reporte generado correctamente todavía requiere comprobar si la evidencia corresponde al control, si el criterio contempla las configuraciones válidas y si la recomendación resulta pertinente. Registrar las inconsistencias como parte de la evaluación aportó información concreta para orientar las mejoras y evitar interpretar los ocho resultados aprobados como una medición confiable de cumplimiento.

**XII.II. Aspectos a mejorar para el proyecto**

**Comprobación temprana de la viabilidad del alcance**

El alcance inicial se definió principalmente mediante conversaciones sobre las capacidades deseadas, antes de comprobarlas con un prototipo suficientemente representativo. Durante la implementación se hizo evidente que la propuesta era demasiado amplia para las herramientas de IA que debían utilizarse. Esto obligó a revisar decisiones sobre el modelo y las conexiones con AWS cuando el desarrollo ya estaba en marcha.

Si el proyecto comenzara nuevamente, una mejora prioritaria sería acompañar la definición del alcance con pruebas pequeñas de las funciones centrales. Estas pruebas permitirían evaluar el tratamiento de una normativa, la recuperación de información, la generación de controles y el acceso a la configuración del firewall antes de comprometer una solución más extensa. El resultado de esa exploración debería utilizarse para establecer un alcance realizable y dejar identificadas las capacidades que requieren una etapa posterior.

**Consultas académicas e intercambio con otros equipos desde etapas iniciales**

La necesidad de adaptar el sistema para incorporar RAG mostró la conveniencia de consultar con mayor frecuencia durante el cuatrimestre. Una revisión más temprana de los requisitos y de la estrategia técnica habría ofrecido oportunidades para detectar diferencias entre el planteo del equipo y las expectativas académicas antes de avanzar en la implementación.

También se reconoce como mejora comenzar antes el intercambio con compañeros sobre sus proyectos. Conocer sus enfoques, dificultades y herramientas podría haber ayudado a identificar prácticas aplicables a PostureGuard. Para aprovechar ese intercambio, conviene evaluar cada experiencia en relación con el problema propio y realizar pruebas de las alternativas que resulten pertinentes.

**Formación previa y experimentación con harness**

La investigación y los intentos realizados con harness engineering formaron parte del desarrollo del código del repositorio. Esa modalidad permitió aprender sobre una necesidad concreta, pero también exigió dedicar esfuerzo a comprender cómo organizar el trabajo asistido por IA mientras se construía el sistema. La dificultad para entender por completo algunas alternativas limitó las opciones que el equipo podía incorporar con suficiente conocimiento de su funcionamiento.

En un nuevo proyecto sería conveniente reservar una etapa previa para estudiar estas herramientas y ensayarlas en ejercicios o proyectos pequeños. Esa preparación permitiría comparar opciones con mayor criterio y reconocer qué capacidades se necesitan realmente. La experiencia con una alternativa simple puede utilizarse como base para incorporar funciones más amplias cuando el equipo tenga condiciones de comprenderlas y mantenerlas.

**Actualización del seguimiento y de la documentación**

Trello se utilizó para definir tareas, pero con el transcurso del proyecto su actualización quedó por detrás del avance real. Las reuniones continuaron siendo útiles para coordinarse, aunque el tablero dejó de reflejar con la misma actualidad el estado del trabajo. En Git, el equipo organizó el proyecto mediante ramas por funcionalidad, lo que aportó una forma concreta de separar los cambios de implementación.

El informe también avanzó después del software. Primero se realizaban las pruebas y comprobaciones y, cuando el funcionamiento era satisfactorio, se incorporaba la información que se consideraba necesaria. Esta práctica permitió escribir sobre avances ya probados, pero dejó una distancia entre la evolución del producto y su descripción académica. Las contradicciones de alcance detectadas en la revisión del informe muestran la necesidad de reducir esa distancia.

Como mejora, cada incremento debería cerrar con una actualización breve de las tareas, las decisiones y la evidencia obtenida, además de identificar las secciones del informe afectadas. No es necesario terminar toda la redacción de un capítulo en cada avance, pero sí conservar los motivos del cambio y los resultados de las pruebas mientras están disponibles. Así, las reuniones, el repositorio y la documentación pueden mantener una relación más clara.

**Gestión anticipada de permisos y entornos de prueba**

La obtención del acceso al FortiGate dependió de solicitudes y autorizaciones dentro de la institución pública. La experiencia mostró que disponer de una solución técnica para consultar el equipo no garantiza contar de inmediato con los permisos necesarios para utilizarla. La planificación debe contemplar quién puede habilitar el acceso, qué información necesita para evaluarlo y qué restricciones tendrá la prueba.

La primera prueba real también expuso dificultades asociadas con la conectividad por la VPN de la organización. El recorrido exigía adaptaciones que el equipo consideró poco adecuadas para continuar con las pruebas, lo que motivó el paso a un entorno de laboratorio o sandbox en AWS, donde posteriormente se realizaron corridas. Este cambio dejó como aprendizaje la necesidad de evaluar las condiciones de red y ejecución antes de definir cómo se comprobará el sistema. Las pruebas de laboratorio y las realizadas sobre un equipo institucional deben conservar criterios de aceptación propios, porque sus condiciones y propósitos difieren.

**Definición de criterios para evidencias incompletas**

Los resultados sobre administradores y registro de actividades mostraron que una respuesta vacía o un campo ausente puede derivar en una conclusión insuficientemente respaldada. La mejora del proceso consiste en incluir estos casos al definir y probar los controles. Una consulta sin datos utilizables exige comprobar si el resultado es suficiente para evaluar el requisito antes de asignar un estado.

Corresponde establecer criterios para distinguir cumplimiento, incumplimiento y resultado indeterminado, y comprobarlos con ejemplos representativos. El caso de NTP también señala que deben contemplarse distintas configuraciones válidas, mientras que la cobertura de antivirus e IPS requiere criterios consistentes con la cláusula evaluada. Estos aprendizajes orientan la preparación de pruebas con las que revisar las correcciones antes de una nueva corrida.

**Contraste de las remediaciones con la configuración observada**

En la primera prueba se propuso una longitud mínima de contraseña de ocho caracteres para un equipo que ya tenía configurados doce. El caso muestra la necesidad de revisar las recomendaciones frente al estado observado y al requisito normativo aplicable. Una propuesta de remediación debe responder al hallazgo y conservar las condiciones de seguridad existentes. La revisión del administrador continúa siendo necesaria antes de cualquier cambio sobre el equipo, y las recomendaciones permanecen separadas de la ejecución de la auditoría.

**Registro de versiones y condiciones de ejecución**

La documentación de la primera corrida no fija el commit exacto utilizado, la versión de FortiOS ni todos los identificadores necesarios para reconstruir sus entradas y artefactos. Además, el ejecutor local mencionado en el registro no se encuentra en la ruta esperada del checkout examinado. Esto dificulta repetir la experiencia. Como mejora del proceso, cada corrida debe asociarse con una revisión de código, un procedimiento disponible y metadatos no sensibles sobre la normativa, el script y el reporte. El registro debe prepararse al ejecutar la prueba para evitar reconstrucciones posteriores.

**Separación de los niveles de validación**

La primera ejecución real documentada se realizó mediante un recorrido híbrido: generación en AWS y ejecución local con acceso al FortiGate. La publicación del reporte en S3 y la notificación por SNS quedaron fuera de esa corrida; en Windows tampoco estuvo disponible el respaldo de tiempo total por señal del sandbox de ejecución. Estas condiciones limitan lo que puede concluirse a partir de esa experiencia.

Para mejorar la aceptación del producto, las pruebas deben distinguir integración local, recorrido híbrido y ejecución del executor en AWS. Las corridas realizadas posteriormente en el laboratorio de AWS deben acompañarse con registros que permitan identificar los componentes ejecutados, las condiciones de cada prueba y sus resultados. La comprobación del recorrido técnico y la evaluación del contenido de los hallazgos necesitan evidencias específicas: una conexión exitosa no permite dar por corregidos los criterios de auditoría observados en la primera prueba.

## Fuentes y decisiones

- Confirmaciones del autor del 27/11/2026: investigación y pruebas por cuatrimestre, distribución de tareas, reuniones semanales, desfase de Trello e informe, conversación con el Ing. Sergio Lapertosa, adaptación a RAG, aprendizaje de harness engineering para desarrollar el código del repositorio, gestión institucional de permisos y corridas posteriores en el sandbox de AWS. También confirmó que descartaron incorporar Security Fabric por el tiempo necesario para encontrar información de calidad y validada para la Knowledge Base. Son un relato del proceso; no equivalen a verificación independiente de recursos desplegados.
- [Revisión PIF](../revisiones/2026-11-26-reporte-revision-pif.md): OBS-01 y observaciones de coherencia y trazabilidad.
- [Requisitos de XII](../requisitos/12-lecciones-aprendidas.md): aspectos positivos y aspectos a mejorar.
- [E-002](../evidencia/E-002-primera-prueba-real.md) y anexo G del informe vigente: fecha, recorrido híbrido, cifras originales y defectos pendientes. Doce resultados no equivalen a cobertura integral de la normativa ni a precisión demostrada.
- [Validación local](../../docs/context/handoffs/2026-11-15-local-functional-validation.md): integración con datos sintéticos, consultada como antecedente histórico; no se repitieron pruebas para redactar el capítulo.
- [Contrato del proyecto](../../AGENTS.md) y [decisiones](../../docs/context/decisions/README.md): límites de seguridad y separación de responsabilidades técnicas.

Se conserva la distinción entre comportamiento implementado, resultados históricos y mejoras propuestas. Los aportes individuales se incorporan a partir de la confirmación del autor y no del recuento de commits. La intervención administrativa para crear el usuario de API no se presenta como un requisito de ejecutar auditorías con permisos de escritura.

El desarrollo del punto 5 utiliza las observaciones documentadas de G.7 y E-002, conforme al pedido de completarlo; no atribuye a una persona la detección de los defectos ni inventa reuniones o reacciones. Las corridas posteriores en AWS se incorporan como experiencia confirmada por el autor, sin asignarles fechas, cantidades, resultados satisfactorios ni correcciones no informadas. Tampoco se infiere qué componentes AWS participaron en ellas. Harness engineering para desarrollar el repositorio, laboratorio de pruebas en AWS y sandbox que restringe los scripts son conceptos distintos.

Las tres consultas de precisión de v2 quedan respondidas. Para documentar resultados de las corridas posteriores en otros apartados se necesitan sus registros, versión y condiciones; esto no impide describir aquí el aprendizaje sobre el cambio de entorno. La versión 1 fue el borrador basado en registros; la versión 2 lo amplió con las respuestas del autor y la versión 3 incorpora estas precisiones, sin cambiar el identificador P-007.

## Aprobación y carga

El autor aprobó cargar P-007 v3 al solicitar «Ahora implementa esto en el informe de google docs». Aplicada el 27/11/2026 en la pestaña t.0, después de XI y antes de la conclusión, con protección de revisión concurrente. Se insertaron los 56 párrafos del texto propuesto, sin las notas editoriales ni el diagnóstico local. La lectura nativa confirmó coincidencia exacta y preservación del contenido y los estilos de todos los elementos exteriores al rango insertado.

Se aplicaron títulos nativos, cuerpo justificado con interlineado doble y sangría de 1,27 cm. El PDF exportado contiene 161 páginas; XII ocupa las páginas PDF 117–127 (impresas 116–126). Se inspeccionaron visualmente el inicio, dos páginas interiores y la transición a la conclusión, y se comprobó extracción de texto en las once páginas del capítulo. El índice general sigue pendiente de actualización al completar la estructura. XIII y las correcciones de IV–VII permanecen pendientes para OBS-02 y OBS-03. La carga no implica aprobación de merge ni push.
