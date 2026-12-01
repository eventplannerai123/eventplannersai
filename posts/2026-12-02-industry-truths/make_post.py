"""Wed 2 Dec, 12:30pm — "Things I'd say about the events industry if I wasn't trying to be nice."

The third planner list Reel, same format as Mon 23's and Wed 25's: one image, a
title and short lines in boxes, held 8-10 seconds as a Reel with music on
Instagram and Facebook, and the same image as a photo post on TikTok. Deep
purple #3C3489 ground, lavender #CECBF6 boxes, Poppins.

**THE LINES ARE HERS, CHOSEN MON 30 NOV / TUE 1 DEC FROM A LIST OF TEN.** She
picked six; the format takes at most five, so one had to go. **"Under-promise
and over-deliver" was dropped** because it is already a line on the Nov 24
"advice I'd burn" Reels, and this account does not run the same line twice in
a week. Her five: nobody read the email, the run of show, the headcount,
the centerpieces, "can you just".

Lines use the fuller wording of the option she picked rather than her
shorthand ("Nobody read the email" became the option's own two sentences).
That is the one editorial call in this build, flagged to her on the hand-over.

NO BUDGET LINE, no prompt, no sales line. A planner-life list.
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

TITLE = "Things I’d say about\nthe events industry if\nI wasn’t trying to be nice."

LINES = [
    "Nobody read the email. Everyone has an opinion about it.",
    "The run of show is not a suggestion.",
    "“We’ll know the headcount soon” means we won’t.",
    "Nobody remembers the centerpieces. They remember the line at check-in.",
    "“Can you just…” is never just.",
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
    assert not any("promise" in l.lower() for l in LINES), \
        "under-promise/over-deliver was already on the Nov 24 Reels"
    joined = (TITLE + " " + " ".join(LINES)).lower()
    for banned in ("budget", "prompt", "chatgpt", "link in bio", "gumroad", "comment "):
        assert banned not in joined, f"no CTA or AI demo: found {banned!r}"
    print(f"checks pass: {len(LINES)} lines, longest {max(len(l) for l in LINES)} chars")


def main():
    check()
    os.makedirs(OUT, exist_ok=True)
    img, tpx, bpx, end_y = build()
    assert img.size == (W, H)
    # Nothing important in the top 12% or the bottom 25% is the safe-zone
    # rule; the boxes are the content, so the last one has to clear 1440.
    assert end_y <= 1440, f"the last box ends at {end_y}, inside the bottom 25%"
    p = os.path.join(OUT, "industry-truths.jpg")
    img.save(p, quality=95)
    print(f"title {tpx}px, boxes {bpx}px, ends y={end_y} -> {os.path.basename(p)}")


if __name__ == "__main__":
    main()
