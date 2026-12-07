"""Datos ficticios para los tests del informe. Sin cuentas, hosts ni secretos reales."""

from pps_desktop.domain import normalize

ACCOUNT_ID = "123456789012"
FULL_S3_URI = "s3://pps-bucket-ficticio/reports/informe-secreto.json"


def rich_pair():
    """Cubre pass/fail/not_applicable/indeterminate, sin clause_ref, sin evaluar y referencias."""
    long_cli = "config system admin\n    edit admin\n        set trusthost1 " + "10.10.0.0/" * 40
    clause = {
        "chunk_id": "c1",
        "heading_path": ["Acceso", "Administración"],
        "page": 4,
        "quote": "La administración se limitará a redes autorizadas.",
    }
    checks = [
        {
            "check_id": "C-1",
            "title": "Acceso administrativo",
            "category": "Acceso e identidad",
            "intent": "Limitar la administración.",
            "endpoints": ["admins"],
        },
        {
            "check_id": "C-2",
            "title": "Registro de eventos",
            "category": "Registro y monitoreo",
            "intent": "Registrar eventos.",
            "endpoints": ["log_setting"],
        },
        {
            "check_id": "C-3",
            "title": "Túneles de terceros",
            "category": "Registro y monitoreo",
            "intent": "Revisar túneles.",
            "endpoints": ["vpn"],
        },
        {
            "check_id": "C-4",
            "title": "Inspección de tráfico",
            "category": "Protección de red",
            "intent": "Inspeccionar tráfico.",
            "endpoints": ["firewall_policy"],
        },
        {
            "check_id": "C-5",
            "title": "Retención de eventos",
            "category": "Protección de red",
            "intent": "Retener eventos.",
            "endpoints": ["log_setting"],
        },
    ]
    findings = [
        {
            "check_id": "C-1",
            "status": "fail",
            "traceable": True,
            "clause_ref": clause,
            "evidence": "HTTPS administrativo sin restricción. Cuenta "
            + ACCOUNT_ID
            + " detectada.",
            "endpoints_used": ["admins"],
            "remediation": {
                "summary": "Restringir trusthost.",
                "steps": ["Definir trusthost.", "Verificar acceso."],
                "fortigate_cli": long_cli,
            },
            "references": [
                {"source": "propio/notas-lab.md", "score": 0.8},
                {"source": "nist/NIST-SP-800-53.pdf", "score": 0.7},
            ],
        },
        {
            "check_id": "C-2",
            "status": "pass",
            "traceable": True,
            "clause_ref": clause,
            "evidence": "Registro habilitado.",
            "endpoints_used": ["log_setting"],
            "references": [
                {"source": "nist/NIST-SP-800-53.pdf", "score": 0.6},
                {"source": "fortinet/fortios-7.6-admin-guide.pdf", "score": 0.5},
            ],
        },
        {
            "check_id": "C-3",
            "status": "not_applicable",
            "traceable": False,
            "clause_ref": None,
            "evidence": "Sin túneles.",
            "endpoints_used": ["vpn"],
        },
        {
            "check_id": "C-4",
            "status": "indeterminate",
            "traceable": True,
            "clause_ref": clause,
            "evidence": "El endpoint no respondió.",
            "endpoints_used": ["firewall_policy"],
            "reported_status": "pass",
            "status_reason": "Datos no disponibles: el endpoint `firewall_policy` no pudo leerse.",
            "data_gaps": [
                {"endpoint": "firewall_policy", "kind": "unreadable"},
                {"endpoint": "admins", "kind": "missing_field", "field": "trusthost1"},
            ],
            "remediation": {
                "summary": "No debe mostrarse sin evidencia.",
                "steps": [],
                "fortigate_cli": None,
            },
        },
    ]
    manifest = {
        "run_id": "run-1",
        "policy_key": "policies/politica-institucional.pdf",
        "policy_sha256": "a" * 64,
        "checks": checks,
    }
    report = {
        "run_id": "run-1",
        "policy_key": "policies/politica-institucional.pdf",
        "status": "truncated",
        "truncated": True,
        "timestamp": "2026-09-28T12:42:00Z",
        "findings": findings,
        "notes": ["Se alcanzó el límite de tiempo.", "Copia en " + FULL_S3_URI],
        "failure_reason": "Límite de tiempo alcanzado.",
    }
    return manifest, report


CONTEXT = {
    "audit_id": "audit-7",
    "source": "remote",
    "policy_name": "Política institucional",
    "policy_version": "2.1",
    "device": {"name": "FortiGate Laboratorio"},
}


def rich_result():
    return normalize(*rich_pair(), CONTEXT)


def minimal_result(status="completed", findings=None, checks=None, **report_extra):
    manifest = {"run_id": "r", "checks": checks or []}
    report = {"run_id": "r", "status": status, "findings": findings or [], **report_extra}
    return normalize(manifest, report, {"audit_id": "a"})
