# =============================================================================
# GUARDRAIL.TF — Guardrail de Amazon Bedrock contra ataques de prompt
# =============================================================================
# Opcional y apagado por defecto (var.enable_bedrock_guardrail = false). Con
# false no se crea ningún recurso, policy_generator recibe las variables de
# entorno vacías y las requests a Bedrock son idénticas a las de siempre.
#
# Alcance deliberadamente mínimo: un único filtro PROMPT_ATTACK sobre la
# ENTRADA. bedrock_client.py marca como guardContent solo el texto que viene de
# documentos externos (normativa y documentación de referencia); el guardrail
# evalúa únicamente esos bloques. NO hay temas denegados, listas de palabras ni
# filtros de información sensible: las remediaciones propuestas contienen CLI
# de FortiGate legítima y esos filtros la bloquearían. El control duro sobre lo
# que produce el modelo es script_validator.py, no este recurso.
#
# El provider aws 5.100.0 fijado en este módulo (~> 5.0) no expone
# tier_config, cross_region_config ni input_action (esquema comprobado con
# `terraform providers schema -json`). Lo que no puede declararse (nivel
# Standard, perfil cross-region us.guardrail.v1:0, acción BLOCK explícita)
# existe solo en el guardrail creado a mano; un `apply` desde cero crearía uno
# Classic. Ver la decisión 16.
# -----------------------------------------------------------------------------

resource "aws_bedrock_guardrail" "prompt_attack" {
  count = var.enable_bedrock_guardrail ? 1 : 0

  name = "${local.prefix}-prompt-attack-guardrail"

  blocked_input_messaging   = "Solicitud bloqueada: el contenido enviado al modelo fue identificado como un posible ataque de prompt."
  blocked_outputs_messaging = "Respuesta bloqueada por la barrera de proteccion de PostureGuard."

  content_policy_config {
    filters_config {
      type            = "PROMPT_ATTACK"
      input_strength  = "HIGH"
      output_strength = "NONE"
      # El filtro solo evalúa entrada; la salida debe ser NONE.
    }
  }

  tags = {
    Project = "PostureGuard"
  }

  # El guardrail real se creó a mano en la consola con nivel Standard e
  # inferencia cross-region (perfil us.guardrail.v1:0), atributos que el
  # provider 5.100.0 no puede declarar. Se adopta con `terraform import`
  # (primero import, después plan; ver la decisión 16). Una actualización en
  # sitio enviaría el guardrail sin esos atributos y podría degradarlo a
  # Classic, por eso Terraform no aplica cambios sobre él: editarlo en la
  # consola no se detecta ni se revierte. Quitar este bloque solo después de
  # migrar el módulo al provider 6.x.
  lifecycle {
    ignore_changes = all
  }
}

# Versión numerada e inmutable: la Lambda nunca usa DRAFT. Un cambio del
# guardrail reemplaza este recurso y publica una versión nueva; las versiones
# anteriores se conservan (skip_destroy) para poder volver atrás.
resource "aws_bedrock_guardrail_version" "prompt_attack" {
  count = var.enable_bedrock_guardrail ? 1 : 0

  guardrail_arn = aws_bedrock_guardrail.prompt_attack[0].guardrail_arn
  description   = "Version publicada por Terraform para policy_generator"
  skip_destroy  = true

  lifecycle {
    replace_triggered_by = [aws_bedrock_guardrail.prompt_attack]
  }
}

locals {
  # Regiones destino del perfil de guardrail us.guardrail.v1:0 cuando la región
  # de origen es us-east-1, us-east-2 o us-west-2 (documentación de AWS,
  # comprobada el 2026-12-11). El texto de los prompts marcados puede
  # procesarse en cualquiera de ellas. iam.tf concede ApplyGuardrail sobre el
  # perfil en cada una.
  guardrail_profile_destination_regions = ["us-east-1", "us-east-2", "us-west-2"]

  # Cadenas vacías cuando el guardrail está deshabilitado: es el valor que
  # bedrock_client.resolve_guardrail() interpreta como "sin guardrail".
  bedrock_guardrail_id      = try(aws_bedrock_guardrail.prompt_attack[0].guardrail_id, "")
  bedrock_guardrail_version = try(aws_bedrock_guardrail_version.prompt_attack[0].version, "")
}
