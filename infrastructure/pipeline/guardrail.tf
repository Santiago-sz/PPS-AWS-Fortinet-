# =============================================================================
# GUARDRAIL.TF — referencia a un Guardrail de Amazon Bedrock existente
# =============================================================================
# El guardrail NO es un recurso de este módulo (decisión 16). Se creó con la CLI
# a partir de guardrail-definition.json (nivel Standard, perfil cross-region
# us.guardrail.v1:0, filtro PROMPT_ATTACK sobre la entrada) y es la fuente de
# verdad. El provider aws 5.100.0 fijado en este módulo (~> 5.0) no puede
# declarar tier_config, cross_region_config ni input_action (esquema comprobado
# con `terraform providers schema -json`); por eso Terraform no lo crea, no lo
# importa y no lo administra: solo conecta el pipeline con él mediante
# var.bedrock_guardrail_id y var.bedrock_guardrail_version, igual que con la
# Knowledge Base.
#
# Alcance deliberadamente mínimo: un único filtro sobre la ENTRADA.
# bedrock_client.py marca como guardContent solo el texto que viene de
# documentos externos o que se copia de la salida del modelo; el guardrail
# evalúa únicamente esos bloques. NO hay temas denegados, listas de palabras ni
# filtros de información sensible: las remediaciones propuestas contienen CLI de
# FortiGate legítima y esos filtros la bloquearían. El control duro sobre lo que
# produce el modelo es script_validator.py, no el guardrail.
# -----------------------------------------------------------------------------

locals {
  # Regiones destino del perfil de guardrail us.guardrail.v1:0 cuando la región
  # de origen es us-east-1, us-east-2 o us-west-2 (documentación de AWS,
  # comprobada el 2026-12-11). El texto de los prompts marcados puede
  # procesarse en cualquiera de ellas. iam.tf concede ApplyGuardrail sobre el
  # perfil en cada una y comprueba que var.aws_region sea una de las tres.
  guardrail_profile_destination_regions = ["us-east-1", "us-east-2", "us-west-2"]

  # Variables de entorno de policy_generator: vacío cuando no hay guardrail, así
  # el entorno de la Lambda no cambia (cero diff) con las variables por defecto.
  bedrock_guardrail_environment = var.bedrock_guardrail_id != "" ? {
    BEDROCK_GUARDRAIL_ID      = var.bedrock_guardrail_id
    BEDROCK_GUARDRAIL_VERSION = var.bedrock_guardrail_version
  } : {}
}
