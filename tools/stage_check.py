# -*- coding: utf-8 -*-
"""Стейджинг-проверка Most.exe: чистая temp-папка, запуск, окно, data/, аккуратное закрытие.

Код возврата: 0 — всё хорошо, 1 — есть проблема, 2 — нет exe.
"""
import ctypes
import ctypes.wintypes as wt
import os
import shutil
import subprocess
import sys
import tempfile
import time

TITLE_HINT = "Мост"


def windows_with_title(substr):
    user32 = ctypes.windll.user32
    found = []

    @ctypes.WINFUNCTYPE(ctypes.c_bool, wt.HWND, wt.LPARAM)
    def cb(hwnd, _lparam):
        if user32.IsWindowVisible(hwnd):
            n = user32.GetWindowTextLengthW(hwnd)
            if n > 0:
                buf = ctypes.create_unicode_buffer(n + 1)
                user32.GetWindowTextW(hwnd, buf, n + 1)
                if substr in buf.value:
                    found.append((hwnd, buf.value))
        return True

    user32.EnumWindows(cb, 0)
    return found


def kill_most():
    subprocess.run(["taskkill", "/IM", "Most.exe", "/F"], capture_output=True)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    exe = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, "dist", "Most.exe")
    if not os.path.exists(exe):
        print("[stage] НЕТ exe:", exe)
        return 2

    kill_most()
    time.sleep(0.7)

    stage = os.path.join(tempfile.gettempdir(), "most_stage_check")
    if os.path.isdir(stage):
        shutil.rmtree(stage, ignore_errors=True)
    os.makedirs(stage, exist_ok=True)
    dst = os.path.join(stage, "Most.exe")
    shutil.copy2(exe, dst)
    data = os.path.join(stage, "data")
    if os.path.exists(data):
        shutil.rmtree(data, ignore_errors=True)

    leftover = [w for w in windows_with_title(TITLE_HINT)]
    if leftover:
        print("[stage] ВНИМАНИЕ: окно «Мост» уже было открыто до запуска:", leftover[0][1])

    size = os.path.getsize(dst)
    print(f"[stage] копия в temp: {dst} ({size} байт)")

    # 1) тихая самопроверка сборки: должна записать data/selftest.txt
    ok_selftest = False
    try:
        subprocess.run([dst, "--selftest"], cwd=stage, timeout=120)
        sel = os.path.join(data, "selftest.txt")
        if os.path.exists(sel):
            txt = open(sel, encoding="utf-8").read()
            ok_selftest = len(txt) > 500
            print(f"[stage] --selftest: файл data/selftest.txt {len(txt)} символов, "
                  f"ведущий формат: {'Визуальный' if 'Визуальный формат' in txt else '?'}")
        else:
            print("[stage] --selftest: data/selftest.txt НЕ создан")
    except Exception as e:
        print("[stage] --selftest: ошибка", e)

    t0 = time.time()
    subprocess.Popen([dst], cwd=stage)
    win = None
    while time.time() - t0 < 45:
        wins = windows_with_title(TITLE_HINT)
        if wins:
            win = wins[0]
            break
        time.sleep(0.5)

    if win:
        print(f"[stage] окно открылось за {time.time() - t0:.1f} с: «{win[1]}»")
    else:
        print("[stage] ОКНО НЕ ОТКРЫЛОСЬ за 45 с")

    ok_data = os.path.isdir(data)
    print(f"[stage] data/ рядом с exe: {'да' if ok_data else 'НЕТ'}")
    if ok_data:
        print("[stage] содержимое data/:", os.listdir(data) or "(пусто — это нормально до сохранения)")

    kill_most()
    time.sleep(0.5)
    alive = subprocess.run(["tasklist", "/FI", "IMAGENAME eq Most.exe"],
                           capture_output=True, text=True, errors="ignore").stdout
    still = "Most.exe" in alive
    print(f"[stage] процесс после закрытия: {'ЕЩЁ ЖИВ' if still else 'закрыт'}")
    if still:
        kill_most()

    ok = bool(win) and ok_data and not still and ok_selftest
    print("[stage] ИТОГ:", "OK" if ok else "ПРОБЛЕМА")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
