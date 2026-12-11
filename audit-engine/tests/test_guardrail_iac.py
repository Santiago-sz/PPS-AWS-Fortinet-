"""
Contratos IaC/código del Guardrail opcional de Amazon Bedrock (decisión 16).

Mismo criterio que `test_knowledge_base_iac.py`: se lee el HCL real, sin
ejecutar Terraform ni tocar AWS, para que el contrato entre la infraestructura
y `bedrock_client.py` se verifique en CI y no recién en un despliegue.
"""

import re

import bedrock_client
from tests.test_knowledge_base_iac import (
    PIPELINE,
    _block,
    _environment_variables,
    _read,
    _read_module,
)


def _resource(name: str, kind: str = "aws_bedrock_guardrail") -> str:
    return _block(_read(PIPELINE / "guardrail.tf"), "resource", kind, name)


class TestGuardrailVariable:
    def test_flag_defaults_to_disabled(self):
        block = _block(_read(PIPELINE / "variables.tf"), "variable", "enable_bedrock_guardrail")

        assert re.search(r"type\s*=\s*bool", block)
        assert re.search(r"default\s*=\s*false", block)

    def test_example_tfvars_documents_the_flag_commented(self):
        example = (PIPELINE / "terraform.tfvars.example").read_text(encoding="utf-8")

        assert re.search(r"(?m)^#\s*enable_bedrock_guardrail\s*=", example)


class TestGuardrailResources:
    def test_guardrail_exists_only_when_enabled(self):
        block = _resource("prompt_attack")

        assert re.search(r"count\s*=\s*var\.enable_bedrock_guardrail\s*\?\s*1\s*:\s*0", block)

    def test_only_the_prompt_attack_filter_screens_the_input(self):
        block = _resource("prompt_attack")

        assert re.findall(r'type\s*=\s*"([A-Z_]+)"', block) == ["PROMPT_ATTACK"]
        assert re.search(r'input_strength\s*=\s*"HIGH"', block)
        # El filtro de ataques de prompt solo admite entrada.
        assert re.search(r'output_strength\s*=\s*"NONE"', block)

    def test_no_topic_word_or_sensitive_information_policies(self):
        """Las remediaciones legitimas contienen CLI de FortiGate: los filtros
        de temas, palabras o datos sensibles las bloquearian."""
        block = _resource("prompt_attack")

        for forbidden in (
            "topic_policy_config",
            "word_policy_config",
            "sensitive_information_policy_config",
            "contextual_grounding_policy_config",
        ):
            assert forbidden not in block, forbidden

    def test_blocked_messages_are_defined_and_in_spanish(self):
        block = _resource("prompt_attack")

        for attribute in ("blocked_input_messaging", "blocked_outputs_messaging"):
            match = re.search(rf'{attribute}\s*=\s*"([^"]+)"', block)
            assert match, attribute
            assert "bloque" in match.group(1).lower(), attribute

    def test_declaration_matches_the_guardrail_created_by_hand_so_it_can_be_imported(self):
        """El guardrail se creo a mano en la consola (decision 16): el recurso
        declara el mismo nombre, mensajes y etiqueta para adoptarlo con
        `terraform import` en lugar de duplicarlo."""
        block = _resource("prompt_attack")

        assert re.search(r'name\s*=\s*"\$\{local\.prefix\}-prompt-attack-guardrail"', block)
        assert (
            "Solicitud bloqueada: el contenido enviado al modelo fue identificado como un "
            "posible ataque de prompt."
        ) in block
        assert "Respuesta bloqueada por la barrera de proteccion de PostureGuard." in block
        assert re.search(r'tags\s*=\s*\{\s*Project\s*=\s*"PostureGuard"\s*\}', block)

    def test_updates_are_ignored_because_the_provider_cannot_express_the_tier(self):
        """Con el provider 5.100.0 una actualizacion en sitio enviaria el
        guardrail sin nivel Standard ni cross-region y podria degradarlo."""
        block = _resource("prompt_attack")

        assert re.search(r"ignore_changes\s*=\s*all", block)

    def test_a_numbered_version_is_published_for_the_lambda(self):
        block = _resource("prompt_attack", "aws_bedrock_guardrail_version")

        assert re.search(r"count\s*=\s*var\.enable_bedrock_guardrail\s*\?\s*1\s*:\s*0", block)
        assert re.search(r"guardrail_arn\s*=\s*aws_bedrock_guardrail\.prompt_attack\[0\]", block)
        # Un cambio del guardrail debe publicar una version nueva.
        assert re.search(
            r"replace_triggered_by\s*=\s*\[\s*aws_bedrock_guardrail\.prompt_attack", block
        )

    def test_outputs_expose_id_and_version(self):
        outputs = _read(PIPELINE / "outputs.tf")

        assert "bedrock_guardrail_id" in outputs
        assert "bedrock_guardrail_version" in outputs

    def test_pipeline_keeps_the_provider_constraint(self):
        """El provider 5.100.0 no puede declarar nivel Standard, cross-region ni
        input_action: no se agregan al modulo (decision 16)."""
        module = _read_module(PIPELINE)

        assert "tier_config" not in module
        assert "cross_region_config" not in module
        assert "input_action" not in module


class TestGeneratorEnvironment:
    def test_generator_receives_the_env_vars_the_client_reads(self):
        env_block = _environment_variables(_read(PIPELINE / "lambda.tf"), "policy_generator")

        assert re.search(rf"\b{bedrock_client.GUARDRAIL_ID_ENV}\b\s*=\s*local\.", env_block)
        assert re.search(rf"\b{bedrock_client.GUARDRAIL_VERSION_ENV}\b\s*=\s*local\.", env_block)

    def test_disabled_values_are_empty_strings(self):
        guardrail_tf = _read(PIPELINE / "guardrail.tf")

        assert re.search(r'guardrail_id\s*=\s*try\([^)]*guardrail_id,\s*""\)', guardrail_tf)
        assert re.search(r'guardrail_version\s*=\s*try\([^)]*\.version,\s*""\)', guardrail_tf)

    def test_executor_and_assessor_do_not_receive_guardrail_env_vars(self):
        lambda_tf = _read(PIPELINE / "lambda.tf")

        for function in ("audit_executor", "assessor"):
            assert "GUARDRAIL" not in _environment_variables(lambda_tf, function), function


class TestGeneratorGuardrailPermission:
    def _policy(self, name: str) -> str:
        return _block(_read(PIPELINE / "iam.tf"), "resource", "aws_iam_role_policy", name)

    def test_generator_gets_apply_guardrail_on_the_guardrail_and_its_profile_only(self):
        policy = self._policy("generator_guardrail")

        assert re.search(r"role\s*=\s*aws_iam_role\.generator\.id", policy)
        assert re.findall(r'"([a-z0-9-]+:[A-Za-z*]+)"', policy) == ["bedrock:ApplyGuardrail"]
        assert re.search(r'Effect\s*=\s*"Allow"', policy)
        # El guardrail exacto y el perfil cross-region de cada region destino.
        assert "aws_bedrock_guardrail.prompt_attack[0].guardrail_arn" in policy
        assert (
            "arn:aws:bedrock:${destination}:${data.aws_caller_identity.current.account_id}"
            ":guardrail-profile/us.guardrail.v1:0"
        ) in policy
        assert "local.guardrail_profile_destination_regions" in policy

    def test_destination_regions_are_the_documented_us_profile_routes(self):
        """Fuente: documentacion de AWS (2026-12-11), perfil us.guardrail.v1:0
        desde us-east-1/us-east-2/us-west-2."""
        guardrail_tf = _read(PIPELINE / "guardrail.tf")

        match = re.search(
            r"guardrail_profile_destination_regions\s*=\s*\[(.*?)\]", guardrail_tf, re.DOTALL
        )
        assert match
        assert re.findall(r'"([a-z0-9-]+)"', match.group(1)) == [
            "us-east-1",
            "us-east-2",
            "us-west-2",
        ]

    def test_permission_exists_only_when_enabled(self):
        policy = self._policy("generator_guardrail")

        assert re.search(r"count\s*=\s*var\.enable_bedrock_guardrail\s*\?\s*1\s*:\s*0", policy)
        assert "ApplyGuardrail" not in self._policy("generator_permissions")

    def test_other_roles_do_not_get_the_permission(self):
        iam = _read(PIPELINE / "iam.tf")

        assert iam.count("bedrock:ApplyGuardrail") == 1
        assert "ApplyGuardrail" not in self._policy("executor_permissions")
        assert "ApplyGuardrail" not in self._policy("lambda_permissions")

    def test_no_wildcard_guardrail_resource(self):
        module = _read_module(PIPELINE)

        assert not re.search(r"guardrail/\*", module)
        assert not re.search(r'"bedrock:\*"', module)
