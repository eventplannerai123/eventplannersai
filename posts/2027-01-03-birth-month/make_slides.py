"""Sun 3 Jan 2027, 6:30pm: "Your 2027 event planner energy, by birth month." 13 slides, 1080x1350, brand look.

Approved as written by Sahiba (Jan 1): cover + one month per slide. Format: birth-month carousel.
Content type: identity/relatable. No names, venues or clients.
"""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "build", "fonts"); OUT = os.path.join(HERE, "slides")
W, H = 1080, 1350
LAV, PUR, HAIR = (206, 203, 246), (60, 52, 137), (176, 172, 228)
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f"Poppins-{w}.ttf"), s)
M = 72; HANDLE = "@aiforeventplanners"

MONTHS = [
    ("January", "has a backup outfit in the car, and a backup for the backup."),
    ("February", "answers the client in 4 minutes, even on vacation."),
    ("March", "owns 14 extension cords and knows where every one is."),
    ("April", "the calmest person in the room because she panicked at 5am."),
    ("May", "color-codes the run of show, then color-codes the color code."),
    ("June", "remembers every guest\u2019s dietary note. Forgets her own lunch."),
    ("July", "can spot a missing table number from across the ballroom."),
    ("August", "says \u201clet me check and get back to you\u201d and actually does."),
    ("September", "has a spreadsheet for her spreadsheets."),
    ("October", "walks 20,000 steps on event day and calls it a light one."),
    ("November", "the first one in, the last one out, and somehow still smiling."),
    ("December", "plans everyone\u2019s holiday party and forgets her own."),
]
SLIDES = [dict(n=1, cover=True)] + [dict(n=i + 2, month=m, line=t) for i, (m, t) in enumerate(MONTHS)]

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

def arrow(d, x, y, length, h, w=8):
    """Right arrow drawn as shapes (Poppins has no reliable arrow glyph)."""
    d.line([(x, y), (x + length, y)], fill=PUR, width=w)
    d.polygon([(x + length + 6, y), (x + length - h, y - h), (x + length - h, y + h)], fill=PUR)

def build(s):
    img = Image.new("RGB", (W, H), LAV); d = ImageDraw.Draw(img)
    maxw = W - 2 * M; top, bot = 210, H - 190
    if s.get("cover"):
        hf = F("700", 92); lines = wrap(d, "Your 2027 event planner energy, by birth month.", hf, maxw)
        sf = F("600", 54)
        total = len(lines) * 110 + 70 + 70
        y = top + (bot - top - total) // 2
        for ln in lines:
            d.text((M, y), ln, font=hf, fill=PUR); y += 110
        y += 70
        d.text((M, y), "Find yours", font=sf, fill=PUR)
        arrow(d, M + d.textlength("Find yours", font=sf) + 28, y + 42, 70, 18)
    else:
        lf = F("600", 34); mf = F("700", 120); bf = F("500" if os.path.exists(os.path.join(FONTS, "Poppins-500.ttf")) else "400", 52)
        body = wrap(d, s["line"][0].upper() + s["line"][1:], bf, maxw)
        total = 46 + 20 + 140 + 30 + len(body) * 72
        assert total <= bot - top, f"slide {s['n']} overflows: {total}"
        y = top + (bot - top - total) // 2
        d.text((M, y), "BORN IN", font=lf, fill=PUR); y += 66
        d.text((M, y), s["month"], font=mf, fill=PUR); y += 140 + 30
        for ln in body:
            d.text((M, y), ln, font=F("400", 52), fill=PUR); y += 72
    chrome(d, s["n"]); return img

def check():
    txt = " ".join(" ".join(str(v) for v in s.values()) for s in SLIDES).lower()
    for banned in ("llc", "inc.", "ltd", "hotel", "pavilion", "sahiba"):
        assert banned not in txt, banned
    assert [s["n"] for s in SLIDES] == list(range(1, 14))
    assert [m for m, _ in MONTHS] == ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    check(); os.makedirs(OUT, exist_ok=True)
    for s in SLIDES:
        build(s).save(os.path.join(OUT, f"2027-01-03-birth-month-{s['n']}.jpg"), quality=95)
    print("ok 13 slides")
