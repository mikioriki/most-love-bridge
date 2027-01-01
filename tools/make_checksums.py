# -*- coding: utf-8 -*-
"""Контрольные суммы и паспорт релиза для пакета Most_Windows_x64.

Пишет в пакет:
  SHA256SUMS.txt — хэши всех файлов (кроме самого SHA256SUMS.txt)
  RELEASE.txt    — версия, дата, список файлов с размерами
Печатает sha256 Most.exe.
"""
import hashlib
import os
import sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    pkg = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "Most_Windows_x64")
    if not os.path.isdir(pkg):
        print("[суммы] нет папки пакета:", pkg)
        return 2
    if not os.path.exists(os.path.join(pkg, "Most.exe")):
        print("[суммы] в пакете нет Most.exe")
        return 2

    files = []
    for base, dirs, names in os.walk(pkg):
        for n in names:
            if n in ("SHA256SUMS.txt", "RELEASE.txt"):
                continue
            full = os.path.join(base, n)
            rel = os.path.relpath(full, pkg).replace("\\", "/")
            files.append(rel)
    files.sort()

    lines = []
    exe_hash = None
    for rel in files:
        full = os.path.join(pkg, rel)
        h = sha256(full)
        lines.append(f"{h}  {rel}")
        if rel == "Most.exe":
            exe_hash = h

    with open(os.path.join(pkg, "SHA256SUMS.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")

    ver = "?"
    vp = os.path.join(pkg, "VERSION")
    if os.path.exists(vp):
        ver = open(vp, encoding="utf-8").read().strip()

    total = sum(os.path.getsize(os.path.join(pkg, r)) for r in files)
    rel_lines = [
        "МОСТ — ПАСПОРТ РЕЛИЗА",
        f"Версия: {ver}",
        f"Собран: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"Файлов: {len(files) + 2}, общий размер: {total / 1024 / 1024:.2f} МБ",
        "",
        "Файлы:",
    ]
    for rel in files:
        sz = os.path.getsize(os.path.join(pkg, rel))
        rel_lines.append(f"  {sz:>10}  {rel}")
    rel_lines.append(f"  {'':>10}  SHA256SUMS.txt")
    rel_lines.append(f"  {'':>10}  RELEASE.txt")
    rel_lines.append("")
    rel_lines.append("Проверка целостности (PowerShell):")
    rel_lines.append("  Get-FileHash .\\Most.exe -Algorithm SHA256")
    rel_lines.append(f"  ожидается: {exe_hash}")
    rel_lines.append("")
    with open(os.path.join(pkg, "RELEASE.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(rel_lines) + "\n")

    print(f"[суммы] Most.exe sha256 = {exe_hash}")
    print(f"[суммы] файлов в SHA256SUMS.txt: {len(lines)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
