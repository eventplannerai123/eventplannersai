"""Thu 31 Dec 2026, 6:30pm — "Things event planners are leaving in this year." 8 slides, 1080x1350, lavender / deep purple / Poppins.

Wording is the guide's slide list (Sahiba edits Wed 30). Each item is struck through.
No names, venues or clients.
"""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "build", "fonts"); OUT = os.path.join(HERE, "slides")
W, H = 1080, 1350
LAV, PUR, HAIR = (206, 203, 246), (60, 52, 137), (176, 172, 228)
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f"Poppins-{w}.ttf"), s)
M = 72; HANDLE = "@aiforeventplanners"

SLIDES = [
    dict(n=1, cover=True, head="Things event planners are leaving in this year.", big="", sub="Slide 5 is the hardest one."),
    dict(n=2, leave="Answering emails at 11pm."),
    dict(n=3, leave="Copying vendor dates into a spreadsheet by hand."),
    dict(n=4, leave="Saying \u201cno problem\u201d when it is a problem."),
    dict(n=5, leave="Skipping lunch on event day."),
    dict(n=6, leave="Building every timeline from a blank page."),
    dict(n=7, leave="Being the last one to eat."),
    dict(n=8, label="The AI part", head="Half of these are admin.", sub="AI takes that part now. Every Tuesday and Thursday I show you how."),
]

def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur] if cur else out

def chrome(d, n):
    bf = F("700", 30); r = 32; cx, cy = M + r, 118
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=PUR, width=3)
    d.text((cx - d.textlength(str(n), font=bf) / 2, cy - 23), str(n), font=bf, fill=PUR)
    d.line([(M, H - 150), (W - M, H - 150)], fill=HAIR, width=2)
    wf, hf = F("700", 34), F("400", 24)
    ep = d.textlength("EP", font=wf); sr = 13
    ex, ey = (W - (ep + 10 + sr * 2)) / 2, H - 112
    d.text((ex, ey), "EP", font=wf, fill=PUR)
    sx, sy = ex + ep + 10 + sr, ey + 34 * 0.62; wt = sr * 0.30
    d.polygon([(sx, sy - sr), (sx + wt, sy - wt), (sx + sr, sy), (sx + wt, sy + wt), (sx, sy + sr), (sx - wt, sy + wt), (sx - sr, sy), (sx - wt, sy - wt)], fill=PUR)
    d.text(((W - d.textlength(HANDLE, font=hf)) / 2, H - 64), HANDLE, font=hf, fill=PUR)

def build(s):
    img = Image.new("RGB", (W, H), LAV); d = ImageDraw.Draw(img)
    maxw = W - 2 * M; top, bot = 210, H - 190
    blocks = []  # (font, lines, step, gap, rule_after)
    strike = None
    if s.get("cover"):
        hf = F("700", 78); blocks.append((hf, wrap(d, s["head"], hf, maxw), 96, 0, False))
        sf = F("400", 44); blocks.append((sf, [s["sub"]], 60, 50, False))
    elif s.get("leave"):
        lf = F("600", 34); blocks.append((lf, ["LEAVING BEHIND"], 46, 0, False))
        hf = F("700", 76); lines = wrap(d, s["leave"], hf, maxw)
        blocks.append((hf, lines, 98, 28, False)); strike = (hf, lines, 98)
    else:
        lf = F("600", 34); blocks.append((lf, [s["label"].upper()], 46, 0, False))
        hf = F("700", 72); blocks.append((hf, wrap(d, s["head"], hf, maxw), 90, 24, False))
        sf = F("400", 42); blocks.append((sf, wrap(d, s["sub"], sf, maxw), 58, 40, False))
    total = sum(g + len(l) * st + (40 if r else 0) for _, l, st, g, r in blocks)
    assert total <= bot - top, f"slide {s['n']} overflows: {total}"
    y = top + (bot - top - total) // 2
    for f, lines, st, g, r in blocks:
        y += g
        for ln in lines:
            d.text((M, y), ln, font=f, fill=PUR)
            if strike and lines is strike[1]:
                yy = y + int(st * 0.52); d.line([(M, yy), (M + d.textlength(ln, font=f), yy)], fill=PUR, width=7)
            y += st
        if r:
            y += 14; d.line([(M, y), (M + 132, y)], fill=HAIR, width=3); y += 26
    chrome(d, s["n"]); return img

def check():
    txt = " ".join(" ".join(str(v) for v in s.values()) for s in SLIDES).lower()
    for banned in ("llc", "inc.", "ltd", "hotel", "hall", "pavilion", "sahiba"):
        assert banned not in txt, banned
    assert [s["n"] for s in SLIDES] == list(range(1, 9))

if __name__ == "__main__":
    check(); os.makedirs(OUT, exist_ok=True)
    for s in SLIDES:
        build(s).save(os.path.join(OUT, f"2026-12-31-leaving-{s['n']}.jpg"), quality=95)
    print("ok 8 slides")
