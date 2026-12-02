#!/usr/bin/env python3
"""
Comparación de modelos: repite la suite `generation` en vivo N veces con un
mismo modelo y guarda la evidencia completa de cada pasada.

Reutiliza `run_evals.run_policy` sin modificarlo: mismo chunker, mismos
prompts, mismo validador y mismas métricas que las evaluaciones del
proyecto. Lo único que agrega es la repetición y el guardado de evidencia.

Por cada pasada y normativa escribe
`<out>/<label>/run-NNN/<normativa>.json` con:
  - `metrics`: las métricas de `run_policy`.
  - `events`: los eventos de observabilidad de la pasada (`llm_call`,
    `generation_attempt_rejected` con la regla del validador que rechazó cada
    intento, `generation_result`, `field_catalog_check`).
  - `responses`: las respuestas del modelo tal como llegaron (salida de map y
    de cada intento de reduce).

Es reanudable: una pasada cuya evidencia ya existe se omite. Para repartir el
trabajo en varios procesos se usan rangos disjuntos con `--start`/`--runs`.

Uso (credenciales AWS en el entorno; contacta Amazon Bedrock y genera costo):
    python evals/run_model_comparison.py --model-id deepseek.v3.2 \\
        --label deepseek-v3.2 --runs 50 --out evals/comparisons/<fecha>/raw
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import run_evals

import bedrock_client


def _parse_events(captured: str) -> list[dict]:
    """Eventos JSON de observabilidad; se descartan las métricas EMF."""
    events: list[dict] = []
    for line in captured.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(item, dict) and "event" in item:
            events.append(item)
    return events


def run_once(name: str, max_attempts: int) -> dict:
    """Una normativa, una pasada. Nunca propaga: el error queda en la evidencia."""
    captured = io.StringIO()
    started = datetime.now(UTC).isoformat(timespec="seconds")
    try:
        with contextlib.redirect_stderr(captured):
            metrics, transport = run_evals.run_policy(name, "live", max_attempts, True)
        responses = transport.as_recording()
        crash = None
    except Exception as e:  # noqa: BLE001 - la evidencia debe registrar cualquier fallo
        metrics, responses = None, []
        crash = f"{type(e).__name__}: {e}"
    return {
        "policy": name,
        "started_at": started,
        "finished_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "model_id": bedrock_client.resolve_model_id(),
        "max_attempts": max_attempts,
        "crash": crash,
        "metrics": metrics,
        "events": _parse_events(captured.getvalue()),
        "responses": responses,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--model-id", required=True)
    parser.add_argument("--label", required=True, help="nombre de carpeta del modelo")
    parser.add_argument("--runs", type=int, default=50)
    parser.add_argument("--start", type=int, default=1, help="número de la primera pasada")
    parser.add_argument("--max-attempts", type=int, default=3)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)

    os.environ[bedrock_client.MODEL_ID_ENV] = args.model_id
    names = sorted(p.stem for p in run_evals.POLICIES_DIR.glob("*.md"))
    base = args.out / args.label

    for run in range(args.start, args.start + args.runs):
        run_dir = base / f"run-{run:03d}"
        run_dir.mkdir(parents=True, exist_ok=True)
        for name in names:
            target = run_dir / f"{name}.json"
            if target.exists():
                continue
            began = time.perf_counter()
            evidence = run_once(name, args.max_attempts)
            evidence["run"] = run
            tmp = target.with_suffix(".json.tmp")
            tmp.write_text(json.dumps(evidence, ensure_ascii=False, indent=2), encoding="utf-8")
            tmp.replace(target)
            status = (evidence["metrics"] or {}).get("status", "crash")
            print(
                f"{args.label} run {run:03d} {name}: {status} ({time.perf_counter() - began:.0f}s)",
                flush=True,
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
