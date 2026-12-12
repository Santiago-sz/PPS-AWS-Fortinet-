# PPS-AWS-Fortinet — auditoría de FortiGate guiada por normativas

Sistema que convierte una **normativa de seguridad (PDF/DOCX)** en una
**auditoría automática y de solo lectura** de un firewall FortiGate, con
hallazgos que citan la cláusula incumplida y remediaciones propuestas para
revisión humana. Proyecto de tesis / PPS; infraestructura en AWS.

## Arquitectura en un párrafo

Subir la normativa a `s3://<policies-bucket>/policies/` dispara la Lambda
`policy_generator`: extrae el texto, lo divide en chunks que respetan los
límites de cláusula y, con Claude vía **Amazon Bedrock**, hace un *map*
(cláusulas → controles verificables contra un catálogo cerrado de endpoints
FortiGate) y un *reduce* (controles → script Python). El script pasa por un
**validador AST de allowlist** (sin imports, sin escritura, sin reflexión;
reintenta con feedback hasta 3 veces) y se firma con SHA-256. La Lambda
`audit_executor` —sin acceso al modelo— re-valida el script, lo ejecuta en
un **sandbox** con presupuestos duros que solo expone `fgt.get()` y
`report.finding()`, consulta la REST API del FortiGate y publica
`report.md`/`report.json` en S3 y una notificación SNS. La app de
escritorio (`gui/`) y la API local (`local-api`) permiten
subir normativas, aprobar ejecuciones y revisar reportes sin credenciales
AWS. El sistema **nunca modifica el FortiGate**.

## Empezar

> **Primera vez en este repositorio, o en una PC nueva:** seguir
> [`docs/context/puesta-en-marcha-desde-cero.md`](docs/context/puesta-en-marcha-desde-cero.md).
> Lleva de un clon nuevo a una demostración funcionando: qué no viaja con git,
> instalación, acceso a AWS, tests, guion de demostración, estado actual y
> próximos pasos.

## Instalación

Requisitos: Windows 10 u 11, Git y Python 3.12. Clonar fuera de carpetas
sincronizadas (Drive, OneDrive). Desde PowerShell:

```powershell
git clone https://github.com/Santiago-sz/PPS-AWS-Fortinet-.git
cd PPS-AWS-Fortinet-
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r audit-engine\requirements-dev.txt -r audit-engine\requirements.txt
.\.venv\Scripts\python.exe -m pip install -e "local-api[dev]" -e "gui[dev]"
.\.venv\Scripts\python.exe -m pip install "boto3==1.43.123"
```

El último comando muestra un aviso de conflicto con `checkov`; es el esperado.
Las versiones exactas de cada componente están en los `requirements-lock.txt`
de `audit-engine/`, `local-api/` y `gui/`.

## Ejecución

Sin AWS ni FortiGate, con datos ficticios:

```powershell
.\.venv\Scripts\python.exe gui\launch.py --demo
```

Con la API local y la aplicación, en dos terminales:

```powershell
.\.venv\Scripts\python.exe local-api\launch.py serve
.\.venv\Scripts\python.exe gui\launch.py
```

La generación y la ejecución de auditorías requieren acceso a AWS y a un
FortiGate; ver las secciones 4 y 6 de la guía de puesta en marcha.

## Pruebas

```powershell
cd audit-engine; ..\.venv\Scripts\python.exe -m pytest -q; cd ..
cd local-api;    ..\.venv\Scripts\python.exe -m pytest -q; cd ..
cd gui; $env:QT_QPA_PLATFORM = "offscreen"; ..\.venv\Scripts\python.exe -m pytest -q; Remove-Item Env:QT_QPA_PLATFORM; cd ..
```

Resultado en `v1.0.0` (2026-12-11, Windows): 756 aprobados y 1 omitido en
`audit-engine`, 53 en `local-api` y 192 en `gui`.

## Documentación

- Organización del código: [`docs/context/repository-layout.md`](docs/context/repository-layout.md).
  Componentes independientes en `gui/`, `local-api/`, `audit-engine/` e
  `infrastructure/`. El servidor local y el puente AWS tienen módulos separados;
  la API y la GUI admiten HTTPS local con verificación de certificados.

- Operación y despliegue: [`docs/README.md`](docs/README.md) (índice de la
  documentación: arquitectura, paso a paso de despliegue y prueba, harness,
  conexión al FortiGate, estado y pendientes), complementado por
  `audit-engine/TESTING.md`, `audit-engine/SECRETS.md`,
  `infrastructure/pipeline/terraform.tfvars.example` y el output
  `next_steps` del `terraform apply`.
- Reglas para agentes y colaboradores, mapa de carpetas y definición de
  terminado: [`AGENTS.md`](AGENTS.md).
- Evaluación de la calidad del generador: `audit-engine/evals/README.md`.
- App de escritorio: `gui/` (`SPEC_GUI_PPS_AWS_FORTINET.md` describe la
  especificación de la GUI).

Las carpetas `lambda/` y `terraform/` de la raíz son copias legacy
obsoletas; el código canónico vive en `audit-engine/`.
