# 16 — Guardrail de Bedrock contra ataques de prompt

- Fecha: 2026-12-11.
- Estado: implementada y verificada solo con tests y análisis estático, en la
  rama `feature/bedrock-guardrail` (base `integration/lab-demo` en `8335eef`).
  Revisión del desarrollador y merge pendientes. **No desplegada por esta
  tarea**; el guardrail existente en AWS fue creado a mano por el dueño del
  repositorio (ver «Despliegue»).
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

## Decisión

1. **Un único filtro: `PROMPT_ATTACK`**, fuerza de entrada `HIGH`, salida
   `NONE`, acción de entrada `BLOCK`. Sin temas denegados, palabras ni
   información sensible.
2. **Se aplica dentro de la llamada Converse existente**
   (`bedrock_client.converse`), el único punto del pipeline que habla con el
   modelo. Los llamadores son `llm_client._call_model` (map y reduce) y, sin
   cambios, el analizador legacy.
3. **Solo el texto no confiable viaja en bloques `guardContent`.** Con un
   bloque `guardContent` presente, el guardrail evalúa únicamente esos bloques.
   Se marca como no confiable: en map, cada fragmento de la normativa con su
   delimitador (que incluye los headings del documento); en reduce, la lista de
   controles derivada de la normativa y la sección «DOCUMENTACION DE
   REFERENCIA». Quedan como texto propio: las instrucciones, el catálogo de
   endpoints y las pistas de corrección del validador. El system prompt no se
   evalúa.
4. **Apagado por defecto y byte-idéntico.** `BEDROCK_GUARDRAIL_ID` y
   `BEDROCK_GUARDRAIL_VERSION` vacías = sin guardrail; la request es la misma
   de siempre (los hashes dorados de los prompts siguen vigentes). Solo una
   definida, o una versión que no sea numérica (por ejemplo `DRAFT`), es un
   error de configuración que detiene la llamada.
5. **Una intervención es un fallo explícito.** `stopReason ==
   "guardrail_intervened"` levanta `GuardrailInterventionError` y `llm_client`
   la traduce a `GuardrailBlockedError` (subclase de `ClaudeCallError`). No
   cuenta como intento de generación, no se reintenta y no se entrega ningún
   texto, ni siquiera un script válido anterior.
6. **Observabilidad sin texto.** Evento `guardrail_intervention` y métrica EMF
   `GuardrailInterventions` (dimensión `Stage`); evento `guardrail_detection`
   cuando el filtro detecta sin bloquear (acción `NONE`). Solo llevan etapa,
   intento, id y versión del guardrail, tipo/confianza/acción/detección de cada
   filtro, unidades de uso y caracteres evaluados/totales.
7. **Terraform en `infrastructure/pipeline/guardrail.tf`**, variable
   `enable_bedrock_guardrail` (default `false`), versión numerada,
   variables de entorno solo en `policy_generator` y política IAM separada
   `generator_guardrail` con `bedrock:ApplyGuardrail`.

## Cómo se realizó

Pasos en orden, para quien no estuvo en la sesión.

1. **Rama y base.** Se creó `feature/bedrock-guardrail` desde
   `integration/lab-demo` (`8335eef`), no desde `master`. La sección 11 de
   `AGENTS.md` exige partir de `master`, pero `master` estaba 27 commits detrás
   del código desplegado; el dueño del repositorio autorizó esta excepción el
   2026-12-11. Antes de tocar nada se leyeron `AGENTS.md`, las skills del
   proyecto y la decisión 10, cuyo patrón se imitó.
2. **Línea base.** `pytest` daba 756 passed, 1 skipped. Se comprobó el provider
   con `terraform providers schema -json` (ver «Provider»).
3. **Tests primero, luego el cliente** (`efc5807`).
   `audit-engine/tests/test_bedrock_client.py` ganó pruebas para la resolución
   de la configuración, la forma de la request con y sin guardrail, la
   fusión de segmentos, la intervención y la detección sin bloqueo. Se
   observó que fallaban por falta del comportamiento y recién entonces se
   implementó en `audit-engine/generator/bedrock_client.py`
   (`PromptSegment`, `GuardrailConfig`, `resolve_guardrail`,
   `GuardrailInterventionError`). Un fixture automático en
   `tests/conftest.py` apaga el guardrail en cada test.
4. **Marcado de texto no confiable y manejo de intervenciones**
   (`166948d`). Tests en `tests/test_llm_client.py` y
   `tests/test_handler_generator.py`; implementación en
   `audit-engine/generator/llm_client.py`: los armadores de prompt devuelven
   segmentos y las funciones de texto existentes los concatenan, por lo que el
   texto es idéntico (lo prueban los hashes dorados ya existentes y pruebas
   nuevas de concatenación). `GuardrailBlockedError` sube hasta
   `handler_generator`, que ya informa los fallos con el nombre de la clase en
   `failure_reason`; el handler no necesitó cambios. Un test existente del
   handler que simulaba `converse` con una cadena se adaptó para unir los
   segmentos.
5. **Terraform e IAM** (`f898ffd`). Tests de contrato en
   `tests/test_guardrail_iac.py` (nuevo) y la lista de recursos de
   `tests/test_knowledge_base_iac.py`; después `guardrail.tf`, la variable en
   `variables.tf`, las variables de entorno en `lambda.tf`, la política
   `generator_guardrail` en `iam.tf`, las salidas en `outputs.tf` y el ejemplo
   en `terraform.tfvars.example`. Verificado con `fmt`, `init -backend=false`,
   `validate` y Checkov.
6. **Cambio del dueño a mitad de tarea.** El guardrail se creó a mano en AWS
   con nivel Standard y perfil cross-region. El recurso Terraform se alineó
   (nombre, mensajes, etiqueta) para adoptarlo con `terraform import`, y la
   política IAM incorporó los ARN del perfil de guardrail.
7. **Documentación** (commit documental de esta decisión): esta decisión, el
   handoff, los índices, `AGENTS.md` y `audit-engine/TESTING.md`.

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
  ataques serían falsos positivos seguros. También se reduce el costo, que se
  mide por texto evaluado. Se marcaron los headings con el texto porque
  también provienen del documento.
- **Falla cerrada.** Una configuración a medias o un bloqueo no deben terminar
  en una corrida sin protección ni en un script generado a partir de texto
  sospechoso. Por eso una intervención no se reintenta (reintentar el mismo
  texto solo repetiría el bloqueo y consumiría intentos pensados para el
  validador) y tampoco se degrada a «entregar el mejor script». La regla 7 de
  `AGENTS.md` (fallar explícito, no truncar la normativa) se aplica igual:
  nunca se descarta el fragmento bloqueado para continuar.
- **Apagado por defecto.** Un guardrail puede tener falsos positivos sobre
  normativas que dicen «deshabilitar», «ignorar» o «omitir» y esa medición
  todavía no se hizo. Apagado, el pipeline desplegado no cambia ni en la
  request ni en el IAM.
- **Sin temas denegados ni listas de palabras.** Ver el punto anterior sobre
  remediaciones: la CLI de FortiGate es contenido legítimo del sistema.
- **No garantiza cero inyección.** Ver «Límites».

## Límites

- El filtro es un **clasificador probabilístico**: no garantiza la ausencia de
  inyección; puede dejar pasar un ataque y bloquear texto legítimo.
- **No evalúa resultados de herramientas** (no aplica aquí: el generador no usa
  herramientas), ni evalúa el system prompt, ni el texto marcado como propio.
- Con el nivel Standard y **la inferencia cross-region**, el texto de los
  prompts marcados puede procesarse en `us-east-1`, `us-east-2` o `us-west-2`.
- Las garantías reales son **deterministas y siguen intactas**: el validador de
  AST con lista de permitidos, el sandbox, el cliente de solo lectura y un
  executor sin acceso al modelo. El guardrail las complementa; no las sustituye.
- **Falsos positivos**: es el principal riesgo operativo. Las normas de
  seguridad contienen palabras típicas de ataques de prompt. Hay que medirlos
  con documentos reales y filtro en modo detectar (`inputAction` `NONE`) antes
  de confiar en `BLOCK`.
- El logging de invocaciones de Bedrock es de toda la cuenta y región
  (`bedrock_logging.tf`): si está habilitado, el texto del prompt queda en ese
  log independientemente de este cambio.

## Provider

Con el provider `hashicorp/aws` 5.100.0 (el del lock; es la última versión 5.x
según el registro, consultado el 2026-12-11), `terraform providers schema -json`
muestra que `aws_bedrock_guardrail` **no** tiene `tier_config`,
`cross_region_config` ni `input_action` en `filters_config`. La documentación
de la rama principal del provider (6.x) sí los tiene. No se subió la versión
mayor. Consecuencias:

- El recurso Terraform no puede declarar el nivel Standard, el perfil
  cross-region ni la acción `BLOCK` explícita; solo existen en el guardrail
  creado a mano. Un `apply` desde cero crearía un guardrail Classic.
- El modo «solo detectar» no puede expresarse en Terraform 5.x; se cambia en la
  consola.
- Por eso el recurso lleva `lifecycle { ignore_changes = all }`: una
  actualización en sitio enviaría el guardrail sin nivel ni perfil y podría
  degradarlo. Terraform no aplica cambios sobre él, y **editar el guardrail en
  la consola después de importarlo no se detecta ni se revierte** (deriva
  silenciosa).
- Decisión abierta: migrar el módulo al provider 6.x para declarar todo y quitar
  `ignore_changes`. Exige revisar todos los recursos del pipeline (misma razón
  que la decisión 10).

## Despliegue

1. **Primero `terraform import`, después `plan`.** El guardrail ya existe, creado
   a mano con el nombre `pps-prod-prompt-attack-guardrail`; el recurso declara
   el mismo nombre y valores para adoptarlo en lugar de duplicarlo. Con
   `enable_bedrock_guardrail = true`: importar
   `aws_bedrock_guardrail.prompt_attack[0]` con el id del guardrail y revisar
   que el `plan` no proponga reemplazarlo.
2. `aws_bedrock_guardrail_version` publica una versión numerada nueva; la
   Lambda no usa `DRAFT`. Si ya existe una versión creada a mano, puede
   importarse con `guardrail_id,version` en lugar de crear otra.
3. Aplicar actualiza en sitio las variables de entorno del generador y agrega
   la política IAM `generator_guardrail`. No fue comprobado con `terraform
   plan`.
4. El id del guardrail y el id de cuenta no se escriben en el repositorio.

## Pendientes

- **Despliegue**: requiere el pedido explícito del dueño del repositorio.
- **Medición de falsos positivos** con normativas reales y el filtro en modo
  detectar, leyendo los eventos `guardrail_detection`, antes de depender de
  `BLOCK`.
- **Costo y cuota** por unidad de texto: no verificados.
- Decisión sobre migrar a provider 6.x (ver «Provider»).
- Regrabar las evals en vivo no hace falta: con el guardrail apagado los
  prompts no cambian; las evals en vivo con el guardrail encendido tampoco se
  ejecutaron.

## Fuentes

- Documentación de Amazon Bedrock Guardrails (filtro de ataques de prompt,
  `guardContent`, trace de la API Converse y regiones de inferencia
  cross-region), leída el 2026-12-11. La lista de regiones destino del perfil
  `us.guardrail.v1:0` (`us-east-1`, `us-east-2`, `us-west-2` desde esas tres
  regiones de origen) se confirmó en la página de regiones compatibles.
- Esquema del provider 5.100.0 (`terraform providers schema -json`) y
  documentación de la rama principal del provider para `aws_bedrock_guardrail`.
- [Handoff de la tarea](../handoffs/2026-12-11-bedrock-guardrail.md).
