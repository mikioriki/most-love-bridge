# -*- coding: utf-8 -*-
"""Нативный GUI-тест «Мост»: проходит весь сценарий и делает скриншоты вкладок."""
import os
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
SHOTS = os.path.join(HERE, "tools", "shots")
os.makedirs(SHOTS, exist_ok=True)
LOG = os.path.join(HERE, "tools", "gui_fulltest.log")

lines = []


def log(s):
    lines.append(str(s))
    with open(LOG, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


try:
    import tkinter as tk
    import app as appmod
    from core import SENSORY_ITEMS, LOVE_ITEMS

    # своя папка данных на время теста, чтобы не трогать рабочую
    os.makedirs(os.path.join(HERE, "data_test"), exist_ok=True)
    appmod.data_dir = lambda: os.path.join(HERE, "data_test")
    p = os.path.join(HERE, "data_test", "profiles.json")
    if os.path.exists(p):
        os.remove(p)

    a = appmod.App()
    a.geometry("1180x820+40+30")
    a.nb.select(0)
    a.update()

    # 1. Заполняем анкету для профиля «Анна» (визуал + слова)
    for code, text, key in SENSORY_ITEMS:
        a._s_vars[code].set("5" if key == "visual" else "2")
    for code, text, key in LOVE_ITEMS:
        a._l_vars[code].set("5" if key == "words" else "3")
    a.name_var.set("Анна")
    a._save_profile()
    a.update()
    log(f"после сохранения Анны профилей: {len(a.profiles)}")
    # закрыть окно профиля, если открылось
    for w in a.winfo_children():
        if isinstance(w, tk.Toplevel):
            w.destroy()
    a.update()

    # 2. Профиль «Иван» (практический + прикосновения)
    for code, text, key in SENSORY_ITEMS:
        a._s_vars[code].set("5" if key == "kinesthetic" else "2")
    for code, text, key in LOVE_ITEMS:
        a._l_vars[code].set("5" if key == "touch" else "3")
    a.name_var.set("Иван")
    a._save_profile()
    a.update()
    for w in a.winfo_children():
        if isinstance(w, tk.Toplevel):
            w.destroy()
    a.update()
    log(f"профилей всего: {len(a.profiles)} -> {[x['name'] for x in a.profiles]}")

    # 3. Вкладка «Пара»: строим карту
    a.nb.select(1)
    a.update()
    a.pa_var.set("Анна")
    a.pb_var.set("Иван")
    a._make_pair()
    a.update()
    txt = a.pair_text.get("1.0", "end")
    log(f"карта пары: {len(txt)} символов")
    log("фрагмент карты:")
    log(txt[:1400])

    def shot(name):
        try:
            a.update_idletasks()
            a.update()
        except Exception:
            pass
        return name

    # 4. Вкладка «Что это»
    a.nb.select(2)
    a.update()

    from PIL import ImageGrab
    for i, name in enumerate(["tab_me", "tab_pair", "tab_about"]):
        a.nb.select(i)
        a.update()
        a.after(300)
        a.update()
        img = ImageGrab.grab(bbox=(40, 30, 1220, 850))
        img.save(os.path.join(SHOTS, f"test_{name}.png"))
        log(f"скриншот {name}: {os.path.join(SHOTS, f'test_{name}.png')}")

    a.nb.select(1)
    a.update()
    a.after(200, a.destroy)
    a.mainloop()
    log("FULL GUI TEST OK")
except Exception:
    import traceback
    log("ERROR:\n" + traceback.format_exc())
    raise
