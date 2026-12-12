# P-006 · Incorporación de la primera prueba en entorno real

Versión 1 · 25 de noviembre de 2026 · Aplicada parcialmente: capítulos X y XI, conclusión y anexo G. Resto pendiente.

Destino: resumen, III.III–III.IV, apartados seleccionados del capítulo VI, IX.I–IX.VI, X.II/X.IV/X.VI, XI.I–XI.IV, conclusión y anexos del [informe académico](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit). Lectura de referencia: 25 de noviembre de 2026; el conector informa última modificación del informe el 23 de noviembre de 2026. Se debe releer el destino antes de una eventual carga.

Fuente principal: [evidencia de la primera prueba real](https://docs.google.com/document/d/1dCIBluIqedBGjXoJwVCUTvVG4CnC7lfM/edit), realizada el 21 de noviembre de 2026 y consultada el 25 de noviembre. La revisión de esta propuesta utiliza ese registro documental; no repite la corrida ni inspecciona el equipo productivo.

## Estado de los requisitos

| Requisito o criterio | Google Docs al revisar | Cobertura en P-006 v1 | Fundamento del diagnóstico inicial |
|---|---|---|---|
| Resumen: representar el trabajo y sus límites | Parcial | Cubierto en el texto propuesto | Ya menciona pruebas productivas y evidencia insuficiente, pero omite el recorrido híbrido de la primera corrida. |
| R-03-03 y R-03-04: alcance y límites | Parcial | Cubierto para esta actualización | Reconoce la ejecución local y los defectos; faltan fecha, alcance de la corrida y límites específicos de Windows y de la publicación. |
| R-06-01: prácticas de ingeniería | Parcial | Actualización acotada; revisión integral pendiente | VI.I conserva prácticas descritas para CSPM/IAM y remediación automática; se reemplazan los pasajes de pruebas y medición afectados por esta evidencia. |
| R-06-02: trazabilidad | Parcial | Cubierto para la corrida documentada | Los hitos aún se refieren a monitoreo continuo y acciones correctivas automáticas. |
| R-06-03: gestión de configuración | Parcial | Cubierto para el registro de la prueba; evidencia de versión pendiente | La fuente identifica la corrida, pero no consigna el commit del prototipo utilizado. |
| R-06-04: testing | Parcial | Cubierto para la primera prueba real | Faltan el procedimiento ejecutado, los defectos detectados y la distinción entre finalización y validez de hallazgos. |
| R-09-01 y R-09-02: arquitectura y diseño | Parcial | Cubierto en las adiciones propuestas | Describen el camino AWS sin separar el recorrido efectivamente probado. |
| R-09-03: modelo de datos | Presente; interpretación de resultados incompleta | Cubierto con una adición | El estado de ejecución y el del hallazgo deben distinguirse de la corrección semántica. |
| R-09-04, R-09-05 y R-09-06: comunicaciones, entornos y solución | Parcial | Texto cubierto; incorporación y revisión visual de figuras pendientes | La conexión y la validación real siguen descritas como futuras; la figura de solución utiliza datos ficticios. |
| R-10-02 y R-10-04: recursos físicos y tecnológicos | Parcial | Cubierto para los recursos de la prueba | No se explicita el uso de la estación Windows, FortiClient y el FortiGate productivo. |
| R-11-01: Canvas | Parcial | Cubierto con sustituciones acotadas | El equipo figura como seleccionado para una futura validación. |
| R-11-02: oportunidades | Parcial | Cubierto en el texto propuesto | La primera consulta real y el recorrido funcional aparecen como pendientes. |
| Conclusión: coherencia con alcance y evidencia | Inconsistente | Cubierto en el texto propuesto | Atribuye monitoreo cloud, optimización y remediación que esta prueba no acredita. |
| Anexos: respaldo de la prueba | No incorporado en los anexos A–F consultados | Texto de presentación cubierto; incorporación visual pendiente | Se necesita enlazar o incorporar el documento con sus tablas y capturas protegidas. |

La cobertura se refiere a esta actualización documental. No certifica el cumplimiento integral del reglamento ni la corrección del sistema. Los requisitos se consultan en las fichas de [III](../requisitos/03-entorno-y-dominio.md), [VI](../requisitos/06-metodologias-de-gestion.md), [IX](../requisitos/09-diseno-de-la-solucion.md), [X](../requisitos/10-recursos.md) y [XI](../requisitos/11-oportunidades.md).

## Texto propuesto para revisión

Las instrucciones de edición que preceden a cada bloque no forman parte del texto académico. Las denominaciones y numeraciones de figuras y del anexo G deberán cotejarse antes de cargar, por si el documento cambia. Se conservan los anexos A–F existentes.

### 1. Resumen

Acción: sustituir únicamente el tercer párrafo del resumen aprobado mediante P-004. Conservar los dos primeros párrafos y los antecedentes de otras pruebas registrados en III.III.

La primera prueba documentada con un FortiGate productivo se realizó el 21 de noviembre de 2026 con la Decisión Administrativa 641/2021, Anexo I. La generación se ejecutó en AWS y la auditoría en una estación Windows conectada por VPN al equipo; el reporte se importó en la aplicación de escritorio. La corrida finalizó con 12 controles registrados, 8 aprobados y 4 fallidos. Su revisión detectó resultados con evidencia insuficiente, criterios de evaluación que requieren ajustes y una propuesta de remediación inadecuada para la configuración observada. Por ello, estos valores describen la salida del prototipo y requieren revisión humana antes de utilizarse como conclusiones de cumplimiento. Quedaron pendientes la corrección y repetición de los casos observados y la validación del camino de ejecución desde AWS, con publicación del reporte y notificación.

### 2. Capítulo III: alcance y restricciones

Acción: en III.III, sustituir el tercer párrafo, que comienza «El proyecto comprende». Conservar los dos primeros y los dos últimos párrafos, incluidos los antecedentes de revisión conjunta de los autores.

El proyecto comprende el desarrollo del motor de auditoría, la infraestructura de ejecución, la API local y la aplicación de escritorio. El 21 de noviembre de 2026 se registró la primera prueba real con la Decisión Administrativa 641/2021, Anexo I, y un FortiGate productivo de la institución pública. El generador funcionó en AWS; el ejecutor se inició en una estación Windows con acceso al equipo mediante FortiClient. El reporte se guardó localmente y se importó en la API para consultarlo desde la aplicación. Esta prueba permitió recorrer la generación, la consulta y la presentación de hallazgos. La ejecución desde AWS y la publicación del resultado mediante S3 y SNS quedaron pendientes de validación en ese entorno.

Acción: añadir al final de III.IV los dos párrafos siguientes. Conservar las restricciones de plazo y licencias y los antecedentes de ensayos aislados. El sandbox de ejecución del script y el entorno de laboratorio son conceptos distintos.

La primera corrida documentada abarcó un equipo y una normativa. Los 12 controles previstos por el manifiesto recibieron un resultado, pero ese dato no acredita que se hayan identificado todos los requisitos verificables del documento ni que las conclusiones sean correctas. La revisión detectó aprobaciones y fallos con evidencia insuficiente, diferencias de criterio entre controles y una recomendación que podía reducir una configuración de seguridad ya existente. El porcentaje mostrado por la aplicación debe interpretarse junto con esas observaciones.

La conectividad mediante VPN de usuario permitió la ejecución desde la estación de trabajo, mientras que la función Lambda ejecutora carecía de ruta hacia el dispositivo. En Windows no estuvo disponible el respaldo de tiempo total basado en señales del sandbox; permanecieron activos los límites comprobados en cada llamada. La prueba tampoco incluyó la publicación del reporte en S3 ni el aviso por SNS. Los datos sensibles del equipo se omitieron o se ocultaron en la evidencia destinada al informe.

### 3. Capítulo VI: pruebas, trazabilidad e indicadores

Acción: en VI.I, sustituir el contenido bajo «Pruebas y validación continua» hasta el subtítulo «Gestión de riesgos». Los restantes apartados de VI.I requieren una revisión posterior de coherencia; esta propuesta no los da por corregidos.

**Pruebas y validación continua**

La validación de PostureGuard distingue las pruebas de sus componentes, los ensayos con datos sintéticos y las auditorías sobre configuraciones reales. Las pruebas del motor permiten comprobar contratos de generación, validación y ejecución; las de la API y la aplicación verifican el registro y la presentación de resultados. Un ensayo con respuestas preparadas permite repetir escenarios, pero su resultado no acredita por sí solo una consulta al FortiGate productivo.

La prueba del 21 de noviembre de 2026 incorporó la generación con Amazon Bedrock, la lectura de un FortiGate productivo y la visualización del reporte importado. Se comprobó la integridad del script mediante SHA-256 y se repitió su validación estática antes de ejecutarlo. El reporte registró 12 controles, con 8 aprobados y 4 fallidos. La revisión posterior mostró que una ejecución completada puede contener resultados incorrectos o insuficientemente fundamentados.

Los casos observados se conservan como requisitos de regresión: evitar conclusiones ante lecturas vacías sin justificación, reconocer la configuración de sincronización horaria, explicar los criterios de cobertura de antivirus e IPS y revisar las remediaciones frente a la configuración existente. Su corrección deberá verificarse mediante casos reproducibles y una nueva corrida. La presente evidencia no demuestra que esas correcciones ya estén implementadas.

Acción: en VI.I, sustituir los tres párrafos bajo «Medición mediante métricas e indicadores», hasta «Estimación mediante puntos de función».

**Medición mediante métricas e indicadores**

La medición del prototipo considera el recorrido de una auditoría y la calidad de sus hallazgos. Se registran los controles previstos en el manifiesto, los que reciben un resultado, los casos indeterminados, las discrepancias encontradas durante la revisión y las etapas que no pudieron comprobarse. Estas medidas permiten separar la cobertura de ejecución de la validez de las conclusiones.

La primera prueba registró resultados para los 12 controles previstos. La aplicación mostró 66,7 % de aprobaciones, calculado a partir de 8 aprobados sobre 12 controles. Como se detectaron problemas en la evidencia y en los criterios, ese porcentaje se conserva como salida de la corrida y no se utiliza para afirmar el nivel de cumplimiento de la institución. Tampoco se dispone, en esta evidencia, de una medición comparativa del tiempo o del costo de una auditoría manual y otra asistida.

Acción: sustituir VI.II completo, desde «Trazabilidad» hasta el título duplicado «VI.I. Gestión de la Configuración del Proyecto».

**VI.II. Trazabilidad**

La trazabilidad del proyecto relaciona las necesidades de auditoría con los componentes construidos y la evidencia de las pruebas. Para una corrida, el documento normativo se vincula con los controles del manifiesto, el script generado y los hallazgos del reporte. El identificador de ejecución permite reunir esos artefactos, mientras que las referencias de cláusula permiten volver al requisito que motivó la comprobación.

La primera prueba real quedó identificada como 9c1fa81e1a154d1fa510274997381280. Su registro describe la normativa, el entorno, las etapas ejecutadas, la salida de consola y la visualización del resultado. Los hitos de esa prueba se presentan en la tabla 6.1. El procedimiento y las capturas se reúnen en el anexo G.

**Tabla 6.1. Hitos y evidencia de la primera prueba real de PostureGuard.**

| Hito | Evidencia registrada | Alcance o pendiente |
|---|---|---|
| Generación del script y manifiesto | Procesamiento en AWS con Amazon Bedrock y base de conocimientos | El registro describe generación real; no equivale a demostrar la calidad de todos los controles. |
| Verificación previa | Comprobación de SHA-256, nueva validación estática y consulta inicial respondida | Acredita las comprobaciones registradas para esta corrida. |
| Auditoría de solo lectura | Ejecución local contra el FortiGate productivo | No prueba la conectividad desde Lambda. |
| Presentación del reporte | Importación en la API y capturas de las vistas Resumen, Resultados y Análisis | Las fases intermedias no fueron seguidas desde la API local. |
| Revisión de los hallazgos | Observaciones sobre datos vacíos, NTP, cobertura y remediaciones | Corrección y repetición pendientes. |
| Publicación y notificación desde AWS | No incluidas en esta ejecución | Pendientes de prueba con datos reales. |

La evidencia permite distinguir qué parte del recorrido se ejecutó y qué parte permanece pendiente. Las capturas documentan la presentación del reporte importado. Los estados intermedios de la generación y ejecución deben reconstruirse desde sus propios registros, dado que se realizaron fuera de la API local.

Acción: sustituir desde el título duplicado «VI.I. Gestión de la Configuración del Proyecto» hasta el final del capítulo por VI.III y VI.IV siguientes. Esta corrección ordena la numeración y concentra los indicadores en un apartado identificable.

**VI.III. Gestión de la configuración del proyecto**

La configuración de una prueba debe permitir identificar la versión del prototipo, el documento de entrada, el manifiesto, el script y el reporte obtenidos. El hash del script se utiliza para verificar su integridad antes de ejecutarlo. Ese hash no sustituye la identificación de la versión del código del motor ni acredita la corrección del criterio generado.

El registro de la primera prueba consigna el identificador de ejecución, la normativa y el procedimiento. Antes de una repetición se deberá completar la identificación del commit del prototipo y conservar los hashes de los artefactos y del documento de entrada. La fuente utilizada para este informe no consigna todos esos datos, por lo que la reproducción exacta queda limitada. El código, la configuración pública y la documentación pueden versionarse; el token, los reportes con configuración real y los datos institucionales sensibles deben permanecer fuera de los archivos de entrega pública.

**VI.IV. Indicadores para la evaluación del prototipo**

Los indicadores de la tabla 6.2 permiten planificar las próximas mediciones y reconocer lo que efectivamente se obtuvo en la primera prueba. La duración y el costo se evaluarán sobre un recorrido delimitado, indicando si incluyen generación, ejecución, importación y revisión humana.

**Tabla 6.2. Indicadores y disponibilidad de mediciones en la primera prueba real.**

| Indicador | Criterio de medición | Resultado disponible |
|---|---|---|
| Duración de una auditoría | Tiempo entre el inicio y el fin de las etapas definidas para la medición | No consignado en la evidencia consultada. |
| Costo por auditoría | Consumo atribuible a generación, ejecución, almacenamiento y registros, con fecha y moneda | No consignado en la evidencia consultada. |
| Cobertura de ejecución | Controles con resultado dividido por controles previstos en el manifiesto | 12 de 12; no mide la cobertura completa de la normativa. |
| Aprobaciones informadas | Controles aprobados dividido por controles aplicables con resultado determinado | 8 de 12, equivalente a 66,7 %; valor sujeto a las observaciones de calidad. |
| Calidad de los hallazgos | Contraste de criterio, evidencia y resultado con una revisión técnica de referencia | Se documentaron discrepancias; no se dispone de una tasa de exactitud validada. |
| Adecuación de las remediaciones | Revisión de la propuesta frente a la configuración observada y la cláusula | Se detectó una recomendación de longitud de contraseña inferior a la ya configurada. |

La finalización de la corrida, la cobertura del manifiesto y la corrección de los hallazgos se evalúan por separado. La mejora de productividad requerirá una comparación con la revisión manual sobre casos equivalentes; no se deriva de esta primera ejecución.

### 4. Capítulo IX: arquitectura, entornos y solución

#### 4.1. Adición en IX.I

Acción: conservar IX.I y su figura 9.1. Añadir después de la nota de la figura el párrafo siguiente. La figura sigue representando la arquitectura objetivo.

La primera prueba real utilizó una distribución distinta para la etapa de ejecución. La generación se realizó en AWS y el script se ejecutó desde una estación Windows con conectividad VPN hacia el FortiGate. El reporte se guardó en disco y se importó en la API local para su visualización. Este recorrido permitió comprobar la relación entre normativa, consulta y presentación de hallazgos, mientras que la ejecución desde Lambda, la publicación del reporte en S3 y el aviso por SNS quedaron pendientes de validación en el entorno institucional.

#### 4.2. Adición en IX.II

Acción: conservar IX.II y añadir los dos párrafos siguientes al final.

Para la corrida del 21 de noviembre de 2026 se utilizó run_executor_local.py. El registro de la prueba indica que este script reutilizó los módulos del ejecutor para leer los artefactos de S3, comprobar el SHA-256, validar nuevamente el script y ejecutarlo en el sandbox. Antes de iniciar la auditoría se realizó una consulta de conectividad al recurso system_global. El token se cargó en la sesión de trabajo y las operaciones contra el FortiGate fueron de solo lectura.

La salida se escribió en archivos report.json y report.md dentro de la estación. Mediante el comando import-result se incorporaron el manifiesto y el reporte a una auditoría de la API local, con comprobación de coincidencia de la corrida, la clave de la normativa y el hash del documento. La aplicación mostró el resultado importado en sus vistas Resumen, Resultados y Análisis. La prueba utilizó ese camino de importación en lugar de la sincronización de un reporte publicado en S3.

#### 4.3. Adición en IX.III

Acción: añadir al final de IX.III, conservando el modelo y la figura 9.2.

En la primera corrida, el estado completed indicó que la ejecución terminó normalmente. Los 12 controles previstos recibieron un resultado, pero la revisión encontró hallazgos cuyo criterio o evidencia requerían corrección. Por tanto, el estado de ejecución, la cobertura del manifiesto y la validez de los hallazgos representan aspectos distintos. Del mismo modo, la etiqueta «Verificable» asociada a una referencia normativa no demuestra por sí sola que la consulta seleccionada o el resultado sean adecuados.

#### 4.4. Sustitución de IX.IV

Acción: sustituir IX.IV completo hasta IX.V.

**IX.IV. Infraestructura de comunicaciones y servidores**

El repositorio define con Terraform la infraestructura del motor. Incluye los buckets de documentos y de resultados, las funciones Lambda, los roles de AWS IAM, el acceso al secreto del dispositivo mediante AWS Secrets Manager, las notificaciones SNS y los registros y alarmas de CloudWatch. También prevé colas de mensajes fallidos para investigar invocaciones que agotan sus reintentos. El entorno de laboratorio FortiGate-VM se define por separado.

En la prueba real del 21 de noviembre de 2026, la función generadora procesó la normativa en AWS mediante Amazon Bedrock, con el modelo Claude Sonnet 4.6 y una base de conocimientos de documentación de referencia, conforme al registro de la corrida. La función Lambda ejecutora no tenía una ruta de red hacia el FortiGate productivo. El acceso disponible era una VPN de usuario mediante FortiClient desde una estación Windows, por lo que la ejecución se realizó en esa estación.

El responsable del dispositivo habilitó un usuario de API REST con perfil super_admin_readonly. El ejecutor consultó el equipo mediante operaciones GET del catálogo autorizado. El reporte se almacenó localmente y se importó en la API de desarrollo para visualizarlo en la aplicación. Durante esa ejecución local no se publicó el reporte en S3 ni se envió una notificación SNS, y no se escribieron datos en Secrets Manager.

La arquitectura objetivo prevé una VPN Site-to-Site IPsec y el componente ejecutor dentro de una VPC con acceso al FortiGate. Su conectividad y el recorrido de publicación y notificación deberán comprobarse en una prueba específica. La API local admite HTTPS con un certificado configurado por el operador; esa capacidad no debe confundirse con una verificación de TLS realizada durante esta corrida, que el registro consultado no detalla.

#### 4.5. Sustitución de IX.V

Acción: sustituir IX.V completo hasta IX.VI. Se retiran las cantidades históricas de tests de esta descripción para evitar tratarlas como mediciones actuales sin su registro asociado.

**IX.V. Entornos de trabajo**

El entorno local permite desarrollar y probar la aplicación, la API y la persistencia. La interfaz admite un modo de demostración con datos ficticios y la consulta de reportes importados. Los ensayos con datos preparados permiten repetir escenarios y comprobar la presentación de los hallazgos. Su resultado debe distinguirse del obtenido al consultar un equipo real.

La primera prueba productiva combinó la generación en AWS con la ejecución en una estación Windows conectada al FortiGate institucional mediante VPN. El registro indica que se reutilizaron los módulos de validación y sandbox del ejecutor. En Windows no estuvo disponible signal.setitimer, por lo que el respaldo de tiempo total por señal permaneció inactivo. Los límites comprobados en cada llamada siguieron vigentes. Esta diferencia de plataforma impide afirmar que todas las garantías temporales del entorno Lambda se comprobaron durante la prueba local.

El repositorio dispone además de pruebas del motor, la API y la interfaz, evaluaciones offline y comprobaciones de infraestructura. Los resultados de esas verificaciones deben citarse con su fecha y versión. El anexo G documenta la primera corrida real y sus limitaciones; no sustituye los registros de pruebas automatizadas ni acredita una nueva ejecución de la integración continua.

#### 4.6. Sustitución de IX.VI

Acción: sustituir IX.VI completo. Retirar de este apartado la imagen con datos ficticios y su leyenda actual 9.3; incorporar en su lugar las tres imágenes indicadas después del texto. Conservar su carácter de propuesta hasta cotejar visualmente los originales anonimizados.

**IX.VI. Solución**

El prototipo reúne el ingreso de normativas, la generación de controles, la ejecución restringida y la revisión de evidencias. El operador puede consultar el resultado de cada control, la cláusula de origen, la evidencia disponible y las propuestas de remediación. La primera prueba real permitió observar ese recorrido con datos de un FortiGate productivo y detectar limitaciones en la interpretación de la configuración consultada.

**Primera prueba en entorno real**

El 21 de noviembre de 2026 se auditó un FortiGate productivo a partir de la Decisión Administrativa 641/2021, Anexo I, «Requisitos mínimos de seguridad de la información». La corrida 9c1fa81e1a154d1fa510274997381280 combinó la generación en AWS, la ejecución local a través de una VPN de usuario y la importación del reporte en la aplicación. El procedimiento completo se presenta en el anexo G.

La ejecución finalizó con estado completed y registró 12 controles sobre los 12 previstos en el manifiesto: 8 aprobados y 4 fallidos. No informó controles indeterminados. La aplicación mostró un 66,7 % de aprobaciones. Estos valores corresponden a la salida original del prototipo; la revisión posterior identificó discrepancias que impiden utilizarlos como una medición confiable del cumplimiento del equipo. La tabla 9.1 resume el alcance de los resultados.

**Tabla 9.1. Resultados registrados y alcance de la primera prueba real.**

| Aspecto | Resultado | Interpretación |
|---|---|---|
| Ejecución | completed | El script terminó normalmente. |
| Controles con resultado | 12 de 12 previstos | Se cubrió el manifiesto de la corrida; no se midió la cobertura total de la normativa. |
| Aprobaciones y fallos | 8 aprobados y 4 fallidos | Son las clasificaciones originales, sujetas a revisión. |
| Porcentaje mostrado | 66,7 % | No constituye un nivel de cumplimiento validado. |
| Consulta al dispositivo | Operaciones GET con perfil de solo lectura | No se aplicaron cambios al FortiGate. |
| Presentación | Reporte importado y visualizado en la aplicación | Se comprobaron las vistas con el resultado de la corrida. |
| Ejecución desde AWS y publicación | No incluidas en esta prueba | Pendientes de validación con el equipo institucional. |

Las capturas permiten seguir el resultado general, examinar la evidencia y revisar una recomendación concreta. La figura 9.3 presenta el resumen de la corrida; la figura 9.4 muestra el detalle de la política de contraseñas; y la figura 9.5 muestra el hallazgo de sincronización horaria. Las imágenes mantienen el ocultamiento de información sensible documentado en el anexo G.

**Observaciones sobre la calidad de los hallazgos**

Los controles de administradores chk-0002 y chk-0003 aprobaron pese a registrar cero administradores y cero usuarios de API. La existencia del usuario utilizado para la consulta exige investigar esa lectura antes de sostener una aprobación. El control chk-0007 falló con campos de evidencia ausentes en la respuesta. En estos casos corresponde revisar el tratamiento de evidencia insuficiente y registrar un resultado indeterminado cuando no pueda fundamentarse la conclusión. La causa de las lecturas vacías no quedó determinada en la prueba.

El control chk-0012 falló por no encontrar servidores NTP propios, aunque la evidencia registró sincronización mediante FortiGuard. El criterio debe revisarse para contemplar esa modalidad y su relación con el requisito. Los controles de antivirus e IPS registraron la misma cobertura, 3 de 11 políticas activas, pero recibieron resultados distintos. Se necesita justificar qué políticas requieren cada protección y qué condición permite aprobarlas; la igualdad de cobertura, por sí sola, no basta para fijar el resultado correcto de ambos controles.

La remediación de chk-0001 propuso una longitud mínima de contraseña de 8 caracteres cuando el equipo ya tenía una de 12. La recomendación se generó antes de conocer la configuración leída y requiere revisión para evitar proponer una reducción de la protección existente. Las propuestas de remediación permanecen sujetas al criterio del responsable y no se ejecutan desde el prototipo.

**Alcance de la validación**

La prueba comprobó el recorrido funcional desde la generación hasta la presentación de un reporte con consultas reales. La revisión de ese reporte mostró que la trazabilidad permite examinar el fundamento de los hallazgos, pero no garantiza que el modelo haya elegido un criterio correcto. Las siguientes pruebas deberán corregir y contrastar los casos observados con una referencia técnica y ampliar el conjunto de configuraciones evaluadas. También deberá validarse la ejecución desde AWS con la conectividad prevista, la publicación en S3 y el aviso por SNS.

Instrucciones editoriales para las imágenes, fuera del texto académico:

| Destino | Imagen de origen en el documento de evidencia | Leyenda propuesta |
|---|---|---|
| Figura 9.3 | Figura 1, vista Resumen | Figura 9.3. Resumen de la primera corrida real: 12 controles registrados, 8 aprobados y 4 fallidos. El porcentaje mostrado corresponde a la salida original y está sujeto a las observaciones de calidad descritas en IX.VI. |
| Figura 9.4 | Figura 5, detalle de chk-0001 | Figura 9.4. Hallazgo de política de contraseñas con evidencia, referencia normativa y remediación propuesta. La recomendación requiere revisión frente a la longitud ya configurada. |
| Figura 9.5 | Figura 6, detalle de chk-0012 | Figura 9.5. Hallazgo de sincronización horaria: el criterio aplicado no contempló la sincronización mediante FortiGuard registrada en la evidencia. |

Nota común para las tres figuras: «Fuente: registro de la prueba del 21 de noviembre de 2026, anexo G. Captura obtenida con la aplicación conectada a la API local que contiene el reporte importado. Se conserva el ocultamiento de datos sensibles del documento de origen». No reconstruir capturas ni eliminar los ocultamientos. Las imágenes no fueron inspeccionadas visualmente en esta revisión; su selección se basa en las leyendas del documento fuente.

### 5. Capítulo X: recursos de la prueba

Acción: añadir al final de X.II el párrafo siguiente; conservar los recursos ya descritos.

La prueba productiva utilizó una estación Windows conectada mediante FortiClient y un FortiGate facilitado por la institución pública. La estación ejecutó la auditoría, conservó el reporte local y permitió su importación en la API de desarrollo. El acceso al dispositivo se habilitó mediante un usuario de API REST con perfil de solo lectura. La identificación del equipo y los datos de conexión se omiten por confidencialidad.

Acción: añadir al final de X.IV el párrafo siguiente. El acceso a Security Fabric sigue descrito como recurso disponible y no como integración probada.

Para la primera corrida real, Amazon Bedrock intervino en la generación y S3 en el almacenamiento y la lectura de los artefactos de auditoría. La aplicación PySide6 y la API local permitieron consultar el resultado importado. La ejecución desde Lambda, la publicación del reporte en S3 y la notificación SNS no formaron parte de esa prueba. FortiClient aportó la conectividad desde la estación de trabajo hacia el equipo institucional.

Acción: añadir en X.VI, antes de la tabla 10.1, el párrafo siguiente y agregar al final de la tabla las dos filas propuestas. Mover el título de la tabla inmediatamente encima si continúa debajo en el momento de la carga.

La disponibilidad de una VPN de usuario permitió consultar el equipo desde la estación Windows. Para completar el recorrido previsto desde AWS se requiere una ruta de red habilitada para el ejecutor y una nueva validación. El registro de la prueba no incluye costos desagregados de esos recursos, por lo que no se les asigna un importe adicional en este inventario.

| Recurso | Disponibilidad y uso | Costo o cobertura |
|---|---|---|
| FortiGate institucional | Equipo productivo utilizado en la primera prueba con acceso API de solo lectura. | Recurso facilitado por la institución; costo no consignado en el registro de la prueba. |
| Estación Windows y acceso FortiClient | Ejecución local y conectividad VPN hacia el FortiGate. | Sin costo desagregado consignado para la prueba. |

### 6. Capítulo XI: oportunidades y prioridades

#### 6.1. Sustituciones acotadas en XI.I

Acción: conservar el primer párrafo y sustituir el segundo, que comienza «La integración completa con Fortinet sigue pendiente», por el siguiente.

La prueba del 21 de noviembre de 2026 permitió generar un script con Amazon Bedrock, consultar un FortiGate productivo con permisos de solo lectura y presentar el reporte importado en la aplicación. La ejecución se realizó desde una estación Windows con VPN de usuario. La revisión de los hallazgos detectó ajustes pendientes en el tratamiento de evidencia y en los criterios de evaluación. Estos resultados aportan evidencia técnica del prototipo; la adopción institucional y las modalidades comerciales requieren una evaluación posterior.

Acción: mantener las nueve filas del Canvas y sustituir únicamente la celda «Aplicación a PostureGuard» de «Recursos clave» por este texto. Colocar el título «Tabla 11.1. Lienzo de modelo de negocio de PostureGuard» inmediatamente encima de la tabla.

Código fuente, catálogo de consultas autorizadas, documentación técnica de referencia, entorno AWS, aplicación de escritorio y equipo de desarrollo. La primera prueba utilizó un FortiGate institucional y una estación Windows con acceso VPN. La conectividad del ejecutor desde AWS permanece pendiente de validación.

#### 6.2. Sustitución de XI.II

**XI.II. Oportunidades de evolución del producto**

La primera oportunidad es mejorar la calidad de los controles a partir de los defectos observados en la corrida real. Se necesita investigar las lecturas vacías de administradores y usuarios de API, evitar conclusiones cuando falte evidencia, contemplar las modalidades válidas de sincronización horaria y justificar qué políticas requieren antivirus o IPS. Las propuestas de remediación también deben revisarse frente a la configuración observada para evitar recomendaciones inadecuadas.

Las correcciones deberán contrastarse con casos conocidos y una nueva ejecución. La evaluación podrá registrar discrepancias, controles indeterminados, referencias normativas y adecuación de las recomendaciones. La comparación con una revisión manual sobre el mismo caso permitirá estudiar la utilidad del prototipo y el esfuerzo del operador. La primera prueba no aporta una medición de ahorro de tiempo ni una tasa general de exactitud.

Una vez revisados esos casos, se podrá ampliar el catálogo y evaluar normativas de distinta extensión y estructura, versiones de FortiOS y configuraciones de otros equipos. Cada ampliación necesitará evidencia de compatibilidad y criterios de auditoría explícitos. El alcance actual conserva las operaciones de solo lectura y las remediaciones propuestas para revisión humana.

#### 6.3. Sustitución de XI.III

**XI.III. Escalabilidad e integración institucional**

La consulta del FortiGate institucional fue posible mediante una VPN de usuario desde la estación de trabajo. Para completar la arquitectura objetivo se prevé una VPN Site-to-Site IPsec y el ejecutor dentro de una VPC. Su implementación requiere acordar la conectividad y los permisos con el área responsable, y comprobar la ejecución desde AWS, la publicación del reporte en S3 y la notificación por SNS.

Antes de extender el uso a otros dispositivos se deberán medir la duración de las auditorías, el consumo de generación y los costos asociados. También será necesario comprobar la separación de reportes por dispositivo y versión de normativa, la conservación de evidencia y el tratamiento de datos sensibles. La corrida sobre un equipo no permite atribuir una capacidad de escalamiento ya validada.

Security Fabric y FortiCNAPP continúan como líneas de integración por evaluar. El acceso a una herramienta del ecosistema Fortinet no acredita su incorporación al recorrido de PostureGuard. Para cada integración se deberá identificar qué evidencia aporta, por qué interfaz se obtiene y cómo se relaciona con los controles del reporte.

#### 6.4. Sustitución de XI.IV

**XI.IV. Priorización y próximas actualizaciones del documento**

La prioridad inmediata es corregir y volver a evaluar los hallazgos observados en la primera prueba, con atención a la evidencia insuficiente y a las recomendaciones que puedan contradecir la configuración existente. El resultado esperado de esa etapa es contar con casos de referencia y reportes que permitan explicar por qué cada control se aprueba, falla o queda indeterminado.

La siguiente prioridad es validar el camino de ejecución desde AWS y su publicación y notificación. Con esos resultados se podrá ampliar la evaluación a otros equipos y normativas, revisar la utilidad con personal de redes y auditoría y medir el esfuerzo y el costo por ejecución.

Las próximas actualizaciones deberán identificar la versión del prototipo, la normativa, el entorno, las etapas comprobadas y los defectos pendientes. La evidencia original se conservará junto con el resultado de las repeticiones para permitir la comparación entre versiones. Las oportunidades de adopción y de integración se revisarán a partir de esos resultados.

### 7. Conclusión

Acción: sustituir el texto completo bajo «Conclusión:» hasta el título de anexos.

**Conclusión**

El desarrollo de PostureGuard permitió construir un prototipo de auditoría de configuraciones FortiGate guiado por una normativa. El sistema utiliza Amazon Bedrock para generar controles y un script de consulta, verifica las operaciones permitidas antes de ejecutarlo y reúne los resultados con su cláusula de origen y la evidencia disponible. La aplicación de escritorio facilita la revisión del reporte y de las propuestas de remediación, cuya aplicación queda a criterio del responsable del equipo.

La primera prueba documentada en un entorno productivo se realizó el 21 de noviembre de 2026 a partir de la Decisión Administrativa 641/2021, Anexo I. La generación se ejecutó en AWS y la auditoría desde una estación Windows conectada al FortiGate mediante VPN de usuario. El reporte se guardó localmente, se importó en la API y pudo consultarse desde la aplicación. La corrida registró 12 controles, con 8 aprobados y 4 fallidos, mediante operaciones de solo lectura y sin aplicar cambios al dispositivo.

La revisión mostró que completar el recorrido técnico no basta para validar sus conclusiones. Se detectaron resultados con evidencia insuficiente, un criterio que no contempló la sincronización horaria mediante FortiGuard, diferencias en la evaluación de cobertura de protecciones y una recomendación de contraseña inferior a la configuración existente. Estas observaciones impiden interpretar el porcentaje mostrado como una medición confiable del cumplimiento de la institución. A la vez, el vínculo entre cláusula, criterio y evidencia permitió examinar el fundamento de los hallazgos e identificar los casos que requieren corrección.

El trabajo permitió aplicar conocimientos de desarrollo de software, redes, servicios cloud y auditoría a una necesidad institucional concreta. La evidencia obtenida respalda la continuidad del prototipo con revisión humana de los resultados. Quedan pendientes la corrección y repetición de los casos observados, la evaluación con un conjunto más amplio de configuraciones y la validación del ejecutor desde AWS con publicación y notificación. La medición de precisión, esfuerzo y costo en esas pruebas permitirá evaluar su utilidad para el personal de redes y ciberseguridad.

### 8. Anexos y referencia de la evidencia

Acción: añadir un anexo G después del F. Mantener A–F y las referencias actuales. El encabezado y la introducción siguientes precederán a la incorporación del documento de evidencia, que conserva su fecha de prueba y la salida original. Evitar duplicar su portada si se integra en el mismo archivo académico.

**Anexo G. Primera prueba de PostureGuard en un entorno real**

Este anexo reúne el registro de la prueba realizada el 21 de noviembre de 2026 sobre un FortiGate productivo, a partir de la Decisión Administrativa 641/2021, Anexo I. Incluye el objetivo, la distribución de etapas entre AWS y la estación Windows, el procedimiento, el resultado de la corrida, las capturas de la aplicación, los controles registrados y las observaciones sobre su calidad.

La evidencia corresponde a una ejecución híbrida: generación en AWS, auditoría desde una estación conectada por VPN y visualización de un reporte importado. Los resultados se conservan tal como fueron emitidos para permitir su revisión. Se omitieron o se ocultaron datos sensibles del dispositivo y de la institución. El documento de origen se encuentra en el registro de evidencia de la primera prueba real de PostureGuard.

Acciones editoriales para integrar el anexo, fuera del texto académico:

- Incorporar el contenido completo del documento de evidencia, con sus ocho imágenes y dos tablas; no limitar el anexo a su introducción o enlace.
- Numerar las tablas como G.1 y G.2 y las figuras como G.1 a G.8; actualizar todas sus menciones internas y las notas de las figuras seleccionadas en IX.VI.
- Mantener los títulos encima de las tablas y las leyendas debajo de las figuras. Aplicar el formato del informe y cotejar la paginación mediante el documento renderizado.
- Conservar el ocultamiento original. No incluir reportes crudos, tokens ni información identificatoria adicional.
- Añadir el enlace al documento fuente en la última oración de la introducción. Si se incluye una entrada en Referencias, utilizar: «Suarez, J. S., y Guglielmone, H. S. (2026, 21 de noviembre). Evidencia de la primera prueba real de PostureGuard [Registro técnico de prueba]», con el enlace de la fuente. La fecha corresponde al hecho documentado; la denominación se adapta a la referencia académica, sin alterar la portada del original.
- Actualizar el índice y las listas de tablas y figuras, si existen, después de integrar el contenido.

### 9. Precisiones propuestas para el documento de evidencia

Estas correcciones son un alcance editorial separado sobre el documento compartido. No sustituyen la salida histórica ni presentan los defectos como resueltos.

Acción: sustituir el título «Evidencia de la primera prueba real de extremo a extremo» por:

**Evidencia de la primera prueba real con ejecución híbrida**

Acción: añadir al final de la sección 1:

La expresión «recorrido completo» se refiere en este registro a la generación del script, la consulta del equipo y la presentación de los resultados. La ejecución se distribuyó entre AWS y una estación de trabajo; la función Lambda ejecutora, la publicación del reporte en S3 y la notificación SNS no formaron parte de esta prueba.

Acción: en el paso de la sección 3 que afirma «con el mismo conjunto de funciones y los mismos límites que en la Lambda», sustituir ese paso por:

Ejecución del script de auditoría en el sandbox reutilizado del ejecutor, con los límites comprobados en cada llamada. En Windows no estuvo disponible el respaldo de tiempo total por señal, diferencia de plataforma descrita en las secciones 4 y 8.1.

Acción: sustituir el último párrafo de la sección 4 por:

La corrida informó estado completed y registró un resultado para cada uno de los 12 controles previstos: 8 aprobados y 4 fallidos. No emitió resultados indeterminados ni dejó controles del manifiesto sin evaluar. Estos valores describen la salida original. La revisión de la sección 7 identificó casos que requieren reclasificación o revisión del criterio. La cobertura del manifiesto no acredita la cobertura completa de la normativa.

Acción: añadir al final de la sección 6:

La etiqueta «Verificable» identifica la condición presentada por la aplicación para la referencia de cláusula. No acredita por sí sola que el criterio técnico seleccionado sea adecuado ni que el resultado esté suficientemente respaldado por la evidencia.

Acción: sustituir la primera oración de la sección 7 por:

La prueba comprobó el recorrido funcional con generación en AWS, ejecución local y presentación del reporte importado. La revisión del reporte mostró controles cuyo resultado no estaba suficientemente respaldado por la evidencia o cuyo criterio requería ajustes.

Acción: en la sección 7, sustituir la oración que atribuye una causa probable al script o al tratamiento de la respuesta por:

La causa de las lecturas vacías no quedó determinada en esta prueba. Antes de atribuirla al script generado se deben contrastar la respuesta del endpoint, su alcance de acceso y el tratamiento de los datos.

Acción: sustituir la oración «Los controles restantes resultan coherentes con la evidencia que registran» por:

La revisión documentada identificó las discrepancias anteriores. La ausencia de una observación para los controles restantes no constituye una validación independiente y exhaustiva de sus criterios.

Acción: añadir a 8.2, antes de repetir la prueba:

Completar el registro de reproducibilidad con la versión del prototipo y los hashes del documento y de los artefactos, sin incorporar datos sensibles a la entrega pública. Registrar los resultados esperados de los casos que se repetirán y contrastarlos con la nueva salida.

## Fuentes y decisiones

- El informe académico y el documento de evidencia se releyeron mediante el conector Google Drive. El segundo se entrega como archivo Word según sus metadatos, aunque su enlace abra el editor de Google; una eventual edición deberá utilizar una vía compatible con ese formato o una conversión expresamente acordada. Esta propuesta no modifica ni convierte archivos remotos.
- La distribución de etapas, el modelo, la base de conocimientos, el perfil de lectura, las cifras y las observaciones se atribuyen al registro del 21 de noviembre. No se verificaron mediante nuevas consultas a AWS o al firewall.
- Se conserva el resultado original de 8 aprobados y 4 fallidos. No se calcula un porcentaje corregido ni se cambian etiquetas sin una reevaluación técnica.
- El registro no incluye el commit del prototipo, la versión de FortiOS ni todos los hashes necesarios para reproducir exactamente la corrida. No se inventan esos datos.
- El runner run_executor_local.py descrito por la fuente no aparece en audit-engine/scripts/ del checkout local inspeccionado. La propuesta lo presenta como procedimiento documentado de la prueba y no como disponibilidad comprobada en esta rama. Se deberá localizar la revisión utilizada antes de publicar instrucciones reproducibles.
- La selección de capturas se basa en sus leyendas. Las imágenes del original no se inspeccionaron visualmente durante esta revisión. Esa comprobación, su incorporación y la revisión del documento renderizado quedan pendientes de la fase de carga.
- Se preservan los antecedentes de pruebas y restricciones confirmados en P-003 y el alcance del resumen aprobado en P-004. No se sobrescriben sus versiones históricas ni se altera P-005.
- VI.I conserva otros pasajes del planteo cloud anterior. Su revisión integral, así como la de planificación en V, sigue pendiente; la actualización acotada no certifica coherencia global del informe.

## Verificación documental

Excepción de TDD: solo redacción y documentación. Criterios previos: correspondencia con la fuente, acciones de edición localizables, conservación de resultados históricos, límites explícitos, enlaces válidos y ausencia de datos sensibles. No corresponde crear tests de código ni ejecutar suites del producto.

Verificación ejecutada: cuatro archivos de propuesta, evidencia e índices; 25 enlaces locales válidos; nueve bloques de actualización y tres tablas numeradas; codificación UTF-8, cifras de la corrida y espacios comprobados. El diff acotado de las rutas propias pasó git diff --check. La comprobación global detectó una línea vacía final preexistente en informe/README.md, que se conservó sin modificar. El primer intento del control documental no pudo iniciarse porque no existe el intérprete .venv/Scripts/python.exe; se repitió correctamente con Python 3.11 instalado. No se da por comprobado el formato visual del documento remoto.

## Aprobación y carga

El 25 de noviembre de 2026 el autor aprobó aplicar únicamente los apartados 5 a 8: capítulos X y XI, conclusión y anexo G. Indicó conservar los apartados ajenos a los cambios. Se aplicó ese alcance en la pestaña t.0 del informe académico: adiciones en X, dos filas nuevas en la tabla 10.1, sustituciones acotadas en XI y su Canvas, nueva conclusión y anexo G completo con ocho capturas y dos tablas nativas. Se conservaron los seis apartados de X, los cuatro de XI, las nueve categorías del Canvas, los anexos A–F y la bibliografía.

La comprobación de lectura cotejó los textos aprobados y las tablas del anexo con el original. Se inspeccionaron las ocho capturas antes de insertarlas y las páginas pertinentes de la exportación PDF, incluidos los saltos de leyendas y tablas. Los detalles están en [E-003](../evidencia/E-003-carga-parcial-P-006.md).

Los apartados 1 a 4 y 9 no están aprobados ni cargados: resumen, III, VI, IX y precisiones del documento fuente permanecen pendientes. No se modificó el Word original de evidencia ni se actualizó el índice general, para respetar el alcance restringido. La paginación del índice deberá actualizarse al finalizar las revisiones del informe. El merge continúa pendiente de autorización explícita.
