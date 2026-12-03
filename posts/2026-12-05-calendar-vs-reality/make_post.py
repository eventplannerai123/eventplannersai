"""Sat 5 Dec, 6:30pm — "What my calendar said vs what actually happened."

Planner-life Saturday image Reel: one image held 10 seconds with music and no
voiceover on Instagram and Facebook; TikTok takes the same image as a photo post.
Deep purple #3C3489 frame, lavender #CECBF6 panels, Poppins.

**THE DAY IS A DRAFT SHE APPROVED UNEDITED ("approved", Thu 3 Dec).** She asked
for a draft of one real event day to edit (the guide's YOU line wanted her own
calendar entries by Wed 2) and approved it as written, so every fact on the
image is that approved draft split into the guide's two columns: the left is
the slot as the calendar had it, the right is what happened. Nothing is added.

The guide's brief: the first left-hand entry carries the number from her day; the
caption gets one line from the day with its number.

NO BUDGET, prompt or sales line: planner life, no AI demo.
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

M, GAPX, GAPY = 48, 20, 14
HANDLE = "@aiforeventplanners"
TITLE = "What my calendar said\nvs what actually happened."
LEFT_HEAD, RIGHT_HEAD = "What my calendar said", "What actually happened"

ROWS = [  # (calendar said, what happened) — her approved draft, split in two
    ("6:00am", "Load-in", "The truck arrived at 7:40."),
    ("7:00am", "Staff briefing", "Two of the six iPads wouldn’t turn on."),
    ("8:30am", "Doors", "The photo booth was still setting up."),
    ("10:00am", "Keynote", "The speaker’s slides were on the wrong laptop."),
    ("1:00pm", "Lunch service", "The caterer was 20 minutes behind."),
    ("5:30pm", "Wrap", "I ate my first thing of the day, standing up."),
]
PAD_X, PAD_Y, RADIUS = 26, 20, 24


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def build(body_px):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    colw = (W - 2 * M - GAPX) // 2
    inner = colw - 2 * PAD_X
    bf, bfb = F(P400, body_px), F(P600, body_px)
    step = int(body_px * 1.30)

    rows = []
    for t, what, did in ROWS:
        ll = wrap(d, what, bfb, inner)
        rl = wrap(d, did, bf, inner)
        n = max(1 + len(ll), len(rl))
        rows.append((t, ll, rl, n * step + 2 * PAD_Y))

    tpx = 62
    tf = F(P600, tpx)
    tl = TITLE.split("\n")
    tstep = int(tpx * 1.16)
    hf = F(P600, int(body_px * 0.92))
    head_h = int(body_px * 0.92 * 1.5)
    total = (len(tl) * tstep + 34 + head_h + 12
             + sum(r[3] for r in rows) + GAPY * (len(rows) - 1))
    top, bottom = 250, 1440
    assert total <= bottom - top, f"does not fit: {total} > {bottom - top}"
    y = top + ((bottom - top) - total) // 2
    for ln in tl:
        d.text((M, y), ln, font=tf, fill=WHITE)
        y += tstep
    y += 34
    d.text((M + 4, y), LEFT_HEAD, font=hf, fill=LAVENDER)
    d.text((M + colw + GAPX + 4, y), RIGHT_HEAD, font=hf, fill=LAVENDER)
    y += head_h + 12
    last = len(rows) - 1
    for i, (t, ll, rl, h) in enumerate(rows):
        lx, rx = M, M + colw + GAPX
        d.rounded_rectangle([lx, y, lx + colw, y + h], radius=RADIUS, fill=LAVENDER)
        fill_r = WHITE if i == last else LAVENDER   # the last slot is where it lands
        d.rounded_rectangle([rx, y, rx + colw, y + h], radius=RADIUS, fill=fill_r)
        ty = y + PAD_Y
        d.text((lx + PAD_X, ty), t, font=bfb, fill=PURPLE)
        ty += step
        for ln in ll:
            d.text((lx + PAD_X, ty), ln, font=bf, fill=PURPLE)
            ty += step
        ty = y + PAD_Y
        for ln in rl:
            d.text((rx + PAD_X, ty), ln, font=bf, fill=PURPLE)
            ty += step
        y += h + GAPY
    y -= GAPY
    hdl = F(P400, 24)
    d.text(((W - d.textlength(HANDLE, font=hdl)) / 2, H - 92), HANDLE, font=hdl, fill=LAVENDER)
    return img, y


def check():
    assert len(ROWS) == 6
    assert "7:40" in ROWS[0][2], "the first entry carries the number from her day"
    joined = (TITLE + " " + " ".join(" ".join(r) for r in ROWS)).lower()
    for banned in ("budget", "prompt", "chatgpt", "gumroad", "link in bio", "comment "):
        assert banned not in joined, banned


def main():
    check()
    os.makedirs(OUT, exist_ok=True)
    for body_px in range(36, 25, -1):
        try:
            img, end_y = build(body_px)
            break
        except AssertionError:
            continue
    else:
        raise SystemExit("does not fit")
    assert end_y <= 1440, end_y
    p = os.path.join(OUT, "calendar-vs-reality.jpg")
    img.save(p, quality=95)
    print(f"body {body_px}px, ends y={end_y} -> {os.path.basename(p)}")


if __name__ == "__main__":
    main()
