#!/usr/bin/env python3
"""Inspect APK ZIP contents and report native Android ABIs / ELF architecture."""

from __future__ import annotations

import json
import struct
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

ABI_NAMES = {
    "armeabi-v7a": "ARM 32-bit (ARMv7)",
    "armeabi": "ARM 32-bit (legacy ARM)",
    "arm64-v8a": "ARM 64-bit (AArch64)",
    "x86": "Intel 32-bit",
    "x86_64": "Intel 64-bit",
    "riscv64": "RISC-V 64-bit",
}
ELF_MACHINES = {
    3: "Intel 80386",
    40: "ARM",
    62: "AMD x86-64",
    183: "AArch64",
    243: "RISC-V",
}


def inspect_elf(data: bytes) -> dict[str, object]:
    if len(data) < 20 or data[:4] != b"\x7fELF":
        return {"elf": False, "note": "No es un encabezado ELF válido"}
    elf_class = data[4]
    encoding = data[5]
    endian = "<" if encoding == 1 else ">" if encoding == 2 else None
    if endian is None:
        return {"elf": True, "note": f"Codificación ELF desconocida: {encoding}"}
    machine = struct.unpack(endian + "H", data[18:20])[0]
    return {
        "elf": True,
        "class": {1: "32-bit", 2: "64-bit"}.get(elf_class, f"class={elf_class}"),
        "machine": ELF_MACHINES.get(machine, f"e_machine={machine}"),
    }


def main() -> int:
    if len(sys.argv) != 3:
        print("Uso: inspect_apk.py <entrada.apk> <informe.json>", file=sys.stderr)
        return 2

    apk_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2])
    if not apk_path.is_file():
        print(f"No existe la APK: {apk_path}", file=sys.stderr)
        return 2

    try:
        with zipfile.ZipFile(apk_path) as apk:
            entries = apk.namelist()
            bad_entry = apk.testzip()
            if bad_entry:
                raise ValueError(f"Entrada ZIP corrupta: {bad_entry}")
            dex_files = sorted(name for name in entries if name.endswith(".dex"))
            metadata_candidates = sorted(name for name in entries if name.endswith("global-metadata.dat"))
            metadata_info: dict[str, object] = {"found": False}
            if metadata_candidates:
                metadata_name = metadata_candidates[0]
                header = apk.read(metadata_name)[:8]
                if len(header) == 8:
                    magic, metadata_version = struct.unpack("<II", header)
                    metadata_info = {
                        "found": True,
                        "path": metadata_name,
                        "magic_hex": f"0x{magic:08x}",
                        "version": metadata_version,
                        "valid_magic": magic == 0xFAB11BAF,
                    }
                else:
                    metadata_info = {"found": True, "path": metadata_name, "error": "Cabecera incompleta"}
            libs: dict[str, list[dict[str, object]]] = defaultdict(list)
            for name in entries:
                parts = name.split("/")
                if len(parts) >= 3 and parts[0] == "lib" and name.endswith(".so"):
                    abi, lib_name = parts[1], "/".join(parts[2:])
                    try:
                        details = inspect_elf(apk.read(name)[:64])
                    except Exception as exc:
                        details = {"error": str(exc)}
                    libs[abi].append({"path": name, "name": lib_name, **details})

            abi_report = {
                abi: {
                    "description": ABI_NAMES.get(abi, "ABI no reconocida"),
                    "libraries": sorted(items, key=lambda item: str(item["path"])),
                }
                for abi, items in sorted(libs.items())
            }
            report = {
                "apk": apk_path.name,
                "size_bytes": apk_path.stat().st_size,
                "zip_entries": len(entries),
                "dex_files": dex_files,
                "il2cpp_global_metadata": metadata_info,
                "native_library_abis": abi_report,
                "has_armv7_native_libs": bool(libs.get("armeabi-v7a")),
                "has_arm64_native_libs": bool(libs.get("arm64-v8a")),
                "has_any_native_libs": bool(libs),
                "armv7_assessment": (
                    "Hay bibliotecas ARMv7. Revisar dependencias y manifest antes de probar."
                    if libs.get("armeabi-v7a")
                    else (
                        "Hay bibliotecas nativas, pero no se encontró armeabi-v7a. "
                        "No se pueden convertir bibliotecas ARM64 a ARMv7 renombrándolas."
                        if libs
                        else (
                            "No se encontraron bibliotecas .so. La compatibilidad 32-bit "
                            "depende de bytecode, SDK y dependencias; no se garantiza solo "
                            "con la inspección de ABI."
                        )
                    )
                ),
            }
    except (zipfile.BadZipFile, ValueError, OSError) as exc:
        print(f"Error leyendo la APK: {exc}", file=sys.stderr)
        return 1

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = [
        "# Informe de análisis APK",
        "",
        f"- Archivo: {report['apk']}",
        f"- Tamaño: {report['size_bytes']:,} bytes",
        f"- Entradas ZIP: {report['zip_entries']}",
        f"- DEX: {', '.join(dex_files) if dex_files else 'No se encontraron'}",
        f"- Metadata IL2CPP: {metadata_info.get('path', 'No encontrada')}",
        f"- Versión de metadata IL2CPP: {metadata_info.get('version', 'No identificada')}",
        f"- Cabecera IL2CPP válida: {metadata_info.get('valid_magic', False)}",
        f"- Bibliotecas nativas: {'Sí' if report['has_any_native_libs'] else 'No'}",
        "",
        "## ABI encontradas",
        "",
    ]
    if not abi_report:
        lines.append("No se encontró ninguna carpeta lib/<abi>/ con bibliotecas .so.")
    else:
        for abi, details in abi_report.items():
            lines.append(f"### {abi} — {details['description']}")
            for item in details["libraries"]:
                elf = "ELF" if item.get("elf") else "no ELF"
                lines.append(f"- {item['path']} — {elf}; {item.get('class', '')}; {item.get('machine', item.get('note', ''))}")
            lines.append("")
    lines.extend(["## Evaluación inicial de ARMv7", "", str(report["armv7_assessment"]), ""])
    out_path.with_suffix(".md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
