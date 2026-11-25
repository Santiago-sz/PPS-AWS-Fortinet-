# E-002 · Primera prueba en entorno real

Fecha del hecho: 21 de noviembre de 2026. Consulta documental: 25 de noviembre
de 2026. Utilizada en [P-006 v1](../propuestas/P-006-primera-prueba-real.md).

Fuente: [registro de evidencia de la primera prueba real](https://docs.google.com/document/d/1dCIBluIqedBGjXoJwVCUTvVG4CnC7lfM/edit).
El conector identifica el archivo como Word y devuelve su contenido legible.
La fecha de modificación informada es 22 de noviembre de 2026.

## Afirmaciones respaldadas por el registro

- Normativa utilizada: Decisión Administrativa 641/2021, Anexo I.
- Generación en AWS con Bedrock, Claude Sonnet 4.6 y base de conocimientos.
- Ejecución local en Windows con acceso por FortiClient a un FortiGate productivo.
- Perfil super_admin_readonly, operaciones GET y ausencia de cambios al equipo.
- Corrida 9c1fa81e1a154d1fa510274997381280, estado completed, 12 controles
  previstos y con resultado, 8 aprobados y 4 fallidos.
- Reporte local importado en la API y visualizado en la aplicación.
- Datos vacíos, campos ausentes, criterio de NTP, cobertura antivirus/IPS y
  remediación de contraseñas identificados como observaciones pendientes.
- Sin publicación del reporte en S3 ni aviso SNS durante la ejecución local;
  respaldo de tiempo por señal inactivo en Windows.

## Tipo y límites

Es evidencia documental aportada por el autor, consultada mediante Google Drive.
No constituye una repetición independiente, una inspección del entorno actual
ni una auditoría exhaustiva de los hallazgos. La selección de figuras se basa en
las leyendas; queda pendiente su inspección visual y la revisión renderizada.

No se dispone en esta fuente del commit exacto del prototipo, la versión de
FortiOS ni todos los hashes de entrada y artefactos. El script local que describe
el registro no está en audit-engine/scripts/ del checkout inspeccionado. Su
disponibilidad debe comprobarse en la revisión utilizada para la prueba.

El porcentaje 66,7 % corresponde a la salida original. No se utiliza para
afirmar cumplimiento validado ni se recalculan estados. La cobertura de 12/12
se refiere al manifiesto, no a todos los requisitos de la normativa.

## Uso en el informe

P-006 actualiza el resumen, III, apartados de VI, IX, X, XI, la conclusión y
el anexo G. Las referencias al modelo y al entorno se presentan con la fecha
de la corrida; no se convierten en afirmaciones sobre el despliegue vigente.
