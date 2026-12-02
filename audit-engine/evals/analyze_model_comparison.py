#!/usr/bin/env python3
"""
Analiza la evidencia que deja `run_model_comparison.py` y escribe
`summary.json` y `summary.md` en la carpeta de la comparación.

Sin red y sin credenciales: solo lee `raw/<modelo>/run-NNN/<normativa>.json`.

Qué mide, por modelo y por normativa:
  - Resultado: pasadas con script válido, válidas al primer intento,
    distribución de intentos y de estados.
  - Causas de rechazo: regla del validador y, cuando aplica, el atributo o
    nodo rechazado; cuántas pasadas afecta cada causa y si los reintentos
    reducen la cantidad de errores.
  - Calidad de la extracción: recall de controles esperados, controles
    esperados que se omiten y con qué frecuencia, precisión de endpoints,
    campos fuera del catálogo.
  - Consistencia consigo mismo: dispersión de la cantidad de controles y
    similitud de Jaccard, entre pares de pasadas, del conjunto de controles
    esperados cubiertos y del conjunto de endpoints citados.
  - Costo operativo: tokens, latencia y motivo de corte de cada llamada.

Uso:
    python evals/analyze_model_comparison.py evals/comparisons/<fecha>
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

_ATTRIBUTE = re.compile(r"attribute access '(\.[A-Za-z_]+)'")
_NAME = re.compile(r"name '([A-Za-z_]+)'")


def cause_of(error: dict) -> str:
    """Causa legible de un error del validador: regla más el detalle estable."""
    rule = str(error.get("rule_id", "unknown"))
    message = str(error.get("message", ""))
    attribute = _ATTRIBUTE.search(message)
    if attribute:
        return f"{rule}:{attribute.group(1)}"
    name = _NAME.search(message)
    if name and ":" not in rule:
        return f"{rule}:{name.group(1)}"
    return rule


def _stats(values: list[float]) -> dict:
    if not values:
        return {"n": 0}
    return {
        "n": len(values),
        "mean": round(statistics.fmean(values), 3),
        "stdev": round(statistics.pstdev(values), 3),
        "min": round(min(values), 3),
        "median": round(statistics.median(values), 3),
        "max": round(max(values), 3),
    }


def _mean_pairwise_jaccard(sets: list[frozenset]) -> float | None:
    if len(sets) < 2:
        return None
    scores = []
    for a, b in itertools.combinations(sets, 2):
        union = a | b
        scores.append(len(a & b) / len(union) if union else 1.0)
    return round(statistics.fmean(scores), 3)


def _rate(count: int, total: int) -> float:
    return round(count / total, 3) if total else 0.0


def summarize_policy(records: list[dict], prices: dict | None = None) -> dict:
    """Resumen de todas las pasadas de un modelo sobre una normativa."""
    total = len(records)
    metrics = [r["metrics"] for r in records if r.get("metrics")]
    statuses = Counter((r.get("metrics") or {}).get("status", "crash") for r in records)
    ok = [m for m in metrics if m["status"] == "ok"]

    runs_by_cause: Counter = Counter()
    errors_by_cause: Counter = Counter()
    errors_per_attempt: dict[int, list[int]] = defaultdict(list)
    first_attempt_causes: Counter = Counter()
    stop_reasons: Counter = Counter()
    call_latency: dict[str, list[float]] = defaultdict(list)
    transport_errors: Counter = Counter()

    prompt_tokens: list[float] = []
    cache_write: list[float] = []
    costs: list[float] = []

    for record in records:
        causes_this_run: set[str] = set()
        usage = {"input": 0, "output": 0, "cache_read": 0, "cache_write": 0}
        for event in record.get("events", []):
            kind = event.get("event")
            if kind == "generation_attempt_rejected":
                attempt = int(event.get("attempt") or 0)
                errors_per_attempt[attempt].append(int(event.get("error_count") or 0))
                for error in event.get("errors", []):
                    cause = cause_of(error)
                    errors_by_cause[cause] += 1
                    causes_this_run.add(cause)
                    if attempt == 1:
                        first_attempt_causes[cause] += 1
            elif kind == "llm_call":
                if event.get("error"):
                    transport_errors[str(event["error"])[:80]] += 1
                    continue
                usage["input"] += int(event.get("input_tokens") or 0)
                usage["output"] += int(event.get("output_tokens") or 0)
                usage["cache_read"] += int(event.get("cache_read_tokens") or 0)
                usage["cache_write"] += int(event.get("cache_write_tokens") or 0)
                stage = str(event.get("stage"))
                stop_reasons[f"{stage}:{event.get('stop_reason')}"] += 1
                if event.get("latency_ms") is not None:
                    call_latency[stage].append(float(event["latency_ms"]))
        for cause in causes_this_run:
            runs_by_cause[cause] += 1
        # `inputTokens` de Converse no incluye lo leido o escrito en cache:
        # el prompt real enviado es la suma de los tres.
        prompt_tokens.append(usage["input"] + usage["cache_read"] + usage["cache_write"])
        cache_write.append(usage["cache_write"])
        price = (prices or {}).get(record.get("model_id"))
        if price:
            costs.append(sum(usage[k] * price[k] for k in usage) / 1_000_000)
        error = (record.get("metrics") or {}).get("error") or record.get("crash")
        if error:
            transport_errors[str(error)[:80]] += 1

    missed: Counter = Counter()
    for m in metrics:
        missed.update(m.get("expected_missed", []))
    unknown_fields: Counter = Counter()
    for m in metrics:
        unknown_fields.update(m.get("unknown_fields", []))

    covered_sets = [frozenset(m.get("expected_matched", [])) for m in metrics]
    endpoint_sets = [
        frozenset(e for c in m.get("produced_checks", []) for e in (c.get("endpoints") or []))
        for m in metrics
    ]
    endpoint_usage: Counter = Counter()
    for endpoints in endpoint_sets:
        endpoint_usage.update(endpoints)

    return {
        "runs": total,
        "statuses": dict(statuses),
        "valid_script_rate": _rate(len(ok), total),
        "first_attempt_pass_rate": _rate(sum(1 for m in metrics if m["first_attempt_pass"]), total),
        "attempts_used": dict(sorted(Counter(m["attempts_used"] for m in metrics).items())),
        "checks_count": _stats([m["checks_count"] for m in metrics]),
        "checks_in_range_rate": _rate(sum(1 for m in metrics if m["checks_in_range"]), total),
        "check_recall": _stats([m["check_recall"] for m in metrics]),
        "expected_missed_runs": dict(missed.most_common()),
        "endpoint_precision": _stats([m["endpoint_precision"] for m in metrics]),
        "remediation_coverage": _stats([m["remediation_coverage"] for m in metrics]),
        "unknown_field_runs": sum(1 for m in metrics if m.get("unknown_fields")),
        "unknown_fields": dict(unknown_fields.most_common()),
        "self_consistency": {
            "covered_controls_jaccard": _mean_pairwise_jaccard(covered_sets),
            "endpoints_jaccard": _mean_pairwise_jaccard(endpoint_sets),
            "distinct_covered_sets": len(set(covered_sets)),
            "distinct_endpoint_sets": len(set(endpoint_sets)),
            "endpoint_usage_runs": dict(endpoint_usage.most_common()),
        },
        "rejections": {
            "runs_with_any_rejection": sum(
                1
                for r in records
                if any(e.get("event") == "generation_attempt_rejected" for e in r["events"])
            ),
            "runs_by_cause": dict(runs_by_cause.most_common()),
            "errors_by_cause": dict(errors_by_cause.most_common()),
            "first_attempt_errors_by_cause": dict(first_attempt_causes.most_common()),
            "mean_errors_per_attempt": {
                str(k): round(statistics.fmean(v), 2) for k, v in sorted(errors_per_attempt.items())
            },
            "rejected_attempts": {str(k): len(v) for k, v in sorted(errors_per_attempt.items())},
        },
        "input_tokens": _stats([m["input_tokens"] for m in metrics]),
        "output_tokens": _stats([m["output_tokens"] for m in metrics]),
        "cache_read_tokens": _stats([m["cache_read_tokens"] for m in metrics]),
        "cache_write_tokens": _stats(cache_write),
        "prompt_tokens_including_cache": _stats(prompt_tokens),
        "cost_usd": {**_stats(costs), "total": round(sum(costs), 4)} if costs else None,
        "cost_usd_per_valid_script": round(sum(costs) / len(ok), 4) if costs and ok else None,
        "latency_ms": _stats([m["latency_ms"] for m in metrics]),
        "call_latency_ms": {k: _stats(v) for k, v in sorted(call_latency.items())},
        "stop_reasons": dict(stop_reasons.most_common()),
        "transport_errors": dict(transport_errors.most_common()),
    }


def load(raw: Path) -> dict[str, dict[str, list[dict]]]:
    data: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for path in sorted(raw.glob("*/run-*/*.json")):
        record = json.loads(path.read_text(encoding="utf-8"))
        data[path.parent.parent.name][record["policy"]].append(record)
    return data


def _merge_counts(per_policy: dict[str, dict], *keys: str) -> Counter:
    merged: Counter = Counter()
    for summary in per_policy.values():
        node = summary
        for key in keys:
            node = node[key]
        merged.update(node)
    return merged


def overall(per_policy: dict[str, dict], records: list[dict], prices: dict | None = None) -> dict:
    """Agregado del modelo: una «pasada» es una normativa en una ejecución."""
    block = summarize_policy(records, prices)
    by_run: dict[int, list[dict]] = defaultdict(list)
    for record in records:
        by_run[int(record["run"])].append(record)
    complete = [
        all((r.get("metrics") or {}).get("status") == "ok" for r in group)
        for group in by_run.values()
        if len(group) == len(per_policy)
    ]
    block["executions"] = len(by_run)
    block["executions_all_policies_valid"] = sum(complete)
    block["executions_all_policies_valid_rate"] = _rate(sum(complete), len(complete))
    # Entre normativas distintas la similitud no tiene sentido: se promedia.
    for key in ("covered_controls_jaccard", "endpoints_jaccard"):
        values = [
            s["self_consistency"][key]
            for s in per_policy.values()
            if s["self_consistency"][key] is not None
        ]
        block["self_consistency"][key] = round(statistics.fmean(values), 3) if values else None
    for key in ("distinct_covered_sets", "distinct_endpoint_sets", "endpoint_usage_runs"):
        block["self_consistency"].pop(key, None)
    return block


def _pct(value: float) -> str:
    return f"{value * 100:.0f} %"


def _top(counts: dict, limit: int = 6) -> str:
    items = list(counts.items())[:limit]
    return ", ".join(f"`{k}` ({v})" for k, v in items) if items else "ninguna"


def render_markdown(summary: dict) -> str:
    models = list(summary["models"])
    lines = ["# Comparación de modelos: resumen calculado", ""]
    lines.append(
        "Generado por `evals/analyze_model_comparison.py` a partir de `raw/`. "
        "Una pasada es una normativa en una ejecución."
    )
    lines += ["", "## Agregado por modelo", ""]
    rows = [
        ("Pasadas", lambda o: str(o["runs"])),
        ("Con script válido", lambda o: _pct(o["valid_script_rate"])),
        ("Válido al primer intento", lambda o: _pct(o["first_attempt_pass_rate"])),
        (
            "Ejecuciones con las 3 normativas válidas",
            lambda o: f"{o['executions_all_policies_valid']} de {o['executions']}",
        ),
        (
            "Recall de controles (media ± desvío)",
            lambda o: f"{o['check_recall']['mean']} ± {o['check_recall']['stdev']}",
        ),
        ("Recall mínimo", lambda o: str(o["check_recall"]["min"])),
        (
            "Precisión de endpoints (media ± desvío)",
            lambda o: f"{o['endpoint_precision']['mean']} ± {o['endpoint_precision']['stdev']}",
        ),
        ("Pasadas con campos fuera del catálogo", lambda o: str(o["unknown_field_runs"])),
        (
            "Consistencia: controles cubiertos (Jaccard)",
            lambda o: str(o["self_consistency"]["covered_controls_jaccard"]),
        ),
        (
            "Consistencia: endpoints citados (Jaccard)",
            lambda o: str(o["self_consistency"]["endpoints_jaccard"]),
        ),
        (
            "Tokens de entrada sin cache por pasada (media)",
            lambda o: str(o["input_tokens"]["mean"]),
        ),
        (
            "Tokens de prompt por pasada, con cache (media)",
            lambda o: str(o["prompt_tokens_including_cache"]["mean"]),
        ),
        (
            "Costo por pasada, USD (media)",
            lambda o: f"{o['cost_usd']['mean']:.4f}" if o["cost_usd"] else "s/d",
        ),
        (
            "Costo total del lote, USD",
            lambda o: f"{o['cost_usd']['total']:.2f}" if o["cost_usd"] else "s/d",
        ),
        (
            "Costo por script valido, USD",
            lambda o: str(o["cost_usd_per_valid_script"]),
        ),
        ("Tokens de salida por pasada (media)", lambda o: str(o["output_tokens"]["mean"])),
        (
            "Latencia de modelo por pasada, s (media)",
            lambda o: f"{o['latency_ms']['mean'] / 1000:.1f}",
        ),
        (
            "Pasadas con algún rechazo del validador",
            lambda o: str(o["rejections"]["runs_with_any_rejection"]),
        ),
    ]
    lines.append("| Métrica | " + " | ".join(models) + " |")
    lines.append("|---|" + "---|" * len(models))
    for label, getter in rows:
        cells = [getter(summary["models"][m]["overall"]) for m in models]
        lines.append(f"| {label} | " + " | ".join(cells) + " |")

    lines += ["", "## Causas de rechazo del validador (pasadas afectadas)", ""]
    for model in models:
        rejections = summary["models"][model]["overall"]["rejections"]
        lines.append(f"- **{model}**: {_top(rejections['runs_by_cause'], 10)}")
        lines.append(
            f"  - Errores medios por intento rechazado: {rejections['mean_errors_per_attempt']}; "
            f"intentos rechazados: {rejections['rejected_attempts']}"
        )

    lines += ["", "## Por normativa", ""]
    policies = sorted({p for m in models for p in summary["models"][m]["per_policy"]})
    for policy in policies:
        lines += [f"### {policy}", ""]
        lines.append(
            "| Modelo | Válido | 1.er intento | Controles (media ± desvío) | Recall | "
            "Prec. endpoints | Jaccard controles | Jaccard endpoints | Omitidos más frecuentes |"
        )
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for model in models:
            s = summary["models"][model]["per_policy"].get(policy)
            if not s:
                continue
            lines.append(
                f"| {model} | {_pct(s['valid_script_rate'])} | "
                f"{_pct(s['first_attempt_pass_rate'])} | "
                f"{s['checks_count']['mean']} ± {s['checks_count']['stdev']} | "
                f"{s['check_recall']['mean']} | {s['endpoint_precision']['mean']} | "
                f"{s['self_consistency']['covered_controls_jaccard']} | "
                f"{s['self_consistency']['endpoints_jaccard']} | "
                f"{_top(s['expected_missed_runs'], 4)} |"
            )
        lines.append("")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("comparison_dir", type=Path)
    args = parser.parse_args(argv)

    data = load(args.comparison_dir / "raw")
    if not data:
        print("no evidence found", file=sys.stderr)
        return 1
    prices_file = args.comparison_dir / "prices.json"
    prices = (
        json.loads(prices_file.read_text(encoding="utf-8"))["models"]
        if prices_file.exists()
        else None
    )
    summary: dict = {"models": {}}
    for model, policies in sorted(data.items()):
        per_policy = {
            name: summarize_policy(records, prices) for name, records in sorted(policies.items())
        }
        everything = [r for records in policies.values() for r in records]
        summary["models"][model] = {
            "model_ids": sorted({r["model_id"] for r in everything}),
            "overall": overall(per_policy, everything, prices),
            "per_policy": per_policy,
        }
    (args.comparison_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    markdown = render_markdown(summary)
    (args.comparison_dir / "summary.md").write_text(markdown, encoding="utf-8")
    print(markdown)
    return 0


if __name__ == "__main__":
    sys.exit(main())
