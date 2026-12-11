# Testing y calidad de código

Guía rápida para correr tests, linter y análisis estático de IaC en este
proyecto (Lambda Python + Terraform).

## 1. Entorno virtual

El venv vive en la **raíz del repositorio** (`../.venv` visto desde
`audit-engine/`), Python 3.12, con las dependencias de desarrollo
(`requirements-dev.txt`) y de runtime (`requirements.txt`) instaladas.
Está ignorado por Git (`.venv/` en el `.gitignore` raíz).

Si el venv no existe todavía (clon nuevo del repo), recrearlo desde la raíz:

```bash
python -m venv .venv
cd audit-engine
../.venv/Scripts/python.exe -m pip install -r requirements-dev.txt
../.venv/Scripts/python.exe -m pip install -r requirements.txt
```

`requirements.txt` trae `pypdf`/`python-docx`/`lxml` — dependencias de
runtime de `extractor.py` (policy_generator), pineadas a la misma versión
que el Lambda Layer `pps-doc-parsers` (ver `scripts/layer-requirements.txt`).
Sin este segundo `pip install`, los tests de `test_extractor.py` fallan por
`ModuleNotFoundError`.

Todos los comandos de abajo se corren desde `audit-engine/` invocando el
intérprete del venv directamente (no hace falta activarlo):

```bash
cd audit-engine
../.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider
```

## 2. Correr los tests (pytest)

```bash
../.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider
```

Verificación local del 2026-12-11 (Windows, `.venv`), después del guardrail
opcional de Bedrock (decisión 16): **837 tests passed, 1 skipped** (línea base
de la rama: 756 passed, 1 skipped); los 81 nuevos cubren la resolución del
guardrail (id simple, versión numerada, ambas o ninguna) y la forma de la
request con y sin él, la intervención, la detección sin bloqueo y los traces
malformados (`test_bedrock_client.py`), el marcado de segmentos no confiables,
incluido el texto copiado del script en los reintentos, y la propagación del
bloqueo (`test_llm_client.py`, `test_handler_generator.py`) y el contrato
IaC/código de las variables, el entorno condicional, la política IAM y
`guardrail-definition.json` (`test_guardrail_iac.py`,
`test_knowledge_base_iac.py`).

Verificación local del 2026-11-22 (Windows, Python 3.12, `.venv`), después
del catálogo de campos del generador y de la separación de referencias
técnicas y normativas: **755 tests passed, 1 skipped**; los 135
nuevos cubren la clasificación de referencias y su sección del reporte
(`test_reference_kinds.py`, `test_reference_context.py`, `test_reporter.py`,
`test_toolkit.py`), el constructor del catálogo y el catálogo versionado
(`test_build_field_catalog.py`), la sección del prompt y la detección de
campos no listados (`test_field_catalog.py`), el ciclo de reintento con la
pista de corrección y el registro de rechazos (`test_llm_client.py`), el bloque
`field_catalog` del manifest (`test_s3_io.py`, `test_handler_generator.py`) y
las métricas nuevas de evals (`test_evals_offline.py`). La cifra siguiente es
anterior.

Verificación del mismo día, antes de ese cambio y después
de la corrección de datos ausentes en el toolkit: **620 tests passed, 1
skipped**; los 48 nuevos cubren el registro de lecturas, los endpoints que no
pueden estar vacíos, los endpoints ilegibles, los campos ausentes, la sección
del reporte y las rutas `cmdb` (`test_toolkit.py`, `test_sandbox.py`,
`test_reporter.py`, `test_handler_executor.py`, `test_fortigate_client.py`).
Las cifras siguientes son anteriores.

Verificación local del 2026-11-21 (Windows, Python 3.12, `.venv`, pytest
8.3.5): 522 passed, 1 skipped; los 21 nuevos son los del conversor
de STIG a Markdown (`test_stig_to_markdown.py`). Verificación del 2026-11-22,
mismo entorno: **572 tests passed, 1 skipped**; los 50 nuevos son los del
diagnóstico de la forma de las respuestas (`test_diagnose_fortigate_local.py`).
La anterior del 2026-11-21 daba
501 passed, 1 skipped, con los 37 de la ejecución local del executor
(`test_run_executor_local.py`). La del 2026-11-18 daba 464
passed, 1 skipped. La del 2026-11-17 daba 350 passed,
1 skipped; la diferencia son los 110 tests del uso de la Knowledge Base en la
generación, su trazabilidad y las evals de recuperación (ver abajo). La del
2026-11-15 (Python 3.11, `.venv-gui`, pytest 9.1.1) daba 283 passed, 1 skipped.
(skip documentado: `signal.setitimer`/`SIGALRM` no existe en Windows, ver
`test_sandbox.py::TestWallClockBudgetViaSignalBackstop`; en Linux/CI ese
test corre de verdad. CI en Linux aprobó el 2026-11-15, con 284 tests y ese
test incluido, y de nuevo para el commit `e86bbc1` según lo informado el
2026-11-18; para el estado actual se espera 573 passed sin omitidos, valor
inferido y no observado.) Todos mockean AWS
(S3/Secrets Manager/SNS/`lambda:InvokeFunction`/Bedrock)/FortiGate — nunca se
hace red real, se puede correr sin credenciales ni conectividad.

Regresiones añadidas: claves S3 con espacios, Unicode, signo `+` y escapes
literales se decodifican una sola vez para descarga y manifest. Los fallos al
leer el secreto o construir el cliente FortiGate producen `could_not_audit`
con `preparation_error:<tipo>`, reporte y evento terminal, sin ejecutar el
sandbox. Esto requiere que la entrega del reporte a S3 esté disponible.

El test de no propagación observa directamente un handler del logger raíz:
pytest 9.1 captura también loggers con `propagate=False`, por lo que `caplog`
no permite deducir si el evento alcanzó el logger raíz.

Nota: el `botocore` del venv es 1.43.123 (comprobado el 2026-11-18). Su
modelo de servicio ya incluye el bloque `cachePoint` de la API Converse y la
operación `Retrieve` con `vectorSearchConfiguration` y
`managedSearchConfiguration`. Los tests igualmente reemplazan los clientes
`bedrock-runtime` y `bedrock-agent-runtime` por dobles y verifican la forma
del payload a mano: eso no acredita que el servicio real acepte la petición.
Lo único comprobado contra el servicio (2026-11-18, fuera de esta suite) es
que una base `MANAGED` rechaza `vectorSearchConfiguration` y acepta
`managedSearchConfiguration` con `numberOfResults`; el filtro de metadatos
dentro de esa configuración sigue sin probarse.
La versión de boto3 del runtime de Lambda no fue comprobada.

### Archivos de test — infraestructura compartida

| Archivo | Qué cubre |
|---|---|
| `test_bedrock_client.py` | Transporte Converse sobre Bedrock: forma exacta de la request (`modelId`, `cachePoint`, `maxTokens` explícito), parseo de usage/latencia, mapeo de errores a `BedrockCallError`, cliente cacheado, evento `llm_call` + métricas EMF |
| `test_observability.py` | `log_event` (una línea JSON), `emit_metric` (estructura EMF `_aws`), `timer` |
| `test_knowledge_retriever.py` | Recuperación sobre la Knowledge Base administrada (`bedrock-agent-runtime.retrieve`) con cliente simulado: configuración por entorno (id vacío = deshabilitado), forma exacta de la request, mapeo de `retrievalResults`, rechazo de consultas vacías o sobre el límite de la API (20000 caracteres, sin recortar), errores envueltos en `KnowledgeRetrievalError` solo con código o tipo, un evento `kb_retrieve` por llamada sin consulta ni texto recuperado, cliente cacheado; filtro de metadatos opcional (`equals` sobre `fortios_version`, env `KNOWLEDGE_BASE_FORTIOS_VERSION`) y constante `SEARCH_CONFIGURATION_KEY`, con una guarda contra el modelo de servicio de botocore para las dos configuraciones de búsqueda |
| `test_reference_context.py` | Documentación de referencia para reduce con el recuperador simulado: una consulta por control armada solo con `title`/`intent` (nunca texto de la normativa), topes `MAX_RETRIEVE_CALLS`, `MAX_REFERENCE_CHARS_PER_CONTROL` y `MAX_REFERENCE_CHARS` (un fragmento entra entero o se omite: por control se prueba el siguiente que quepa, sobre el total se descartan primero los de menor puntaje; nunca controles), origen reducido a la clave del objeto sin id de cuenta en prompt, manifest ni eventos, formato de la sección delimitada, bloque `knowledge_base` del manifest sin texto de fragmentos, fallo blando por control con evento `kb_retrieve` y evento resumen `kb_references` |
| `test_retrieval_evals.py` | Evals de recuperación (`run_evals.py --suite retrieval`): métricas hit rate en k y MRR, conjunto de preguntas versionado, fixture marcada como sintética, modo offline con umbrales y modo live con `knowledge_retriever.retrieve` simulado (sin red) |
| `test_knowledge_base_iac.py` | Contratos IaC/código de la Knowledge Base, leyendo el HCL real: variables `knowledge_base_id`/`knowledge_base_max_results`/`knowledge_base_fortios_version` y sus validaciones, env del generador (y su ausencia en executor y assessor), `bedrock:Retrieve` solo en la política condicional `generator_knowledge_base` con el ARN exacto, provider del pipeline intacto (`~> 5.0`, lock 5.100.0) y propiedades del módulo `infrastructure/knowledge-base/` (tipo `MANAGED`, conector S3 administrado, condiciones de confianza, sin comodines, bucket endurecido, outputs) |
| `test_repository_layout.py` | Ubicación y empaquetado: módulos aplanables sin colisiones, `knowledge_retriever.py` empaquetado con el generador, y el executor sin imports de `llm_client`/`bedrock_client`/`knowledge_retriever`/`reference_context` ni referencias a Bedrock |

### Archivos de test — flujo legacy NIST CSF 2.0 (`enable_legacy_nist_schedule=false` por defecto; la Lambda assessor sigue desplegada)

| Archivo | Qué cubre |
|---|---|
| `test_fortigate_client.py` | Cliente REST FortiGate — `collect_all()` legacy + `get(endpoint_key)` público memoizado (task 6.3) |
| `test_analyzer.py` | Prompt building + llamada al modelo vía Bedrock del análisis NIST CSF 2.0 hardcodeado (`{"error": "bedrock_error"}` ante fallos, nunca levanta) |
| `test_handler.py` | Orquestación del Lambda `assessor` legacy + contrato de env vars con `../infrastructure/pipeline/lambda.tf` (incluye que `CLAUDE_SECRET_ARN` ya no se inyecta y `BEDROCK_MODEL_ID` sí) |
| `test_reporter.py` | Reporte Markdown/JSON/SNS del análisis NIST (funciones legacy, sin cambios) + capa policy-agnostic (ver abajo) |

### Archivos de test — flujo policy-driven audit script generation (Fases 3-8)

| Archivo | Qué cubre |
|---|---|
| `test_extractor.py` | Extracción de texto PDF/DOCX; falla explícita ante corrupción/encriptación/sin capa de texto |
| `test_chunker.py` | Chunking preservando límites de cláusula/sección + retrieval TF-IDF |
| `test_script_validator.py` | Allowlist AST (happy-path + corpus adversarial RED completo: reflexión, imports, builtins denegados, caps estáticas) |
| `test_toolkit.py` | Capabilities `fgt`/`report` inyectadas en el sandbox — memoización, resolución server-side de `clause_ref`, de la `remediation` propuesta y de `references` (documentos de referencia leídos del bloque `knowledge_base` del manifest; ausentes con manifests anteriores) |
| `test_sandbox.py` | Namespace restringido + presupuestos duros (wall-clock, call-count, findings) — `SandboxBudgetExceeded` |
| `test_llm_client.py` | Fase map (chunk group → `PolicyCheck[]`, normalización de `remediation`) + fase reduce con reintento acotado (`MAX_GENERATION_ATTEMPTS`); eventos `llm_call`/`generation_result`; prompts byte-idénticos sin Knowledge Base (hashes fijados sobre `e86bbc1`) y, con `reference_provider`, sección de referencia en reduce, nota en el system prompt y normativa sin recortar; catálogo de campos en el system prompt de reduce (antes del `cachePoint`, idéntico entre intentos, ausente de map), pista de corrección por campos no listados sin rechazo (el script se acepta aunque conserve el campo; un intento de corrección rechazado, sin mejora o con fallo del modelo entrega el script válido anterior) y evento `generation_attempt_rejected` con el detalle del validador, truncado y sin el cuerpo del script |
| `test_reference_kinds.py` | `contracts/reference_kinds.py`: una referencia es técnica si su clave está bajo `propio/` o `fortinet/` y normativa en cualquier otro caso, incluido un origen ausente; el módulo no importa nada. La sección «Referencias técnicas (no normativas)» del reporte se prueba en `test_reporter.py` y el campo `kind` del manifest en `test_reference_context.py` |
| `test_field_catalog.py` | `field_catalog.py` con un catálogo sintético: sección del prompt (versión de FortiOS, forma y campos por endpoint, endpoints sin verificar, reglas, determinismo, ASCII) y detección de campos no listados; fija sobre todo lo que **no** se informa (diccionarios del script, búsquedas de texto, pruebas de pertenencia, claves no literales, endpoints sin verificar o truncados, scripts que no se pueden analizar) |
| `test_build_field_catalog.py` | `scripts/build_field_catalog.py` con diagnósticos sintéticos: unión de varios diagnósticos, endpoints `unknown` sin nombres inventados, rechazo de entradas que puedan tener valores o mezclen versiones, salida determinista. Catálogo versionado: cubre exactamente `ENDPOINTS`, solo nombres con forma de campo de esquema, ordenado e idéntico a lo que el constructor escribe. Empaquetado: el catálogo viaja en el ZIP de la Lambda, el constructor no, y el executor no lo usa |
| `test_s3_io.py` | Get/put de policy/script/manifest/report; integridad `script_sha256` end-to-end; bloque aditivo `knowledge_base` del manifest (sin él, manifest byte-idéntico); bloque aditivo `field_catalog` |
| `test_reporter.py` (clases `TestBuildPolicyReport*`, `TestRemediation*`, `TestDeliverPolicyReport`) | Reporte policy-agnostic keyed en `Finding`/`RunManifest`; distingue tres status: `completed`, `truncated` (hallazgos parciales SÍ se muestran) y `could_not_audit`; sección `## Remediaciones propuestas` (solo propuestas, nunca aplicadas); JSON con `remediation` por hallazgo y `remediation_count`; `references` por hallazgo en JSON y sección `## Documentación de referencia` en Markdown solo cuando el manifest declara la recuperación habilitada (sin ella, reporte byte-idéntico); escritura en `reports/{run_id}/report.{md,json}` |
| `test_handler_generator.py` | Entrypoint S3-triggered `policy_generator` — flujo feliz, compuerta `AUTO_EXECUTE` (`awaiting_approval` sin invocar executor), reintentos agotados, sin controles verificables, fallo del modelo, fallo de extracción; evento `generator_result`; con `KNOWLEDGE_BASE_ID` vacío la llamada al generador y el manifest no cambian, y con valor se consulta una vez por control, se registra el bloque `knowledge_base` y un fallo de recuperación no interrumpe la generación |
| `test_handler_executor.py` | Entrypoint async `audit_executor` — re-validación independiente; integridad `script_sha256` ANTES del AST; tolerancia a fallo parcial de endpoint; presupuesto agotado reporta `status="truncated"`; los hallazgos llevan las `references` del manifest y un manifest anterior sin el bloque sigue funcionando |
| `test_integration_generator_executor.py` | Contrato generator→executor de punta a punta con S3 real (`moto`): manifest+script llegan sin cambios; script alterado se rechaza; `report.json`/`report.md` quedan donde el bridge local los busca; `AUTO_EXECUTE=false` deja artifacts firmados sin invocar |
| `test_run_executor_local.py` | Ejecución local del executor (`scripts/run_executor_local.py`) con S3 de `moto` y un cliente FortiGate simulado: escribe JSON y Markdown solo en disco, sin `put` a S3, SNS ni Secrets Manager; hash distinto y rechazo del validador abortan antes de ejecutar; la comprobación de conectividad fallida termina con código 3 sin ejecutar el sandbox; variables faltantes, `run_id` inválido y token con espacios dan un mensaje claro; el token no aparece en stdout, stderr, registros ni reporte; presupuesto del sandbox por entorno; el script queda fuera del paquete de la Lambda |
| `test_diagnose_fortigate_local.py` | Diagnóstico de la forma de las respuestas (`scripts/diagnose_fortigate_local.py`) con HTTP simulado en `urlopen`: extracción de forma para lista, objeto, mapa indexado por nombres, lista vacía, `results` ausente o nulo y error; la consulta reutiliza URL, encabezados y contexto TLS del cliente y solo usa `GET`; ningún valor de las respuestas de prueba, ni el host ni el token, aparece en stdout, stderr, registros o `shapes.json`; códigos de salida (primera consulta fallida, fallos posteriores, corte por fallos de red consecutivos, configuración); `--only`, `--counts-only` y `--probe-global-scope`; los scripts de estación quedan fuera del paquete de la Lambda y el diagnóstico no importa el SDK de AWS |
| `test_stig_to_markdown.py` | Conversor de un benchmark XCCDF de DISA a Markdown para el corpus de la Knowledge Base (`scripts/stig_to_markdown.py`), con un benchmark sintético: una sección delimitada por regla con identificadores, severidad y categoría, descripción, texto de verificación y de corrección sin cambios; las líneas de CLI que empiezan con `#` no se convierten en títulos; rechazo de XML con DTD o entidades, de documentos que no son un benchmark y de benchmarks sin reglas; salida en UTF-8 sin sobrescribir archivos |
| `test_evals_offline.py` | Smoke test del harness de evals (`evals/run_evals.py --mode offline`) en el mismo proceso: exit 0, archivo de resultados, métricas presentes, el ciclo de reintento ejercitado por una fixture, `bedrock_client.converse` restaurado; campos no listados y llamadas de corrección sin respuesta grabada informados por normativa |

Útil:

```bash
../.venv/Scripts/python.exe -m pytest -v                    # verbose, un test por línea
../.venv/Scripts/python.exe -m pytest tests/test_handler.py   # un solo módulo
../.venv/Scripts/python.exe -m pytest -k "truncat"          # filtrar por nombre
../.venv/Scripts/python.exe -m pytest tests/test_handler_generator.py tests/test_handler_executor.py tests/test_integration_generator_executor.py -v  # solo Fase 8
```

La configuración de pytest vive en `pyproject.toml` (`[tool.pytest.ini_options]`):
agrega las áreas del motor al `pythonpath` para que los tests puedan hacer
`from handler import lambda_handler` igual que en el runtime real de Lambda
(que deposita todos los `.py` sueltos en la raíz del paquete de despliegue).

## 3. Correr el linter (ruff)

```bash
../.venv/Scripts/python.exe -m ruff check generator/ executor/ contracts/ legacy/ tests/ evals/ scripts/          # lint (pyflakes + pycodestyle + isort + pyupgrade + bugbear)
../.venv/Scripts/python.exe -m ruff format --check generator/ executor/ contracts/ legacy/ tests/ evals/ scripts/ # verifica formato sin modificar
../.venv/Scripts/python.exe -m ruff format generator/ executor/ contracts/ legacy/ tests/ evals/ scripts/         # aplica el formato
```

Configuración en `pyproject.toml` (`[tool.ruff]` / `[tool.ruff.lint]`).

## 4. Correr checkov sobre Terraform

```bash
PYTHONUTF8=1 ../.venv/Scripts/python.exe -m checkov.main -d ../infrastructure/pipeline
PYTHONUTF8=1 ../.venv/Scripts/python.exe -m checkov.main -d ../infrastructure/knowledge-base
```

`PYTHONUTF8=1` es necesario en Windows: sin eso, Python usa cp1252 por
defecto para leer archivos y checkov revienta con `UnicodeDecodeError` al
toparse con los comentarios en español (tildes, guiones largos) de los
`.tf`.

Es un análisis de solo lectura — checkov nunca corre `terraform plan` ni
`apply`, solo parsea el HCL estáticamente. El resultado consolidado de la
última corrida está en `checkov-report.md`; el del módulo de la Knowledge
Base, en `../infrastructure/knowledge-base/README.md`.

## 5. `terraform validate` / `plan`

Conviene mantener el directorio de trabajo de Terraform (`.terraform/`, con
los binarios de los providers) fuera del árbol del repositorio apuntando
`TF_DATA_DIR` a un path local. Evita que herramientas de sincronización o
antivirus toquen los binarios descargados y rompan el checksum registrado en
`.terraform.lock.hcl` (`Error: missing or corrupted provider plugins`):

```bash
export TF_DATA_DIR="C:/Users/<usuario>/.terraform-data/pps-audit-pipeline"
mkdir -p "$TF_DATA_DIR"
cd ../infrastructure/pipeline
terraform init -backend=false -input=false
terraform validate
```

Los archivos `.tf` (código fuente) se quedan en el repo; el único directorio
que se saca es `.terraform/`, que ya está en `.gitignore` de todas formas.
Conviene exportar esa variable en el perfil de shell si se va a correr
Terraform seguido en este proyecto.

Prerrequisito: `layers/pps-doc-parsers.zip` tiene que existir antes de
`validate`/`plan`/`apply` (ver sección "Layer"), porque
`aws_lambda_layer_version.doc_parsers` calcula `filebase64sha256()` sobre
él. También `terraform fmt -check -recursive` debe pasar (CI lo exige).

El módulo `../infrastructure/knowledge-base/` (Knowledge Base administrada
de Bedrock, provider aws 6.x) se verifica igual pero con su propio
directorio de datos y sin necesidad del layer:

```bash
export TF_DATA_DIR="C:/Users/<usuario>/.terraform-data/pps-knowledge-base"
terraform -chdir=../infrastructure/knowledge-base fmt -check -recursive
terraform -chdir=../infrastructure/knowledge-base init -backend=false -input=false
terraform -chdir=../infrastructure/knowledge-base validate
```

No compartir `TF_DATA_DIR` entre módulos: usan versiones distintas del
provider.

## 6. tflint (pendiente — instalación manual opcional)

`tflint` no está instalado en este entorno: requiere descargar un binario y
agregarlo al PATH.

Para instalarlo manualmente en Windows, ver la guía oficial:
https://github.com/terraform-linters/tflint/blob/master/docs/user-guide/install.md

(en Windows sin choco/scoop, la opción más simple es descargar el `.zip` de
la release desde https://github.com/terraform-linters/tflint/releases y
agregar el binario al PATH del usuario).

Una vez instalado, correr desde el directorio Terraform:

```bash
cd ../infrastructure/pipeline && tflint --init && tflint
```

## 7. Layer (`layers/pps-doc-parsers.zip`)

El Lambda Layer con `pypdf` + `python-docx` + `lxml` (solo lo monta
`policy_generator`) se construye con cualquiera de los dos scripts
equivalentes; el `.py` es el recomendado en Windows porque no depende de
Git Bash ni de `du`/`zip`:

```bash
# multiplataforma (stdlib), desde audit-engine/
../.venv/Scripts/python.exe scripts/build_layer.py
# o con un intérprete puntual (no hace falta que sea 3.12: pip resuelve para 3.12 igual)
python scripts/build_layer.py --python C:/Users/<usuario>/AppData/Local/Programs/Python/Python312/python.exe

# alternativa bash
./scripts/build_layer.sh
```

Ambos usan `pip install --platform manylinux2014_x86_64 --only-binary=:all:
--python-version 3.12 --implementation cp --target <tmp>/python -r
scripts/layer-requirements.txt` y empaquetan `python/` en la raíz del zip
(layout que exige Lambda). El script `.py` verifica al final que existan
`python/pypdf/__init__.py`, `python/docx/__init__.py` y
`python/lxml/__init__.py`, y que **no** haya `boto3`/`botocore` dentro (el
runtime python3.12 de Lambda ya los provee; `layer-requirements.txt` no los
lista ni los arrastra como transitivas). Resultado típico: ~5.5 MiB, ~370
entradas. `layers/` está ignorado por Git: se regenera en cada máquina y en
el job `terraform` de CI antes de `terraform validate`.

## 8. Evals (offline / live)

```bash
../.venv/Scripts/python.exe evals/run_evals.py --mode offline   # sin red; también corre dentro de pytest
```

Métricas, modo live, re-grabado de fixtures y qué citar en la tesis: ver
`evals/README.md`.

## 9. CI (GitHub Actions)

`.github/workflows/ci.yml` corre en cada push/PR, en `ubuntu-latest` con
Python 3.12: `lambda` (ruff + pytest), `api` (pytest), `desktop` (pytest
con Qt offscreen), `terraform` (build del layer + `fmt -check` + `init
-backend=false` + `validate` + checkov en modo `soft_fail`, para
`infrastructure/pipeline` y para `infrastructure/knowledge-base`) y
`evals-offline`. Son las mismas órdenes de este documento; si pasan acá,
pasan en CI.
