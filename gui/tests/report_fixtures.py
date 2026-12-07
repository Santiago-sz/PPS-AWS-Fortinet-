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


LEAKS = [
    '{"AccountId": "123456789012"}',
    "AccessDenied on bucket pps-dev-reports-123456789012",
    "arn:aws:s3:::pps-dev-reports-123456789012/reportes/x.json",
    "https://pps-dev-reports.s3.amazonaws.com/r/x.json?X-Amz-Credential=AKIAXXXXXXXXXXXXXXXX"
    "%2F20260928&X-Amz-Signature=deadbeefcafe",
    "ver (s3://pps-bucket/reports/x.json), luego seguir",
]
LEAK_NEEDLES = [
    "123456789012",
    "s3://",
    "X-Amz-Signature=deadbeef",
    "X-Amz-Credential=AKIA",
    "amazonaws.com",
    "pps-bucket",
]
KEPT = [
    "serie 123456789012 del equipo",
    "sha256 3f2a9c4e1b7d5a60123456789012cafe0011223344556677889900aabbccddee",
    "marca 202609281242 en el log",
    "auditoría 3f2a1b9c-4d5e-4f60-8a7b-123456789012",
    "audit-7",
]


def kept_result():
    """Datos que parecen ids de cuenta pero no lo son: deben llegar intactos."""
    manifest = {"run_id": "r", "checks": [{"check_id": "K-1", "title": "Datos"}]}
    finding = {"check_id": "K-1", "status": "pass", "evidence": "\n".join(KEPT)}
    return normalize(manifest, {"run_id": "r", "status": "completed", "findings": [finding]})


def leaky_result():
    """Una auditoría cuya evidencia, motivo, nota y CLI traen cada forma de fuga conocida."""
    manifest = {"run_id": "r", "checks": [{"check_id": "L-1", "title": "Fugas"}]}
    report = {
        "run_id": "r",
        "status": "completed",
        "notes": [LEAKS[1]],
        "findings": [
            {
                "check_id": "L-1",
                "status": "fail",
                "evidence": "\n".join(LEAKS),
                "remediation": {
                    "summary": LEAKS[0],
                    "steps": [LEAKS[2]],
                    "fortigate_cli": LEAKS[4],
                },
            }
        ],
    }
    return normalize(manifest, report, {"audit_id": "a"})
