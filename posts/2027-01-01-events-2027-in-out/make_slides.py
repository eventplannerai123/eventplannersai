"""Fri 1 Jan 2027, 6:30pm — "Events in 2027: what's in, what's out." 9 slides, 1080x1350, lavender / deep purple / Poppins.

Format: In & Out list. Content type: expert opinion. Wording is her approved list, verbatim (Sahiba, Dec 30). No names,
venues or clients. Each slide 2-8 pairs one IN with one OUT; the OUT is struck through.
"""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "build", "fonts"); OUT = os.path.join(HERE, "slides")
W, H = 1080, 1350
LAV, PUR, HAIR, WHITE = (206, 203, 246), (60, 52, 137), (176, 172, 228), (255, 255, 255)
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f"Poppins-{w}.ttf"), s)
M = 72; HANDLE = "@aiforeventplanners"

SLIDES = [
    dict(n=1, cover=True, head="Events in 2027: what\u2019s in, what\u2019s out.", sub="17 years in, here\u2019s my list."),
    dict(n=2, i="Mocktail menus as good as the cocktails.", o="Soda as the \u201cnon-drinker option.\u201d"),
    dict(n=3, i="Quiet rooms at conferences.", o="10 straight hours of sessions."),
    dict(n=4, i="20-minute keynotes.", o="Hour-long talks nobody finishes."),
    dict(n=5, i="Swag people actually use, or none at all.", o="Tote bags that go straight in the trash."),
    dict(n=6, i="QR check-in.", o="A line at the registration table."),
    dict(n=7, i="A contingency line in every budget.", o="\u201cWe\u2019ll figure it out if it rains.\u201d"),
    dict(n=8, i="AI drafting the vendor follow-ups.", o="Answering emails at 11pm."),
    dict(n=9, close=True, head="What would you add to the list?",
         sub="Every Tuesday and Thursday I show you how to put the AI part to work."),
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

def pill(d, x, y, label, filled):
    f = F("700", 34); w = int(d.textlength(label, font=f)) + 56; h = 56
    if filled:
        d.rounded_rectangle([x, y, x + w, y + h], radius=28, fill=PUR); d.text((x + 28, y + 6), label, font=f, fill=WHITE)
    else:
        d.rounded_rectangle([x, y, x + w, y + h], radius=28, outline=PUR, width=4); d.text((x + 28, y + 6), label, font=f, fill=PUR)
    return h

def build(s):
    img = Image.new("RGB", (W, H), LAV); d = ImageDraw.Draw(img)
    maxw = W - 2 * M; top, bot = 210, H - 190
    if s.get("cover") or s.get("close"):
        hp = 84 if s.get("cover") else 70
        hf = F("700", hp); sf = F("400", 44)
        hl = wrap(d, s["head"], hf, maxw); sl = wrap(d, s["sub"], sf, maxw)
        total = len(hl) * int(hp * 1.2) + 40 + len(sl) * 62
        assert total <= bot - top, s["n"]
        y = top + (bot - top - total) // 2
        for ln in hl: d.text((M, y), ln, font=hf, fill=PUR); y += int(hp * 1.2)
        y += 40
        for ln in sl: d.text((M, y), ln, font=sf, fill=PUR); y += 62
    else:
        f = F("700", 62); step = 80
        il, ol = wrap(d, s["i"], f, maxw), wrap(d, s["o"], f, maxw)
        total = 56 + 26 + len(il) * step + 90 + 56 + 26 + len(ol) * step
        assert total <= bot - top, f"slide {s['n']} {total}"
        y = top + (bot - top - total) // 2
        pill(d, M, y, "IN", True); y += 56 + 26
        for ln in il: d.text((M, y), ln, font=f, fill=PUR); y += step
        y += 90
        pill(d, M, y, "OUT", False); y += 56 + 26
        of = F("600", 62)
        for ln in ol:
            d.text((M, y), ln, font=of, fill=(120, 114, 190))
            yy = y + int(step * 0.52); d.line([(M, yy), (M + d.textlength(ln, font=of), yy)], fill=(120, 114, 190), width=6)
            y += step
    chrome(d, s["n"]); return img

def check():
    txt = " ".join(" ".join(str(v) for v in s.values()) for s in SLIDES).lower()
    for banned in ("llc", "inc.", "ltd", "hotel", "hall", "pavilion", "sahiba"):
        assert banned not in txt, banned
    assert [s["n"] for s in SLIDES] == list(range(1, 10))
    assert SLIDES[1]["i"].startswith("Mocktail") and SLIDES[7]["i"].startswith("AI drafting")

if __name__ == "__main__":
    check(); os.makedirs(OUT, exist_ok=True)
    for s in SLIDES:
        build(s).save(os.path.join(OUT, f"2027-01-01-in-out-{s['n']}.jpg"), quality=95)
    print("ok 9 slides")
