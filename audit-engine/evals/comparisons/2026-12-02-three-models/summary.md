# Comparación de modelos: resumen calculado

Generado por `evals/analyze_model_comparison.py` a partir de `raw/`. Una pasada es una normativa en una ejecución.

## Agregado por modelo

| Métrica | deepseek-v3.2 | mistral-large-3 | sonnet-4.6 |
|---|---|---|---|
| Pasadas | 150 | 150 | 150 |
| Con script válido | 31 % | 22 % | 100 % |
| Válido al primer intento | 4 % | 4 % | 89 % |
| Ejecuciones con las 3 normativas válidas | 1 de 50 | 1 de 50 | 50 de 50 |
| Recall de controles (media ± desvío) | 0.872 ± 0.151 | 0.948 ± 0.1 | 0.953 ± 0.069 |
| Recall mínimo | 0.0 | 0.0 | 0.75 |
| Precisión de endpoints (media ± desvío) | 0.893 ± 0.165 | 0.936 ± 0.118 | 0.996 ± 0.019 |
| Pasadas con campos fuera del catálogo | 11 | 10 | 1 |
| Consistencia: controles cubiertos (Jaccard) | 0.896 | 0.978 | 0.989 |
| Consistencia: endpoints citados (Jaccard) | 0.859 | 0.957 | 0.985 |
| Tokens de entrada sin cache por pasada (media) | 40116.947 | 38919.34 | 3445.233 |
| Tokens de prompt por pasada, con cache (media) | 40116.947 | 38919.34 | 20191.473 |
| Costo por pasada, USD (media) | 0.0380 | 0.0300 | 0.1120 |
| Costo total del lote, USD | 5.74 | 4.55 | 16.74 |
| Costo por script valido, USD | 0.1247 | 0.1379 | 0.1116 |
| Tokens de salida por pasada (media) | 7227.727 | 7257.647 | 5697.947 |
| Latencia de modelo por pasada, s (media) | 200.9 | 65.9 | 30.4 |
| Pasadas con algún rechazo del validador | 143 | 144 | 17 |

## Causas de rechazo del validador (pasadas afectadas)

- **deepseek-v3.2**: `max_nesting_exceeded` (108), `attribute_not_allowlisted:.join` (78), `attribute_not_allowlisted:.startswith` (43), `attribute_not_allowlisted:.append` (33), `check_id_not_literal` (33), `denied_node:Try` (28), `attribute_not_allowlisted:.get` (21), `attribute_not_allowlisted:.isdigit` (19), `attribute_not_allowlisted:.split` (16), `endpoint_arg_not_literal` (9)
  - Errores medios por intento rechazado: {'1': 9.76, '2': 6.2, '3': 5.29}; intentos rechazados: {'1': 143, '2': 126, '3': 103}
- **mistral-large-3**: `attribute_not_allowlisted:.join` (107), `max_nesting_exceeded` (102), `attribute_not_allowlisted:.get` (71), `attribute_not_allowlisted:.append` (53), `attribute_not_allowlisted:.startswith` (49), `attribute_not_allowlisted:.split` (30), `check_id_unknown` (23), `denied_node:Try` (13), `syntax_error` (8), `attribute_not_allowlisted:.isdigit` (8)
  - Errores medios por intento rechazado: {'1': 10.72, '2': 7.15, '3': 6.4}; intentos rechazados: {'1': 143, '2': 130, '3': 117}
- **sonnet-4.6**: `attribute_not_allowlisted:.join` (14), `syntax_error` (2), `max_nesting_exceeded` (1)
  - Errores medios por intento rechazado: {'1': 1.82}; intentos rechazados: {'1': 17}

## Por normativa

### politica-acceso-administrativo

| Modelo | Válido | 1.er intento | Controles (media ± desvío) | Recall | Prec. endpoints | Jaccard controles | Jaccard endpoints | Omitidos más frecuentes |
|---|---|---|---|---|---|---|---|---|
| deepseek-v3.2 | 20 % | 6 % | 5.94 ± 1.139 | 0.932 | 0.733 | 0.894 | 0.839 | `https-only-management` (14), `admin-idle-timeout` (3) |
| mistral-large-3 | 30 % | 6 % | 4.76 ± 1.464 | 1.0 | 0.828 | 1.0 | 0.938 | ninguna |
| sonnet-4.6 | 100 % | 92 % | 6.74 ± 0.559 | 0.996 | 0.989 | 0.992 | 0.954 | `https-only-management` (1) |

### politica-contrasenas

| Modelo | Válido | 1.er intento | Controles (media ± desvío) | Recall | Prec. endpoints | Jaccard controles | Jaccard endpoints | Omitidos más frecuentes |
|---|---|---|---|---|---|---|---|---|
| deepseek-v3.2 | 46 % | 6 % | 8.68 ± 1.224 | 0.963 | 0.992 | 0.931 | 0.948 | `admin-force-password-change` (7), `local-user-two-factor` (4), `sslvpn-idle-timeout` (2), `password-min-length` (1) |
| mistral-large-3 | 22 % | 4 % | 9.44 ± 1.745 | 0.973 | 0.98 | 0.946 | 0.96 | `admin-force-password-change` (4), `password-min-length` (1), `password-complexity` (1), `password-reuse-history` (1) |
| sonnet-4.6 | 100 % | 96 % | 9.2 ± 0.4 | 1.0 | 1.0 | 1.0 | 1.0 | ninguna |

### politica-registro-y-ntp

| Modelo | Válido | 1.er intento | Controles (media ± desvío) | Recall | Prec. endpoints | Jaccard controles | Jaccard endpoints | Omitidos más frecuentes |
|---|---|---|---|---|---|---|---|---|
| deepseek-v3.2 | 26 % | 0 % | 5.66 ± 1.07 | 0.723 | 0.952 | 0.862 | 0.79 | `implicit-deny-logging` (50), `log-transport-encrypted` (44), `centralized-logging` (5), `firewall-policy-logtraffic-all` (5) |
| mistral-large-3 | 14 % | 2 % | 5.82 ± 0.59 | 0.87 | 1.0 | 0.989 | 0.974 | `implicit-deny-logging` (50), `log-transport-encrypted` (2) |
| sonnet-4.6 | 100 % | 78 % | 8.2 ± 0.872 | 0.863 | 1.0 | 0.974 | 1.0 | `implicit-deny-logging` (50), `log-transport-encrypted` (5) |

