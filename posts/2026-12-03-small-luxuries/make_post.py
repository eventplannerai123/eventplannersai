"""Thu 3 Dec hook test — "Small luxuries I refuse to give up on event day."

The same five lines in two image Reels, only the TITLE differs (the hook test of
the Nov 24 advice-burn pair, run again on a list):

  A  "Small luxuries I refuse to give up on event day."
  B  "[her hours] hours on my feet. Five small luxuries I won't give up."

Both go to her Wed 2 morning to upload as TRIAL Reels on Thu 3; neither goes to
TikTok or Facebook until a winner is picked (Fri 6 comparison). Deep purple
ground, lavender boxes, Poppins, as the other planner lists.

**THE FIVE LINES ARE HERS**, picked from a draft of eight on Tue 1 Dec with her
edits: "shoes" became "flats", "snack" was removed, "bathroom breaks" was added.
B's hours figure is hers too and is not invented: until she sends it, B is not
built.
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

TITLE_A = "Small luxuries I\nrefuse to give up\non event day."
TITLE_B = "{hours} hours on my feet.\nFive small luxuries\nI won’t give up."
TITLE = TITLE_A

LINES = [
    "Flats I’ve already broken in.",
    "A real coffee before doors open.",
    "Five minutes alone in the empty room.",
    "A phone charger that never leaves my bag.",
    "Bathroom breaks.",
]

PAD_X, PAD_Y, GAP = 38, 30, 24
RADIUS = 26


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


def layout(d, title_px, box_px):
    maxw = W - 2 * M
    tf = F(P600, title_px)
    title = []
    for line in TITLE.split("\n"):
        title += wrap(d, line, tf, maxw)
    tstep = int(title_px * 1.16)

    bf = F(P400, box_px)
    bstep = int(box_px * 1.34)
    inner = maxw - 2 * PAD_X
    boxes = [wrap(d, t, bf, inner) for t in LINES]
    bh = [len(b) * bstep + 2 * PAD_Y for b in boxes]

    total = (len(title) * tstep + int(title_px * 0.80)
             + sum(bh) + GAP * (len(boxes) - 1))
    return (tf, title, tstep, bf, bstep, boxes, bh), total, len(title)


def build():
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    # THE SAFE ZONES ARE THE LAYOUT, not a check afterwards. Nothing
    # important in the top 12% (230px) or the bottom 25% (from 1440), where
    # TikTok's caption and buttons sit — and on this format the boxes ARE the
    # content, so the whole block is centred inside that band rather than in
    # the frame. Centring in the frame put the last box at y=1499.
    top, bottom = 250, 1440
    budget = bottom - top

    # The title carries its own break, so a size that re-wraps it is the wrong
    # size however well the block fits. Both sizes come down together.
    written = len(TITLE.split("\n"))
    for title_px in range(86, 43, -2):
        box_px = max(28, int(title_px * 0.46))
        parts, total, nlines = layout(d, title_px, box_px)
        if total <= budget and nlines == written:
            break
    else:
        raise SystemExit("the list does not fit")

    tf, title, tstep, bf, bstep, boxes, bh = parts
    y = top + (budget - total) // 2

    for ln in title:
        d.text((M, y), ln, font=tf, fill=WHITE)
        y += tstep
    y += int(title_px * 0.80)

    for lines, h in zip(boxes, bh):
        d.rounded_rectangle([M, y, W - M, y + h], radius=RADIUS, fill=LAVENDER)
        ty = y + PAD_Y
        for ln in lines:
            d.text((M + PAD_X, ty), ln, font=bf, fill=PURPLE)
            ty += bstep
        y += h + GAP
    y -= GAP

    hf = F(P400, 24)
    d.text(((W - d.textlength(HANDLE, font=hf)) / 2, H - 92), HANDLE,
           font=hf, fill=LAVENDER)
    return img, title_px, box_px, y


def check():
    assert len(LINES) == 5, "the format is five lines"
    joined = (TITLE_A + " " + TITLE_B + " " + " ".join(LINES)).lower()
    for banned in ("budget", "prompt", "chatgpt", "link in bio", "gumroad", "comment "):
        assert banned not in joined, f"no CTA or AI demo: found {banned!r}"
    assert "snack" not in joined, "she removed the snack line"
    print(f"checks pass: {len(LINES)} lines, longest {max(len(l) for l in LINES)} chars")


def main():
    import sys
    global TITLE
    check()
    os.makedirs(OUT, exist_ok=True)
    versions = {"a": TITLE_A}
    if len(sys.argv) > 1:
        hours = sys.argv[1]
        assert hours.replace(".", "", 1).isdigit(), "pass her hours figure as a number"
        versions["b"] = TITLE_B.format(hours=hours)
    for v, title in versions.items():
        TITLE = title
        img, tpx, bpx, end_y = build()
        assert img.size == (W, H)
        assert end_y <= 1440, f"{v}: the last box ends at {end_y}, inside the bottom 25%"
        p = os.path.join(OUT, f"small-luxuries-{v}.jpg")
        img.save(p, quality=95)
        print(f"{v}: title {tpx}px, boxes {bpx}px, ends y={end_y} -> {os.path.basename(p)}")


if __name__ == "__main__":
    main()
