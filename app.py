# -*- coding: utf-8 -*-
"""«Мост» v0.2 — яркое позитивное оформление (светлая тема).

Запуск: Most.exe или `python app.py`.
Данные: data/profiles.json рядом с exe (или рядом с app.py).
"""
import os
import sys
import json
from datetime import datetime

import tkinter as tk
from tkinter import ttk, messagebox

from core import (SENSORY, SENSORY_ITEMS, LOVE, LOVE_ITEMS, build_profile,
                  profile_summary, pair_report)

APP_TITLE = "Мост — как мы говорим о любви"

# ------------------------------------------------------------------ палитра
BG = "#FFF7EF"        # тёплый кремовый фон
CARD = "#FFFFFF"
BORDER = "#FFE3C8"
INK = "#2B2D42"       # основной текст
MUTED = "#7A7F94"

CORAL = "#FF6B6B"
SUN = "#FFB703"
GOLD = "#FFD166"
MINT = "#2EC4B6"
SKY = "#4CC9F0"
VIOLET = "#9B5DE5"
LEAF = "#8AC926"

CHIP_BG = "#FFF1DC"
CHIP_SEL = SUN

SENSORY_COLORS = {"visual": SKY, "auditory": VIOLET, "kinesthetic": MINT}
LOVE_COLORS = {"words": CORAL, "time": SUN, "gifts": VIOLET, "service": MINT, "touch": SKY}

FONT = "Segoe UI"


# ------------------------------------------------------------------ служебное
def app_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def resource_path(name):
    """Ищет ресурс в сборке PyInstaller (_MEIPASS), затем рядом с исходником."""
    base = getattr(sys, "_MEIPASS", None)
    if base:
        p = os.path.join(base, name)
        if os.path.exists(p):
            return p
    return os.path.join(app_dir(), name)


def read_version():
    try:
        with open(resource_path("VERSION"), "r", encoding="utf-8") as f:
            return f.read().strip() or "0.2"
    except Exception:
        return "0.2"


def data_dir():
    d = os.path.join(app_dir(), "data")
    os.makedirs(d, exist_ok=True)
    return d


def profiles_path():
    return os.path.join(data_dir(), "profiles.json")


def load_profiles():
    p = profiles_path()
    if not os.path.exists(p):
        return []
    try:
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except Exception:
        return []


def save_profiles(profiles):
    p = profiles_path()
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(profiles, f, ensure_ascii=False, indent=2)
    os.replace(tmp, p)


def apply_theme(root):
    root.configure(bg=BG)
    st = ttk.Style(root)
    try:
        st.theme_use("clam")
    except Exception:
        pass
    st.configure(".", background=BG, foreground=INK, font=(FONT, 10))
    st.configure("TFrame", background=BG)
    st.configure("Card.TFrame", background=CARD)
    st.configure("TLabel", background=BG, foreground=INK, font=(FONT, 10))
    st.configure("Card.TLabel", background=CARD, foreground=INK)
    st.configure("Muted.TLabel", background=BG, foreground=MUTED)
    st.configure("MutedCard.TLabel", background=CARD, foreground=MUTED)

    st.configure("TNotebook", background=BG, borderwidth=0, tabmargins=(8, 6, 8, 0))
    st.configure("TNotebook.Tab", background="#FFE8D2", foreground=INK,
                 padding=(16, 8), font=(FONT, 10, "bold"), borderwidth=0)
    st.map("TNotebook.Tab",
           background=[("selected", CARD), ("active", "#FFDFC2")],
           foreground=[("selected", CORAL)])

    st.configure("TButton", background="#FFE8D2", foreground=INK, padding=(12, 7),
                 borderwidth=0, font=(FONT, 10))
    st.map("TButton", background=[("active", "#FFDFC2")])

    st.configure("Accent.TButton", background=CORAL, foreground="#FFFFFF",
                 padding=(14, 8), borderwidth=0, font=(FONT, 10, "bold"))
    st.map("Accent.TButton", background=[("active", "#FF5252")],
           foreground=[("active", "#FFFFFF")])

    st.configure("Mint.TButton", background=MINT, foreground="#FFFFFF",
                 padding=(14, 8), borderwidth=0, font=(FONT, 10, "bold"))
    st.map("Mint.TButton", background=[("active", "#25AFA3")],
           foreground=[("active", "#FFFFFF")])

    st.configure("TCombobox", fieldbackground=CARD, background=CARD, foreground=INK,
                 arrowcolor=CORAL, bordercolor=BORDER, lightcolor=BORDER,
                 darkcolor=BORDER, padding=(6, 4))
    st.map("TCombobox", fieldbackground=[("readonly", CARD)],
           foreground=[("readonly", INK)])

    st.configure("TEntry", fieldbackground=CARD, foreground=INK, bordercolor=BORDER,
                 lightcolor=BORDER, darkcolor=BORDER, padding=(6, 4))

    st.configure("TScrollbar", background="#FFE8D2", troughcolor=BG, arrowcolor=CORAL,
                 bordercolor=BG, lightcolor=BG, darkcolor=BG)
    st.configure("TSeparator", background=BORDER)


# ------------------------------------------------------------------ виджеты
class Header(tk.Canvas):
    """Яркая шапка с градиентом, заголовком и версией."""

    def __init__(self, master, version):
        super().__init__(master, height=104, highlightthickness=0, bg=BG)
        self.version = version
        self._last = (0, 0)
        self.bind("<Configure>", self._draw)

    def _draw(self, _evt=None):
        w, h = max(self.winfo_width(), 1), max(self.winfo_height(), 1)
        if (w, h) == self._last:
            return
        self._last = (w, h)
        self.delete("all")
        c1 = (255, 107, 107)   # коралл
        c2 = (255, 183, 3)     # солнце
        for i in range(h):
            t = i / max(h - 1, 1)
            r = int(c1[0] + (c2[0] - c1[0]) * t)
            g = int(c1[1] + (c2[1] - c1[1]) * t)
            b = int(c1[2] + (c2[2] - c1[2]) * t)
            self.create_line(0, i, w, i, fill="#%02x%02x%02x" % (r, g, b), tags="bg")
        # декоративные круги
        self.create_oval(w - 150, -70, w + 60, 140, fill="#FFD166", outline="", stipple="")

        self.create_text(26, 44, text="♥  Мост", anchor="w",
                         font=(FONT, 22, "bold"), fill="#FFFFFF", tags="t")
        self.create_text(28, 78, text="как мы говорим о любви · само-оценка, не диагноз",
                         anchor="w", font=(FONT, 10), fill="#FFF8E7", tags="t")
        self.create_text(w - 22, 88, text=f"v{self.version}", anchor="e",
                         font=(FONT, 9), fill="#FFF1D6", tags="t")


class AnswerRow(tk.Frame):
    """Строка вопроса: текст + разноцветные фишки 1–5."""

    def __init__(self, master, num, text, var):
        super().__init__(master, bg=CARD)
        self.var = var
        tk.Label(self, text=f"{num:02d}", bg=CARD, fg=GOLD, font=(FONT, 10, "bold"),
                 width=3, anchor="nw").pack(side="left", anchor="n", pady=(2, 0))
        body = tk.Frame(self, bg=CARD)
        body.pack(side="left", fill="x", expand=True)
        tk.Label(body, text=text, bg=CARD, fg=INK, font=(FONT, 10), justify="left",
                 wraplength=700, anchor="w").pack(anchor="w")
        chips = tk.Frame(body, bg=CARD)
        chips.pack(anchor="w", pady=(4, 0))
        for i in range(1, 6):
            tk.Radiobutton(chips, text=str(i), value=str(i), variable=var,
                           indicatoron=0, width=2, pady=4, bd=0,
                           bg=CHIP_BG, selectcolor=CHIP_SEL,
                           activebackground=GOLD, activeforeground=INK,
                           fg=INK, font=(FONT, 10, "bold"),
                           highlightthickness=0, relief="flat",
                           cursor="hand2").pack(side="left", padx=(0, 5))
        tk.Label(chips, text="1 — совсем не про меня   ·   5 — точно про меня",
                 bg=CARD, fg=MUTED, font=(FONT, 9)).pack(side="left", padx=(10, 0))
        tk.Frame(self, bg="#FFF3E4", height=1).pack(fill="x", pady=(10, 0)) if False else None


class BarRow(tk.Frame):
    """Цветная полоска результата."""

    def __init__(self, master, label, value, max_value, color):
        super().__init__(master, bg=CARD)
        tk.Label(self, text=label, bg=CARD, fg=INK, font=(FONT, 10),
                 width=26, anchor="w").pack(side="left")
        c = tk.Canvas(self, width=260, height=18, bg="#FFF1DC", highlightthickness=0)
        c.pack(side="left", padx=(4, 8))
        w = max(6, int(260 * value / max_value))
        c.create_rectangle(0, 0, w, 18, fill=color, outline="")
        tk.Label(self, text=str(value), bg=CARD, fg=MUTED, font=(FONT, 10, "bold")).pack(side="left")


# ------------------------------------------------------------------ приложение
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.version = read_version()
        self.title(f"{APP_TITLE} · v{self.version}")
        self.geometry("1040x800")
        self.minsize(940, 700)
        apply_theme(self)

        try:
            ico = resource_path(os.path.join("assets", "icon.ico"))
            if os.path.exists(ico):
                self.iconbitmap(ico)
        except Exception:
            pass

        self.profiles = load_profiles()
        self._s_vars = {}
        self._l_vars = {}

        Header(self, self.version).pack(fill="x")

        self.nb = ttk.Notebook(self)
        self.nb.pack(fill="both", expand=True, padx=16, pady=(6, 4))

        self.tab_me = ttk.Frame(self.nb)
        self.tab_pair = ttk.Frame(self.nb)
        self.tab_about = ttk.Frame(self.nb)
        self._tab_icons = []
        for idx, (tab, ico_name, label) in enumerate([
                (self.tab_me, "tab_me.png", " Я "),
                (self.tab_pair, "tab_pair.png", " Пара "),
                (self.tab_about, "tab_about.png", " Что это ")]):
            img = None
            p = resource_path(os.path.join("assets", ico_name))
            if os.path.exists(p):
                try:
                    img = tk.PhotoImage(file=p)
                    self._tab_icons.append(img)
                except Exception:
                    img = None
            self.nb.add(tab, text=label, image=img, compound="left" if img else "none")

        self._build_me()
        self._build_pair()
        self._build_about()

        self.status = tk.Label(self, text="", bg=BG, fg=MUTED, font=(FONT, 9), anchor="w")
        self.status.pack(fill="x", padx=18, pady=(0, 8))

        self._refresh_profiles()
        self._set_status(f"Данные: {profiles_path()}")

    # ---------------------------------------------------------- вспомогательное
    def _set_status(self, txt):
        self.status.configure(text=txt)

    def _card(self, parent, **kw):
        f = tk.Frame(parent, bg=CARD, highlightbackground=BORDER,
                     highlightthickness=1, bd=0, **kw)
        return f

    # ---------------------------------------------------------- вкладка «Я»
    def _build_me(self):
        top = self._card(self.tab_me)
        top.pack(fill="x", pady=(10, 8))
        pad = tk.Frame(top, bg=CARD)
        pad.pack(fill="x", padx=14, pady=10)

        tk.Label(pad, text="Как тебя зовут?", bg=CARD, fg=INK,
                 font=(FONT, 10, "bold")).pack(side="left")
        self.name_var = tk.StringVar()
        ttk.Entry(pad, textvariable=self.name_var, width=24).pack(side="left", padx=(8, 16))
        ttk.Button(pad, text="Демо-заполнение", command=self._demo_fill).pack(side="left", padx=4)
        ttk.Button(pad, text="Очистить", command=self._reset_form).pack(side="left", padx=4)
        ttk.Button(pad, text="♥ Сохранить профиль", style="Accent.TButton",
                   command=self._save_profile).pack(side="right")

        body = tk.Frame(self.tab_me, bg=BG)
        body.pack(fill="both", expand=True)
        canvas = tk.Canvas(body, bg=BG, highlightthickness=0)
        vsb = ttk.Scrollbar(body, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=BG)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        win = canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=vsb.set)
        canvas.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(win, width=e.width))
        canvas.bind_all("<MouseWheel>",
                        lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))

        # --- блок 1
        s_card = self._card(inner)
        s_card.pack(fill="x", padx=2, pady=(4, 10))
        sh = tk.Frame(s_card, bg=CARD)
        sh.pack(fill="x", padx=14, pady=(12, 0))
        tk.Label(sh, text="1", bg=CORAL, fg="#FFFFFF", font=(FONT, 11, "bold"),
                 width=2).pack(side="left")
        tk.Label(sh, text="  В каком формате тебе удобнее понимать друг друга?",
                 bg=CARD, fg=CORAL, font=(FONT, 12, "bold")).pack(side="left")
        tk.Label(s_card, text="Выбери, насколько каждое утверждение про тебя — по ощущению, не думая долго.",
                 bg=CARD, fg=MUTED, font=(FONT, 9)).pack(anchor="w", padx=14, pady=(2, 4))
        s_body = tk.Frame(s_card, bg=CARD)
        s_body.pack(fill="x", padx=14, pady=(4, 12))
        for i, (code, text, key) in enumerate(SENSORY_ITEMS, 1):
            var = tk.StringVar(value="")
            self._s_vars[code] = var
            AnswerRow(s_body, i, text, var).pack(fill="x", pady=(6, 0))

        # --- блок 2
        l_card = self._card(inner)
        l_card.pack(fill="x", padx=2, pady=(0, 10))
        lh = tk.Frame(l_card, bg=CARD)
        lh.pack(fill="x", padx=14, pady=(12, 0))
        tk.Label(lh, text="2", bg=MINT, fg="#FFFFFF", font=(FONT, 11, "bold"),
                 width=2).pack(side="left")
        tk.Label(lh, text="  Как ты чувствуешь и показываешь любовь?",
                 bg=CARD, fg=MINT, font=(FONT, 12, "bold")).pack(side="left")
        tk.Label(l_card, text="Здесь про заботу: что тебя трогает и что ты сам(а) делаешь для близких.",
                 bg=CARD, fg=MUTED, font=(FONT, 9)).pack(anchor="w", padx=14, pady=(2, 4))
        l_body = tk.Frame(l_card, bg=CARD)
        l_body.pack(fill="x", padx=14, pady=(4, 12))
        for i, (code, text, key) in enumerate(LOVE_ITEMS, 1):
            var = tk.StringVar(value="")
            self._l_vars[code] = var
            AnswerRow(l_body, i, text, var).pack(fill="x", pady=(6, 0))

        tk.Label(inner, text="Ответы — только само-оценка: это не «тип личности» и не диагноз. "
                             "Нет правильных ответов — есть твои.",
                 bg=BG, fg=MUTED, font=(FONT, 9), wraplength=860, justify="left").pack(
            anchor="w", padx=8, pady=(2, 16))

    def _demo_fill(self):
        for code, text, key in SENSORY_ITEMS:
            self._s_vars[code].set("5" if key == "visual" else "2")
        for code, text, key in LOVE_ITEMS:
            self._l_vars[code].set("5" if key == "touch" else "3")
        if not self.name_var.get().strip():
            self.name_var.set("Демо")
        self._set_status("Форма заполнена демо-ответами. Нажми «Сохранить профиль».")

    def _reset_form(self):
        for v in list(self._s_vars.values()) + list(self._l_vars.values()):
            v.set("")
        self.name_var.set("")
        self._set_status("Форма очищена.")

    def _collect_answers(self):
        answers, missing = {}, []
        for d in (self._s_vars, self._l_vars):
            for code, var in d.items():
                val = var.get()
                if not val:
                    missing.append(code)
                else:
                    answers[code] = int(val)
        return answers, missing

    def _save_profile(self):
        answers, missing = self._collect_answers()
        if missing:
            messagebox.showwarning(
                "Не все ответы",
                f"Отвечено {len(answers)} из {len(SENSORY_ITEMS) + len(LOVE_ITEMS)}. "
                f"Не хватает {len(missing)} ответ(ов). Заполни все шкалы — тогда результат будет честным.")
            return
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("Нужно имя", "Впиши имя, чтобы профиль было легко найти.")
            return

        prof = build_profile(answers, respondent_id=None, name=name, role="self")
        idx = next((i for i, p in enumerate(self.profiles) if p.get("name") == name), None)
        if idx is None:
            prof["id"] = f"p{datetime.now().strftime('%y%m%d%H%M%S')}"
            self.profiles.append(prof)
        else:
            prof["id"] = self.profiles[idx].get("id")
            self.profiles[idx] = prof
        save_profiles(self.profiles)
        self._refresh_profiles()
        self._show_summary(prof)

    # ---------------------------------------------------------- окно результата
    def _show_summary(self, prof):
        top = tk.Toplevel(self)
        top.title(f"Профиль: {prof.get('name')}")
        top.geometry("760x720")
        top.configure(bg=BG)
        wrap = tk.Frame(top, bg=BG)
        wrap.pack(fill="both", expand=True, padx=14, pady=12)

        tk.Label(wrap, text=f"♥  Профиль «{prof.get('name')}» сохранён", bg=BG, fg=CORAL,
                 font=(FONT, 14, "bold")).pack(anchor="w")

        card = self._card(wrap)
        card.pack(fill="x", pady=(8, 8))
        inner = tk.Frame(card, bg=CARD)
        inner.pack(fill="x", padx=14, pady=12)

        tk.Label(inner, text="Формат общения", bg=CARD, fg=CORAL,
                 font=(FONT, 11, "bold")).pack(anchor="w")
        s_max = max(1, max(prof["sensory"].values()))
        for key, val in sorted(prof["sensory"].items(), key=lambda kv: -kv[1]):
            BarRow(inner, SENSORY[key], val, s_max, SENSORY_COLORS.get(key, CORAL)).pack(anchor="w", pady=2)

        tk.Label(inner, text="Языки любви", bg=CARD, fg=MINT,
                 font=(FONT, 11, "bold")).pack(anchor="w", pady=(10, 0))
        l_max = max(1, max(prof["love"].values()))
        for key, val in sorted(prof["love"].items(), key=lambda kv: -kv[1]):
            BarRow(inner, LOVE[key], val, l_max, LOVE_COLORS.get(key, MINT)).pack(anchor="w", pady=2)

        txt = profile_summary(prof)
        box = tk.Text(wrap, bg=CARD, fg=INK, wrap="word", relief="flat", padx=12, pady=10,
                      highlightbackground=BORDER, highlightthickness=1, font=(FONT, 10))
        box.pack(fill="both", expand=True)
        box.tag_configure("head", foreground=CORAL, font=(FONT, 10, "bold"))
        box.tag_configure("lead", foreground=MINT, font=(FONT, 10, "bold"))
        box.tag_configure("warn", foreground=VIOLET)
        for line in txt.splitlines():
            if line.isupper() or line.startswith("ПРЕДПОЧ"):
                box.insert("end", line + "\n", "head")
            elif line.strip().startswith("→"):
                box.insert("end", line + "\n", "lead")
            elif line.startswith("ВНИМАНИЕ"):
                box.insert("end", line + "\n", "warn")
            else:
                box.insert("end", line + "\n")
        box.configure(state="disabled")

        btns = tk.Frame(wrap, bg=BG)
        btns.pack(fill="x", pady=(8, 0))
        ttk.Button(btns, text="Скопировать текст",
                   command=lambda: (self.clipboard_clear(), self.clipboard_append(txt),
                                    self._set_status("Текст профиля скопирован в буфер обмена."))).pack(side="left")
        ttk.Button(btns, text="Закрыть", style="Accent.TButton", command=top.destroy).pack(side="right")
        self._set_status(f"Профиль «{prof.get('name')}» сохранён.")

    # ---------------------------------------------------------- вкладка «Пара»
    def _build_pair(self):
        top = self._card(self.tab_pair)
        top.pack(fill="x", pady=(10, 8))
        p1 = tk.Frame(top, bg=CARD)
        p1.pack(fill="x", padx=14, pady=10)

        tk.Label(p1, text="♥", bg=CARD, fg=CORAL, font=(FONT, 13)).pack(side="left")
        tk.Label(p1, text="Партнёр A:", bg=CARD, fg=INK, font=(FONT, 10)).pack(side="left", padx=(4, 4))
        self.pa_var = tk.StringVar()
        self.pa = ttk.Combobox(p1, textvariable=self.pa_var, state="readonly", width=22)
        self.pa.pack(side="left", padx=(0, 14))
        tk.Label(p1, text="Партнёр B:", bg=CARD, fg=INK, font=(FONT, 10)).pack(side="left")
        self.pb_var = tk.StringVar()
        self.pb = ttk.Combobox(p1, textvariable=self.pb_var, state="readonly", width=22)
        self.pb.pack(side="left", padx=(4, 14))
        ttk.Button(p1, text="♥ Построить карту", style="Mint.TButton",
                   command=self._make_pair).pack(side="left", padx=4)

        p2 = tk.Frame(top, bg=CARD)
        p2.pack(fill="x", padx=14, pady=(0, 10))
        ttk.Button(p2, text="Профиль A", command=lambda: self._show_stored("a")).pack(side="left", padx=(0, 6))
        ttk.Button(p2, text="Профиль B", command=lambda: self._show_stored("b")).pack(side="left", padx=(0, 6))
        ttk.Button(p2, text="Удалить профиль", command=self._delete_profile).pack(side="left")

        boxf = self._card(self.tab_pair)
        boxf.pack(fill="both", expand=True)
        self.pair_text = tk.Text(boxf, bg=CARD, fg=INK, wrap="word", relief="flat",
                                 padx=14, pady=12, font=("Consolas", 10),
                                 highlightthickness=0)
        sb = ttk.Scrollbar(boxf, orient="vertical", command=self.pair_text.yview)
        self.pair_text.configure(yscrollcommand=sb.set)
        self.pair_text.pack(side="left", fill="both", expand=True, padx=(1, 0), pady=1)
        sb.pack(side="right", fill="y")
        self.pair_text.tag_configure("h", foreground=CORAL, font=("Consolas", 11, "bold"))
        self.pair_text.tag_configure("sec", foreground=MINT, font=("Consolas", 10, "bold"))
        self.pair_text.tag_configure("q", foreground=VIOLET)

        btns = tk.Frame(self.tab_pair, bg=BG)
        btns.pack(fill="x", pady=(8, 4))
        ttk.Button(btns, text="Скопировать карту", command=self._copy_pair).pack(side="left")
        ttk.Button(btns, text="Сохранить в txt", command=self._export_pair).pack(side="left", padx=6)

        self.pair_text.insert(
            "1.0",
            "Выбери два сохранённых профиля и нажми «Построить карту».\n\n"
            "Как это работает: приложение сравнивает предпочтительный формат общения и способы "
            "проявления любви двух людей и выдаёт конкретные «переводчики» — что делать, чтобы "
            "другой человек почувствовал заботу.\n"
            "Это не оценка совместимости и не вердикт для пары.", "q")
        self.pair_text.configure(state="disabled")

    def _refresh_profiles(self):
        names = [p.get("name", "—") for p in self.profiles]
        self.pa["values"] = names
        self.pb["values"] = names
        if names:
            if self.pa_var.get() not in names:
                self.pa_var.set(names[0])
            if self.pb_var.get() not in names:
                self.pb_var.set(names[1] if len(names) > 1 else names[0])
        else:
            self.pa_var.set("")
            self.pb_var.set("")

    def _find_profile(self, name):
        return next((p for p in self.profiles if p.get("name") == name), None)

    def _paint_pair(self, txt):
        self.pair_text.configure(state="normal")
        self.pair_text.delete("1.0", "end")
        for line in txt.splitlines():
            if line.startswith("КАРТА ПАРЫ") or line.startswith("РИТУАЛ") or line.startswith("Формат общения") \
                    or line.startswith("Язык любви"):
                self.pair_text.insert("end", line + "\n", "h")
            elif line.strip().startswith(("•", "1.", "2.", "3.", "4.")):
                self.pair_text.insert("end", line + "\n", "sec")
            else:
                self.pair_text.insert("end", line + "\n")
        self.pair_text.configure(state="disabled")

    def _make_pair(self):
        a = self._find_profile(self.pa_var.get())
        b = self._find_profile(self.pb_var.get())
        if not a or not b:
            messagebox.showwarning("Нужны два профиля",
                                   "Сначала сохрани минимум два профиля на вкладке «Я».")
            return
        if a.get("id") == b.get("id") and a.get("name") == b.get("name"):
            messagebox.showinfo("Один и тот же профиль",
                                "Выбери два разных профиля — иначе сравнивать нечего.")
            return
        self._pair_result = pair_report(a, b)
        self._paint_pair(self._pair_result)
        self._set_status("Карта пары построена.")

    def _copy_pair(self):
        txt = getattr(self, "_pair_result", "")
        if txt:
            self.clipboard_clear()
            self.clipboard_append(txt)
            self._set_status("Карта пары скопирована в буфер обмена.")

    def _export_pair(self):
        txt = getattr(self, "_pair_result", "")
        if not txt:
            messagebox.showinfo("Нет карты", "Сначала построй карту пары.")
            return
        path = os.path.join(data_dir(), f"pair_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)
        self._set_status(f"Сохранено: {path}")
        messagebox.showinfo("Сохранено", path)

    def _show_stored(self, which):
        name = self.pa_var.get() if which == "a" else self.pb_var.get()
        prof = self._find_profile(name)
        if prof:
            self._show_summary(prof)

    def _delete_profile(self):
        name = self.pa_var.get()
        prof = self._find_profile(name)
        if not prof:
            return
        if not messagebox.askyesno("Удалить профиль", f"Удалить профиль «{name}» из data/profiles.json?"):
            return
        self.profiles = [p for p in self.profiles if p.get("id") != prof.get("id")]
        save_profiles(self.profiles)
        self._refresh_profiles()
        self._set_status(f"Профиль «{name}» удалён.")

    # ---------------------------------------------------------- вкладка «Что это»
    def _build_about(self):
        txt = (
            "ЧТО ЭТО ТАКОЕ\n\n"
            "Программа «Мост» помогает двум людям сформулировать, как каждый предпочитает разговаривать "
            "и как каждый чувствует заботу, — и показывает конкретные «переводчики» на языке партнёра.\n\n"
            "ЧТО ЗДЕСЬ ЧЕСТНО, А ЧТО НЕТ\n"
            "• «Визуал / аудиал / кинестетик» — это репрезентативные системы НЛП. Идея «ведущего канала» "
            "как устойчивого типа и гипотеза, что подача под канал улучшает понимание (стили обучения), "
            "научной опоры не получили: обзор Pashler, McDaniel, Rohrer & Bjork (2008) и прямые "
            "эксперименты (Rogowsky et al., 2015, 2020) такого эффекта не нашли.\n"
            "  Поэтому здесь шкала называется «предпочтительный формат общения»: это то, что вы сами "
            "отметили себе сейчас, а не диагностика и не тип личности.\n"
            "• «Языки любви» (Чепмен, 1992) — популярная рамка со слабой эмпирической базой: обзоры "
            "(Impett et al., 2024) показывают, что категории не чёткие, люди ценят сразу несколько "
            "языков, а совпадение ведущих языков не предсказывает удовлетворённость. Рамка полезна "
            "как способ поговорить о потребностях — в этом качестве она тут и используется.\n\n"
            "• Что действительно стоит держать в голове: разговор в формуле «наблюдение → чувство → "
            "потребность → просьба» (ненасильственное общение, Розенберг); прикосновения — только "
            "с согласия; никаких процентов совместимости и вердиктов «вам не подходит».\n\n"
            "ПРИВАТНОСТЬ\n"
            "Ответы и профили хранятся только на этом компьютере, в папке data рядом с программой. "
            "Ничего не отправляется в интернет.\n\n"
            "ОГРАНИЧЕНИЯ\n"
            "Это не психотерапия. Если в отношениях есть страх, контроль или насилие — обратитесь к "
            "специалисту или в службу поддержки; советы программы их не заменяют.\n\n"
            "ИСТОЧНИКИ\n"
            "• Pashler H., McDaniel M., Rohrer D., Bjork R. (2008). Learning Styles: Concepts and "
            "Evidence. Psychol Sci Public Interest 9(3):105–119. DOI 10.1111/j.1539-6053.2009.01038.x\n"
            "• Rogowsky B. A. et al. (2015); Rogowsky et al. (2020) — эксперименты со взрослыми и детьми.\n"
            "• Impett E. A. et al. (2024). Popular Psychology Through a Scientific Lens: Evaluating Love "
            "Languages… Current Directions in Psychological Science.\n"
            "• Flicker S. M., Sancier-Barbosa F., Impett E. A. (2025). Revisiting the Five Love Languages "
            "Framework… J Marital Fam Ther. DOI 10.1111/jmft.70078\n"
            "• Розенберг М. «Язык жизни. Ненасильственное общение».\n"
        )
        card = self._card(self.tab_about)
        card.pack(fill="both", expand=True, pady=(10, 6))
        box = tk.Text(card, bg=CARD, fg=INK, wrap="word", relief="flat", padx=16, pady=14,
                      font=(FONT, 10), highlightthickness=0)
        sb = ttk.Scrollbar(card, orient="vertical", command=box.yview)
        box.configure(yscrollcommand=sb.set)
        box.pack(side="left", fill="both", expand=True, padx=(1, 0), pady=1)
        sb.pack(side="right", fill="y")
        box.tag_configure("h", foreground=CORAL, font=(FONT, 11, "bold"))
        box.tag_configure("src", foreground=MUTED, font=(FONT, 9))
        for line in txt.splitlines():
            if line.isupper():
                box.insert("end", line + "\n", "h")
            elif line.startswith("• ") and ("DOI" in line or "Rogowsky" in line or "Розенберг" in line):
                box.insert("end", line + "\n", "src")
            else:
                box.insert("end", line + "\n")
        box.configure(state="disabled")


def selftest():
    """Тихая проверка сборки: считает профиль и пишет data/selftest.txt рядом с exe."""
    answers = {c: 4 for c, _, _ in SENSORY_ITEMS}
    for c, _, k in LOVE_ITEMS:
        answers[c] = 5 if k == "touch" else 3
    prof = build_profile(answers, "selftest", name="Selftest")
    p = os.path.join(data_dir(), "selftest.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write(profile_summary(prof))
        f.write("\n\n---\n\n")
        f.write(pair_report(prof, prof))
    with open(p, "r", encoding="utf-8") as f:
        return 0 if len(f.read()) > 500 else 3


def main():
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    App().mainloop()


if __name__ == "__main__":
    main()
