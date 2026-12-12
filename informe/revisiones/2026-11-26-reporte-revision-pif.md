# Reporte de revisión del informe académico de PostureGuard

Fecha: 26 de noviembre de 2026. Revisión preparatoria solicitada por el autor. La versión examinada requiere correcciones antes de recomendar su elevación al tribunal. La aceptación y la habilitación de defensa corresponden al equipo docente; este reporte no concede ni deniega esa aprobación.

## 1. Identificación y resultado

| Dato | Versión examinada |
| --- | --- |
| Asignatura | Proyecto Final de Grado — Ingeniería en Sistemas de Información, UCP |
| Proyecto | PostureGuard |
| Estudiantes | Jorge Santiago Suarez y Hector Santiago Guglielmone |
| Fuente | [Informe vigente en Google Docs](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit) |
| Versión | Exportación consultada el 26/11/2026; última modificación informada por Drive: 25/11/2026, 22:43:56 UTC |
| PDF | 149 páginas; primera hoja del PDF = página 1 |
| SHA-256 del PDF | f28843f734438a33410c468c94ad4573529f1811ca6d319cb07968e067d9cfad |
| Marco | RR 97/23; CAT-IA de los materiales suministrados; estándares de cátedra identificados por separado |
| Modalidad que corresponde declarar | Art. 23.2: Diseño y Desarrollo de un Sistema de Información |
| Observaciones | 18: 3 ROJO y 15 AMARILLO. Los controles no comprobados se detallan como GRIS, sin contarlos como incumplimientos. |
| Referencias | 45 entradas / 40 obras: 27 entradas verificadas, 10 con discrepancias, 8 con cotejo parcial; 0 clasificadas como no localizadas o fabricadas. |

ROJO identifica un faltante estructural o contradicción central comprobada. AMARILLO identifica una corrección necesaria o mejora expresamente delimitada. VERDE exige evidencia positiva dentro del alcance revisado. GRIS significa pendiente de verificación. Estos colores organizan el trabajo; no son una calificación.

## 2. Encuadre normativo y alcance

El Art. 11 reserva al equipo docente la aprobación previa a la defensa. Los Arts. 8.2.2, 8.2.4 y 8.2.6 encuadran la devolución, el seguimiento y la evaluación del informe. La estructura, el contenido y la presentación se contrastan con los Arts. 20–24; el Art. 18.1 orienta la valoración de coherencia y fuentes. No se evalúan notas, regularidad ni requisitos de cierre de las AE.

Se aplica la skill local [corregir-pif-ucp](../../corregir-pif-ucp.skill/corregir-pif-ucp/SKILL.md). Para la declaración de IA se toma la cláusula CAT-IA del [material complementario suministrado](../../pif-review-harness/pif-review-harness/reglamento/04_etica_y_ia.md), que exige finalidad, verificación, prompts y enlace en un apartado final. La diferencia con la skill anterior queda explícita: las reglas de las AE no se trasladan automáticamente a esta revisión final. No se exigen portafolio ni bitácora. La declaración individual del capítulo XII se recomienda cuando ayude a mostrar aportes; no se presenta como un requisito textual adicional de la RR.

Los artículos de estructura y formato se cotejaron con las imágenes del reglamento local (PDF pp. 8–10 y 14–15), además del texto OCR. Las afirmaciones normativas restantes se apoyan en el registro suministrado; no se realiza aquí una búsqueda de modificaciones posteriores del reglamento institucional.

## 3. Valoración general y cobertura por capítulo

El informe ya delimita en I y III una auditoría FortiGate con permisos de lectura; IX describe la separación entre generador y ejecutor, la doble validación y los límites de ejecución. II declara diez respuestas, selección no probabilística y las excepciones de las preguntas múltiples. VIII distingue la marca del código y conserva seis consultas de INPI con reservas sobre su alcance. X separa trabajo ad honorem, gastos informados y escenario de viabilidad. XI y la conclusión reconocen la necesidad de revisión humana.

El anexo G es una fortaleza: conserva los 12 resultados históricos (8 aprobados y 4 fallidos), describe la ejecución híbrida y enumera problemas concretos de evidencia vacía, NTP, cobertura y remediación. No transforma ese 66,7 % en precisión del modelo ni cumplimiento confiable. Esa transparencia debe conservarse en la corrección.

| Capítulo o parte | Resultado de la lectura |
| --- | --- |
| Resumen | VERDE en extensión: 278 palabras según el extractor; presenta problema, solución y límites. Declarar modalidad expresamente en el documento. |
| I | Contenido principal presente y coherente con el alcance de lectura; la descripción detallada continúa a la breve. |
| II | Fuentes, instrumento, n, datos, gráficos, análisis y conclusiones presentes. GRIS: acceso actual al respaldo de las respuestas y cotejo visual completo de las seis figuras. |
| III | Entorno, dominio, actores, alcance y límites presentes. La ruta AWS y la trazabilidad del RAG siguen condicionadas por OBS-06. |
| IV | Definición y rivalidad actualizadas; desde IV.IV reaparece el alcance anterior. Estimaciones y cifras requieren OBS-03, 07 y 08. |
| V | Fases, organización, Gantt, PERT y riesgos presentes; deben adecuarse al MVP actual y a la distribución real de tareas. |
| VI | Prácticas descritas, pero predomina el planteo cloud original; faltan resultados y trazabilidad concretos del producto actual. |
| VII | Perfiles, propuesta y canales presentes; el producto ofrecido aún incluye CSPM/IAM y correcciones automáticas. |
| VIII | Marca, clases 9/42 y capturas presentes. La grilla sin resultados no demuestra disponibilidad registral ni titularidad. |
| IX | Arquitectura, datos, infraestructura, entornos y solución presentes; estado de validación por actualizar. |
| X | Recursos humanos, materiales, financieros y tecnológicos presentes. Meses abonados y consumos reales no totalizados. |
| XI | Nueve bloques de Canvas y oportunidades presentes; hipótesis comerciales separadas del resultado técnico. |
| XII y XIII | ROJO: no se localizan en índice, encabezados ni texto completo. |
| Conclusión y bibliografía | Ambas existen. La bibliografía comienza en PDF p. 142 (impresa 141); no se acepta el falso negativo automático de ausencia. |
| Anexos | A–G presentes; paginación e índice requieren corrección. No se impone sustituir letras por romanos por sí solo. |

No se compara contra un PDF previo congelado: las propuestas e hitos del repositorio permiten contextualizar el avance, pero no justifican marcar reincidencias ni subsanaciones de una devolución docente anterior.

## 4. Observaciones obligatorias y de completitud

### OBS-01 — Lecciones aprendidas sin capítulo XII (ROJO)

Fundamento: Arts. 22.4.12 y 24.3.12.

El documento pasa del capítulo XI a la conclusión, sin desarrollar el capítulo XII. La conclusión y G.7 no sustituyen el análisis del proceso de trabajo.

Evidencia: PDF p. 7 (impresa 6); PDF p. 115 (impresa 114): «XI. IV. Priorización y próximas actualizaciones del documento». PDF p. 7 (impresa 6); PDF p. 116 (impresa 115): «Conclusión:». La ausencia se comprobó además en los encabezados y en las 149 páginas.

Qué se espera: Incorporar aspectos positivos y aspectos a mejorar, con ejemplos del desarrollo y la validación; distinguirlos del listado de funciones futuras.

Evidencia a presentar: Capítulo XII completo, con referencias a hitos y decisiones verificables.

### OBS-02 — Entregables sin capítulo XIII (ROJO)

Fundamento: Arts. 20, 22.4.13 y 24.3.13.

No aparece el capítulo XIII. El anexo ofrece enlaces a GitHub y Trello, pero no describe la versión entregada, los módulos, las dependencias y la documentación para reproducirla.

Evidencia: PDF p. 118 (impresa 117): «Trello de organización del proyecto:». PDF p. 118 (impresa 117): «Repositorio:». La ausencia se comprobó además en los encabezados y en las 149 páginas.

Qué se espera: Incorporar inventario de entregables, árbol canónico, manuales y referencia inmutable. Identificar aportes sin inferir responsabilidades solo de la cantidad de commits.

Evidencia a presentar: Capítulo XIII, commit o etiqueta de entrega y procedimiento reproducible; evidencia del acceso público o de lectura.

## 5. Inconsistencias internas y evidencia técnica

### OBS-03 — Contradicción sobre las capacidades del sistema (ROJO)

Fundamento: Arts. 18.1.6, 18.1.8 y 24.3.4–24.3.7.

IV.IV, V, VI y VII describen gobernanza IAM, monitoreo cloud y aplicación automática de cambios como capacidades del producto. I, III, IX y G delimitan una auditoría FortiGate de solo lectura. Esta diferencia afecta la planificación, los riesgos y el mensaje comercial.

Evidencia: PDF p. 62 (impresa 61): «El framework incorporará procesos capaces de ejecutar acciones correctivas automáticas». PDF p. 99 (impresa 98): «La auditoría opera en modo de solo lectura.».

Qué se espera: Presentar la evolución de alcance con fechas y separar antecedentes, funciones implementadas e hipótesis futuras. Ajustar mapa competitivo, fases, riesgos y marketing.

Evidencia a presentar: Secciones corregidas y una matriz breve que relacione objetivo actual, funcionalidad, evidencia y estado.

### OBS-04 — Testing y trazabilidad sin evidencia concreta en el capítulo VI (AMARILLO)

Fundamento: Arts. 24.3.6 y 18.1.8.

VI expone prácticas generales y pruebas previstas de remediación y rollback. No documenta allí la estrategia y los resultados del motor, la API y la GUI actuales. IX enumera cantidades históricas de pruebas sin vincularlas con fecha, commit e informe de ejecución.

Evidencia: PDF p. 77 (impresa 76): «Entre las pruebas previstas se incluyen». PDF p. 104 (impresa 103): «284 pruebas del motor, 37 de la API y 49 de la interfaz».

Qué se espera: Reescribir VI con las pruebas realmente aplicadas, los contratos de seguridad, el alcance de los evals y la validación manual; conservar el carácter histórico de cada resultado.

Evidencia a presentar: Tabla requisito–componente–prueba–resultado con fecha y versión; enlaces a TESTING.md, registros de ejecución y anexo G.

### OBS-05 — Estado de validación desactualizado en IX (AMARILLO)

Fundamento: Arts. 18.1.6 y 24.3.9.

IX.V mantiene pendiente documentar la validación con Bedrock y el equipo institucional, pero G y la conclusión ya registran la corrida del 21/11. Continúa pendiente la ejecución del executor desde AWS y la corrección de los resultados semánticos.

Evidencia: PDF p. 104 (impresa 103): «La validación completa con Bedrock y el FortiGate institucional queda pendiente de documentar.». PDF p. 116 (impresa 115): «La primera prueba documentada en un entorno productivo se realizó el 21 de noviembre de 2026».

Qué se espera: Actualizar IX.V y IX.VI y remitir al anexo G, conservando la diferencia entre recorrido híbrido, ejecución AWS y validez de los hallazgos.

Evidencia a presentar: Texto concordante entre IX, X, XI, conclusión y G.

### OBS-06 — Reproducibilidad insuficiente de la primera corrida (AMARILLO)

Fundamento: Arts. 18.1.8, 20 y 24.3.13.

G.2 atribuye la ejecución a run_executor_local.py y a una Knowledge Base, sin fijar el commit usado, la versión de FortiOS ni la revisión del corpus recuperado. El checkout inspeccionado no contiene ese script en audit-engine/scripts ni una integración de Knowledge Base identificable en generator/. Esto es una discrepancia de trazabilidad, no una prueba de que la ejecución no ocurrió.

Evidencia: PDF p. 126 (impresa 125); PDF p. 128 (impresa 127): «run_executor_local.py». PDF p. 126 (impresa 125): «una Knowledge Base de Bedrock con documentos de referencia».

Qué se espera: Vincular la prueba con el código exacto, el script de ejecución y la configuración no sensible del modelo y la recuperación. Si pertenecen a otra revisión, identificarla.

Evidencia a presentar: Commit y rutas del runner, versión FortiOS, hashes de normativa/script/manifiesto/reporte y metadatos de modelo/Knowledge Base, sin token ni datos internos.

### OBS-07 — Estimación económica sin fundamento rastreable (AMARILLO)

Fundamento: Arts. 18.1.7, 18.1.8 y 24.3.10.

Las tablas de puntos de función aún cuentan funcionalidades IAM/Security Hub del alcance anterior. Los USD 11.000 de ahorro anual, USD 2.000 de mantenimiento, 12 h/PFA y tasa del 15 % no se vinculan con mediciones, cotizaciones o una justificación identificable. Un escenario positivo no demuestra rentabilidad observada ni riesgo bajo.

Evidencia: PDF p. 47 (impresa 46): «103 PFA × 12 horas». PDF p. 47 (impresa 46): «$11.000 de ahorro operativo menos $2.000 de mantenimiento».

Qué se espera: Reestimar el alcance actual o conservar explícitamente el ejercicio como escenario hipotético anterior. Fundamentar entradas, costos recurrentes y sensibilidad; separar gastos reales de costo de oportunidad.

Evidencia a presentar: Planilla reproducible con supuestos, fuentes, fecha y escenarios; coherencia con X y XI.

### OBS-08 — TIR y redondeos financieros inconsistentes (AMARILLO)

Fundamento: Arts. 18.1.6 y 18.1.8.

Para inversión de USD 18.540 y tres flujos anuales vencidos de USD 9.000, la TIR calculada es 21,4364 %, no 21,6 %. El ROI aparece como 45,5 % y 45,6 %. El VAN exacto al 15 % es USD 2.009,0261; la diferencia con 2.009,01 es menor y proviene del redondeo.

Evidencia: PDF p. 50 (impresa 49): «TIR = 21,6%». PDF p. 51 (impresa 50): «ROI= 45,6%».

Qué se espera: Usar una única planilla, declarar la periodicidad y redondear al final. El ROI es 45,6311 % y el recupero simple 2,06 años; expresar su conversión a días con la convención elegida.

Evidencia a presentar: Fórmulas y resultados coincidentes en texto y tablas 5–8; TIR aproximada 21,44 %.

El recálculo de OBS-08 usa flujos al final de los años 1, 2 y 3: VAN = −18.540 + Σ(9.000 / 1,15ᵗ) = USD 2.009,0261; la raíz de −18.540 + Σ(9.000 / (1+r)ᵗ) es r = 0,2143639311. ROI = (27.000 − 18.540) / 18.540 = 45,6311 %. Recupero simple = 18.540 / 9.000 = 2,06 años. Los cálculos validan la aritmética del escenario, no sus supuestos económicos.

## 6. Formato, redacción, bibliografía y requisitos complementarios

### OBS-09 — Declaración de IA incompleta (AMARILLO)

Fundamento: Cláusula de cátedra CAT-IA; Art. 18.1.8.

X menciona ChatGPT Plus como apoyo al desarrollo, pero no hay apartado final con finalidad, verificación, prompts y enlaces de conversación. Nombrar una suscripción no satisface esa cláusula. No se infiere autoría de la prosa ni una infracción intencional.

Evidencia: PDF p. 110 (impresa 109): «Suscripción de apoyo al desarrollo.».

Qué se espera: Incluir una declaración factual diferenciando herramientas de apoyo, IA integrada en PostureGuard y verificación humana. No inventar prompts ni conversaciones faltantes.

Evidencia a presentar: Apartado final y enlaces válidos, con límites documentados cuando un registro no se conserve.

### OBS-10 — Índice incompleto y desactualizado (AMARILLO)

Fundamento: Arts. 22.3 y 24.2.

El índice no incorpora el anexo G ni índices de tablas y figuras. Ubica Referencias en la página impresa 123, mientras la sección comienza en la 141. Los capítulos faltantes deberán sumarse al cerrar la estructura.

Evidencia: PDF p. 7 (impresa 6); PDF p. 142 (impresa 141): «Referencias:». PDF p. 125 (impresa 124): «Anexo G. Primera prueba de PostureGuard en un entorno real».

Qué se espera: Actualizar el índice general y generar listas de tablas y figuras después de las correcciones.

Evidencia a presentar: Índices con enlaces y páginas cotejadas contra el PDF final.

### OBS-11 — Anexos sin paginación independiente (AMARILLO)

Fundamento: Art. 20.

A–G continúan la numeración general (por ejemplo, A imprime 118 y G termina en 140), sin el formato independiente página X de Y. La organización con letras es admisible como anexos adicionales; no se exige renombrarlos solo por usar A–G.

Evidencia: PDF p. 7 (impresa 6); PDF p. 119 (impresa 118): «Anexo A. Consulta de «Posture Guard» en la clase 9». PDF p. 141 (impresa 140): «G.8. Limitaciones y próximos pasos».

Qué se espera: Configurar secciones y numeración independiente; indicar qué anexos contienen datos relevados, documentos del dominio y evidencia de prueba.

Evidencia a presentar: PDF con paginación X de Y y referencias internas actualizadas.

### OBS-12 — Bibliografía duplicada y cita institucional sin expansión (AMARILLO)

Fundamento: Arts. 20, 22.6 y 24.5.

Se repiten cinco obras: Beck et al., Gartner, IBM Security, IFPUG y PMI. Hay 45 entradas para 40 obras. La secuencia no es alfabética y la primera versión de Beck abrevia autores con et al. VI cita IFPUG sin presentar su equivalencia con el nombre institucional de las entradas. Además, la DA 641/2021, central en la prueba y en la conclusión, carece de entrada bibliográfica.

Evidencia: PDF p. 144 (impresa 143); PDF p. 145 (impresa 144): «International Function Point Users Group.». PDF p. 144 (impresa 143); PDF p. 145 (impresa 144): «Beck, K., Beedle, M., van Bennekum».

Qué se espera: Conservar una entrada completa por obra, ordenar alfabéticamente y normalizar abreviaturas y citas. Revisar cursivas, sangría francesa y los sufijos s. f.-a a s. f.-f. Incorporar la fuente oficial de la DA 641/2021 y su Anexo I.

Evidencia a presentar: Bibliografía sin duplicados (40 obras actualmente listadas, más las fuentes omitidas que se incorporen), con cruce de citas revisado.

### OBS-13 — Fuentes con versión o identificación insuficiente (AMARILLO)

Fundamento: Arts. 18.1.7, 18.1.8 y 20.

Hay enlaces de entrada general en lugar de la guía citada; IBM lleva a la edición 2026 pese a citar 2024. Las versiones históricas de Fortinet y la ficha original de Gartner necesitan respaldo; otras diferencias se detallan en la tabla de referencias.

Evidencia: PDF p. 144 (impresa 143); PDF p. 145 (impresa 144): «Gartner. (2019).». PDF p. 144 (impresa 143); PDF p. 145 (impresa 144): «Cost of a data breach report 2024.».

Qué se espera: Sustituir enlaces generales por documentos específicos y conservar la edición usada. Corregir autor, título o año solo contra la fuente real; no eliminar antecedentes pertinentes por tratarse de cloud.

Evidencia a presentar: Fuentes completas o copias autorizadas y párrafos corregidos cuando cambie la evidencia. No hay referencias clasificadas como fabricadas.

### OBS-14 — Tablas y subtítulos sin criterio uniforme (AMARILLO)

Fundamento: Art. 21; criterio editorial acordado para el informe.

Las tablas 3–8 de IV y otras tablas de V llevan el título debajo, mientras las tablas nuevas lo llevan encima. Se mezclan numeración global y por capítulo. En VI se repite VI.I para Gestión de la Configuración después de VI.II.

Evidencia: PDF p. 46 (impresa 45): «Tabla 3. Dimensionamiento del sistema mediante puntos de función.». PDF p. 6 (impresa 5); PDF p. 86 (impresa 85): «VI.I. Gestión de la Configuración del Proyecto».

Qué se espera: Aplicar el criterio acordado de número y título inmediatamente arriba; elegir un único sistema y actualizar menciones, listas y subtítulos.

Evidencia a presentar: Tablas y títulos revisados visualmente en el PDF; numeración de VI corregida.

### OBS-15 — Denominación y fecha de portada por ajustar (AMARILLO)

Fundamento: Arts. 20 y 22.1.

La portada dice Proyecto Final de Grado y Mayo - 2026; el documento ya incluye evidencia de noviembre. La carrera y los autores están identificados y la carátula no lleva número visible. La denominación requerida es Proyecto Integrador Final.

Evidencia: PDF p. 1 (impresa sin número detectado): «“Proyecto Final de Grado”». PDF p. 1 (impresa sin número detectado): «Corrientes, Mayo - 2026».

Qué se espera: Usar la denominación del PIF y el mes/año de la presentación efectiva; conservar la asignatura como dato adicional si corresponde.

Evidencia a presentar: Portada actualizada y confirmación de la fecha de entrega.

### OBS-16 — Requisitos sin catálogo verificable (AMARILLO)

Fundamento: Estándar de contenido de cátedra; relación con Art. 18.1.6.

El texto describe requisitos de manera narrativa; no presenta un catálogo con identificador, prioridad, criterio de aceptación y trazabilidad. Se trata de una mejora de cátedra, no de un capítulo extra obligatorio de la RR.

Evidencia: PDF p. 73 (impresa 72): «A partir de este análisis se definen los requisitos principales del sistema».

Qué se espera: Definir requisitos del alcance actual y vincularlos con instrumentos, componentes y pruebas; incluir criterios para evidencia vacía e indeterminados.

Evidencia a presentar: Matriz de requisitos y validación que no declare cumplidos los defectos pendientes del anexo G.

### OBS-17 — Modalidad académica sin declaración expresa (AMARILLO)

Fundamento: Art. 23.2.

El desarrollo descrito corresponde a Diseño y Desarrollo de un Sistema de Información, pero el texto no declara esa modalidad académica. Las modalidades de adopción comercial mencionadas en IV y XI son otro concepto.

Evidencia: PDF p. 2 (impresa 1): «En este Proyecto Final de Grado se desarrolló PostureGuard».

Qué se espera: Declarar y justificar la modalidad 23.2, delimitando el MVP entregado, sus restricciones y la validación alcanzada.

Evidencia a presentar: Declaración explícita y alcance del MVP coherentes en introducción, V y XIII.

### OBS-18 — Redacción de planificación futura en una entrega final (AMARILLO)

Fundamento: Art. 21.

V y VI conservan formulaciones en futuro como se seleccionará y se establecerán, aunque resumen, conclusión y G ya presentan desarrollo y pruebas realizados.

Evidencia: PDF p. 57 (impresa 56): «se seleccionará una metodología ágil». PDF p. 84 (impresa 83): «se establecerán distintos puntos de control».

Qué se espera: Distinguir planificación original, trabajo efectivamente realizado y próximos pasos, empleando una redacción impersonal y un criterio temporal uniforme sin alterar la cronología de la evidencia.

Evidencia a presentar: V y VI revisados y concordantes con los hitos fechados.

La medición automática confirma A4 en todas las páginas y predominio de Times New Roman y cuerpo 12. La carátula no tiene número visible y las carátulas I–XI detectadas separan el título del cuerpo. Las alertas de interlineado coinciden mayormente con tablas: se inspeccionaron muestras y no se convierten en un incumplimiento general del texto. La geometría de texto no prueba el margen inferior configurado ni todos los estilos; esas comprobaciones quedan GRIS. No se contaron errores ortográficos ni se aplicaron descuentos.

## 7. Verificación de referencias y afirmaciones

Fecha: 26/11/2026. Método: apertura de URLs, búsquedas web reales de título/autor/edición y cotejo con sitios institucionales o editoriales; consulta de GitHub para el repositorio y el commit. Sin Nimble. Se revisaron las 45 entradas (40 obras), incluidas las académicas y las que sostienen decisiones centrales. Parcial significa identificada o accesible con algún dato histórico o de autoría sin confirmar; no equivale a inexistente ni a fabricada. Una URL accesible no acredita por sí misma una edición anterior.

Los números siguientes identifican las entradas en su orden original. Las verificadas se conservan en la tabla para permitir el cotejo completo; las que requieren acción se muestran primero.

| N.º | Referencia | Estado | Resultado y acción | Fuente |
| --- | --- | --- | --- | --- |
| 2 | Amazon Web Services. (2024) | Con discrepancias | La URL redirige a la versión actual del pilar Security; no acredita por sí misma la edición 2024. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 143 / impresa 142. | [Fuente consultada](https://docs.aws.amazon.com/wellarchitected/latest/framework/security.html) |
| 3 | Amazon Web Services. (s. f.-a) | Con discrepancias | La URL lleva al índice de documentación, no directamente a Developer Guide. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 143 / impresa 142. | [Fuente consultada](https://docs.aws.amazon.com/config/) |
| 4 | Amazon Web Services. (s. f.-b) | Con discrepancias | La URL lleva al índice de documentación, no directamente a User Guide. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 143 / impresa 142. | [Fuente consultada](https://docs.aws.amazon.com/iam/) |
| 5 | Amazon Web Services. (s. f.-c) | Con discrepancias | La URL lleva al índice de documentación, no directamente a User Guide. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 143 / impresa 142. | [Fuente consultada](https://docs.aws.amazon.com/securityhub/) |
| 9 | Beck, K., Beedle, M., van Bennekum, A., Cockburn, A., Cunningham, W., Fowler, M., Grenning, J., Highsmith, J., Hunt, A., Jeffries, R., et al. (2001) | Con discrepancias | Entrada duplicada de la 20 y autores abreviados con et al.; la página enumera los 17 firmantes. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 144 / impresa 143, PDF 145 / impresa 144. | [Fuente consultada](https://agilemanifesto.org/) |
| 15 | IBM Security. (2024) | Con discrepancias | El enlace actual muestra el informe 2026, no el de 2024. IBM confirma la existencia del informe 2024 en su comunicado del 30/07/2024. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 144 / impresa 143, PDF 145 / impresa 144. | [Fuente consultada](https://newsroom.ibm.com/2024-07-30-ibm-report-escalating-data-breach-disruption-pushes-costs-to-new-highs) |
| 22 | IBM Security. (2024) | Con discrepancias | Duplicado de 15; la URL móvil no identifica la edición de 2024. Completar o corregir los datos contra el ejemplar efectivamente consultado. Unificar con la entrada duplicada. PDF 144 / impresa 143, PDF 145 / impresa 144. | [Fuente consultada](https://www.ibm.com/reports/data-breach) |
| 30 | Google Cloud. (2026) | Con discrepancias | La entrada atribuye el artículo a Google Cloud; la página identifica al autor Thomas Kurian y fecha 11/03/2026. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 146 / impresa 145. | [Fuente consultada](https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz) |
| 31 | Microsoft. (2026) | Con discrepancias | Página oficial actualizada el 30/06/2026; el título actual es Cloud Secure Score in Microsoft Defender for Cloud. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 146 / impresa 145. | [Fuente consultada](https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls) |
| 43 | Santiago-sz. (2026, 15 de noviembre) | Con discrepancias | Commit y fecha confirmados localmente y por GitHub. La revisión fue creada por GuglielmoneSantiago; distinguir autoría del software, propietario del repo y autor del commit. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 148 / impresa 147. | [Fuente consultada](https://github.com/Santiago-sz/PPS-AWS-Fortinet-/commit/32e0ac5d3479aa73c30486969c5f6c8b72067a69) |
| 1 | Albrecht, A. J. (1979) | Parcial | Obra identificada por búsquedas y referencias institucionales; la copia del original supera el límite de lectura web. Falta cotejar paginación 83–92 con el ejemplar usado. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 142 / impresa 141. | [Fuente consultada](https://www.fattocs.com/wp-content/uploads/2020/04/Measuring-Application-Development-Productivity.pdf) |
| 10 | Fortinet. (2023) | Parcial | La página existe pero su título actual difiere y no permite acreditar la versión de 2023. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 144 / impresa 143. | [Fuente consultada](https://www.fortinet.com/solutions/enterprise-midsize-business/security-fabric) |
| 11 | Fortinet. (2024) | Parcial | Ficha oficial accesible; no se encontró 2024 en el texto del PDF actual. Conservar la edición consultada. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 144 / impresa 143. | [Fuente consultada](https://www.fortinet.com/content/dam/fortinet/assets/data-sheets/forticnapp.pdf) |
| 14 | Gartner. (2019) | Parcial | La URL de la lista es genérica. Búsquedas localizan el documento 3899373 atribuido a Neil MacDonald; la URL específica redirige y no permite cotejar la ficha original. No se clasifica como inexistente. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 144 / impresa 143, PDF 145 / impresa 144. | [Fuente consultada](https://www.gartner.com/en/documents/3899373/innovation-insight-for-cloud-security-posture-management) |
| 21 | Gartner. (2019) | Parcial | Duplicado de 14; se mantienen las mismas reservas de acceso y autoría. Completar o corregir los datos contra el ejemplar efectivamente consultado. Unificar con la entrada duplicada. PDF 144 / impresa 143, PDF 145 / impresa 144. | [Fuente consultada](https://www.gartner.com/en/documents/3899373/innovation-insight-for-cloud-security-posture-management) |
| 34 | Universidad Católica de Salta. (2024) | Parcial | Noticia institucional localizada; el evento es de 2024, pero no aparece fecha de publicación para acreditar el año de la entrada. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 147 / impresa 146. | [Fuente consultada](https://www.ucasal.edu.ar/noticias/noticias-ucasalx/ucasal-potencia-su-experiencia-educativa-con-amazon) |
| 35 | Wiz. (s. f.) | Parcial | Producto y URL oficiales accesibles; el encabezado actual cambió. Conservar título y versión efectivamente consultados. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 147 / impresa 146. | [Fuente consultada](https://www.wiz.io/platform/wiz-cloud) |
| 42 | Santiago-sz. (s. f.) | Parcial | Archivo local localizado; la lectura pública web no respondió. La cuenta propietaria del repo no prueba por sí sola autoría del logotipo. Completar o corregir los datos contra el ejemplar efectivamente consultado. PDF 148 / impresa 147. | [Fuente consultada](https://github.com/Santiago-sz/PPS-AWS-Fortinet-/blob/master/gui/pps_desktop/assets/LogoPostureGuard.png) |
| 6 | Amazon Web Services. (s. f.-d) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 143 / impresa 142. | [Fuente consultada](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) |
| 7 | Amazon Web Services. (s. f.-e) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 143 / impresa 142. | [Fuente consultada](https://aws.amazon.com/es/solutions/case-studies/poder-judicial-san-luis-case-study/) |
| 8 | Amazon Web Services. (s. f.-f) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 143 / impresa 142. | [Fuente consultada](https://aws.amazon.com/solutions/case-studies/rmit-university-modernization-case-study/) |
| 12 | FireMon. (s. f.) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 144 / impresa 143. | [Fuente consultada](https://www.firemon.com/case-study/national-bank-1-5-million-firewall-rules) |
| 13 | Fortinet. (s. f.) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 144 / impresa 143. | [Fuente consultada](https://docs.fortinet.com/document/fortigate/7.4.9/administration-guide/292634/security-rating) |
| 16 | International Function Point Users Group. (2010) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 144 / impresa 143, PDF 145 / impresa 144. | [Fuente consultada](https://ifpug.org/wp-content/uploads/2021/10/2010SummerMV.pdf) |
| 17 | International Organization for Standardization. (2022) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 145 / impresa 144. | [Fuente consultada](https://www.iso.org/standard/27001) |
| 18 | Joint Task Force. (2020) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 145 / impresa 144. | [Fuente consultada](https://doi.org/10.6028/NIST.SP.800-53r5) |
| 19 | Project Management Institute. (2017) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 145 / impresa 144, PDF 146 / impresa 145. | [Fuente consultada](https://pmi.bookstore.ipgbook.com/a-guide-to-the-project-management-body-of-knowledge--pmbok---guide----sixth-edition-products-9781628253917.php) |
| 20 | Beck, K., Beedle, M., van Bennekum, A., Cockburn, A., Cunningham, W., Fowler, M., Grenning, J., Highsmith, J., Hunt, A., Jeffries, R., Kern, J., Marick, B., Martin, R. C., Mellor, S., Schwaber, K., Sutherland, J., & Thomas, D. (2001) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. Unificar con la entrada duplicada. PDF 144 / impresa 143, PDF 145 / impresa 144. | [Fuente consultada](https://agilemanifesto.org/) |
| 23 | International Function Point Users Group. (2010) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. Unificar con la entrada duplicada. PDF 144 / impresa 143, PDF 145 / impresa 144. | [Fuente consultada](https://ifpug.org/wp-content/uploads/2021/10/2010SummerMV.pdf) |
| 24 | Pressman, R. S., & Maxim, B. R. (2020) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 146 / impresa 145. | [Fuente consultada](https://www.mheducation.me/computing/computer-science/software-engineering) |
| 25 | Project Management Institute. (2017) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. Unificar con la entrada duplicada. PDF 145 / impresa 144, PDF 146 / impresa 145. | [Fuente consultada](https://pmi.bookstore.ipgbook.com/a-guide-to-the-project-management-body-of-knowledge--pmbok---guide----sixth-edition-products-9781628253917.php) |
| 26 | Cloud Security Alliance. (2025) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 146 / impresa 145. | [Fuente consultada](https://cloudsecurityalliance.org/artifacts/the-state-of-cloud-and-ai-security-2025) |
| 27 | Cloud Security Alliance. (2026) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 146 / impresa 145. | [Fuente consultada](https://cloudsecurityalliance.org/artifacts/top-threats-to-cloud-computing-2026) |
| 28 | Check Point Software Technologies. (2025) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 146 / impresa 145. | [Fuente consultada](https://sc1.checkpoint.com/documents/CloudGuard_Dome9/Documentation/Overview/CloudGuard-CSPM-Introduction.htm) |
| 29 | Google Cloud. (s. f.) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 146 / impresa 145. | [Fuente consultada](https://docs.cloud.google.com/security-command-center/docs/service-tiers) |
| 32 | Orca Security. (s. f.) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 147 / impresa 146. | [Fuente consultada](https://orca.security/platform/cloud-security-posture-management-cspm/) |
| 33 | Palo Alto Networks. (2025) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 147 / impresa 146. | [Fuente consultada](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-introduces-cortex-cloud--the-future-of-real-time-cloud-security) |
| 36 | Dirección Nacional del Derecho de Autor. (s. f.) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 147 / impresa 146. | [Fuente consultada](https://www.argentina.gob.ar/servicio/registrar-un-software-puesto-en-conocimiento-publico) |
| 37 | Instituto Nacional de la Propiedad Industrial. (s. f.-a) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 147 / impresa 146. | [Fuente consultada](https://portaltramites.inpi.gob.ar/MarcasConsultas/Busqueda) |
| 38 | Instituto Nacional de la Propiedad Industrial. (s. f.-b) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 147 / impresa 146. | [Fuente consultada](https://www.argentina.gob.ar/sites/default/files/2018/03/buscadordemarcas2024.pdf) |
| 39 | Instituto Nacional de la Propiedad Industrial. (s. f.-c) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 148 / impresa 147. | [Fuente consultada](https://www.argentina.gob.ar/inpi/marcas/clasificacion-de-marcas) |
| 40 | Instituto Nacional de la Propiedad Industrial. (s. f.-d) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 148 / impresa 147. | [Fuente consultada](https://www.argentina.gob.ar/inpi/marcas) |
| 41 | Organización Mundial de la Propiedad Intelectual. (s. f.) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 148 / impresa 147. | [Fuente consultada](https://nclpub.wipo.int/) |
| 44 | The Optimism Company. (s. f.) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 148 / impresa 147. | [Fuente consultada](https://simonsinek.com/golden-circle/) |
| 45 | Programa de las Naciones Unidas para el Desarrollo. (s. f.) | Verificada | Existencia y datos principales cotejados en fuente institucional o del editor; no acredita todas las afirmaciones que la citan. Conservar y citar en el cuerpo donde corresponda. PDF 148 / impresa 147. | [Fuente consultada](https://www.undp.org/es/sustainable-development-goals) |

Cruce de citas: las duplicaciones comprobadas son 9/20 (Beck), 14/21 (Gartner), 15/22 (IBM), 16/23 (IFPUG) y 19/25 (PMI). Las entradas AWS s. f.-a a s. f.-d, que pueden parecer no citadas a un patrón autor–año, aparecen mencionadas en la comparación de productos del capítulo II; deben normalizarse sus llamadas y no eliminarse automáticamente. IFPUG tiene una cita abreviada sin expansión institucional. La DA 641/2021 aparece en la conclusión y G, pero no en la lista: incorporar su [texto oficial](https://www.argentina.gob.ar/normativa/nacional/decisi%C3%B3n_administrativa-641-2021-351345/texto) y el anexo efectivamente procesado. No se certifica ausencia total de otras citas huérfanas: los patrones automáticos fallaron con el encabezado y con algunos sufijos sin fecha.

| Afirmación del informe | Ubicación | Contraste y resultado |
| --- | --- | --- |
| CSA como antecedente de problemas de identidad y permisos | II.I y II.V; PDF pp. 17 y 24 | Sí, con reservas: las síntesis oficiales de [2025](https://cloudsecurityalliance.org/artifacts/the-state-of-cloud-and-ai-security-2025) y [2026](https://cloudsecurityalliance.org/artifacts/top-threats-to-cloud-computing-2026) tratan esos riesgos. No convierten n=10 en muestra representativa. |
| Caso FireMon: análisis de políticas y reportes PCI DSS/CIS | IV.III; PDF pp. 39–40 | Sí: el [caso oficial](https://www.firemon.com/case-study/national-bank-1-5-million-firewall-rules) describe ese uso en un banco. Es un caso publicado por el proveedor, no evidencia de superioridad de PostureGuard. |
| Security Rating como referencia de verificación y recomendaciones | II.V y IV.III | Sí: la [guía FortiOS 7.4.9](https://docs.fortinet.com/document/fortigate/7.4.9/administration-guide/292634/security-rating) describe pruebas, puntuaciones y recomendaciones. No demuestra traducción de cualquier normativa propia. |
| Adopción de AWS por UCASAL, RMIT y Poder Judicial de San Luis | II.I y II.V | Sí para adopción: [UCASAL](https://www.ucasal.edu.ar/noticias/noticias-ucasalx/ucasal-potencia-su-experiencia-educativa-con-amazon), [RMIT](https://aws.amazon.com/solutions/case-studies/rmit-university-modernization-case-study/) y [San Luis](https://aws.amazon.com/es/solutions/case-studies/poder-judicial-san-luis-case-study/). Son casos institucionales/comerciales, no confirmaciones de demanda por PostureGuard. |
| Enfoque ágil como fundamento de iteración y adaptación | V.I y VI.I | Parcialmente: el [Manifiesto Ágil](https://agilemanifesto.org/) respalda adaptación y software funcional. No demuestra por sí solo las afirmaciones particulares sobre el ciclo de cascada ni la ejecución real de sprints del equipo. |
| Escenario con ahorro operativo de USD 11.000 al año | IV; PDF p. 47 | No verificable con las fuentes presentadas: falta medición de esfuerzo evitado, frecuencia de auditoría y costo horario; se trata de un supuesto. Véanse OBS-07 y 08. |
| 12 controles, 8 aprobados y 4 fallidos | G.4 y G.6; PDF pp. 128 y 138–139 | Consistencia interna entre resumen, tablas y discusión; GRIS frente a artefactos originales de la corrida, que no se descargaron ni reejecutaron en esta revisión. No acredita exactitud semántica. |

## 8. Matriz de respuesta a observaciones

Completen una fila por observación con el cambio real y su evidencia. Los campos se dejan vacíos para el equipo; no se inventan responsables ni estados de corrección. La cátedra determina las condiciones de recepción de la reentrega.

| N.º | Observación | Cambio realizado | Ubicación | Evidencia presentada | Responsable | Uso de IA |
| --- | --- | --- | --- | --- | --- | --- |
| OBS-01 | Lecciones aprendidas sin capítulo XII |  |  |  |  |  |
| OBS-02 | Entregables sin capítulo XIII |  |  |  |  |  |
| OBS-03 | Contradicción sobre las capacidades del sistema |  |  |  |  |  |
| OBS-04 | Testing y trazabilidad sin evidencia concreta en el capítulo VI |  |  |  |  |  |
| OBS-05 | Estado de validación desactualizado en IX |  |  |  |  |  |
| OBS-06 | Reproducibilidad insuficiente de la primera corrida |  |  |  |  |  |
| OBS-07 | Estimación económica sin fundamento rastreable |  |  |  |  |  |
| OBS-08 | TIR y redondeos financieros inconsistentes |  |  |  |  |  |
| OBS-09 | Declaración de IA incompleta |  |  |  |  |  |
| OBS-10 | Índice incompleto y desactualizado |  |  |  |  |  |
| OBS-11 | Anexos sin paginación independiente |  |  |  |  |  |
| OBS-12 | Bibliografía duplicada y cita institucional sin expansión |  |  |  |  |  |
| OBS-13 | Fuentes con versión o identificación insuficiente |  |  |  |  |  |
| OBS-14 | Tablas y subtítulos sin criterio uniforme |  |  |  |  |  |
| OBS-15 | Denominación y fecha de portada por ajustar |  |  |  |  |  |
| OBS-16 | Requisitos sin catálogo verificable |  |  |  |  |  |
| OBS-17 | Modalidad académica sin declaración expresa |  |  |  |  |  |
| OBS-18 | Redacción de planificación futura en una entrega final |  |  |  |  |  |

## 9. Uso de IA generativa e integridad académica

La declaración debe describir el uso real de cada herramienta y la comprobación humana, remitiendo a prompts y conversaciones conservados. Bedrock como componente del software y los asistentes usados para desarrollar o redactar tienen funciones distintas y deben identificarse. OBS-09 trata una carencia documental; no hay una conclusión sobre autoría de la prosa ni intención de falseamiento. No se completó una auditoría de secretos o datos personales de todo el historial o de todas las imágenes; esos controles quedan GRIS.

## 10. Repositorio y estructura del código

GitHub confirma que [Santiago-sz/PPS-AWS-Fortinet-](https://github.com/Santiago-sz/PPS-AWS-Fortinet-) es público y usa master. El commit 32e0ac5d3479aa73c30486969c5f6c8b72067a69 existe y tiene fecha 15/11/2026. Su autor de commit es GuglielmoneSantiago; la titularidad del repositorio no equivale a la autoría de cada activo. El README local de esa revisión describe auditoría FortiGate de lectura, coherente con el alcance actual. No se acreditó que sea la revisión usada en la prueba del 21/11.

La estructura que debe explicarse en XIII comprende gui/, local-api/, audit-engine/ e infrastructure/. lambda/ y terraform/ de la raíz son copias legacy y no deben presentarse como el código canónico. Incorporen los manuales de instalación y de prueba, los manifiestos de dependencias y una referencia estable de entrega. La cátedra debe poder consultar el repositorio; al ser público no se exige una invitación privada. No se invitó a colaboradores, no se envió un mensaje al docente y no se creó una etiqueta ni se publicó código.

## 11. Coloquio previo

Como preparación para la revisión docente, cada integrante debería poder recorrer los cambios, localizar la evidencia elegida y fundamentar sus decisiones. La skill propone una instancia individual de unos 15 minutos; duración, fecha y aplicación efectiva corresponden a la cátedra. No reemplaza la defensa ni se informa aquí un resultado de validación.

## 12. Preguntas para preparar el coloquio y la defensa

1. ¿Cómo distinguen validez sintáctica, ejecución exitosa y validez semántica de un control generado? Usen los casos vacíos de G.7.

2. ¿Qué puede consultar el ejecutor y qué impide que un script aplique cambios? Expliquen la doble validación y los límites, incluida la limitación de Windows.

3. ¿Qué revisión, modelo, corpus y artefactos permiten reproducir la corrida del 21/11? ¿Qué dato falta registrar?

4. ¿Cómo diseñarían casos de referencia para NTP, antivirus/IPS y remediaciones que no reduzcan una configuración ya más exigente?

5. ¿Por qué la encuesta cloud no valida por sí misma demanda de auditoría FortiGate? ¿Qué validación complementaria proponen?

6. ¿Cómo cambian tamaño funcional, horas y ahorro esperado al pasar del alcance CSPM/IAM a auditoría de lectura?

7. ¿Qué datos de configuración y de personas pueden aparecer en la evidencia y cómo restringen su exposición y acceso?

8. ¿Qué aportó cada integrante a los componentes, pruebas y documentación, y qué decisiones puede demostrar con evidencia?

## 13. Próximos pasos y lista de control

- [ ] Completar XII y XIII y fijar modalidad y MVP (OBS-01, 02 y 17).
- [ ] Unificar alcance y planificación antes de modificar cifras o material comercial (OBS-03, 04 y 18).
- [ ] Actualizar IX y fijar los artefactos reproducibles de G (OBS-05 y 06).
- [ ] Revisar supuestos y cálculos de viabilidad (OBS-07 y 08).
- [ ] Completar declaración de IA y bibliografía (OBS-09, 12 y 13).
- [ ] Corregir portada, tablas, índices y paginación de anexos (OBS-10, 11, 14 y 15).
- [ ] Incorporar catálogo verificable como mejora de cátedra (OBS-16).
- [ ] Completar la matriz, comprobar los enlaces públicos y acordar la revisión con el docente.
- [ ] Antes de la defensa, confirmar el trámite del Art. 14 (remisión al tribunal al menos cinco días hábiles antes). Tras la defensa, cumplir el Art. 19 sobre ejemplar digital y autorización de publicación con Formulario N.º 2; no confundir ese formulario con los anexos técnicos del PIF.

### Verificaciones pendientes y límites del reporte

GRIS: instalación y arranque por un tercero; artefactos originales y configuración exacta de la corrida; ejecución AWS–FortiGate; comprobación completa de figuras y datos personales; margen inferior e interlineado configurados en todas las secciones; permisos de la carpeta de anexos y tablero; vigencia institucional de requisitos no cotejados fuera de los originales suministrados. No se ejecutó código del producto, pytest, Terraform ni comandos AWS. Las cantidades históricas de tests no se presentan como una ejecución nueva.

Se ejecutaron extracción paginada y controles auxiliares de formato, coherencia y citas. Se corrigió en el análisis el falso negativo del detector de Bibliografía y no se usó su salida vacía para certificar el cruce. Las alertas de anexos y espaciado se contrastaron con muestras visuales. Las citas de este reporte se comprobaron por coincidencia normalizada de espacios en las páginas indicadas, sin el umbral difuso del verificador. No se ejecutó el flujo Maker–Checker completo ni se presenta este resultado como una certificación automática del harness.

La copia PDF, el texto extraído, las consultas web, los controles y el Word de lectura se conservan localmente en .harness/pif-2026-11-26/, excluido de Git. Este reporte y el inventario estructurado conservan la identificación de la fuente y las observaciones; el informe original no recibió cambios.
