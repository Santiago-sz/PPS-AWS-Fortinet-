# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_data_files

# python-docx crea los informes Word a partir de su plantilla `default.docx`, que es
# un archivo de datos y no se detecta por los imports: se incluye de forma explícita.
docx_data = collect_data_files("docx")


a = Analysis(
    ["launch.py"],
    pathex=["."],
    binaries=[],
    datas=[("pps_desktop/assets", "pps_desktop/assets")] + docx_data,
    hiddenimports=["keyring.backends.Windows"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="PPS-Desktop",
    icon="pps_desktop/assets/FaviconPostureGuard.ico",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="dist",
)
