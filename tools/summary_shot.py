# -*- coding: utf-8 -*-
"""Скриншот окна результата (профиль) для визуальной проверки."""
import os
import sys
import tkinter as tk

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
os.makedirs(os.path.join(HERE, "data_test"), exist_ok=True)
import app as appmod
from core import SENSORY_ITEMS, LOVE_ITEMS
from PIL import ImageGrab

appmod.data_dir = lambda: os.path.join(HERE, "data_test")
p = os.path.join(HERE, "data_test", "profiles.json")
if os.path.exists(p):
    os.remove(p)

a = appmod.App()
a.geometry("1040x800+20+20")
a.update()
for code, text, key in SENSORY_ITEMS:
    a._s_vars[code].set("5" if key == "visual" else "2")
for code, text, key in LOVE_ITEMS:
    a._l_vars[code].set("5" if key == "words" else "3")
a.name_var.set("Анна")

# перехватываем Toplevel, чтобы снять скриншот
orig = tk.Toplevel

def show_and_shoot():
    tops = [w for w in a.winfo_children() if isinstance(w, tk.Toplevel)]
    if not tops:
        return
    t = tops[-1]
    t.geometry("760x720+300+80")
    t.lift()
    a.update()
    a.after(400, lambda: shot(t))

def shot(t):
    a.update()
    img = ImageGrab.grab(bbox=(300, 80, 300 + 760, 80 + 720))
    path = os.path.join(HERE, "tools", "shots", "summary.png")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
    print("saved", path)
    a.after(200, a.destroy)

a.after(300, lambda: (a._save_profile(), a.after(200, show_and_shoot)))
a.after(4000, a.destroy)
a.mainloop()
print("done")
