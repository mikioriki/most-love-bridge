# -*- coding: utf-8 -*-
"""Дым-проверка GUI «Мост»: строит окно, прощается через 6 секунд, пишет статус в файл."""
import os
import sys
import traceback

log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gui_smoke.log")

try:
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import app

    a = app.App()
    lines = []
    a.update()

    # имитируем прохождение анкеты
    for code, text, key in app.SENSORY_ITEMS:
        a._s_vars[code].set("5")
    for code, text, key in app.LOVE_ITEMS:
        a._l_vars[code].set("4")
    a.name_var.set("Тест-Профиль")
    answers, missing = a._collect_answers()
    lines.append(f"answers={len(answers)} missing={len(missing)}")
    prof = app.build_profile(answers, "p_test", name="Тест-Профиль")
    lines.append("top sensory=" + max(prof["sensory"].items(), key=lambda kv: kv[1])[0])
    lines.append("top love=" + max(prof["love"].items(), key=lambda kv: kv[1])[0])
    rep = app.pair_report(prof, prof)
    lines.append(f"pair_report_len={len(rep)}")

    # проверим, что вкладки существуют и переключаются
    for i in range(3):
        a.nb.select(i)
        a.update()
    a.after(1500, a.destroy)
    a.mainloop()
    lines.append("GUI OK: окно создано и закрыто без ошибок")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
except Exception:
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("ERROR:\n" + traceback.format_exc())
    raise
