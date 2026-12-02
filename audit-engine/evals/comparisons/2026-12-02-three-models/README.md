# Comparación de tres modelos en la generación de guiones de auditoría

- Fecha: 2026-12-02. Cuenta de PostureGuard, Amazon Bedrock, `us-east-1`.
- Modelos: Claude Sonnet 4.6 (`us.anthropic.claude-sonnet-4-6`), DeepSeek V3.2
  (`deepseek.v3.2`) y Mistral Large 3 (`mistral.mistral-large-3-675b-instruct`).
- Tamaño: 50 ejecuciones por modelo sobre las 3 normativas de evaluación, es
  decir 150 pasadas por modelo y 450 en total. Una **pasada** es una normativa
  en una ejecución.
- Qué se ejercita: la etapa de generación completa (extracción de controles y
  escritura del guion, con hasta 3 intentos y validador). No interviene el
  FortiGate ni la base de conocimientos.

## Resultado en una línea

Los tres modelos leen la normativa con una calidad parecida, pero solo Sonnet
4.6 escribe guiones que el validador acepta: 150 de 150, contra 46 de 150 de
DeepSeek V3.2 y 33 de 150 de Mistral Large 3.

## Cuadro comparativo

| Aspecto | Sonnet 4.6 | DeepSeek V3.2 | Mistral Large 3 |
|---|---|---|---|
| Pasadas con guion válido | 150 de 150 (100 %) | 46 de 150 (31 %) | 33 de 150 (22 %) |
| Guion válido al primer intento | 133 de 150 (89 %) | 6 de 150 (4 %) | 6 de 150 (4 %) |
| Ejecuciones con las 3 normativas válidas | 50 de 50 | 1 de 50 | 1 de 50 |
| Recuperación tras un primer rechazo | 17 de 17 | 40 de 143 (28 %) | 27 de 143 (19 %) |
| Recall de controles (media ± desvío) | 0,953 ± 0,069 | 0,872 ± 0,151 | 0,948 ± 0,100 |
| Precisión de endpoints (media ± desvío) | 0,996 ± 0,019 | 0,893 ± 0,165 | 0,936 ± 0,118 |
| Guiones válidos con campos fuera del catálogo | 1 de 150 | 11 de 46 | 10 de 33 |
| Respuesta de extracción ilegible (JSON inválido) | 0 | 1 | 1 |
| Consistencia de controles cubiertos (Jaccard) | 0,989 | 0,896 | 0,978 |
| Consistencia de endpoints citados (Jaccard) | 0,985 | 0,859 | 0,957 |
| Tiempo de modelo por pasada (media) | 30 s | 201 s | 66 s |
| Tokens de prompt por pasada, con caché | 20.191 | 40.117 | 38.919 |
| Costo por pasada | USD 0,112 | USD 0,038 | USD 0,030 |
| Costo por guion válido | USD 0,112 | USD 0,125 | USD 0,138 |
| Costo del lote de 150 pasadas | USD 16,74 | USD 5,74 | USD 4,55 |

El detalle por normativa está en [`summary.md`](summary.md) y todos los números
en [`summary.json`](summary.json).

## Por qué falla cada uno

El validador es una lista de construcciones permitidas. El prompt de generación
enumera de forma explícita lo que está prohibido (métodos como `.join()`,
`.append()`, `.startswith()`, la sentencia `try` y el anidamiento profundo) y
da la forma equivalente permitida. Los rechazos son, por lo tanto,
incumplimientos de instrucciones escritas, no reglas que el modelo desconociera.

| Causa de rechazo (pasadas afectadas de 150) | Sonnet 4.6 | DeepSeek V3.2 | Mistral Large 3 |
|---|---|---|---|
| Anidamiento mayor al permitido | 1 | 108 | 102 |
| Método `.join()` | 14 | 78 | 107 |
| Método `.startswith()` | 0 | 43 | 49 |
| Método `.append()` | 0 | 33 | 53 |
| Método `.get()` sobre datos | 0 | 21 | 71 |
| Sentencia `try` | 0 | 28 | 13 |
| Método `.split()` | 0 | 16 | 30 |
| `check_id` no literal o desconocido | 0 | 33 | 23 |
| Error de sintaxis | 2 | 0 | 8 |
| Pasadas con algún rechazo | 17 | 143 | 144 |

**Sonnet 4.6.** Falla poco y de una sola manera: en 14 pasadas usó `.join()`.
Con el mensaje del validador lo corrige siempre en el segundo intento.

**DeepSeek V3.2.** Escribe Python idiomático y lo mantiene aunque el prompt lo
prohíba. Su fallo dominante es el anidamiento, que además es el más
persistente: de 83 pasadas que lo tenían en el primer intento y llegaron al
tercero, 68 lo seguían teniendo. Los reintentos bajan la cantidad de errores
(9,8 → 6,2 → 5,3 por intento) pero rara vez llegan a cero. Es también el que
peor extrae controles (omite `https-only-management` en 14 de 50 pasadas y
`log-transport-encrypted` en 44 de 50) y el más lento.

**Mistral Large 3.** Mismo patrón, con más uso de métodos (`.join()`, `.get()`,
`.append()`). Corrige bien `.append()` (36 → 5) pero no el anidamiento ni
`.join()`. Tiene un fallo propio: al reescribir pierde o inventa
identificadores de control (`check_id_unknown` sube de 2 pasadas en el primer
intento a 16 en el tercero), es decir que la corrección introduce errores
nuevos. Lee la normativa casi tan bien como Sonnet.

## Preguntas y respuestas

**¿Cuál es mejor para este sistema?** Sonnet 4.6. Es el único que entrega un
guion utilizable en todas las pasadas, el más rápido y el más estable.

**¿Los modelos más baratos salen más baratos?** Por pasada sí (entre 3 y 4
veces menos). Por guion válido no: USD 0,112 con Sonnet, 0,125 con DeepSeek y
0,138 con Mistral, porque la mayoría de sus pasadas se paga y no produce nada.

**¿La diferencia está en entender la normativa o en escribir el código?** En
escribir el código. El recall de Mistral (0,948) es prácticamente el de Sonnet
(0,953). El de DeepSeek es menor (0,872). La brecha grande aparece en el guion:
4 % de aprobación al primer intento contra 89 %.

**¿Por qué Sonnet hace mejores inferencias?** Lo que los datos muestran es que
respeta restricciones negativas dentro de un prompt largo (unos 40.000
caracteres entre reglas y catálogo de campos) y que usa el mensaje de error
para corregir: recupera 17 de 17 rechazos. Los otros dos vuelven a la forma
habitual de Python aun con la prohibición escrita y el error a la vista. La
causa interna de esa diferencia no se midió; es una interpretación compatible
con los datos, no un resultado.

**¿Los reintentos sirven?** Con Sonnet, siempre. Con los otros, poco: recuperan
el 28 % (DeepSeek) y el 19 % (Mistral) de los rechazos. Como los errores bajan
despacio y los de anidamiento persisten, subir el tope de intentos daría una
mejora chica a un costo alto.

**¿Qué tan parecido es cada modelo a sí mismo entre pasadas?** Sonnet casi no
cambia: la cantidad de controles varía ±0,4 a ±0,9 según la normativa y cubre
el mismo conjunto de controles (0,989). Mistral es estable en lo que cubre
(0,978) pero varía más en cuántos controles produce (hasta ±1,7). DeepSeek es
el más variable en todo (0,896 en controles y 0,859 en endpoints).

**¿Alguno inventa campos de FortiOS?** Sí, y la diferencia es grande: 1 de 150
guiones válidos de Sonnet lee un campo que no está en el catálogo, contra 11 de
46 de DeepSeek y 10 de 33 de Mistral. Ejemplos: `admin-lockout-duration`,
`force-password-change`, `passwd-time`. El toolkit dejaría esos controles en
`indeterminate`; no dan un veredicto falso, pero el control no se evalúa.

**¿Hubo respuestas cortadas por límite de tokens?** No. Las 1.492 llamadas
terminaron con `end_turn`. Los fallos no se deben a truncamiento.

**¿Hubo errores del servicio?** No hubo errores de Bedrock ni de cuota. Hubo
dos respuestas de extracción que no eran JSON válido (una de DeepSeek y una de
Mistral).

**¿Hay algo que fallen los tres?** Sí. El control `implicit-deny-logging` de la
normativa de registro no lo cubre ninguno en ninguna de las 150 pasadas. La
cláusula 3.1 de la normativa no menciona la denegación implícita, que es la
palabra que exige el criterio esperado: es un defecto del criterio de
evaluación, no de los modelos, y baja el recall de los tres por igual en esa
normativa.

**¿Cuál es más rápido?** Sonnet (30 s por pasada), después Mistral (66 s) y
DeepSeek (201 s). Por llamada, Sonnet y Mistral tardan parecido en la
extracción (unos 16 s); DeepSeek tarda 57 s. La diferencia por pasada se agranda
por los reintentos.

## Límites de esta comparación

- **Los prompts se desarrollaron y ajustaron con Claude.** La comparación mide
  qué modelo funciona mejor con este sistema tal como está, no cuál es mejor en
  general. Un prompt ajustado para DeepSeek o Mistral podría mejorar sus
  números; no se probó.
- **Sonnet usa caché de prompts y los otros dos no**, porque Bedrock no lo
  ofrece para ellos. Afecta el costo y algo la latencia, no la calidad.
- **Temperatura por defecto de cada modelo**: el sistema no la fija. Parte de la
  variabilidad entre pasadas viene de ahí y los valores por defecto pueden
  diferir entre proveedores.
- **Tres normativas sintéticas y cortas.** Con una normativa real y larga el
  resultado puede cambiar; no se midió.
- **El recall se calcula por palabras clave**, con el defecto señalado en
  `implicit-deny-logging`.
- **No se ejecutó ningún guion contra un FortiGate.** Un guion válido puede
  tener errores de lógica que esta comparación no detecta.
- Los precios son los de lista del 2026-12-02 ([`prices.json`](prices.json)).
- Antes del lote se corrigió un defecto que impedía usar modelos distintos de
  Claude: el pedido incluía un punto de caché que Bedrock rechaza para ellos
  (commit `18e059b`).

## Evidencia y cómo reproducir

| Ruta | Contenido |
|---|---|
| `raw/<modelo>/run-NNN/<normativa>.json` | Una pasada: métricas, eventos (incluida la regla que rechazó cada intento) y la respuesta del modelo en cada llamada |
| `logs/` | Salida de cada proceso del lote |
| `summary.json`, `summary.md` | Cálculo de `evals/analyze_model_comparison.py` |
| `prices.json` | Precios usados y su fuente |

```bash
# Desde audit-engine/, con credenciales de la cuenta de PostureGuard.
# Contacta Amazon Bedrock y genera costo; es reanudable.
../.venv/Scripts/python.exe evals/run_model_comparison.py --model-id deepseek.v3.2 \
  --label deepseek-v3.2 --runs 50 --out evals/comparisons/<fecha>/raw

# Sin red: recalcula el resumen a partir de raw/.
../.venv/Scripts/python.exe evals/analyze_model_comparison.py evals/comparisons/<fecha>
```

La pasada 1 de Mistral Large 3 es la prueba piloto del guion de comparación;
se hizo con el mismo código y la misma configuración que el resto.
