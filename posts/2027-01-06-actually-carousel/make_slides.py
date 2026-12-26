"""Wed 6 Jan 2027, 6:30pm — the "Actually…" carousel. 9 slides, 1080x1350, lavender / deep purple / Poppins.

First test of the "Actually…" format from the guide's Format bank. All nine slides are approved as written
(Sahiba, Dec 26): wording below is verbatim from the guide. Slide 1 is a text cover (no photo supplied).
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
    dict(n=1, cover=True, head="Every event you’ve ever loved looked effortless.", big="Actually…", sub="Swipe."),
    dict(n=2, top="The perfect timeline.", rest="version 14 went out at 1am."),
    dict(n=3, top="The calm planner smiling at the door.", rest="she’s been up since 4:30 and hasn’t eaten."),
    dict(n=4, top="“We pulled it together in six weeks!”", rest="nobody slept for six weeks."),
    dict(n=5, top="A seated dinner for 200.", rest="the headcount changed three times this week."),
    dict(n=6, top="The sweet parent giving a toast.", rest="an hour before, they tried to redo the seating chart."),
    dict(n=7, top="A smooth load-in.", rest="the truck was 90 minutes late, and nobody noticed because there was a plan B."),
    dict(n=8, top="“Thank you, it was lovely!”", rest="the post-event report is due Friday."),
    dict(n=9, label="The AI part", head="Most of the “actually” is admin.", sub="AI takes that part now. Every Tuesday and Thursday I show you how."),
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
    if s.get("cover"):
        hf = F("700", 66); blocks.append((hf, wrap(d, s["head"], hf, maxw), 80, 0, False))
        bf = F("700", 120); blocks.append((bf, [s["big"]], 140, 50, False))
        sf = F("400", 40); blocks.append((sf, [s["sub"]], 54, 30, False))
    elif s.get("top"):
        tf = F("400", 46); blocks.append((tf, wrap(d, s["top"], tf, maxw), 62, 0, True))
        af = F("700", 64); blocks.append((af, wrap(d, "Actually, " + s["rest"], af, maxw), 82, 44, False))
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
            d.text((M, y), ln, font=f, fill=PUR); y += st
        if r:
            y += 14; d.line([(M, y), (M + 132, y)], fill=HAIR, width=3); y += 26
    chrome(d, s["n"]); return img

def check():
    txt = " ".join(" ".join(str(v) for v in s.values()) for s in SLIDES).lower()
    for banned in ("llc", "inc.", "ltd", "hotel", "hall", "pavilion", "sahiba"):
        assert banned not in txt, banned
    assert [s["n"] for s in SLIDES] == list(range(1, 10))
    assert "version 14" in txt and "90 minutes" in txt and "4:30" in txt and "post-event report" in txt

if __name__ == "__main__":
    check(); os.makedirs(OUT, exist_ok=True)
    for s in SLIDES:
        build(s).save(os.path.join(OUT, f"2027-01-06-actually-{s['n']}.jpg"), quality=95)
    print("ok 9 slides")
