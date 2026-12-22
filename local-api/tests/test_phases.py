"""Fases del panel: solo se confirma lo que prueba un artefacto o el reporte."""

import json

import pytest
from test_api import pair, upload_and_analyze
from test_bridge import bridge, put_json  # noqa: F401  (fixture)

MANIFEST_PHASES = ["extrayendo", "generando controles", "validando"]
ALL_PHASES = [*MANIFEST_PHASES, "recopilando evidencia", "elaborando reporte"]


def phases(audit):
    """Fases intermedias en el orden en que las entrega la API."""
    return [e["phase"] for e in audit["events"] if e["phase"] not in {"recibido", "finalizado"}]


def outcome(document, status, reason, with_manifest):
    manifest, report = pair(document)
    report["status"] = status
    if reason:
        report.update(failure_reason=reason, findings=[])
    if not with_manifest:
        manifest = {k: manifest[k] for k in ("run_id", "policy_key", "policy_sha256")}
        manifest["checks"] = []
    return manifest, report


@pytest.mark.parametrize(
    "status,reason,with_manifest,expected",
    [
        ("completed", None, True, ALL_PHASES),
        ("truncated", "max_fgt_calls", True, ALL_PHASES),
        ("could_not_audit", "extraction_error:no_text_layer", False, ["extrayendo"]),
        ("could_not_audit", "ClaudeCallError:timeout", False, MANIFEST_PHASES[:2]),
        ("could_not_audit", "MapResponseParseError:x", False, MANIFEST_PHASES[:2]),
        ("could_not_audit", "MapCallBudgetExceededError:x", False, MANIFEST_PHASES[:2]),
        ("could_not_audit", "generation_failed", False, MANIFEST_PHASES[:2]),
        ("could_not_audit", "no_verifiable_controls", False, MANIFEST_PHASES[:2]),
        ("could_not_audit", "integrity_check_failed", True, MANIFEST_PHASES),
        ("could_not_audit", "revalidation_failed:R1", True, MANIFEST_PHASES),
        ("could_not_audit", "preparation_error:ClientError", True, MANIFEST_PHASES),
        ("could_not_audit", "execution_error:NameError:x", True, MANIFEST_PHASES),
        ("could_not_audit", "motivo_desconocido", False, []),
    ],
)
def test_finish_records_only_proven_phases(
    service, document, status, reason, with_manifest, expected
):
    created, _ = upload_and_analyze(service, document)
    aid = created["audit_id"]
    service.finish(aid, *outcome(document, status, reason, with_manifest))
    audit = service.audit(aid)
    assert phases(audit) == expected
    assert audit["events"][-1]["phase"] == "finalizado" == audit["phase"]
    # Lo confirmado queda persistido, no solo derivado al leer.
    with service.db() as db:
        assert phases(json.loads(db.execute("SELECT data FROM audits").fetchone()[0])) == expected


@pytest.mark.parametrize(
    "status,reason,with_manifest,expected",
    [
        ("completed", None, True, ALL_PHASES),
        ("could_not_audit", "generation_failed", False, MANIFEST_PHASES[:2]),
    ],
)
def test_old_finished_audits_are_completed_on_read_without_writing(
    service, document, status, reason, with_manifest, expected
):
    created, _ = upload_and_analyze(service, document)
    aid = created["audit_id"]
    service.finish(aid, *outcome(document, status, reason, with_manifest))
    with service.db() as db:
        old = json.loads(db.execute("SELECT data FROM audits").fetchone()[0])
        old["events"] = [e for e in old["events"] if e["phase"] in {"recibido", "finalizado"}]
        stored = json.dumps(old)
        db.execute("UPDATE audits SET data=?", (stored,))
    audit = service.audit(aid)
    assert phases(audit) == expected
    assert audit["events"][-1]["phase"] == "finalizado"
    derived = [e for e in audit["events"] if e["phase"] in expected]
    assert {e["timestamp"] for e in derived} == {old["finished_at"]}
    assert all("hora de recepción del reporte" in e["message"] for e in derived)
    assert service.collection("audits")["items"] == [audit]
    with service.db() as db:
        assert db.execute("SELECT data FROM audits").fetchone()[0] == stored


def test_manifest_advances_a_running_audit_once(bridge, document):  # noqa: F811
    service = bridge.service
    created, _ = upload_and_analyze(service, document)
    aid = created["audit_id"]
    bridge.dispatch()
    assert bridge.sync() == 0 and phases(service.audit(aid)) == []
    manifest, report = pair(document, policy_key=f"policies/{aid}.docx")
    put_json(bridge, "artifacts/other/manifest.json", pair(document, run_id="other")[0])
    bridge.s3.put_object(
        Bucket=bridge.reports_bucket, Key="artifacts/broken/manifest.json", Body=b"{"
    )
    put_json(bridge, "artifacts/run123/manifest.json", manifest)
    assert bridge.sync() == 0 and bridge.sync() == 0
    running = service.audit(aid)
    assert phases(running) == MANIFEST_PHASES
    assert running["status"] == "running" and running["phase"] == "validando"
    assert running["run_id"] is None
    written = bridge.s3.head_object(
        Bucket=bridge.reports_bucket, Key="artifacts/run123/manifest.json"
    )["LastModified"]
    assert running["events"][-1]["timestamp"] == written.strftime("%Y-%m-%dT%H:%M:%SZ")
    put_json(bridge, "reports/run123/report.json", report)
    assert bridge.sync() == 1
    done = service.audit(aid)
    assert phases(done) == ALL_PHASES
    assert done["events"][: len(running["events"])] == running["events"]
    assert not any("hora de recepción" in e["message"] for e in done["events"])


def test_several_manifests_for_one_policy_confirm_nothing(bridge, document):  # noqa: F811
    created, _ = upload_and_analyze(bridge.service, document)
    aid = created["audit_id"]
    bridge.dispatch()
    for run_id in ("one", "two"):
        manifest, _ = pair(document, run_id=run_id, policy_key=f"policies/{aid}.docx")
        put_json(bridge, f"artifacts/{run_id}/manifest.json", manifest)
    assert bridge.sync() == 0
    assert phases(bridge.service.audit(aid)) == []
