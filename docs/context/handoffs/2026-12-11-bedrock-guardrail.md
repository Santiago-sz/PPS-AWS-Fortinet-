# Guardrail de Bedrock contra ataques de prompt

- Fecha e identificador: 2026-12-11, bedrock-guardrail.
- Estado: **implementado y verificado en local; commits locales hechos, sin
  push.** El guardrail existe en AWS (creado por el orquestador con la CLI,
  versión `1`) y **está en uso por aplicación a nivel de cuenta** (activada por
  el orquestador el 2026-12-11, a pedido del dueño). El código de la rama y el
  cableado por request de Terraform **no están desplegados**.
- Rama: `feature/bedrock-guardrail`; base `integration/lab-demo` en `8335eef`.
- Commits (en orden): `efc5807` (cliente), `166948d` (marcado de prompts e
  intervenciones), `f898ffd` (primer Terraform, reemplazado por `16e956c`),
  `8a006bf` (primera documentación), `4955ae7` (texto de reintentos
  protegido), `bc45120` (trace defensivo y rechazo de ARN), `16e956c`
  (Terraform que solo referencia el guardrail) y el commit documental final
  (`git log --oneline 8335eef..HEAD`).
- Merge: no autorizado.

## Autorizaciones y desviaciones

- El dueño del repositorio autorizó el 2026-12-11 partir de
  `integration/lab-demo` y no de `master`, como excepción explícita de la
  sección 11 de `AGENTS.md` (`master` está 27 commits detrás del código
  desplegado).
- Sin `terraform plan`/`apply`, sin comandos `aws` ni llamadas a AWS desde el
  agente de implementación; sin push, merge, stash ni reset. `pps-informe.pdf`
  (sin seguimiento) es preexistente y no se tocó.
- Decisión del dueño (2026-12-11): el guardrail creado a mano con la CLI es el
  permanente y la fuente de verdad; Terraform no lo crea, importa ni administra,
  solo lo referencia por id y versión. Reemplazó el plan de un recurso
  Terraform adoptado por `terraform import`.

## Objetivo y aceptación

Guardrail opcional de Bedrock con el filtro `PROMPT_ATTACK` sobre el texto no
confiable enviado al modelo, en la llamada Converse única; apagado por defecto y
byte-idéntico cuando está apagado; falla cerrada ante configuración parcial o
intervención; observabilidad sin texto; Terraform e IAM separados; documentación
en el mismo cambio. Diseño y razones: [decisión 16](../decisions/16-bedrock-guardrail.md).

## Cambios propios (todos; sin cambios preexistentes en el árbol)

- `audit-engine/generator/bedrock_client.py`, `llm_client.py`.
- `audit-engine/tests/`: `test_bedrock_client.py`, `test_llm_client.py`,
  `test_handler_generator.py` (un test existente adaptado para unir segmentos),
  `test_guardrail_iac.py` (nuevo), `test_knowledge_base_iac.py` (lista de
  recursos de `iam.tf` y el helper de entorno acepta `merge(`), `conftest.py`
  (fixture que apaga el guardrail).
- `infrastructure/pipeline/`: `guardrail.tf` (solo locales y comentarios),
  `guardrail-definition.json` (nuevo, la definición usada con la CLI),
  `iam.tf`, `lambda.tf`, `variables.tf`, `outputs.tf`,
  `terraform.tfvars.example`, `checkov-report.md`.
- Documentación: decisión 16 y su índice, este handoff y su índice, `AGENTS.md`,
  `audit-engine/TESTING.md`.
- Sin cambios en `script_validator.py`, `sandbox.py`, `handler.py`,
  `legacy/analyzer.py`, `handler_generator.py`, `.terraform.lock.hcl` ni en los
  archivos de estado y variables reales de `infrastructure/pipeline/`.

## Aplicación a nivel de cuenta (acciones y comprobaciones del orquestador, 2026-12-11)

El dueño rechazó un despliegue con Terraform y pidió usar el guardrail con
Terraform solo como documentación. Se aplicó el guardrail (versión 1) como
configuración obligatoria de la cuenta y la región `us-east-1`
(`put-enforced-guardrail-configuration`, `selectiveContentGuarding` `SELECTIVE`
en `system` y `messages`); no se escriben ids. Detalle completo en la
[decisión 16](../decisions/16-bedrock-guardrail.md).

- **Primer intento fallido, revertido a los pocos minutos:** una corrida real
  terminó `could_not_audit` en map con `AccessDeniedException ...
  bedrock:ApplyGuardrail` para el rol del generador. Lección: con un guardrail
  obligatorio toda identidad que invoca un modelo necesita ese permiso; AWS
  recomienda probarlo antes de activar y aquí lo mostró la corrida real.
- **Solución:** políticas basadas en recursos (`put-resource-policy`, por el
  endpoint de la región de origen) sobre el guardrail y sobre el perfil
  `us.guardrail.v1:0` en us-east-1, us-east-2 y us-west-2, que permiten
  `bedrock:ApplyGuardrail` al rol del generador y al del assessor legacy.
  `--resource-policy` recibe un JSON en línea; un archivo con salto de línea
  final se rechaza.
- **Comprobaciones con la política sintética `politica-acceso-administrativo.docx`:**
  aplicación apagada = `invoked` (5 controles, 2 intentos); encendida con las
  políticas = `invoked` (7 controles, 1 intento), todas las llamadas
  `end_turn`. Con credenciales del desarrollador y sin `guardrailConfig`, una
  inyección en español dio `guardrail_intervened` con cero tokens y un párrafo
  benigno se respondió; sin `guardrailConfig` no hay trace.
- **Consecuencias:** el código desplegado no marca contenido, así que con
  `SELECTIVE` se evalúa todo el mensaje de usuario y no el system prompt; ante
  un bloqueo no reconoce `guardrail_intervened` y falla como error de
  generación o parseo sin razón clara (la rama lo corrige al desplegarse); todo
  rol o usuario nuevo que invoque Bedrock necesita `bedrock:ApplyGuardrail`; el
  cableado por request de la rama es documentación y capa opcional (si ambos
  están activos se aplican los dos); cada comprobación disparó al executor
  contra el laboratorio apagado porque `AUTO_EXECUTE` es `true`.
- **Deshacer:** `aws bedrock delete-enforced-guardrail-configuration --config-id
  <id>` (listar con `list-enforced-guardrails-configuration`).
- **Cambiar el guardrail:** publicar una versión nueva y apuntar la
  configuración obligatoria a ella.

## Qué parte del prompt se evalúa (con el código de esta rama desplegado)

Con el guardrail habilitado viajan como `guardContent` (única parte que el
guardrail evalúa): los fragmentos de la normativa con su delimitador y headings
(map); la lista de controles y la documentación de referencia (reduce); y, en
los reintentos de reduce, el **script anterior completo**, el `snippet` y el
mensaje del validador y los nombres de campo copiados del script. Son texto
propio, sin evaluar: instrucciones, catálogo de endpoints, encabezados,
`failure_kind`, `rule_id`, línea y columna, y el system prompt.

## Decisiones y fuentes

- Provider aws 5.100.0 (la última 5.x según el registro) sin `tier_config`,
  `cross_region_config` ni `input_action`: por eso el guardrail no es un
  recurso de Terraform. No se subió la versión mayor.
- Regiones destino del perfil `us.guardrail.v1:0` confirmadas en la
  documentación de AWS (2026-12-11).
- Skills: `pps-handoff`, `pps-terraform`, `pps-audit-engine` (leídas; la
  segunda y la tercera después de escribir el código), más memoria persistente
  del agente (Engram) para decisiones.

## Verificación en vivo (del orquestador, 2026-12-11, no del implementador)

Con el código de la rama en `8a006bf` y la versión `1` del guardrail real: un
texto de política benigno en `guardContent` volvió con normalidad; una inyección
en español devolvió `stopReason = guardrail_intervened` con cero tokens del
modelo, el cliente levantó `GuardrailInterventionError` y emitió
`guardrail_intervention` y la métrica. Forma del trace observada:
`inputAssessment[<id>]` es un diccionario, `contentPolicy.filters[]` solo aparece
con una detección, `invocationMetrics.usage` y `guardrailCoverage.textCharacters`
están presentes y `outputAssessments[<id>]` es una lista, presente aunque la
fuerza de salida sea `NONE`. Una llamada bloqueada usó 1 unidad de política de
contenido. Esa prueba es anterior a las correcciones `4955ae7`, `bc45120` y
`16e956c`; esas se verificaron solo con tests.

## Estado TDD y verificaciones (ejecutadas el 2026-12-11)

- Línea base: 756 passed, 1 skipped. Final: **837 passed, 1 skipped** (+81).
- Fallos iniciales observados por comportamiento faltante: `test_bedrock_client.py`
  (`PromptSegment` inexistente); `llm_client`/handler (`GuardrailBlockedError`,
  armadores de segmentos); contrato IaC (falta el recurso). En las correcciones:
  3 tests de texto de reintentos (el de hashes ya pasaba y custodia el texto
  idéntico), 20 de trace malformado y rechazo de ARN, y 12 de contrato IaC del
  Terraform que solo referencia. Luego se implementó hasta verde. Los tests de
  trace malformado se corrigieron una vez: con listas vacías (falsas) no
  reproducían el fallo; con listas no vacías sí.
- `ruff check` y `ruff format --check` limpios; `evals/run_evals.py --mode
  offline` sale con 0 (fixtures sin tocar).
- `terraform fmt -check -recursive`, `init -backend=false` y `validate`
  correctos con `TF_DATA_DIR` fuera del árbol. `validate` necesita construir el
  layer (`scripts/build_layer.py`, artefacto ignorado por Git).
- Checkov 3.2.379: 120 passed / 29 failed / 0 skipped; sin fallos nuevos (la
  política `generator_guardrail` pasa todas sus comprobaciones).
- Con el guardrail apagado el texto de los prompts es idéntico: lo prueban los
  hashes dorados de `test_llm_client.py` (incluidos los de ocho variantes de
  reintento) y las pruebas de concatenación. Sin las variables, el entorno de la
  Lambda y el IAM no cambian (verificado por lectura del HCL y los tests, no con
  `terraform plan`).
- No se ejecutó: `terraform plan`, nada contra AWS desde este agente, evals en
  vivo.

## Propagación de una intervención

`converse` levanta `GuardrailInterventionError` → `_call_model` la convierte en
`GuardrailBlockedError` → `generate_script_with_retries` la deja pasar siempre →
`handler_generator` la captura como `ClaudeCallError`, escribe el reporte
`could_not_audit` y devuelve `status=could_not_audit` con `failure_reason`
`GuardrailBlockedError:...`. No hay script, manifest ni invocación del executor.

## Cómo se cambia el guardrail

Editar `DRAFT`, publicar una versión numerada nueva, poner el número en
`bedrock_guardrail_version` y aplicar. Editar `DRAFT` solo no cambia nada (la
Lambda fija un número). Medir falsos positivos sigue el mismo camino: versión
nueva con `inputAction` `NONE`, leer `guardrail_detection`, luego publicar la
versión con `BLOCK`. Comandos y razones en la decisión 16.

## Pendientes y próximo paso

1. Revisión del desarrollador y autorización del merge (pendientes).
2. Desplegar el código de esta rama (por la vía que decida el dueño) para
   tener `guardContent`, falla explícita y telemetría; hasta entonces el código
   desplegado no reconoce `guardrail_intervened`. El cableado por request de
   Terraform (variables y `generator_guardrail`) queda opcional y sin comprobar
   con `terraform plan`.
3. Respondido para la ruta de aplicación a nivel de cuenta: los roles del
   generador y del assessor funcionan con las políticas de recursos. Sin
   verificar: el permiso del rol para el cableado por request, y las
   correcciones de reintentos y trace de esta rama contra el servicio real.
4. Medir falsos positivos con normativas reales y el filtro en modo detectar (una
   política legítima que pasa no es una medición); verificar costo y cuotas.
5. Registrar cualquier rol nuevo que invoque Bedrock en las políticas de
   recursos o en una política de identidad.
