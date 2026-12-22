# PPS Desktop

Aplicación de escritorio **PySide6** para `SPEC_GUI_PPS_AWS_FORTINET.md` (v1.1).
Primera plataforma: Windows 10/11 x64, Python 3.11 o superior. No se conecta
directamente a FortiGate, Lambda o Secrets Manager, y no maneja credenciales de AWS.
Desde un checkout puede iniciar la API local como proceso aparte
([una sola ventana](#una-sola-ventana)).

## Ejecutar

Desde la raíz del repositorio, en PowerShell:

```powershell
python -m venv .venv-gui
.\.venv-gui\Scripts\python -m pip install -e './gui[dev]'
.\.venv-gui\Scripts\python gui/launch.py --demo
```

Para iniciar sin datos ficticios:

```powershell
.\.venv-gui\Scripts\python gui/launch.py
```

También se puede abrir `gui/dist/PPS-Desktop.exe` después de
compilar. El modo demostración está disponible en **Configuración**.

## Una sola ventana

Con la aplicación abierta alcanza para lanzar una auditoría y ver el resultado,
sin iniciar la API local ni ejecutar comandos de envío en otra consola.

Al abrirse sin `--demo` y sin una sesión institucional guardada, la aplicación
comprueba si algo responde en `127.0.0.1:8765`:

- **Si no responde nadie**, inicia la API local como proceso aparte, con el mismo
  intérprete de Python y con el envío automático a AWS
  (`serve --aws-bridge`, ver [la API local](../local-api/README.md#envío-y-recuperación-automáticos-opcional)),
  y se conecta. Al cerrar la aplicación, termina ese proceso.
- **Si ya hay una API en ejecución**, se conecta a ella. No inicia otra y no la
  detiene al salir.

Lo mismo ocurre al pulsar **Conectar API local** con la dirección habitual.

El estado se informa en dos lugares:

- En **Configuración → API local de desarrollo**: si la aplicación inició la API,
  si ya estaba en ejecución o si no pudo iniciarse.
- En el aviso superior: «Envío automático a AWS activo» cuando la API conectada
  envía y recupera por su cuenta; si no, «el procesamiento AWS requiere el comando
  de envío». Este dato lo informa la propia API, también cuando la inició otra
  persona.

Requisitos y límites:

- La configuración de AWS se lee del `.env` de la raíz del repositorio, como en los
  comandos de la API. La aplicación no la lee ni la recibe. Si falta, la API se
  inicia igual, **sin envío automático**, y la aplicación lo indica.
- Hace falta el paquete `pps_api` instalado en el mismo entorno
  (`pip install -e './local-api[dev]'`) o ejecutar desde un checkout del
  repositorio. El ejecutable compilado no puede iniciar la API: hay que iniciarla
  a mano.
- Solo se administra la dirección `http://127.0.0.1:8765`. Con otra dirección o
  con HTTPS local, la API se inicia a mano, como antes.
- La salida de la API iniciada por la aplicación se guarda en `local-api.log`,
  dentro de la carpeta de datos locales de la aplicación. No contiene credenciales.
- El proceso se termina de forma inmediata al salir. Si en ese instante había un
  envío a S3 en curso, queda marcado como ambiguo y no se repite solo
  (ver el manual de la API).
- `--no-local-api` desactiva este comportamiento.

Para que la auditoría llegue al FortiGate de laboratorio hace falta, además, la
[conexión privada](../infrastructure/executor-network/README.md) entre la cuenta
de PostureGuard y la del laboratorio. Al 2026-11-22 esa conexión no está
aplicada, y este flujo completo no se ejecutó contra AWS ni contra el equipo.

## Funciones implementadas

- Resumen: cumplimiento observado, cobertura, agrupación por sección, dispositivo
  y tabla de hallazgos. Cada ejecución conserva versión, hora local, `run_id` y hash.
- Políticas: búsqueda, filtros por estado/dispositivo/fecha, carga PDF/DOCX por diálogo
  nativo o arrastre, hash SHA-256, validación preliminar de tamaño y cabecera,
  detalle de controles/versiones y vista previa textual cuando el servicio la ofrece.
- Análisis: fases confirmadas, errores, sondeo cada 4 segundos durante ejecuciones
  activas y espera progresiva hasta 60 segundos al perder conexión.
- Resultados: filtros, evidencia, cláusula verificable, endpoints y descarga del informe a Word (.docx), PDF, JSON y Markdown con el botón «Descargar informe» (arriba a la derecha, también en Resumen). El informe Word/PDF
  (portada, índice, resumen, hallazgos, indeterminados y bibliografía) se genera en el
  equipo, funciona sin conexión y con datos de demostración; ver la
  [decisión 14](../docs/context/decisions/14-informe-word-pdf.md).
  Duplicados y observaciones desconocidas se conservan para investigación.
- Configuración: inicio de sesión OIDC Authorization Code + PKCE en navegador del sistema,
  roles informados por el servidor, cierre de sesión, tamaño de texto y borrado de caché.
- Caché cifrada Fernet con clave en el almacén de credenciales del sistema, caducidad de
  24 horas y separación por API/organización/usuario. Si no hay almacén seguro, no se
  persiste caché. Preferencias sin secretos en `QSettings`; tokens únicamente en memoria.
- Ventana adaptable: tres, dos o una columna; tablas desplazables y navegación por teclado.
  `Ctrl+O`: abrir reportes. `F5`: actualizar. Botones explícitos permiten abrir una fila sin ratón.
- Sin falsos clics: cada botón está deshabilitado, con su motivo en el tooltip, hasta que se cumple su
  precondición (fila elegida, análisis con resultados, conexión, rol, campos completos, sin operación en
  curso). Las tablas vacías dicen qué hacer a continuación. Tabla completa en la
  [decisión 15](../docs/context/decisions/15-gui-acciones-y-aspecto.md).
- Aspecto: los colores, el espaciado y la hoja de estilos están en `pps_desktop/theme.py`; los estados
  (Aprobado, Fallido, Indeterminado…) son etiquetas con texto, nunca solo color.

![Resumen de demostración](docs/resumen.png)

## Tres fuentes claramente diferenciadas

**Demostración:** datos ficticios deterministas, sin red, sin subida, sin ejecución ni
seguimiento remoto. Sirve para recorrer todas las pantallas y descargar una vista de ejemplo.

**Archivos locales:** en Políticas o Configuración, elegir primero `manifest.json` y luego
`report.json` del pipeline. Se comprueba que correspondan al mismo `run_id` y política.
No se infiere el dispositivo, organización ni versión a partir del nombre del archivo.
El manifest no se ejecuta y el script generado no se abre. Los archivos importados no se
guardan en la caché de una organización autenticada.

**Servicio conectado:** requiere implementar y desplegar la API de
[API_CONTRACT.md](API_CONTRACT.md), configurar su URL, emisor OIDC, client ID público,
scopes y audience cuando corresponda. El proveedor debe admitir redirect loopback con
puerto efímero `http://127.0.0.1:{port}/callback` para un cliente nativo público y PKCE S256.
El listener se abre solo en loopback durante el inicio de sesión (máximo 120 segundos).
No se usan client secrets ni claves AWS permanentes. La API valida el access token y la
pertenencia a la organización; la aplicación no deduce permisos de un JWT sin verificar.

## Alcance real y pendientes de infraestructura

La conexión local también admite HTTPS: iniciar la API con `--tls-cert` y
`--tls-key`, ingresar `https://127.0.0.1:8765` e indicar la CA PEM en el campo
de CA local si no pertenece a la confianza del sistema. Se conserva la validación
TLS y se rechazan cambios de origen o degradación de una carga a HTTP. HTTP
loopback sigue disponible para desarrollo explícito. Ver el manual de la API
para los requisitos del certificado.

Ya existe una [API local para desarrollo](../local-api/README.md) con
persistencia SQLite, carga/validación de PDF y DOCX, consultas, exportación y
reanálisis en cola. La aplicación la inicia sola si no hay una en ejecución
([una sola ventana](#una-sola-ventana)); también se puede iniciar a mano con
`python local-api/launch.py serve` desde la raíz y usar
**Configuración → API local de desarrollo → Conectar API local**.
No requiere login. El envío a AWS y la recuperación de resultados son comandos
explícitos, salvo que la API se inicie con el envío automático; las cargas no
generan auditorías ficticias. Esta alternativa local
no reemplaza los componentes remotos autenticados enumerados a continuación.

Esta entrega implementa **la GUI y el cliente del contrato remoto**. El repositorio original
no contiene esa API, una base de metadatos multiusuario ni un proveedor de identidad.
No se han creado recursos AWS ni modificado el pipeline para fingir que existen.

Por tanto, una auditoría real desde esta GUI todavía requiere:

1. API autenticada, persistencia e índices, autorización por organización/dispositivo
   en cada endpoint y registro de acciones sensibles.
2. Registro previo de auditoría y correlación entre objeto S3, `audit_id` y `run_id`.
   Generador y ejecutor deben persistir fases y errores reales.
3. Validación **servidor** de documentos, hash, tamaño, formato y permisos; el chequeo local
   es preliminar. Extracción de PDF cifrado, escaneado o corrupto sigue siendo del pipeline.
4. Sondeo de FortiGate desde AWS, no desde el equipo del analista.
5. Disparador desacoplado y endpoint de seguimiento si se habilitan esas capacidades.
6. Definir política institucional de retención, tratamiento de IA y firma/distribución.

El botón «Cargar política» solo guarda y valida el documento; el análisis se inicia con
«Analizar». «Volver a analizar» y «Guardar seguimiento» solo se habilitan si el servidor anuncia soporte y el
rol tiene permisos. No hay aprobación humana simulada, ranking inventado, letras A–F ni
severidades/puntuaciones deducidas; las remediaciones se muestran como propuestas, nunca
como acciones ejecutadas.

La administración de usuarios/conectores/retención y la aprobación de controles quedan
en el servicio por implementar. La vista previa de documentos es textual, no un editor
PDF/DOCX. No hay actualizador automático ni firma de código. La accesibilidad con un lector
de pantalla real y las pruebas con el IdP institucional requieren validación en destino.

## Remediaciones propuestas

El pipeline puede adjuntar a cada control una propuesta de remediación generada por IA:
un resumen, pasos sugeridos y, cuando corresponde, un bloque de CLI FortiGate. Son texto
para que un operador las revise; **ni el pipeline ni la aplicación aplican cambios en el
dispositivo**. La GUI las muestra únicamente en controles fallidos o indeterminados:

- Resumen: «Remediaciones propuestas: N» en la tarjeta de hallazgos.
- Resultados: columna **REMEDIACIÓN** (`Sí`/`—`).
- Detalle del hallazgo: bloque **REMEDIACIÓN PROPUESTA**, después de la cláusula, con la
  leyenda «Propuesta generada por IA. No se aplicó ningún cambio en el dispositivo».

El texto de la propuesta pasa por la misma redacción de credenciales que la evidencia.
No hay botón para ejecutar la CLI ni se copia al portapapeles automáticamente. Una
auditoría en estado `awaiting_approval` («Pendiente de aprobación») espera que alguien
apruebe la ejecución desde la API local (`pps-api aws approve`); la GUI solo la informa.

## Cálculos

Universo = IDs únicos del manifest. Un ID duplicado en el manifest o en los hallazgos se
marca como **anomalía** y se excluye de cobertura/cumplimiento; se conservan las entradas.
Un hallazgo ajeno al manifest no aumenta el denominador ni los aprobados.

- Cobertura = `(pass + fail + indeterminate + not_applicable) / previstos`.
- Cumplimiento observado = `pass / (pass + fail)`; sin denominador, «Sin datos suficientes».
- Faltantes = `not_evaluated`; se muestran las exclusiones junto a la métrica.
- Fallos, truncamiento, anomalías o cobertura incompleta llevan aviso de postura parcial.
- Una referencia requiere `traceable=true` **y** una cita no vacía; nunca se fabrica a partir
  de otra observación o de una cláusula esperada.

El servicio remoto debe calcular los mismos agregados. La GUI recalcula sobre el par
manifest/reporte completo para ofrecer la misma semántica al importar archivos y detectar
inconsistencias; no utiliza scores del flujo NIST legado como si fueran comparables.

## Compilar e instalar para Windows

```powershell
./gui/scripts/Build-Windows.ps1
./gui/scripts/Install-PPS.ps1
```

Si la política de PowerShell impide ejecutar scripts, se puede compilar directamente
sin modificar esa política:

```powershell
cd gui
../.venv-gui/Scripts/python -m PyInstaller --noconfirm --distpath . PPS-Desktop.spec
```

En ese caso, la distribución también funciona de forma portable; la instalación por
script queda sujeta a la política de ejecución institucional.

El build es una distribución **onedir**: conservar la carpeta completa, no copiar solo el
`.exe`. El instalador PowerShell copia la distribución a `%LOCALAPPDATA%/Programs/PPS-Desktop/0.1.0`
y crea un acceso directo en el menú Inicio del usuario, sin privilegios de administrador.
El script de instalación se ejecuta a petición del usuario; compilar no instala ni abre ventanas.
Para actualizar, compilar la versión nueva y ejecutar su instalador. Antes de distribuir a
otros equipos se debe firmar el ejecutable con el certificado de la institución.

## Verificación

```powershell
.\.venv-gui\Scripts\python -m pytest -q gui/tests
.\.venv-gui\Scripts\python -m ruff check desktop
.\.venv-gui\Scripts\python gui/scripts/capture.py
# Dependencias y pruebas existentes del pipeline:
.\.venv-gui\Scripts\python -m pip install -r audit-engine/requirements.txt pytest-mock 'moto[s3,secretsmanager]' boto3
.\.venv-gui\Scripts\python -m pytest -q -c audit-engine/pyproject.toml audit-engine/tests
```

Las pruebas nuevas ejercitan contratos, duplicados, estados parciales, autorización visual,
caché cifrada/expirada, transporte de subida, filtros, teclado y cambio de ancho. No sustituyen
una prueba de autorización del backend con un cliente modificado, S3 → eventos → API, ni una
prueba de instalación en una máquina limpia. Ver [docs/VALIDATION.md](docs/VALIDATION.md).

Referencias usadas: [Qt, hilos y señales](https://doc.qt.io/qtforpython-6/examples/example_widgets_thread_signals.html)
y [RFC 8252, OAuth para aplicaciones nativas](https://www.rfc-editor.org/info/rfc8252/).
