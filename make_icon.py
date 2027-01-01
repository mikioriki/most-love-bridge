# -*- coding: utf-8 -*-
"""Генерация иконок «Мост»: главная и маленькие иконки вкладок."""
import os
import math
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

# ------------------------------------------------ главная иконка (256)
S = 256
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle([8, 8, S - 8, S - 8], radius=52, fill=(255, 179, 71, 255), outline=(255, 107, 107, 255), width=8)
d.arc([44, 92, 212, 236], start=200, end=340, fill=(255, 255, 255, 255), width=16)
d.line([44, 168, 44, 212], fill=(255, 255, 255, 255), width=14)
d.line([212, 168, 212, 212], fill=(255, 255, 255, 255), width=14)
d.line([128, 150, 128, 212], fill=(255, 255, 255, 255), width=10)
d.line([30, 168, 226, 168], fill=(255, 255, 255, 255), width=12)
d.ellipse([62, 66, 94, 98], fill=(255, 107, 107, 255))
d.ellipse([162, 66, 194, 98], fill=(255, 107, 107, 255))
img.resize((64, 64), Image.LANCZOS).save(os.path.join(OUT, "icon.ico"), format="ICO",
                                        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64)])
img.resize((256, 256), Image.LANCZOS).save(os.path.join(OUT, "icon.png"))

# ------------------------------------------------ иконки вкладок (20x20, 2x для резкости)
T = 40  # рисуем 40x40 и уменьшаем до 20


def save(tag, im):
    im.resize((20, 20), Image.LANCZOS).save(os.path.join(OUT, f"tab_{tag}.png"))


# «Я» — цветок
im = Image.new("RGBA", (T, T), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
cx, cy = T / 2, T / 2
for k in range(5):
    a = -math.pi / 2 + k * 2 * math.pi / 5
    px, py = cx + 10 * math.cos(a), cy + 10 * math.sin(a)
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(255, 107, 107, 255))
d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 183, 3, 255))
save("me", im)

# «Пара» — сердце
im = Image.new("RGBA", (T, T), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.ellipse([4, 8, 22, 26], fill=(255, 107, 107, 255))
d.ellipse([18, 8, 36, 26], fill=(255, 107, 107, 255))
d.polygon([(6, 20), (34, 20), (20, 36)], fill=(255, 107, 107, 255))
save("pair", im)

# «Что это» — искра
im = Image.new("RGBA", (T, T), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.polygon([(20, 2), (25, 15), (38, 20), (25, 25), (20, 38), (15, 25), (2, 20), (15, 15)],
          fill=(255, 183, 3, 255))
save("about", im)

print("icons:", sorted(os.listdir(OUT)))
