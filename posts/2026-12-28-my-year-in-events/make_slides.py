"""Wed 30 Dec — "My year in events, Wrapped." 10 slides, 1080x1350, brand lavender/deep purple/Poppins.

Her Wrapped rewrite, approved wording (Sat 26 Dec): she kept the four lines that go beyond what she had
told us ("Fix I'll never stop ordering", "written clearly in the invite", "Glad it was there",
"the one I still think about"). No names, venues or clients. Slide 6 is the ambulance slide (caption hook).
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
    dict(n=1, head="My year in\nevents,\nWrapped.", sub="Slide 6 is the one I still think about."),
    dict(n=2, big="2", line="Conference breakfasts where the scrambled eggs came out runny. Nobody complained. Everyone remembered."),
    dict(n=3, big="1", line="Fix I’ll never stop ordering: frittata or quiche. They hold up for the whole service. Scrambled eggs don’t."),
    dict(n=4, big="1", line="Plate left on the station, with a line still waiting. Every event needs one person who owns the food."),
    dict(n=5, big="1", line="Entrance, written clearly in the invite. Guests still went to the other one."),
    dict(n=6, big="1", line="Ambulance. After that, everything else this year was small stuff."),
    dict(n=7, big="5%", line="Of every budget set aside with no name on it. Used once. Glad it was there."),
    dict(n=8, big="1", line="Rain plan I actually had to use. Decided on day one, not the morning of."),
    dict(n=9, label="Lesson of the year", head="If you don’t write down what success looks like before the event, you can’t prove it after."),
    dict(n=10, label="Next year", head="Less time in spreadsheets, more time in the room.",
         sub="AI takes the timelines, vendor emails and budget updates. I show you how every Tuesday and Thursday."),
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
    blocks = []  # (font, lines, step, gap)
    if s.get("big"):
        bp = 300 if len(s["big"]) == 1 else 260
        blocks.append((F("700", bp), [s["big"]], int(bp * 1.0), 0))
        lf = F("600", 46); blocks.append((lf, wrap(d, s["line"], lf, maxw), 64, 26))
    else:
        if s.get("label"):
            lf = F("600", 34); blocks.append((lf, [s["label"].upper()], 46, 0))
        hp = 92 if s["n"] == 1 else 60
        hf = F("700", hp); lines = []
        for para in s["head"].split("\n"): lines += wrap(d, para, hf, maxw)
        blocks.append((hf, lines, int(hp * 1.2), 24 if s.get("label") else 0))
        if s.get("sub"):
            sf = F("400", 38); blocks.append((sf, wrap(d, s["sub"], sf, maxw), 54, 40))
    total = sum(g + len(l) * st for _, l, st, g in blocks)
    assert total <= bot - top, f"slide {s['n']} overflows: {total}"
    y = top + (bot - top - total) // 2
    for f, lines, st, g in blocks:
        y += g
        for ln in lines:
            d.text((M, y), ln, font=f, fill=PUR); y += st
    chrome(d, s["n"]); return img

def check():
    txt = " ".join(" ".join(str(v) for v in s.values()) for s in SLIDES).lower()
    for banned in ("llc", "inc.", "ltd", "hotel", "hall", "pavilion", "sahiba"):
        assert banned not in txt, banned
    assert [s["n"] for s in SLIDES] == list(range(1, 11))
    assert "ambulance" in SLIDES[5]["line"].lower() and "6" in SLIDES[0]["sub"]
    assert "budget" in SLIDES[6]["line"].lower()

if __name__ == "__main__":
    check(); os.makedirs(OUT, exist_ok=True)
    for s in SLIDES:
        build(s).save(os.path.join(OUT, f"2026-12-30-my-year-wrapped-{s['n']}.jpg"), quality=95)
    print("ok 10 slides")
