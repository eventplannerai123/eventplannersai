"""Mon 7 Dec, 6:30pm — "Told exactly which entrance. Still went to the wrong one."

Image Reel from content bank 16 (her story, Sep 30). Her facts only; no venue named.
Headline Poppins SemiBold white, three lines lavender, handle small at the bottom,
last line smaller: the AI Fix #1 teaser. A 1080x1350 panel (deep purple) centred on
the 1080x1920 frame: nothing important in the top 12% / bottom 25%.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "slides")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
PURPLE = (60, 52, 137)
LAVENDER = (206, 203, 246)
WHITE = (255, 255, 255)
P400 = os.path.join(FONTS, "Poppins-400.ttf")
P600 = os.path.join(FONTS, "Poppins-600.ttf")
F = lambda p, s: ImageFont.truetype(p, s)
M = 72
HANDLE = "@aiforeventplanners"

HEADLINE = "Told them exactly where to go.\nThey still went to\nthe wrong entrance."
LINES = [
    "The invitation named the event entrance.",
    "Most guests went to the main doors anyway. Nobody reads an invitation twice.",
    "Two short messages fix it: the day before and the morning of, entrance in the first line.",
]
TEASER = ""  # cut Dec 7 (her call): it did not follow from the entrance story


def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            out.append(cur); cur = w
    if cur: out.append(cur)
    return out


def build():
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    maxw = W - 2 * M
    top, bottom = 250, 1440
    bf, tf = F(P400, 40), F(P400, 32)
    for px in range(64, 40, -2):
        hf = F(P600, px)
        head = []
        for l in HEADLINE.split("\n"):
            head += wrap(d, l, hf, maxw)
        if len(head) == 3:
            break
    else:
        raise SystemExit("headline does not fit")
    print("headline px", px)
    hs, bs, ts = 74, 56, 46
    blocks = [wrap(d, t, bf, maxw) for t in LINES]
    tease = wrap(d, TEASER, tf, maxw) if TEASER else []
    total = len(head) * hs + 60 + sum(len(b) * bs for b in blocks) + 44 * (len(blocks) - 1) + (70 if tease else 0) + ts * len(tease)
    y = top + (bottom - top - total) // 2
    for l in head:
        d.text((M, y), l, font=hf, fill=WHITE); y += hs
    y += 60
    for b in blocks:
        for l in b:
            d.text((M, y), l, font=bf, fill=LAVENDER); y += bs
        y += 44
    if tease:
        y += 26
    for l in tease:
        d.text((M, y), l, font=tf, fill=WHITE); y += ts
    end = y
    f = F(P400, 24)
    d.text(((W - d.textlength(HANDLE, font=f)) / 2, H - 92), HANDLE, font=f, fill=LAVENDER)
    return img, end


def check():
    j = (HEADLINE + " ".join(LINES) + TEASER).lower()
    for b in ("budget", "prompt", "link in bio", "gumroad", "comment "):
        assert b not in j, b
    print("checks pass")


if __name__ == "__main__":
    check()
    os.makedirs(OUT, exist_ok=True)
    img, end = build()
    assert end <= 1440, end
    img.save(os.path.join(OUT, "entrance.jpg"), quality=95)
    print("ends y=", end)
