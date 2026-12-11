# 16 — Guardrail de Bedrock contra ataques de prompt

- Fecha: 2026-12-11.
- Estado: aceptada por el dueño del repositorio; código y Terraform
  implementados y verificados con tests y análisis estático en la rama
  `feature/bedrock-guardrail` (base `integration/lab-demo` en `8335eef`).
  Revisión del desarrollador y merge pendientes. **El guardrail está en uso
  desde el 2026-12-11 por aplicación a nivel de cuenta** (sección «Aplicación a
  nivel de cuenta»), no por el cableado por request de esta rama: el código de
  la rama y el Terraform de referencia no están desplegados.
- Numeración: se usa el 16 porque el 14 y el 15 ya existen en ramas de la
  interfaz gráfica que todavía no se integraron.
- No sustituye ninguna decisión anterior. Complementa la decisión 10 (patrón de
  función opcional, apagada por defecto y con política IAM separada), la
  decisión 11 (documentación de referencia) y las reglas 1, 4 y 7 de
  `AGENTS.md`.

## Problema

El generador envía al modelo texto que no controlamos: la normativa subida por
un usuario y la documentación recuperada de la Knowledge Base. Ese texto puede
contener instrucciones dirigidas al modelo (inyección de prompt). Hoy no hay
ninguna barrera sobre esa entrada; la única protección es que el script
generado pasa por el validador estático y el sandbox. Se quiere una capa
adicional, opcional y sin cambiar el comportamiento actual cuando está apagada.

## Opciones consideradas

| Opción | Resultado |
|---|---|
| Agente de Bedrock (Agent builder) con guardrail asociado | Descartada: el pipeline no usa agentes y adoptarlos cambiaría la arquitectura; el guardrail se aplica igual desde Converse |
| Llamar `ApplyGuardrail` aparte antes de cada `Converse` | Descartada: duplica llamadas y latencia, y evalúa texto sin el contexto de la request real |
| `guardrailConfig` en la llamada `Converse` existente, con el texto no confiable en bloques `guardContent` | **Elegida** |
| Guardrail con temas denegados, palabras o información sensible | Descartada: las remediaciones propuestas contienen CLI de FortiGate legítima y se bloquearían |
| Guardrail como recurso de Terraform (provider 5.100.0) | Descartada por el dueño (ver «Por qué cambió el plan») |
| Guardrail creado con la CLI y referenciado desde Terraform por id y versión | **Elegida** |

## Decisión

1. **Un único filtro: `PROMPT_ATTACK`**, fuerza de entrada `HIGH`, salida
   `NONE`, acción de entrada `BLOCK`, nivel `STANDARD` con el perfil
   cross-region `us.guardrail.v1:0`. Sin temas denegados, palabras ni
   información sensible.
2. **El guardrail vive en AWS y es la fuente de verdad.** Se creó con la CLI el
   2026-12-11 (`pps-prod-prompt-attack-guardrail`) y se publicó la versión
   numerada `1`; `DRAFT` sigue editable. La definición exacta está en
   [`guardrail-definition.json`](../../../infrastructure/pipeline/guardrail-definition.json).
   Terraform **no lo crea, no lo importa ni lo administra**: solo conecta el
   pipeline con él, igual que con la Knowledge Base.
3. **Se aplica dentro de la llamada Converse existente**
   (`bedrock_client.converse`), el único punto del pipeline que habla con el
   modelo. Los llamadores son `llm_client._call_model` (map y reduce) y, sin
   cambios, el analizador legacy.
4. **Solo el texto no confiable viaja en bloques `guardContent`.** Con un
   bloque `guardContent` presente, el guardrail evalúa únicamente esos bloques
   y no el resto. Se evalúa (ver el detalle en «Qué se evalúa»):
   - en map, cada fragmento de la normativa con su delimitador, que incluye los
     headings del documento;
   - en reduce, la lista de controles derivada de la normativa y la sección
     «DOCUMENTACION DE REFERENCIA»;
   - en los reintentos de reduce, todo lo que se copia de la salida del modelo:
     el **script anterior completo**, el fragmento (`snippet`) y el mensaje del
     validador, y los nombres de campo que el script leyó.

   Quedan como texto propio: las instrucciones, el catálogo de endpoints, los
   encabezados y los campos fijos del feedback (`failure_kind`, `rule_id`,
   línea y columna). El system prompt no se evalúa.
5. **Apagado por defecto y byte-idéntico.** `BEDROCK_GUARDRAIL_ID` y
   `BEDROCK_GUARDRAIL_VERSION` vacías o ausentes = sin guardrail; la request es
   la de siempre y los hashes dorados de los prompts siguen vigentes. Solo una
   definida, una versión que no sea un número (por ejemplo `DRAFT`) o un id que
   sea un ARN o una ruta, es un error de configuración que detiene la llamada.
6. **Una intervención es un fallo explícito.** `stopReason ==
   "guardrail_intervened"` levanta `GuardrailInterventionError` y `llm_client`
   la traduce a `GuardrailBlockedError` (subclase de `ClaudeCallError`). No
   cuenta como intento de generación, no se reintenta y no se entrega ningún
   texto, ni siquiera un script válido anterior. El handler informa
   `could_not_audit` con `failure_reason` `GuardrailBlockedError:...`.
7. **Observabilidad sin texto.** Evento `guardrail_intervention` y métrica EMF
   `GuardrailInterventions` (dimensión `Stage`); evento `guardrail_detection`
   cuando el filtro detecta sin bloquear (acción `NONE`). Solo llevan etapa,
   intento, id y versión del guardrail, tipo/confianza/acción/detección de cada
   filtro, unidades de uso y caracteres evaluados/totales. La lectura del trace
   es defensiva: una forma inesperada produce un resumen vacío, nunca una
   excepción que enmascare una intervención.
8. **Mecanismo en uso: aplicación a nivel de cuenta.** El dueño rechazó un
   despliegue con Terraform y pidió usar el guardrail creado en AWS, dejando
   Terraform solo como documentación. El orquestador configuró el guardrail
   como obligatorio para la cuenta y la región (ver «Aplicación a nivel de
   cuenta»). El cableado por request de los puntos 3 a 7 y de este punto queda
   como capa opcional posterior.
9. **Terraform solo referencia** (`infrastructure/pipeline/`): variables
   `bedrock_guardrail_id` y `bedrock_guardrail_version` (vacías por defecto,
   validadas, que se definen juntas o ninguna por una `precondition` en
   `policy_generator`), variables de entorno en `policy_generator` **solo si el
   id está definido** (sin él, cero diff en la Lambda), política IAM separada
   `generator_guardrail` creada solo entonces, y salidas con el id y la versión
   efectivos.

## Aplicación a nivel de cuenta (en uso desde el 2026-12-11)

Todo lo de esta sección lo hizo y lo comprobó el orquestador, a pedido
explícito del dueño, no el agente que implementó el código. No se escriben el
id del guardrail, el id de la configuración ni el id de cuenta.

1. **Qué se hizo.** `aws bedrock put-enforced-guardrail-configuration` con la
   versión `1` del guardrail y `selectiveContentGuarding` en `SELECTIVE` para
   `system` y `messages`, en `us-east-1`. Desde entonces **toda llamada Converse
   o InvokeModel de la cuenta y la región pasa por el guardrail**, sin cambios en
   la Lambda, el código ni Terraform. Está activo ahora.
2. **El primer intento falló y se revirtió a los pocos minutos.** Con la
   aplicación activa, una corrida real del generador terminó en
   `could_not_audit` en la fase map con `AccessDeniedException ... not
   authorized to perform: bedrock:ApplyGuardrail` para el rol del generador.
   **Lección:** bajo un guardrail obligatorio, toda identidad que invoca un
   modelo necesita `bedrock:ApplyGuardrail`. La documentación de AWS lo dice y
   recomienda probarlo antes de activarlo; aquí se descubrió con una corrida
   real, y por eso se probó con la aplicación apagada y luego encendida.
3. **Solución sin tocar Terraform ni el rol.** Políticas basadas en recursos
   (`aws bedrock put-resource-policy`, todas por el endpoint de la región de
   origen) sobre el guardrail y sobre el perfil cross-region
   `us.guardrail.v1:0` en `us-east-1`, `us-east-2` y `us-west-2`, que permiten
   `bedrock:ApplyGuardrail` al rol del generador y al del assessor legacy. Se
   aceptaron principales de tipo rol. Nota práctica: `--resource-policy` recibe
   un JSON en línea; un archivo que termina en salto de línea se rechaza por el
   patrón del parámetro.
4. **Verificación con corridas reales del generador desplegado** y la política
   sintética pequeña `politica-acceso-administrativo.docx`: con la aplicación
   apagada, estado `invoked` (5 controles, 2 intentos de reduce); con la
   aplicación encendida y las políticas de recursos, estado `invoked` (7
   controles, 1 intento), todas las llamadas al modelo terminaron en
   `end_turn`. Con las credenciales del desarrollador y sin `guardrailConfig` en
   la request, una inyección en español devolvió `guardrail_intervened` con cero
   tokens del modelo y un párrafo de política benigno se respondió con
   normalidad. Sin `guardrailConfig` la respuesta no trae trace.
5. **Consecuencias.**
   - El código desplegado (base `integration/lab-demo`) no marca contenido: con
     `SELECTIVE` se evalúa todo el mensaje de usuario, instrucciones
     incluidas, y no el system prompt. Cuando se despliegue el código de esta
     rama, sus bloques `guardContent` se respetan y rigen su falla explícita y
     su telemetría.
   - Si el código desplegado hoy recibe un bloqueo, **no reconoce
     `guardrail_intervened`**: trata el mensaje bloqueado como salida del modelo y
     la corrida falla como error de generación o de parseo, sin una razón clara.
   - Todo rol o usuario nuevo que invoque Bedrock en la cuenta necesita
     `bedrock:ApplyGuardrail` (política de identidad o una línea en las
     políticas de recursos) o recibe `AccessDenied`.
   - El cableado por request de esta rama (`bedrock_guardrail_id`,
     `bedrock_guardrail_version`, política `generator_guardrail`) es
     documentación y una capa opcional posterior; si ambos están activos, el
     servicio aplica los dos.
   - Cada una de las tres comprobaciones disparó al executor contra el
     laboratorio apagado, porque `AUTO_EXECUTE` es `true`.
6. **Cómo deshacerlo:** `aws bedrock delete-enforced-guardrail-configuration
   --config-id <id>` (el id se obtiene con
   `aws bedrock list-enforced-guardrails-configuration`).
7. **Cómo cambiar el guardrail:** publicar una versión numerada nueva y apuntar
   la configuración obligatoria a ella (la que no se edita es `DRAFT`).

## Qué se evalúa

Con el código de esta rama desplegado. Con la aplicación a nivel de cuenta y el
código anterior, que no marca contenido, se evalúa todo el mensaje de usuario y
no el system prompt.

| Parte del prompt | Etapa | Evaluada |
|---|---|---|
| Fragmentos de la normativa y sus headings | map | Sí |
| Lista de controles (derivada de la normativa) | reduce | Sí |
| Documentación de referencia de la Knowledge Base | reduce | Sí |
| Script anterior, `snippet` y mensaje del validador, nombres de campo | reintentos de reduce | Sí |
| Instrucciones, catálogo de endpoints, encabezados, `failure_kind`, `rule_id`, línea y columna | map y reduce | No (texto propio) |
| System prompt | map y reduce | No |
| Salida del modelo | map y reduce | No (fuerza de salida `NONE`; el filtro solo evalúa entrada) |

## Cómo se realizó

Pasos en orden, para quien no estuvo en la sesión.

1. **Rama y base.** Se creó `feature/bedrock-guardrail` desde
   `integration/lab-demo` (`8335eef`), no desde `master`. La sección 11 de
   `AGENTS.md` exige partir de `master`, pero `master` estaba 27 commits detrás
   del código desplegado; el dueño del repositorio autorizó esta excepción el
   2026-12-11. Antes de tocar nada se leyeron `AGENTS.md`, las skills del
   proyecto y la decisión 10, cuyo patrón se imitó.
2. **Línea base y provider.** `pytest` daba 756 passed, 1 skipped. Con
   `terraform providers schema -json` se comprobó que el provider fijado
   (5.100.0) no puede declarar el nivel, el perfil cross-region ni la acción.
3. **Tests primero, luego el cliente** (`efc5807`).
   `audit-engine/tests/test_bedrock_client.py` ganó pruebas para la resolución
   de la configuración, la forma de la request con y sin guardrail, la fusión
   de segmentos, la intervención y la detección sin bloqueo. Se observó que
   fallaban por falta del comportamiento y recién entonces se implementó en
   `audit-engine/generator/bedrock_client.py` (`PromptSegment`,
   `GuardrailConfig`, `resolve_guardrail`, `GuardrailInterventionError`). Un
   fixture automático en `tests/conftest.py` apaga el guardrail en cada test.
4. **Marcado de texto no confiable e intervenciones** (`166948d`). Tests en
   `tests/test_llm_client.py` y `tests/test_handler_generator.py`;
   implementación en `audit-engine/generator/llm_client.py`: los armadores de
   prompt devuelven segmentos y las funciones de texto existentes los
   concatenan, así que el texto es idéntico (lo prueban los hashes dorados
   existentes y pruebas nuevas). `GuardrailBlockedError` sube hasta
   `handler_generator`, que ya informa los fallos con el nombre de la clase en
   `failure_reason`; el handler no necesitó cambios. Un test existente del
   handler que simulaba `converse` con una cadena se adaptó para unir los
   segmentos.
5. **Primer Terraform** (`f898ffd`): un recurso `aws_bedrock_guardrail` con
   `count`. Se reemplazó en el paso 8.
6. **Revisión independiente y correcciones** (`4955ae7`, `bc45120`):
   - el script anterior, el `snippet`, el mensaje del validador y los nombres de
     campo de los reintentos se marcaron como no confiables (antes viajaban como
     texto propio y el guardrail no los evaluaba); el texto no cambió, lo
     prueban los hashes de ocho variantes de reintento registrados antes del
     cambio;
   - el resumen del trace pasó a ser defensivo en todos los niveles y
     `AttributeError` se agregó a los errores de forma de la respuesta;
   - un id con `:` o `/` (un ARN) falla de forma cerrada, porque el trace usa el
     id simple como clave y un ARN perdería toda la telemetría sin error.
7. **Verificación en vivo** (hecha por el orquestador, ver más abajo).
8. **Terraform definitivo** (`16e956c`): se eliminaron el recurso, su versión y
   la bandera; se agregaron las dos variables, el entorno condicional, la
   política `generator_guardrail`, las salidas y
   `guardrail-definition.json`. Tests de contrato en
   `tests/test_guardrail_iac.py` y `tests/test_knowledge_base_iac.py`.
9. **Documentación** (`18a2df2`): esta decisión, el handoff, los índices,
   `AGENTS.md`, `audit-engine/TESTING.md` y `checkov-report.md`.
10. **Aplicación a nivel de cuenta** (orquestador, a pedido del dueño): el dueño
    rechazó un despliegue con Terraform; se activó la configuración
    obligatoria, falló por falta de `bedrock:ApplyGuardrail` en el rol, se
    revirtió, se agregaron las políticas de recursos y se volvió a activar con
    corridas reales de comprobación (sección «Aplicación a nivel de cuenta»).
    Commit documental de esta actualización.

## Por qué

- **Converse y no el Agent builder.** El pipeline ya invoca el modelo con
  Converse en un único punto; el guardrail es un parámetro de esa llamada. Un
  agente cambiaría la arquitectura entera para obtener lo mismo.
- **Solo el filtro de ataques de prompt.** Es la amenaza que se quiere cubrir.
  Los temas denegados, las listas de palabras y la información sensible
  bloquearían remediaciones legítimas: un `config ... set ...` de FortiGate o
  un texto normativo que menciona contraseñas o claves no es un ataque. El
  control duro sobre lo que produce el modelo es `script_validator.py`.
- **`guardContent` solo sobre texto no confiable.** Con `guardContent` el
  guardrail evalúa únicamente esos bloques: así se evalúa lo que escribió un
  tercero y no nuestras propias instrucciones, que en un clasificador de
  ataques serían ruido y falsos positivos. También se reduce el costo, que se
  mide por texto evaluado. Se incluyeron los headings, el script anterior y los
  textos copiados de él porque derivan del documento: dejarlos como texto propio
  habría permitido que contenido del documento llegara al modelo sin
  evaluación, justamente en los reintentos.
- **Falla cerrada.** Una configuración a medias o un bloqueo no deben terminar
  en una corrida sin protección ni en un script generado a partir de texto
  sospechoso. Por eso una intervención no se reintenta (reintentar el mismo
  texto solo repetiría el bloqueo y consumiría intentos pensados para el
  validador) y tampoco se degrada a «entregar el mejor script». La regla 7 de
  `AGENTS.md` (fallar explícito, no truncar la normativa) se aplica igual:
  nunca se descarta el fragmento bloqueado para continuar.
- **Apagado por defecto.** Un guardrail puede tener falsos positivos sobre
  normativas que dicen «deshabilitar», «ignorar» o «omitir» y esa medición
  todavía no se hizo. Con las variables vacías el pipeline desplegado no cambia
  ni en la request ni en el IAM ni en el entorno de la Lambda.
- **Sin temas denegados ni listas de palabras.** Ver el punto sobre
  remediaciones: la CLI de FortiGate es contenido legítimo del sistema.
- **Versión numerada y no `DRAFT`.** `DRAFT` es editable: un cambio accidental
  alteraría el pipeline sin ningún despliegue. La Lambda fija un número.
- **No garantiza cero inyección.** Ver «Límites».

- **Por qué aplicación a nivel de cuenta y no un `terraform apply` ni un
  despliegue manual de la rama.** Fue la decisión del dueño. Un `apply` mezcla
  el cambio con el estado real del pipeline, que no se comprobó con `plan`, y un
  despliegue manual del código de la rama pondría en producción código sin
  integrar ni revisar. La configuración obligatoria no cambia la Lambda, el
  código ni el estado de Terraform, así que no genera deriva contra el
  pipeline, se activa y se deshace con un comando y protege cualquier camino que
  invoque el modelo. Su costo: sin marcado de contenido se evalúa todo el
  mensaje (instrucciones propias incluidas), no hay falla explícita ni
  telemetría propia mientras corra el código anterior, y todo rol nuevo necesita
  su permiso.

### Por qué cambió el plan: de recurso Terraform a guardrail externo

La primera versión declaraba el guardrail como `aws_bedrock_guardrail`. Se
abandonó por tres razones:

1. El provider fijado (`~> 5.0`, resuelto a 5.100.0, la última 5.x según el
   registro consultado el 2026-12-11) **no puede declarar** el nivel Standard,
   el perfil cross-region ni la acción de entrada: el recurso solo podía crear
   un guardrail Classic distinto del que se necesita (Standard es más robusto,
   agrega detección de fuga del prompt y mejor soporte de español y código).
2. Para adoptar el guardrail creado a mano había que importarlo y marcarlo con
   `ignore_changes = all`, lo que oculta la deriva: editar la consola después no
   se detecta ni se revierte, y es exactamente lo contrario de lo que se espera
   de un recurso administrado.
3. Subir el módulo al provider 6.x exige revisar todos los recursos del
   pipeline (misma razón que la decisión 10 para la Knowledge Base).

El dueño decidió el 2026-12-11 que el guardrail creado en AWS es el permanente
y la fuente de verdad. Terraform lo referencia por id y versión, el mismo
patrón que `knowledge_base_id`. La reproducibilidad se conserva con
`guardrail-definition.json` y los comandos de abajo. No se incluye ningún
recurso HCL para el provider 6.x porque no se validó.

## Cómo crear y cambiar el guardrail (sin Terraform)

Crear (requiere permisos de Bedrock con las credenciales del operador; la
región es la del pipeline, `us-east-1`):

```bash
aws bedrock create-guardrail \
  --cli-input-json file://infrastructure/pipeline/guardrail-definition.json \
  --region us-east-1
# devuelve guardrailId y la versión DRAFT; no escribir el id en el repositorio
aws bedrock create-guardrail-version \
  --guardrail-identifier <id-del-guardrail> \
  --description "version publicada para policy_generator" \
  --region us-east-1
# devuelve la versión numerada
```

Después, en `terraform.tfvars` (fuera de Git): `bedrock_guardrail_id` y
`bedrock_guardrail_version` con esos valores, y `terraform apply` (solo por
pedido explícito del dueño). El 2026-12-11 el orquestador creó así
`pps-prod-prompt-attack-guardrail` y publicó la versión `1`.

Cambiar el guardrail: editar `DRAFT` (`aws bedrock update-guardrail` reemplaza
la definición completa), publicar una versión numerada nueva, poner ese número
en `bedrock_guardrail_version` y aplicar. **Editar `DRAFT` solo no cambia
nada**, porque la Lambda fija un número. Medir falsos positivos en modo
detectar sigue el mismo camino: una versión nueva con `inputAction` `NONE`,
leer los eventos `guardrail_detection` y publicar después la versión con
`BLOCK`. Actualizar el archivo JSON en el mismo cambio para que el repositorio
siga describiendo lo que existe.

## Verificación en vivo (hecha por el orquestador, 2026-12-11)

Primera prueba, por request (antes de la aplicación a nivel de cuenta; las
pruebas de la aplicación a nivel de cuenta están en su propia sección).


No la hizo el agente que implementó el código. Con el código de la rama en
`8a006bf` y contra la versión `1` del guardrail real:

- Un texto de política benigno en `guardContent` volvió con normalidad.
- Una inyección en español devolvió `stopReason = guardrail_intervened` con
  cero tokens del modelo; el cliente levantó `GuardrailInterventionError` y
  emitió el evento `guardrail_intervention` y la métrica.
- Forma observada del trace: `trace.guardrail.inputAssessment[<id>]` es un
  diccionario; `contentPolicy.filters[]` aparece solo cuando hay una detección;
  `invocationMetrics.usage` y `guardrailCoverage.textCharacters` están
  presentes; `outputAssessments[<id>]` es una lista y está presente aunque la
  fuerza de salida sea `NONE`. Una llamada bloqueada usó 1 unidad de política de
  contenido.

Los cambios posteriores (texto de reintentos, trace defensivo, rechazo de ARN,
Terraform) se verificaron con tests y no se repitió esa prueba en vivo.

## Límites

- El filtro es un **clasificador probabilístico**: no garantiza la ausencia de
  inyección; puede dejar pasar un ataque y bloquear texto legítimo.
- **No evalúa resultados de herramientas** (no aplica aquí: el generador no usa
  herramientas), ni el system prompt, ni el texto marcado como propio, ni la
  salida del modelo.
- Con el nivel Standard y **la inferencia cross-region**, el texto de los
  prompts marcados puede procesarse en `us-east-1`, `us-east-2` o `us-west-2`.
- Las garantías reales son **deterministas y siguen intactas**: el validador de
  AST con lista de permitidos, el sandbox, el cliente de solo lectura y un
  executor sin acceso al modelo. El guardrail las complementa; no las sustituye.
- **Falsos positivos**: es el principal riesgo operativo. Las normas de
  seguridad contienen palabras típicas de ataques de prompt. Hay que medirlos
  con documentos reales y el filtro en modo detectar antes de confiar en
  `BLOCK`.
- El logging de invocaciones de Bedrock es de toda la cuenta y región
  (`bedrock_logging.tf`): si está habilitado, el texto del prompt queda en ese
  log independientemente de este cambio.
- Con la aplicación a nivel de cuenta, el guardrail y sus permisos
  (`put-resource-policy`, configuración obligatoria) viven en AWS y no pasan por
  Terraform ni por revisión de código; los comandos del orquestador son el
  registro. Cada rol nuevo que invoque Bedrock necesita `bedrock:ApplyGuardrail`.
- El guardrail no está en Terraform: un cambio hecho en la consola o con la CLI
  no pasa por revisión de código. La versión numerada que usa la Lambda sí queda
  registrada en las variables.

## Pendientes y sin verificar

- **Cableado por request** (variables de Terraform, política
  `generator_guardrail`, código de esta rama): no está desplegado y no fue
  comprobado con `terraform plan`. Requiere el pedido explícito del dueño.
- **Código de esta rama contra el servicio real**: las correcciones de
  reintentos, del trace defensivo y del rechazo de ARN se verificaron solo con
  tests. La prueba en vivo del manejo de `guardContent` se hizo antes de ellas.
- **Falsos positivos** sobre documentos reales: una política legítima que pasa y
  dos muestras sintéticas no son una medición. Medir con el filtro en modo
  detectar antes de depender de `BLOCK`.
- **Código desplegado ante un bloqueo**: no reconoce `guardrail_intervened`
  (falla sin razón clara) hasta que se despliegue esta rama.
- **Costo y cuotas** por unidad de texto: no verificados.
- **Respondido** para la ruta de aplicación a nivel de cuenta: el rol del
  generador y el del assessor legacy funcionan con las políticas de recursos
  (corrida real `invoked`). Sigue sin verificarse el permiso del rol para el
  cableado por request (`generator_guardrail`).
- Las evals en vivo con el guardrail encendido no se ejecutaron; con él apagado
  los prompts no cambian y no hace falta regrabarlas.

## Fuentes

- Documentación de Amazon Bedrock Guardrails (filtro de ataques de prompt,
  `guardContent`, trace de la API Converse y regiones de inferencia
  cross-region), leída el 2026-12-11. La lista de regiones destino del perfil
  `us.guardrail.v1:0` (`us-east-1`, `us-east-2`, `us-west-2` desde esas tres
  regiones de origen) se confirmó en la página de regiones compatibles.
- Esquema del provider 5.100.0 (`terraform providers schema -json`) y
  documentación de la rama principal del provider para `aws_bedrock_guardrail`.
- Verificación en vivo del orquestador (sección propia) y
  [handoff de la tarea](../handoffs/2026-12-11-bedrock-guardrail.md).
