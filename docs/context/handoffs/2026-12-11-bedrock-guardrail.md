# Guardrail de Bedrock contra ataques de prompt

- Fecha e identificador: 2026-12-11, bedrock-guardrail.
- Estado: **implementado y verificado en local; commits locales hechos, sin
  push, sin desplegar.** Revisión del desarrollador y merge pendientes.
- Rama: `feature/bedrock-guardrail`; base `integration/lab-demo` en `8335eef`.
- Commits: `efc5807` (cliente), `166948d` (marcado de prompts e intervenciones),
  `f898ffd` (Terraform e IAM) y el commit documental que agrega este archivo
  (`git log --oneline 8335eef..HEAD`).
- Merge: no autorizado.

## Autorizaciones y desviaciones

- El dueño del repositorio autorizó el 2026-12-11 partir de
  `integration/lab-demo` y no de `master`, como excepción explícita de la
  sección 11 de `AGENTS.md` (`master` está 27 commits detrás del código
  desplegado).
- Sin `terraform plan`/`apply`, sin comandos `aws` ni llamadas a AWS, sin push,
  merge, stash ni reset. `pps-informe.pdf` (sin seguimiento) es preexistente y
  no se tocó.
- A mitad de tarea el dueño informó que crea el guardrail a mano en AWS
  (`pps-prod-prompt-attack-guardrail`, Standard, cross-region) y pidió que el
  Terraform declare los mismos valores para adoptarlo por `terraform import`.
  Ese trabajo en AWS no lo hizo este agente.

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
  recursos de `iam.tf`), `conftest.py` (fixture que apaga el guardrail).
- `infrastructure/pipeline/`: `guardrail.tf` (nuevo), `iam.tf`, `lambda.tf`,
  `variables.tf`, `outputs.tf`, `terraform.tfvars.example`, `checkov-report.md`.
- Documentación: decisión 16 y su índice, este handoff y su índice, `AGENTS.md`,
  `audit-engine/TESTING.md`.
- Sin cambios en `script_validator.py`, `sandbox.py`, `handler.py`,
  `legacy/analyzer.py`, `handler_generator.py`, `.terraform.lock.hcl` ni en los
  archivos de estado y variables reales de `infrastructure/pipeline/`.

## Decisiones y fuentes

- Provider 5.100.0 sin `tier_config`, `cross_region_config` ni `input_action`
  (esquema real); no se subió la versión mayor. Recurso con `ignore_changes =
  all` para que una actualización no degrade el guardrail Standard creado a
  mano. Detalle y consecuencias en la decisión 16.
- Regiones destino del perfil `us.guardrail.v1:0` confirmadas en la
  documentación de AWS (2026-12-11).
- Skills: `pps-handoff`, `pps-terraform`, `pps-audit-engine` (leídas; sin
  scripts propios), más memoria persistente del agente (Engram) para decisiones.

## Estado TDD y verificaciones (ejecutadas el 2026-12-11)

- Línea base: 756 passed, 1 skipped. Final: **810 passed, 1 skipped** (+54).
- Fallo inicial observado por comportamiento faltante: `test_bedrock_client.py`
  (`PromptSegment` inexistente), 12 tests nuevos de `llm_client`/handler
  (`GuardrailBlockedError`, armadores de segmentos) y 14 de contrato IaC (falta
  `guardrail.tf`). Luego se implementó hasta verde. Las pruebas del recurso
  adoptado por importación, de la política con el perfil cross-region y de
  `ignore_changes` se escribieron al mismo tiempo que el cambio del dueño, no
  antes de ver fallar el código previo.
- `ruff check` y `ruff format --check` limpios; `evals/run_evals.py --mode
  offline` sale con 0 (fixtures sin tocar).
- `terraform fmt -check -recursive`, `init -backend=false` y `validate`
  correctos con `TF_DATA_DIR` fuera del árbol. `validate` necesitó construir el
  layer (`scripts/build_layer.py`, artefacto ignorado por Git).
- Checkov 3.2.379: 119 passed / 29 failed / 0 skipped; sin fallos nuevos sobre
  recursos del guardrail. No se repitió la corrida previa sobre la misma base.
- Con el guardrail apagado el texto de los prompts es idéntico: lo prueban los
  hashes dorados de `test_llm_client.py` y las pruebas de concatenación.
- No se ejecutó: `terraform plan`, nada contra AWS, evals en vivo, el guardrail
  real. La política del guardrail y la adopción por importación están sin
  comprobar contra la cuenta.

## Propagación de una intervención

`converse` levanta `GuardrailInterventionError` → `_call_model` la convierte en
`GuardrailBlockedError` → `generate_script_with_retries` la deja pasar siempre →
`handler_generator` la captura como `ClaudeCallError`, escribe el reporte
`could_not_audit` y devuelve `status=could_not_audit` con `failure_reason`
`GuardrailBlockedError:...`. No hay script, manifest ni invocación del executor.

## Pendientes y próximo paso

1. Revisión del desarrollador y autorización del merge (pendientes).
2. Despliegue, solo por pedido explícito: **primero `terraform import`, después
   `plan`**; editar el guardrail en la consola luego crea deriva que Terraform
   no detecta. Pasos en la decisión 16.
3. Medir falsos positivos con el filtro en modo detectar y normativas reales;
   verificar costo y cuota por unidad de texto.
4. Decidir la migración del módulo al provider 6.x.
5. Con el guardrail encendido, probar una corrida real: un bloque `guardContent`
   por etapa no se comprobó contra el servicio.
