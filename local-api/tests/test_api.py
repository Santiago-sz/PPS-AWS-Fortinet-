import hashlib
import json
import threading
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

import pytest
from pps_api.server import create_server
from pps_api.service import MIMES, Error, Service
from pps_desktop.api import ApiClient, ApiError
from pps_desktop.domain import normalize


def metadata(document):
    return {
        "name": "Política de prueba",
        "version_label": "1",
        "scope": "Laboratorio",
        "description": "",
        "device_id": "fgt_local",
        "extension": "docx",
        "mime_type": MIMES["docx"],
        "size": len(document),
        "sha256": hashlib.sha256(document).hexdigest(),
    }


@pytest.fixture
def connected(service):
    server = create_server(service, 0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    client = ApiClient(f"http://127.0.0.1:{server.server_port}", "", development=True)
    yield service, client
    server.shutdown()
    server.server_close()
    thread.join(timeout=5)


def upload(service, document, key="upload-key"):
    meta = metadata(document)
    created = service.create_policy(meta, key)
    token = parse_qs(urlsplit(created["upload"]["url"]).query)["token"][0]
    service.put_upload(created["upload_id"], token, document, meta["mime_type"])
    payload = {"upload_id": created["upload_id"], "sha256": meta["sha256"], "size": meta["size"]}
    service.complete(created["policy_id"], created["version_id"], payload, key)
    return created, payload


def analyze(service, created, key="analyze-key"):
    """Equivale a presionar «Analizar»: la única vía que crea una auditoría."""
    body = {"policy_version_id": created["version_id"], "device_id": "fgt_local"}
    return service.reaudit(body, key)["audit_id"]


def upload_and_analyze(service, document, key="upload-key"):
    created, payload = upload(service, document, key)
    return {**created, "audit_id": analyze(service, created, key)}, payload


def audit_rows(service):
    with service.db() as db:
        return [row["dispatch"] for row in db.execute("SELECT dispatch FROM audits")]


def test_upload_only_stores_and_analyze_creates_one_ready_audit(connected, document):
    service, client = connected
    created = client.upload(metadata(document), document, "desktop-key")
    assert "audit_id" not in created
    assert audit_rows(service) == []
    detail = client.call("/api/policies/" + created["policy_id"])
    assert detail["status"] == "cargada" and detail["check_count"] == 0
    assert detail["checks"] == [] and "last_audit_id" not in detail
    new = client.call(
        "/api/audits",
        "POST",
        {"policy_version_id": created["version_id"], "device_id": "fgt_local"},
        "analyze",
    )
    assert audit_rows(service) == ["ready"]
    assert client.call("/api/policies/" + created["policy_id"])["last_audit_id"] == new["audit_id"]


def pair(document, run_id="run123", policy_key="policies/local.docx"):
    manifest = {
        "run_id": run_id,
        "policy_key": policy_key,
        "policy_sha256": hashlib.sha256(document).hexdigest(),
        "script_key": "private/script.py",
        "script_sha256": "private",
        "checks": [{"check_id": "C1", "title": "Control"}],
    }
    report = {
        "run_id": run_id,
        "policy_key": policy_key,
        "status": "completed",
        "timestamp": "2026-10-20T12:00:00Z",
        "truncated": False,
        "notes": [],
        "findings": [{"check_id": "C1", "status": "pass", "evidence": "correcto"}],
    }
    return manifest, report


def test_desktop_http_roundtrip_persistence_and_reaudit(connected, document):
    service, client = connected
    assert client.snapshot()["session"]["development"] is True
    created = client.upload(metadata(document), document, "desktop-key")
    aid = client.call(
        "/api/audits",
        "POST",
        {"policy_version_id": created["version_id"], "device_id": "fgt_local"},
        "first-audit",
    )["audit_id"]
    assert service.audit(aid)["events"][0]["phase"] == "recibido"
    assert service.audit(aid)["run_id"] is None
    assert len(client.snapshot()["policies"]) == 1
    detail = client.call("/api/policies/" + created["policy_id"])
    assert "bloqueo" in detail["preview_text"]
    path = f"/api/policies/{created['policy_id']}/versions/{created['version_id']}/document"
    assert client.call(path, raw=True) == document
    with pytest.raises(ApiError) as pending:
        client.results(aid)
    assert pending.value.code == "409"
    manifest, report = pair(document)
    report["findings"][0]["token"] = "do-not-expose"
    report["findings"][0]["evidence"] = "token=do-not-expose"
    service.finish(aid, manifest, report)
    result = client.results(aid)
    assert "script_key" not in result["manifest"]
    assert "do-not-expose" not in json.dumps(result)
    assert normalize(result["manifest"], result["report"])["counts"]["pass"] == 1
    assert b"completed" in client.call(f"/api/audits/{aid}/export?format=json", raw=True)
    assert b"C1" in client.call(f"/api/audits/{aid}/export?format=md", raw=True)
    reopened = Service(service.database)
    assert reopened.audit(aid)["status"] == "completed"
    assert reopened.audit(aid, results=True) == result
    new = client.call(
        "/api/audits",
        "POST",
        {"policy_version_id": created["version_id"], "device_id": "fgt_local"},
        "new-audit",
    )
    assert new["audit_id"] != aid
    assert service.audit(aid)["status"] == "completed"
    assert service.audit(new["audit_id"])["status"] == "pending"


def test_idempotent_create_complete_and_concurrent_retries(service, document):
    meta = metadata(document)
    with ThreadPoolExecutor(max_workers=4) as pool:
        responses = list(pool.map(lambda _: service.create_policy(meta, "same"), range(8)))
    assert all(r == responses[0] for r in responses)
    assert audit_rows(service) == []
    with pytest.raises(Error) as conflict:
        service.create_policy({**meta, "name": "Changed"}, "same")
    assert conflict.value.status == 409
    created, payload = upload(service, document, "same")
    expected = {
        "policy_id": created["policy_id"],
        "version_id": created["version_id"],
        "status": "cargada",
    }
    for key in ("same", "retry-other-key"):
        done = service.complete(created["policy_id"], created["version_id"], payload, key)
        assert done == expected
    assert audit_rows(service) == []
    analyze(service, created, "again")
    completion = service.complete(
        created["policy_id"], created["version_id"], payload, "late-complete"
    )
    assert completion == expected
    assert audit_rows(service) == ["ready"]


def test_upload_integrity_expiration_and_immutability(service, document):
    meta = metadata(document)
    created = service.create_policy(meta, "one")
    token = parse_qs(urlsplit(created["upload"]["url"]).query)["token"][0]
    with pytest.raises(Error, match="invalid upload token"):
        service.put_upload(created["upload_id"], "wrong", document, meta["mime_type"])
    with pytest.raises(Error, match="checksum mismatch"):
        service.put_upload(created["upload_id"], token, document + b"x", meta["mime_type"])
    created, _ = upload(service, document, "one")
    with pytest.raises(Error, match="upload already confirmed"):
        service.put_upload(created["upload_id"], token, document, meta["mime_type"])
    other = service.create_policy(meta, "two")
    token = parse_qs(urlsplit(other["upload"]["url"]).query)["token"][0]
    service.clock = lambda: 10**12
    with pytest.raises(Error, match="upload expired"):
        service.put_upload(other["upload_id"], token, document, meta["mime_type"])


def test_corrupt_document_never_becomes_dispatchable(service):
    with pytest.raises(Error) as invalid:
        upload(service, b"not a docx")
    assert invalid.value.status == 422
    assert audit_rows(service) == []


def test_complete_without_put_and_other_version(service, document):
    meta = metadata(document)
    created = service.create_policy(meta, "one")
    body = {"upload_id": created["upload_id"], "sha256": meta["sha256"], "size": meta["size"]}
    with pytest.raises(Error, match="upload missing"):
        service.complete(created["policy_id"], created["version_id"], body, "one")
    with pytest.raises(Error) as absent:
        service.complete(created["policy_id"], "other", body, "one")
    assert absent.value.status == 404


def test_results_correlation_and_immutable_reports(service, document):
    created, _ = upload_and_analyze(service, document)
    manifest, report = pair(document)
    with pytest.raises(Error, match="run mismatch"):
        service.finish(created["audit_id"], {**manifest, "run_id": "wrong"}, report)
    with pytest.raises(Error, match="policy hash mismatch"):
        service.finish(created["audit_id"], {**manifest, "policy_sha256": "wrong"}, report)
    service.finish(created["audit_id"], manifest, report)
    service.finish(created["audit_id"], manifest, report)
    with pytest.raises(Error, match="immutable result"):
        service.finish(created["audit_id"], manifest, {**report, "status": "truncated"})


def test_results_summary_and_markdown_remediations(service, document):
    created, _ = upload_and_analyze(service, document)
    manifest, report = pair(document)
    remediation = {
        "summary": "Restringir el acceso administrativo a redes autorizadas.",
        "steps": ["Definir trusthost para cada administrador.", "Verificar el acceso."],
        "fortigate_cli": "config system admin\n    edit admin\n    next\nend",
    }
    manifest["checks"] = [
        {"check_id": "C1", "title": "Control", "remediation": {"summary": None, "steps": []}},
        {"check_id": "C2", "title": "Acceso", "remediation": remediation},
        {"check_id": "C3", "title": "Reglas", "remediation": remediation},
        {"check_id": "C4", "title": "Logs", "remediation": None},
    ]
    report["findings"] = [
        {"check_id": "C1", "status": "pass", "evidence": "correcto", "remediation": None},
        {"check_id": "C2", "status": "fail", "evidence": "abierto", "remediation": remediation},
        {"check_id": "C3", "status": "indeterminate", "evidence": "?", "remediation": remediation},
        {"check_id": "C4", "status": "fail", "evidence": "sin registro", "remediation": None},
    ]
    service.finish(created["audit_id"], manifest, report)
    result = service.audit(created["audit_id"], results=True)
    assert set(result) == {"manifest", "report", "next_cursor", "summary"}
    assert result["summary"] == {
        "total": 4,
        "pass": 1,
        "fail": 2,
        "indeterminate": 1,
        "not_applicable": 0,
        "with_remediation": 2,
    }
    assert result["report"]["findings"][1]["remediation"]["fortigate_cli"].startswith("config")
    markdown = service.export(created["audit_id"], "md")[0].decode()
    assert "ninguna fue aplicada" in markdown.splitlines()[5]
    assert markdown.count("### Remediación propuesta") == 3
    assert "1. Definir trusthost" in markdown and "```\nconfig system admin" in markdown
    assert "Sin propuesta de remediación disponible" in markdown.split("## C4")[1]
    assert "Remediación" not in markdown.split("## C1")[1].split("## C2")[0]
    exported = json.loads(service.export(created["audit_id"], "json")[0])
    assert exported["findings"][1]["remediation"] == remediation


def test_finding_degraded_by_missing_data_keeps_its_reason(service, document):
    """El executor deja en `indeterminate` un control que depende de un dato
    ausente y agrega claves aditivas; la API las conserva y las exporta."""
    created, _ = upload_and_analyze(service, document)
    manifest, report = pair(document)
    reason = "Datos no disponibles: el endpoint `admins` devolvió una respuesta vacía."
    manifest["checks"] = [{"check_id": "C1", "title": "Administradores"}]
    report["findings"] = [
        {
            "check_id": "C1",
            "status": "indeterminate",
            "evidence": "total_admins=0",
            "remediation": None,
            "reported_status": "pass",
            "data_gaps": [{"endpoint": "admins", "kind": "empty_not_possible"}],
            "status_reason": reason,
        }
    ]
    service.finish(created["audit_id"], manifest, report)
    result = service.audit(created["audit_id"], results=True)
    finding = result["report"]["findings"][0]
    assert finding["reported_status"] == "pass"
    assert finding["data_gaps"] == [{"endpoint": "admins", "kind": "empty_not_possible"}]
    assert finding["status_reason"] == reason
    assert result["summary"]["indeterminate"] == 1 and result["summary"]["pass"] == 0
    section = service.export(created["audit_id"], "md")[0].decode().split("## C1")[1]
    assert "indeterminate" in section.splitlines()[0]
    assert reason in section
    assert "Estado informado por el script: pass" in section
    assert "Remediación" not in section


def test_pagination_has_no_duplicates(service, document):
    for index in range(52):
        service.create_policy(metadata(document), str(index))
    first = service.collection("policies")
    second = service.collection("policies", first["next_cursor"])
    assert len(first["items"]) == 50 and len(second["items"]) == 2
    assert second["next_cursor"] is None
    assert len({p["id"] for p in first["items"] + second["items"]}) == 52
    with pytest.raises(Error):
        service.collection("policies", "bad cursor")


@pytest.mark.parametrize(
    "headers", [{"Origin": "https://untrusted.example"}, {"Host": "untrusted.example"}]
)
def test_http_rejects_browser_and_rebinding(connected, headers):
    _, client = connected
    with pytest.raises(HTTPError) as error:
        urlopen(Request(client.base_url + "/api/session", headers=headers), timeout=5)
    assert error.value.code == 403
    body = json.loads(error.value.read())
    assert body["correlation_id"] == error.value.headers["X-Correlation-ID"]


@pytest.mark.parametrize(
    "field,value",
    [("size", True), ("size", -1), ("device_id", "other"), ("extension", []), ("sha256", "wrong")],
)
def test_invalid_metadata_returns_client_error(connected, document, field, value):
    _, client = connected
    with pytest.raises(ApiError) as error:
        client.call("/api/policies", "POST", {**metadata(document), field: value}, "invalid")
    assert error.value.code in {"400", "404", "413"}
