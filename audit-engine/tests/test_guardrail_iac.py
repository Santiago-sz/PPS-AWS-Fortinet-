"""
Contratos IaC/código del Guardrail opcional de Amazon Bedrock (decisión 16).

El guardrail NO es un recurso de Terraform: se creó con la CLI (definición en
`infrastructure/pipeline/guardrail-definition.json`) y Terraform solo lo
referencia por id y versión, igual que la Knowledge Base. Mismo criterio que
`test_knowledge_base_iac.py`: se lee el HCL real, sin ejecutar Terraform ni
tocar AWS, para verificar el contrato en CI y no recién en un despliegue.
"""

import json
import re

import bedrock_client
from tests.test_knowledge_base_iac import (
    PIPELINE,
    _block,
    _environment_variables,
    _read,
    _read_module,
)

ID_SET = r"var\.bedrock_guardrail_id\s*!=\s*\"\""


def _variable(name: str) -> str:
    return _block(_read(PIPELINE / "variables.tf"), "variable", name)


def _validation_pattern(block: str, variable: str) -> re.Pattern:
    match = re.search(rf'regex\("([^"]+)",\s*var\.{variable}\)', block)
    assert match, "la validacion debe usar una expresion regular"
    return re.compile(match.group(1))


class TestGuardrailIsNotATerraformResource:
    def test_no_guardrail_resource_or_version_in_the_module(self):
        """El provider 5.100.0 no declara nivel, cross-region ni accion: el
        guardrail vive en AWS y Terraform no lo crea, importa ni administra."""
        module = _read_module(PIPELINE)

        assert "aws_bedrock_guardrail" not in module
        assert "enable_bedrock_guardrail" not in module
        guardrail_hcl = _read(PIPELINE / "guardrail.tf") + _block(
            _read(PIPELINE / "iam.tf"), "resource", "aws_iam_role_policy", "generator_guardrail"
        )
        for forbidden in (
            "ignore_changes",
            "replace_triggered_by",
            "skip_destroy",
            "tier_config",
            "cross_region_config",
            "input_action",
        ):
            assert forbidden not in guardrail_hcl, forbidden

    def test_the_definition_used_to_create_it_is_versioned(self):
        path = PIPELINE / "guardrail-definition.json"
        assert path.is_file()
        definition = json.loads(path.read_text(encoding="utf-8"))

        assert definition["name"] == "pps-prod-prompt-attack-guardrail"
        filters = definition["contentPolicyConfig"]["filtersConfig"]
        assert filters == [
            {
                "type": "PROMPT_ATTACK",
                "inputStrength": "HIGH",
                "outputStrength": "NONE",
                "inputAction": "BLOCK",
                "inputEnabled": True,
            }
        ]
        assert definition["contentPolicyConfig"]["tierConfig"] == {"tierName": "STANDARD"}
        assert definition["crossRegionConfig"] == {
            "guardrailProfileIdentifier": "us.guardrail.v1:0"
        }
        assert definition["tags"] == [{"key": "Project", "value": "PostureGuard"}]
        for key in ("blockedInputMessaging", "blockedOutputsMessaging"):
            assert "bloquead" in definition[key].lower()
        for forbidden in (
            "topicPolicyConfig",
            "wordPolicyConfig",
            "sensitiveInformationPolicyConfig",
        ):
            assert forbidden not in definition, forbidden

    def test_the_definition_has_no_account_or_guardrail_ids(self):
        text = (PIPELINE / "guardrail-definition.json").read_text(encoding="utf-8")

        assert not re.search(r"\b\d{12}\b", text)
        assert "arn:aws" not in text


class TestGuardrailVariables:
    def test_both_default_to_empty(self):
        for name in ("bedrock_guardrail_id", "bedrock_guardrail_version"):
            block = _variable(name)
            assert re.search(r"type\s*=\s*string", block), name
            assert re.search(r'default\s*=\s*""', block), name

    def test_id_validation_rejects_arns_and_paths(self):
        pattern = _validation_pattern(_variable("bedrock_guardrail_id"), "bedrock_guardrail_id")

        assert pattern.fullmatch("")
        assert pattern.fullmatch("abc123def456")
        for rejected in (
            "arn:aws:bedrock:us-east-1:123456789012:guardrail/abc123",
            "guardrail/abc123",
            "abc:123",
            "*",
            "ABC",
            "abc 123",
        ):
            assert not pattern.fullmatch(rejected), rejected

    def test_version_validation_accepts_only_positive_integers(self):
        pattern = _validation_pattern(
            _variable("bedrock_guardrail_version"), "bedrock_guardrail_version"
        )

        assert pattern.fullmatch("")
        for accepted in ("1", "2", "15"):
            assert pattern.fullmatch(accepted), accepted
        for rejected in ("DRAFT", "draft", "0", "01", "-1", "1.0", "latest"):
            assert not pattern.fullmatch(rejected), rejected

    def test_example_tfvars_documents_both_commented_with_placeholders(self):
        example = (PIPELINE / "terraform.tfvars.example").read_text(encoding="utf-8")

        id_line = re.search(r"(?m)^#\s*bedrock_guardrail_id\s*=\s*(.+)$", example)
        version_line = re.search(r"(?m)^#\s*bedrock_guardrail_version\s*=\s*(.+)$", example)
        assert id_line and version_line
        assert "<" in id_line.group(1)
        assert "enable_bedrock_guardrail" not in example


class TestBothOrNeitherPrecondition:
    def test_generator_lambda_requires_id_and_version_together(self):
        block = _block(
            _read(PIPELINE / "lambda.tf"), "resource", "aws_lambda_function", "policy_generator"
        )

        assert re.search(r"precondition\s*\{", block)
        condition = re.search(r"condition\s*=\s*\(?var\.bedrock_guardrail_id[^\n]*", block)
        assert condition, "la precondicion debe comparar id y version"
        assert "var.bedrock_guardrail_version" in block[condition.start() :][:200]


class TestGeneratorEnvironment:
    def test_keys_exist_only_when_the_id_is_set(self):
        """Con las variables vacias el entorno de la Lambda no cambia: cero
        diff en un despliegue que no usa el guardrail."""
        lambda_tf = _read(PIPELINE / "lambda.tf")
        function = _block(lambda_tf, "resource", "aws_lambda_function", "policy_generator")
        literal = _environment_variables(lambda_tf, "policy_generator")

        assert "GUARDRAIL" not in literal
        assert re.search(r"variables\s*=\s*merge\(", function)
        assert "local.bedrock_guardrail_environment" in function

        local = re.search(
            r"bedrock_guardrail_environment\s*=\s*" + ID_SET + r"\s*\?\s*\{(.*?)\}\s*:\s*\{\}",
            _read_module(PIPELINE),
            re.DOTALL,
        )
        assert local, "el entorno condicional debe ser {} con el id vacio"
        keys = re.findall(r"(?m)^\s*([A-Z_]+)\s*=", local.group(1))
        assert keys == [bedrock_client.GUARDRAIL_ID_ENV, bedrock_client.GUARDRAIL_VERSION_ENV]
        assert re.search(
            rf"{bedrock_client.GUARDRAIL_ID_ENV}\s*=\s*var\.bedrock_guardrail_id", local.group(1)
        )
        assert re.search(
            rf"{bedrock_client.GUARDRAIL_VERSION_ENV}\s*=\s*var\.bedrock_guardrail_version",
            local.group(1),
        )

    def test_executor_and_assessor_do_not_receive_guardrail_env_vars(self):
        lambda_tf = _read(PIPELINE / "lambda.tf")

        for function in ("audit_executor", "assessor"):
            block = _block(lambda_tf, "resource", "aws_lambda_function", function)
            assert "GUARDRAIL" not in block, function
            assert "guardrail" not in block.lower(), function


class TestGeneratorGuardrailPermission:
    EXACT_ARN = (
        '"arn:aws:bedrock:${var.aws_region}:${data.aws_caller_identity.current.account_id}'
        ':guardrail/${var.bedrock_guardrail_id}"'
    )
    PROFILE_ARN = (
        '"arn:aws:bedrock:${destination}:${data.aws_caller_identity.current.account_id}'
        ':guardrail-profile/us.guardrail.v1:0"'
    )

    def _policy(self, name: str) -> str:
        return _block(_read(PIPELINE / "iam.tf"), "resource", "aws_iam_role_policy", name)

    def test_generator_gets_apply_guardrail_on_the_exact_guardrail_and_the_profile(self):
        policy = self._policy("generator_guardrail")

        assert re.search(r"role\s*=\s*aws_iam_role\.generator\.id", policy)
        assert re.findall(r'"([a-z0-9-]+:[A-Za-z*]+)"', policy) == ["bedrock:ApplyGuardrail"]
        assert re.search(r'Effect\s*=\s*"Allow"', policy)
        assert self.EXACT_ARN in policy
        assert self.PROFILE_ARN in policy
        assert "local.guardrail_profile_destination_regions" in policy

    def test_destination_regions_are_the_documented_us_profile_routes(self):
        """Fuente: documentacion de AWS (2026-12-11), perfil us.guardrail.v1:0
        desde us-east-1, us-east-2 y us-west-2."""
        module = _read_module(PIPELINE)

        match = re.search(
            r"guardrail_profile_destination_regions\s*=\s*\[(.*?)\]", module, re.DOTALL
        )
        assert match
        assert re.findall(r'"([a-z0-9-]+)"', match.group(1)) == [
            "us-east-1",
            "us-east-2",
            "us-west-2",
        ]

    def test_permission_exists_only_when_the_id_is_set(self):
        policy = self._policy("generator_guardrail")

        assert re.search(rf"count\s*=\s*{ID_SET}\s*\?\s*1\s*:\s*0", policy)
        assert "ApplyGuardrail" not in self._policy("generator_permissions")

    def test_region_precondition_matches_the_documented_source_regions(self):
        policy = self._policy("generator_guardrail")

        match = re.search(r"contains\(\[(.*?)\],\s*var\.aws_region\)", policy)
        assert match
        assert re.findall(r'"([a-z0-9-]+)"', match.group(1)) == [
            "us-east-1",
            "us-east-2",
            "us-west-2",
        ]

    def test_other_roles_do_not_get_the_permission(self):
        iam = _read(PIPELINE / "iam.tf")

        assert iam.count("bedrock:ApplyGuardrail") == 1
        assert "ApplyGuardrail" not in self._policy("executor_permissions")
        assert "ApplyGuardrail" not in self._policy("lambda_permissions")

    def test_no_wildcard_guardrail_resource(self):
        module = _read_module(PIPELINE)

        assert not re.search(r"guardrail/\*", module)
        assert not re.search(r'"bedrock:\*"', module)


class TestOutputs:
    def test_outputs_expose_the_effective_id_and_version(self):
        outputs = _read(PIPELINE / "outputs.tf")

        for name, variable in (
            ("bedrock_guardrail_id", "bedrock_guardrail_id"),
            ("bedrock_guardrail_version", "bedrock_guardrail_version"),
        ):
            block = _block(outputs, "output", name)
            assert re.search(rf"value\s*=\s*var\.{variable}\b", block), name
