# API de políticas para desarrollo

API HTTP/HTTPS local compatible con `gui/API_CONTRACT.md`. Permite desarrollar la GUI
sin OIDC: ofrece una identidad fija de desarrollo y un solo dispositivo (`fgt_local`).
Escucha exclusivamente en `127.0.0.1`; rechaza solicitudes con `Origin` y con otro
`Host`. No es un servicio multiusuario ni un despliegue público de AWS.

## Separación de responsabilidades

- `pps_api/server/`: transporte HTTP/HTTPS y enrutamiento; no importa AWS.
- `pps_api/aws/`: configuración, puente S3/Lambda y comandos AWS explícitos.
- `pps_api/services/`: casos de uso locales y validación documental.
- `pps_api/domain/`: errores y precondiciones sin dependencias de transporte.
- `pps_api/storage/`: esquema y conexiones SQLite, sin cambios de formato de datos.

`service.py`, `aws_bridge.py` y `config.py` conservan los imports anteriores como
adaptadores de compatibilidad. La implementación nueva usa los paquetes separados.
Las cargas HTTP/HTTPS no despachan trabajos a AWS; el ciclo opcional de
`pps_api/aws/worker.py` corre aparte y solo con `serve --aws-bridge`. Los tests de integración usan
el cliente de la GUI, pero el servidor y sus servicios no dependen de ese paquete.

## HTTPS local

El servidor acepta certificado y clave PEM, proporcionados por el operador:

```powershell
./.venv-gui/Scripts/python local-api/launch.py serve --tls-cert .pps-api/tls/cert.pem --tls-key .pps-api/tls/key.pem
```

Ambas opciones son obligatorias juntas. El certificado debe ser válido para
`127.0.0.1` mediante Subject Alternative Name de tipo IP. Se requiere TLS 1.2 o
superior. No se generan ni versionan certificados o claves privadas.

En la GUI, ingresar `https://127.0.0.1:8765` en la conexión local y, si corresponde,
la ruta al certificado CA PEM en el campo de CA local. Sin CA explícita se usa la
confianza del sistema. La verificación de certificado y nombre permanece activa;
no se permite degradar una carga a HTTP ni cambiar su origen. El archivo CA es
público; la clave privada permanece exclusivamente en el servidor.

Sin opciones TLS se conserva HTTP de desarrollo sobre loopback, como en las
versiones anteriores. HTTPS no añade OIDC ni convierte esta API en un servidor
público o multiusuario.

## Iniciar

Desde la raíz del repositorio, con Python 3.11 o superior:

```powershell
.\.venv-gui\Scripts\python -m pip install -e './local-api[dev]'
.\.venv-gui\Scripts\python local-api/launch.py serve
```

En otra terminal:

```powershell
.\.venv-gui\Scripts\python gui/launch.py
```

En **Configuración → API local de desarrollo**, usar `http://127.0.0.1:8765` y
**Conectar API local**. La interfaz habilita la carga y el reanálisis sin abrir el
navegador. HTTP está permitido únicamente con esta conexión explícita, a esa IP y
al mismo puerto; la conexión institucional sigue exigiendo HTTPS y OIDC.

Los datos se guardan en `.pps-api/development.sqlite3`, ignorado por Git. Incluye
documentos originales, metadatos, comprobantes de idempotencia, eventos y resultados.
El contenido no está cifrado por la API: usar documentos de prueba y proteger la
cuenta del sistema. Cerrar y volver a abrir el servidor conserva las cargas.
Para elegir otra base o puerto:

```powershell
.\.venv-gui\Scripts\python local-api/launch.py --database .pps-api/otro.sqlite3 serve --port 8766
```

La opción `--database` debe preceder al subcomando. Usar la misma ruta absoluta o
ejecutar todos los comandos desde la raíz para compartir la base.

## Flujo implementado

1. `POST /api/policies`: valida metadatos y crea política y versión, sin auditoría.
   Requiere `Idempotency-Key`; repetir la misma solicitud devuelve los mismos IDs.
   Reutilizar la clave con otro contenido devuelve 409.
2. `PUT /uploads/{upload_id}?token=...`: autorización local temporal de 15 minutos.
   Comprueba MIME, tamaño máximo de 20 MiB y SHA-256 de los bytes recibidos.
3. `POST /api/policies/{id}/versions/{version_id}/complete-upload`: vuelve a comprobar
   los bytes persistidos, interpreta PDF/DOCX y rechaza documentos corruptos,
   cifrados o sin texto. Limita expansión ZIP y cantidad de páginas/entradas. Confirma
   una sola vez y no encola ningún análisis. Una carga confirmada es inmutable.
4. `GET /api/policies` y `GET /api/audits`: colecciones paginadas de 50 elementos;
   detalle por ID, vista previa textual de hasta 100.000 caracteres y descarga original.
5. `GET /api/audits/{id}/results`: manifest y reporte saneados cuando están disponibles;
   antes responde 409. Exportación `json` o `md`. El Markdown se construye desde el
   reporte saneado, no es una copia del artefacto Markdown de S3. La respuesta añade
   `summary`, calculado al leer desde el reporte almacenado (el resultado guardado
   sigue siendo inmutable):

   ```json
   {"manifest": {}, "report": {}, "next_cursor": null,
    "summary": {"total": 12, "pass": 7, "fail": 2, "indeterminate": 1,
                "not_applicable": 1, "with_remediation": 2}}
   ```

   `with_remediation` cuenta hallazgos cuya `remediation` trae resumen, pasos o CLI,
   sin importar el estado. Cada hallazgo conserva `remediation`
   (`{"summary", "steps", "fortigate_cli"}` o `null`) tal como lo produce el pipeline;
   el saneado no la elimina. En el Markdown, cada control `fail` (y cada `indeterminate`
   con propuesta) incluye un bloque `### Remediación propuesta` con resumen, pasos
   numerados y la CLI en un bloque de código; el encabezado del archivo aclara que son
   propuestas y que nada se aplicó al dispositivo. Un hallazgo que el executor dejó
   en `indeterminate` por un dato ausente o ilegible conserva sus claves aditivas
   `status_reason`, `reported_status` y `data_gaps`; el Markdown agrega el motivo y el
   estado que había informado el script debajo de la evidencia.
6. `POST /api/audits`: única vía que encola un análisis (botones «Analizar» y
   «Re-auditar»). Crea una ejecución de una versión confirmada con una clave de
   idempotencia nueva, conservando los resultados de las anteriores.

Cada carga crea una política con una versión; aún no hay una operación para añadir
versiones a una política existente. El dashboard sigue calculándose en la GUI.
El seguimiento de hallazgos está deshabilitado (`follow_up=false`).

## Procesamiento real con el pipeline AWS existente

### Configurar `.env`

En la raíz del repositorio se usa `.env` (ignorado por Git). La plantilla versionada
es `.env.example`; si falta el archivo local, copiarla sin sobrescribir credenciales
existentes. Completar:

```dotenv
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_SESSION_TOKEN=
AWS_PROFILE=
AWS_REGION=
PPS_POLICIES_BUCKET=
PPS_REPORTS_BUCKET=
PPS_EXECUTOR_FUNCTION=
```

`PPS_EXECUTOR_FUNCTION` es opcional: nombre o ARN de la Lambda ejecutora, usado solo
por `aws approve` (ver «Aprobación humana» más abajo).

Usar claves de acceso programático, no la contraseña de la consola AWS. Para claves
temporales también completar `AWS_SESSION_TOKEN`. Alternativamente, dejar las tres
credenciales vacías y usar `AWS_PROFILE` con un perfil/SSO ya configurado. Las claves
explícitas tienen prioridad sobre el perfil. Si no se indican claves ni perfil,
boto3 mantiene su cadena habitual de credenciales.

Los nombres de buckets deben ser los reales del despliegue, sin `s3://`. La región
debe corresponder al entorno desplegado. Las variables de entorno no vacías prevalecen
sobre `.env`; los argumentos `--policies-bucket` y `--reports-bucket` prevalecen sobre
ambos. El lector acepta comentarios en líneas separadas y valores literales con o sin
comillas; no ejecuta comandos ni expande `$VARIABLE`. Solo acepta las variables AWS
y de buckets enumeradas en la plantilla, además de `AWS_DEFAULT_REGION`.

Con el `.env` completado, desde la raíz:

```powershell
.\.venv-gui\Scripts\python local-api/launch.py aws dispatch
.\.venv-gui\Scripts\python local-api/launch.py aws sync
```

Para otro archivo, usar `--env-file ruta/al/archivo` antes de `aws`. Las credenciales
se cargan únicamente en los comandos AWS y, si se pide con `--aws-bridge`, en el ciclo
automático descrito más abajo; nunca en el transporte HTTP ni en la GUI.
El envío sigue siendo explícito por defecto: `serve` sin opciones no sube nada a S3.

La carga HTTP **no llama a AWS** ni encola nada. Un análisis pedido con
«Analizar» queda pendiente hasta ejecutar el comando de envío.
El puente usa credenciales de la cadena habitual de boto3 (por ejemplo un perfil
temporal), nunca credenciales enviadas desde la GUI.

Se requieren los recursos de `infrastructure/pipeline/` desplegados, secretos válidos
y conectividad de la Lambda ejecutora con FortiGate. `fgt_local` representa el único
FortiGate configurado mediante `FORTIGATE_HOST` en ese despliegue. No se permite
seleccionar destinos arbitrarios desde la API; el estado del conector permanece
`unknown` porque no se ha implementado un sondeo de salud.

```powershell
# Envía todos los trabajos confirmados pendientes al bucket del pipeline.
.\.venv-gui\Scripts\python local-api/launch.py aws dispatch --policies-bucket NOMBRE_POLICIES --reports-bucket NOMBRE_REPORTS

# Ejecutar después, y repetir mientras se espera la terminación del pipeline.
.\.venv-gui\Scripts\python local-api/launch.py aws sync --policies-bucket NOMBRE_POLICIES --reports-bucket NOMBRE_REPORTS
```

El perfil necesita `s3:PutObject` en `policies/*` del bucket de políticas,
`s3:ListBucket` para el prefijo `reports/` y `s3:GetObject` en `reports/*` y
`artifacts/*/manifest.json` del bucket de reportes. No necesita obtener secretos ni
descargar scripts; solo `aws approve` invoca Lambda directamente. La notificación de S3 existente
dispara el generador al escribir `policies/{audit_id}.pdf|docx`, **después** de la
validación. El `policy_key` de los reportes permite correlacionar el `run_id` real
con el `audit_id` persistido. Para fallos anteriores al manifest se proporciona uno
vacío usando el `run_id` real del reporte y el hash de la carga confirmada.

Solo se registran hechos confirmados. Además de la recepción en S3, `sync` marca
extracción, generación y validación cuando aparece el manifest de la ejecución (una
sola coincidencia por `policy_key`), y al recuperar el reporte completa las fases que
este prueba (mapeo en `pps_api/domain/phases.py`). Las auditorías ya finalizadas sin
esos eventos se completan al leerlas, sin reescribir la base. El sondeo de la GUI
consulta SQLite; `aws sync` incorpora los resultados de AWS a esa base.
Por defecto no hay ciclo automático; es opcional (sección siguiente).

### Envío y recuperación automáticos (opcional)

Para operar solo desde la aplicación de escritorio, `serve` acepta un ciclo en
segundo plano que repite `aws dispatch` y después `aws sync`:

```powershell
.\.venv-gui\Scripts\python local-api/launch.py serve --aws-bridge
.\.venv-gui\Scripts\python local-api/launch.py serve --aws-bridge --aws-bridge-interval 30
```

- Está apagado por defecto. Sin `--aws-bridge`, el servidor no importa el SDK de
  AWS ni contacta AWS.
- Usa la misma configuración que los comandos explícitos (`.env` y entorno). Si
  faltan los buckets, las credenciales o el archivo de `--env-file`, el servidor
  **no arranca**: informa el motivo y termina con código 2.
- El intervalo entre ciclos es de 15 segundos por defecto y de 5 como mínimo.
- Un error de AWS o de red no detiene el servidor: se informa por la salida de
  error y el ciclo sigue. Solo se registra el tipo de error y el código de AWS,
  nunca el mensaje ni credenciales. Un error que se repite se informa una vez.
- Las reglas del puente no cambian. Un envío ambiguo o interrumpido queda marcado
  y **no se repite**; un conflicto por ejecuciones duplicadas no se resuelve solo.
  En los dos casos hay que actuar a mano, como se describe abajo.
- Al cerrar el servidor con `Ctrl+C`, el ciclo termina el paso en curso y se
  detiene.
- `GET /api/session` informa `capabilities.automatic_dispatch` (`true` solo con
  esta opción); la GUI lo usa para indicar si el envío automático está activo.
- No aprueba ejecuciones: con `AUTO_EXECUTE=false` en la Lambda generadora sigue
  haciendo falta `aws approve`.

Cada ciclo con auditorías en curso enumera los reportes del bucket, igual que
`aws sync`: es adecuado para un sandbox pequeño. La
[aplicación de escritorio](../gui/README.md#una-sola-ventana) inicia el servidor con
esta opción cuando no encuentra uno en ejecución.

La cola marca el envío antes de contactar S3. Un envío ambiguo o interrumpido no se
repite automáticamente y boto3 se configura sin reintentos en este comando. Ejecutar
`aws sync` primero para verificar si ya existe el reporte; si no, comprobar el objeto
y los logs del pipeline antes de solicitar una nueva auditoría. Un fallo sin reporte
no se convierte en éxito ni en resultado vacío. Las cargas abandonadas y estos
trabajos se conservan para inspección; todavía no hay expiración/limpieza automática
de registros ni recuperación automática de trabajos atascados.

S3 puede entregar eventos duplicados y el pipeline todavía crea un UUID por
invocación. Si `sync` encuentra múltiples runs para la misma auditoría, registra el
conflicto y no elige un resultado arbitrariamente. Puede resolverse adjuntando
explícitamente los artefactos elegidos con el comando siguiente. Un resultado ya
asociado es inmutable; duplicados que aparezcan después no lo sobrescriben.

`sync` enumera reportes para reconciliar: está pensado para un sandbox pequeño.
Un despliegue de producción debe sustituirlo por eventos e índices persistidos,
instrumentar las fases en las Lambdas y deduplicar sus invocaciones.

### Aprobación humana antes de ejecutar

Con `AUTO_EXECUTE=false` en la Lambda generadora, cada análisis enviado produce
`artifacts/{run_id}/manifest.json` y `artifacts/{run_id}/script.py` pero **no** invoca
al ejecutor: el run queda `awaiting_approval` y no aparece en `aws sync` hasta que
alguien lo apruebe. El flujo manual es:

```powershell
# 1. Runs con manifest pero sin reporte (pendientes de aprobación o en ejecución).
.\.venv-gui\Scripts\python local-api/launch.py aws list-pending

# 2. Revisar artifacts/{run_id}/manifest.json en el bucket de reportes (controles y
#    remediaciones propuestas) y, si corresponde, aprobar un run concreto.
.\.venv-gui\Scripts\python local-api/launch.py aws approve RUN_ID --executor-function NOMBRE_O_ARN

# 3. Incorporar el reporte cuando el ejecutor termine.
.\.venv-gui\Scripts\python local-api/launch.py aws sync
```

`approve` lee el manifest, exige que `run_id`, `script_key` (bajo `artifacts/{run_id}/`)
y `script_sha256` (64 hex) estén presentes, rechaza runs que ya tienen
`reports/{run_id}/report.json` y envía una única invocación asíncrona
(`InvocationType=Event`) con `{"run_id", "manifest_key", "script_key", "script_sha256"}`.
El ejecutor vuelve a calcular el hash del script antes de ejecutarlo; la API nunca
descarga ni ejecuta el script. Sin reintentos: repetir el comando duplicaría la
ejecución, por lo que ante una salida ambigua conviene esperar y usar `list-pending`.
Si se omite `--executor-function`, se usa `PPS_EXECUTOR_FUNCTION` del `.env`.
El perfil necesita además `lambda:InvokeFunction` sobre esa función y `s3:ListBucket`
sobre el prefijo `artifacts/`. `list-pending` no distingue un run pendiente de uno
que ya está ejecutándose; la aprobación no se registra en la base local.

## Adjuntar reportes existentes

Para desarrollar resultados sin ejecutar AWS, se pueden asociar artefactos reales
de una auditoría sobre el mismo documento:

```powershell
.\.venv-gui\Scripts\python local-api/launch.py import-result aud_ID ruta/manifest.json ruta/report.json
```

Se exige coincidencia del `run_id`, del `policy_key` entre artefactos y del SHA-256
del documento. Si la auditoría ya fue enviada a AWS, el `policy_key` también debe
coincidir con el objeto registrado. Se retiran campos de script y credenciales
identificables antes de guardar los resultados para la GUI. El comando no ejecuta
scripts. No puede reemplazar resultados ya asociados por otros diferentes.

## Pruebas

```powershell
.\.venv-gui\Scripts\python -m pytest -q -c local-api/pyproject.toml local-api/tests
.\.venv-gui\Scripts\python -m pytest -q gui/tests
```

Pruebas HTTP reales en loopback con el cliente de escritorio, persistencia SQLite,
idempotencia concurrente, integridad/expiración de cargas, validación de documentos,
resultados inmutables, paginación y puente S3 con Moto. El ciclo automático se prueba
con un puente simulado: orden de los pasos, continuidad ante errores, registro sin
mensajes y detención. No prueban un despliegue AWS.

Pendientes para un servicio remoto: identidad/OIDC, autorización por organización,
hosting HTTPS, persistencia compartida, carga directa a S3, aislamiento del parser,
retención, instrumentación de fases y recuperación de trabajos. El servidor local
no debe exponerse mediante proxies o túneles como sustituto de esos componentes.
