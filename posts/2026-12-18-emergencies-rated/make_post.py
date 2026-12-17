"""Fri 18 Dec test Reel (Instagram only): "6 event-day emergencies, rated 1 to 10 by how stressed I get."

Content bank item 47. One image, a title and five rows, each with a stress score in a badge
(list Reels' look: deep purple ground, lavender boxes, Poppins). THE SCORES ARE HERS TO SET:
the first, third and last come from the bank's own example (cake early 2, slides 6, truck 9);
the other two and every score are CC's draft until she approves or edits them.
No BUDGET line, no prompt, no sales line, no names.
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
P700 = os.path.join(FONTS, "Poppins-700.ttf")
F = lambda p, s: ImageFont.truetype(p, s)
M = 72
HANDLE = "@aiforeventplanners"

TITLE = "6 event-day emergencies,\nrated 1 to 10 by how\nstressed I get."

ROWS = [
    ("The cake arrives early.", 2),
    ("The headcount changes at 4pm.", 4),
    ("The speaker\u2019s slides won\u2019t load.", 6),
    ("The caterer is 20 meals short.", 8),
    ("The truck is late.", 9),
    ("An ambulance needs to be called.", 10),
]

PAD_X, PAD_Y, GAP = 38, 22, 18
RADIUS = 26
BADGE = 92
BOX_PX = 38


def main():
    joined = (TITLE + " " + " ".join(t for t, _ in ROWS)).lower()
    for banned in ("budget", "prompt", "chatgpt", "link in bio", "gumroad", "comment ", "trial"):
        assert banned not in joined, banned
    assert len(ROWS) == 6 and [s for _, s in ROWS] == sorted(s for _, s in ROWS)
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    tf = F(P600, 62)
    tstep = int(62 * 1.16)
    bf = F(P400, BOX_PX)
    bstep = int(BOX_PX * 1.34)
    maxw = W - 2 * M
    textw = maxw - 2 * PAD_X - BADGE - 30

    def wrap(text):
        out, cur = [], ""
        for w in text.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=bf) <= textw:
                cur = t
            else:
                out.append(cur); cur = w
        out.append(cur)
        return out

    wrapped = [wrap(t) for t, _ in ROWS]
    heights = [max(len(w) * bstep + 2 * PAD_Y, BADGE + 2 * 24) for w in wrapped]
    title_lines = TITLE.split("\n")
    for ln in title_lines:
        assert d.textlength(ln, font=tf) <= maxw, ln
    total = len(title_lines) * tstep + 36 + sum(heights) + GAP * (len(ROWS) - 1)
    top, bottom = 250, 1440
    assert total <= bottom - top, total
    y = top + (bottom - top - total) // 2
    for ln in title_lines:
        d.text((M, y), ln, font=tf, fill=WHITE)
        y += tstep
    y += 36
    for lines, h, (_, score) in zip(wrapped, heights, ROWS):
        d.rounded_rectangle([M, y, W - M, y + h], radius=RADIUS, fill=LAVENDER)
        ty = y + (h - len(lines) * bstep) // 2 + 2
        for ln in lines:
            d.text((M + PAD_X, ty), ln, font=bf, fill=PURPLE)
            ty += bstep
        cx = W - M - PAD_X - BADGE // 2
        cy = y + h // 2
        d.ellipse([cx - BADGE // 2, cy - BADGE // 2, cx + BADGE // 2, cy + BADGE // 2], fill=PURPLE)
        nf = F(P700, 48)
        s = str(score)
        tw = d.textlength(s, font=nf)
        d.text((cx - tw / 2, cy - 34), s, font=nf, fill=WHITE)
        y += h + GAP
    end_y = y - GAP
    assert end_y <= 1440, end_y
    hf = F(P400, 24)
    d.text(((W - d.textlength(HANDLE, font=hf)) / 2, H - 92), HANDLE, font=hf, fill=LAVENDER)
    os.makedirs(OUT, exist_ok=True)
    img.save(os.path.join(OUT, "emergencies-rated.jpg"), quality=95)
    print("ends y", end_y, "total", total)


if __name__ == "__main__":
    main()
