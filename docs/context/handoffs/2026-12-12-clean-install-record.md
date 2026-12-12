# 2026-12-12-clean-install-record

- **Fecha y estado:** 2026-12-12. Cambios de documentación listos en la rama; revisión y merge pendientes.
- **Objetivo:** registrar en la guía de puesta en marcha la instalación desde un clon nuevo y agregar al `README.md` las secciones de instalación, ejecución y pruebas.
- **Aceptación:** la guía ya no declara la instalación limpia como no ejecutada y los conteos de pruebas coinciden con `v1.0.0`; el `README.md` permite instalar y arrancar sin abrir otro documento.
- **Rama, base y commit:** `docs/clean-install-record`, creada desde `master` en `61d3db8` (`v1.0.0`).
- **Cambios propios:** `README.md`, `docs/context/puesta-en-marcha-desde-cero.md`, este handoff y el índice. Sin cambios de código.
- **Fuentes:** instalación del 2026-12-11 sobre un clon nuevo de `v1.0.0` con entorno virtual nuevo y Python 3.12.10, en la PC original.
- **Verificación (2026-12-12, Windows):** `pytest` en `audit-engine` `756 passed, 1 skipped`; `ruff check` sin observaciones; `ruff format --check` `60 files already formatted`; evaluaciones offline (ambas) con código 0; `pytest` en `local-api` `53 passed` (del 2026-12-11); `pytest` en `gui` `192 passed`; `ruff check` en `gui` sin observaciones.
- **Autorizaciones:** el autor pidió los cambios de documentación. Push, merge y cambio de etiqueta **no autorizados**.
- **Pendientes:** repetir la instalación en un equipo distinto; el valor `757 passed` para Linux es inferido; la CI no usa los archivos de bloqueo; decidir si la versión entregada pasa a una etiqueta nueva que incluya estos cambios.
- **Próximo paso:** revisión del autor y decisión sobre merge y etiqueta.
