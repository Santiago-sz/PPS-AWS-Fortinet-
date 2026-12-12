# P-009 · Capítulo XIII. Entregables de PostureGuard

Versión 2 · 6 de diciembre de 2026 · Aprobada y cargada con pendientes explícitos.

Destino: [informe académico](https://docs.google.com/document/d/1Xe4F3dk1vfgj5ROYR11ACfVK3YQc-43Za8wE-QnbIDA/edit), después de XII.II y antes de la conclusión. En la lectura del 06/12/2026 se identificaron enlaces al repositorio y a Trello, y una referencia bibliográfica a la revisión del 15/11/2026. El capítulo XIII estaba pendiente.

| Requisito | Cobertura en esta propuesta |
|---|---|
| R-13-01 · Código fuente | Se identifican los componentes y cómo consultarlos. Falta fijar la revisión de entrega. |
| R-13-02 · Documentación | Se identifican los manuales, el informe y dos evidencias de evaluación. Se incluye el enlace al informe comparativo. |

## Texto propuesto para revisión

### XIII. Entregables

PostureGuard permite auditar la configuración de un firewall FortiGate a partir de una normativa en PDF o DOCX. El sistema extrae controles verificables, genera un script Python y valida las operaciones que ese script puede realizar. Durante la auditoría, el ejecutor consulta la configuración con permisos de lectura. El resultado reúne la cláusula evaluada, la evidencia obtenida y las recomendaciones que deberá revisar el administrador.

### XIII.I. Código fuente y documentación de uso

La cátedra recibirá acceso al repositorio con el código fuente y las instrucciones de instalación y uso. El código se organiza en cuatro directorios principales del [repositorio del proyecto](https://github.com/Santiago-sz/PPS-AWS-Fortinet-). La siguiente tabla permite localizar cada componente y el material necesario para examinarlo.

**Inventario de componentes y documentación técnica**

| Entregable | Ubicación y formato | Finalidad y documentación |
|---|---|---|
| Motor de auditoría | `audit-engine/` · Python | El generador interpreta la normativa mediante Amazon Bedrock. El ejecutor comprueba el hash y vuelve a validar el script antes de consultar FortiGate. Los contratos compartidos definen los controles de seguridad. `audit-engine/TESTING.md` documenta las dependencias y la ejecución de pruebas. |
| API local | `local-api/` · Python y SQLite | Gestiona documentos, ejecuciones y resultados para la aplicación de escritorio. `local-api/README.md` explica la instalación, el inicio del servidor y el uso explícito del puente con AWS. Las dependencias se declaran en `local-api/pyproject.toml`. |
| Aplicación de escritorio | `gui/` · Python y PySide6 | Permite cargar normativas, consultar hallazgos y exportar reportes en JSON o Markdown. `gui/README.md` describe el modo demostración y la conexión a la API local. `gui/pyproject.toml` declara las dependencias. |
| Infraestructura | `infrastructure/pipeline/` y `infrastructure/fortigate-lab/` · Terraform | El primer directorio describe los recursos AWS del flujo de auditoría y sus permisos. El segundo define el laboratorio independiente de FortiGate y contiene su propio manual. |
| Pruebas y evaluación del generador | `audit-engine/tests/`, `audit-engine/evals/`, `local-api/tests/` y `gui/tests/` · Python y datos de prueba | Las suites permiten comprobar cada componente. El manual `audit-engine/evals/README.md` describe cómo repetir la evaluación con respuestas grabadas y cómo interpretar sus métricas. |

El archivo `README.md` de la raíz orienta la instalación y `docs/context/repository-layout.md` identifica las rutas vigentes. Los directorios históricos `lambda/` y `terraform/` de la raíz se conservan como antecedentes. **Referencia de la versión entregada: [incorporar enlace permanente al commit o etiqueta acordados].**

### XIII.II. Consulta y verificación local

El equipo comprobó la descarga del repositorio. A la fecha de esta propuesta queda pendiente ejecutar el procedimiento completo desde un entorno limpio. Para examinar la interfaz en Windows 10 u 11 de 64 bits se requiere Python 3.11 o posterior. Desde la raíz de una copia de la revisión indicada, los siguientes comandos de PowerShell crean un entorno, instalan la aplicación e inician la demostración.

```powershell
python -m venv .venv-gui
.\.venv-gui\Scripts\python -m pip install -e './gui[dev]'
.\.venv-gui\Scripts\python gui/launch.py --demo
```

La demostración permite recorrer la interfaz con datos sintéticos. Para comprobar la comunicación entre componentes, se instala también `./local-api[dev]` en el mismo entorno. Se inicia `local-api/launch.py serve` y, en otra terminal, `gui/launch.py`, ambos con el intérprete del entorno. En la configuración de la GUI se selecciona la API local en `http://127.0.0.1:8765`. Al cargar un documento de prueba, el servidor registra la carga en SQLite y la interfaz permite consultar su estado. Este recorrido puede realizarse sin credenciales AWS.

Para revisar la generación con datos grabados, se preparan las dependencias según `audit-engine/TESTING.md` y, desde `audit-engine/`, se ejecuta `python evals/run_evals.py --mode offline` con el entorno del motor activo. La ejecución con Bedrock requiere acceso autorizado al modelo. La consulta a un FortiGate requiere además conectividad y un token de lectura administrado por el operador.

### XIII.III. Informe y evidencias de validación

El informe académico describe el alcance implementado, las decisiones de arquitectura y las lecciones del proceso. Dos documentos permiten examinar etapas diferentes de la validación.

| Evidencia | Condiciones y resultado documentado | Qué permite revisar |
|---|---|---|
| Anexo G del informe académico. Primera prueba en un entorno real, 21/11/2026 | Generación en AWS y ejecución local con acceso al FortiGate institucional. El reporte registró doce resultados, ocho aprobados y cuatro fallidos. | La revisión de la evidencia detectó aprobaciones con datos vacíos y criterios de NTP incompletos. El anexo permite contrastar los estados emitidos con las limitaciones observadas. |
| [PostureGuard. Comparación de tres modelos en la generación de guiones de auditoría](https://docs.google.com/document/d/1O3pSyLXO00k_e-VaXj6gO6hQgt2OBgPn/edit), DOCX, 02/12/2026 | En una rama experimental se compararon Claude Sonnet 4.6, DeepSeek V3.2 y Mistral Large 3 sobre tres normativas sintéticas, con 150 pasadas por modelo y hasta tres intentos por pasada. El validador aceptó guiones en 150, 46 y 33 pasadas, respectivamente. | Documenta la generación, los rechazos del validador y los costos del experimento bajo los prompts evaluados. La prueba finalizó con la validación estática, antes de ejecutar los guiones en un equipo. El material de entrega de este experimento es el informe comparativo. |

La selección entre los tres modelos se utilizó exclusivamente en la rama experimental. La aplicación que recibirá la cátedra carece de selector de modelos.

Según la distribución de tareas documentada en el capítulo XII, Jorge Santiago Suarez se especializó en AWS y Hector Santiago Guglielmone en FortiGate, la API local, la interfaz de escritorio y la documentación. Ambos participaron en la investigación y en las pruebas de integración.

## Fuentes, decisiones y datos de cierre

- [Ficha del capítulo XIII](../requisitos/13-entregables.md), [arquitectura](../../docs/context/repository-layout.md), [manual de escritorio](../../gui/README.md), [manual de la API](../../local-api/README.md), [pruebas del motor](../../audit-engine/TESTING.md) y [evaluaciones](../../audit-engine/evals/README.md).
- El autor confirmó la entrega del informe comparativo sin los archivos individuales de las pasadas. El enlace se abrió desde la cuenta conectada el 06/12/2026. Falta comprobar que la cátedra tenga acceso de lectura.
- Seleccionar la versión del producto y comprobar que el inventario y los manuales coincidan con esa revisión. La referencia bibliográfica `32e0ac5` corresponde al 15/11/2026. La selección de la revisión final queda abierta.
- Antes de la carga, armonizar las referencias a los entregables planificados del capítulo V con la revisión de alcance P-008. Al incorporar el capítulo, asignar a sus tablas la numeración acordada y actualizar el índice. Como comprobación opcional, repetir el inicio de la demo desde una descarga nueva de la revisión elegida y registrar fecha, commit, versiones de Windows y Python, comandos y resultado observado.

## Aprobación y carga

Carga autorizada el 06/12/2026. Se incorporó el capítulo entre XII.II y la conclusión y se verificaron sus encabezados y el contenido de ambas tablas. Quedan pendientes el enlace permanente a la revisión de entrega y la realización y carga de la prueba de instalación. OBS-02 continúa abierta.
