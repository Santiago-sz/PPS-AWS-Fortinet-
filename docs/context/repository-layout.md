# Arquitectura del repositorio

Implementación: 2026-11-05. Estructura acordada durante la conversación y aplicada
sin despliegues ni cambios del comportamiento del motor de auditoría.

```text
gui/                         Aplicación PySide6 y cliente HTTP/HTTPS
local-api/                   Servidor local y operación explícita del puente AWS
audit-engine/
  generator/                 Extracción, chunking, prompts y Bedrock
  executor/                  Ejecución, capacidades, lecturas FortiGate y reportes
  contracts/                 Validador AST, artefactos, observabilidad y secrets
  legacy/                    Handlers NIST conservados sin modificación
  tests/                     Suite del motor y contratos IaC/código
  evals/                     Evaluación de generación offline/live
  scripts/                   Construcción del layer y ejecución local del executor
infrastructure/
  pipeline/                  Terraform canónico del pipeline
  knowledge-base/            Knowledge Base administrada de Bedrock (módulo aislado)
  fortigate-lab/             Laboratorio independiente
  executor-network/          Red privada del executor y emparejamiento con el laboratorio (módulo aislado)
docs/base/                   Documentación original conservada como antecedente
docs/context/                Conocimiento actualizado y handoffs
lambda/, terraform/          Copias legacy de raíz: intactas
```

## Informe de auditoría (GUI)

`gui/pps_desktop/report_model.py` (modelo sin Qt ni python-docx),
`report_docx.py` (Word), `report_pdf.py` (PDF con Qt) y `report_export.py`
(escritura atómica) generan el informe descargable desde «Descargar informe». Ver la
[decisión 14](decisions/14-informe-word-pdf.md).

## API local

`server/` se comunica con `services/`, que utiliza `domain/` y `storage/`.
El paquete `aws/` contiene el puente, la configuración de credenciales y el
despacho de comandos CLI. No se importa desde el servidor. El SDK se carga solo
al ejecutar operaciones AWS. El formato SQLite y la sintaxis `serve`,
`import-result` y `aws dispatch|sync|list-pending|approve` se mantienen.
Desde el 2026-11-22, `serve --aws-bridge` activa un ciclo opcional
(`aws/worker.py`) que repite el envío y la recuperación; sin esa opción el
servidor no carga el SDK. La GUI inicia la API con esa opción cuando no
encuentra una en ejecución (`gui/pps_desktop/local_server.py`).

HTTPS es configurable por certificado/clave PEM. La GUI permite confiar en una
CA local sin desactivar validación TLS. Se mantiene HTTP loopback para desarrollo
compatible. Ver [manual API](../../local-api/README.md).

## Empaquetado e infraestructura

Los módulos del motor conservan los imports planos. Pytest y evals añaden las
cuatro áreas al path; Terraform empaqueta sus archivos Python en la raíz del ZIP
mediante bloques `source`. Los nombres de los handlers y recursos Terraform no
cambian. No se incluyen tests ni bytecode en ese archivo. Tampoco `scripts/`:
`run_executor_local.py` (2026-11-21), `diagnose_fortigate_local.py` y su módulo
compartido `local_run_common.py` (2026-11-22) se usan solo en una estación de
trabajo, igual que `build_field_catalog.py` (2026-11-22). El catálogo de campos
que este último escribe, `generator/fortios_field_catalog.py`, sí viaja en el
ZIP: es un módulo `.py` de `generator/`.

La separación de carpetas no constituye aislamiento de permisos. Los roles IAM
siguen definiendo las capacidades del generador y executor. Este cambio conserva
el ZIP común existente y la revalidación independiente del executor.

El layer se construye en `audit-engine/layers/`. Ejecutar Terraform desde
`infrastructure/pipeline/`; `init -backend=false` y `validate` utilizan
`TF_DATA_DIR` fuera del repositorio. No mover estados de Terraform entre entornos
ni ejecutar plan/apply por interpretar esta migración como un despliegue.

`infrastructure/knowledge-base/` (2026-11-17) es un módulo independiente con su
propio provider (aws 6.x), lock y estado; el pipeline sigue en aws 5.x. Solo se
relacionan por el id de la Knowledge Base, que el operador pasa como variable.
Ver [la decisión](decisions/10-bedrock-knowledge-base.md).

`infrastructure/executor-network/` (2026-11-22) es otro módulo independiente
(aws 6.x, lock y estado propios), de la cuenta del pipeline. Se relaciona con
el pipeline solo por los ids de subred y de grupo de seguridad, y con el
laboratorio solo por el id del emparejamiento; el operador pasa esos valores
como variables. Ver [su README](../../infrastructure/executor-network/README.md).

## Rutas anteriores

| Antes | Ahora |
|---|---|
| `desktop/` | `gui/` |
| `audit-pipeline/api/` | `local-api/` |
| `audit-pipeline/lambda/` | Áreas de `audit-engine/` |
| `audit-pipeline/lambda/tests/` | `audit-engine/tests/` |
| `audit-pipeline/evals/` y `scripts/` | `audit-engine/evals/` y `scripts/` |
| `audit-pipeline/terraform/` | `infrastructure/pipeline/` |
| `fortigate-sandbox-2026-06-07/` | `infrastructure/fortigate-lab/` |

La documentación base describe las rutas originales. Los comandos de los manuales
activos, CI y `AGENTS.md` se actualizan a estas ubicaciones. Reinstalar paquetes
editables con `pip install -e "local-api[dev]" -e "gui[dev]"` si el entorno apuntaba
a las ubicaciones anteriores. Los nombres de paquetes y comandos instalados no
cambian (`pps_api`, `pps_desktop`, `pps-api`, `pps-desktop`).
