"""Sun 6 Dec, 12:30pm — weekly cheat sheet: "The final 72 hours before load-in."

First of the Sunday cheat sheets (guide, Nov 29 rule): one screen a planner would come
back to, brand look, still-image Reel with music on Instagram and Facebook, photo post
on TikTok. No demo, no selling, no BUDGET line, no prompt.

DRAFT FOR HER TO CHECK: the guide says she checks every number and line before it
posts, since it carries her name as a 17-year planner. The checklist items below are
general practice drafted here, not her stories; she edits freely.
Deep purple #3C3489 ground, lavender #CECBF6 boxes, Poppins. Content sits inside the
safe band y 250-1440 (top 12%, bottom 25%).
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "slides")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
PURPLE = (60, 52, 137)
LAVENDER = (206, 203, 246)
P400 = os.path.join(FONTS, "Poppins-400.ttf")
P600 = os.path.join(FONTS, "Poppins-600.ttf")
P700 = os.path.join(FONTS, "Poppins-700.ttf")
F = lambda p, s: ImageFont.truetype(p, s)

M = 72
TITLE = "The final 72 hours\nbefore load-in."
BLOCKS = [
    ("72 hours out", ["Final headcount to the caterer, in writing.",
                      "Every vendor's arrival time, confirmed in writing."]),
    ("48 hours out", ["Floor plan checked against the BEO.",
                      "Power and Wi-Fi details confirmed with the venue."]),
    ("24 hours out", ["Day-of contact list sent to every vendor.",
                      "Printed run of show, loading dock and parking sorted."]),
    ("Morning of", ["Arrive before the first vendor does."]),
]
PAD_X, PAD_Y, GAP = 38, 26, 22
RADIUS = 26
TOP, BOT = 250, 1440


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def build(title_px, head_px, body_px):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    maxw = W - 2 * M
    tf, hf, bf = F(P600, title_px), F(P700, head_px), F(P400, body_px)
    tstep, hstep, bstep = int(title_px * 1.16), int(head_px * 1.25), int(body_px * 1.34)
    inner = maxw - 2 * PAD_X
    boxes = []
    for head, items in BLOCKS:
        lines = [wrap(d, "• " + it, bf, inner) for it in items]
        n = sum(len(l) for l in lines)
        boxes.append((head, lines, hstep + n * bstep + 2 * PAD_Y + 6 * (len(items) - 1)))
    title = TITLE.split("\n")
    total = len(title) * tstep + int(title_px * 0.7) + sum(b[2] for b in boxes) + GAP * (len(boxes) - 1)
    y = TOP
    assert total <= BOT - TOP, f"does not fit: {total} > {BOT - TOP}"
    y = TOP + (BOT - TOP - total) // 2
    for t in title:
        d.text((M, y), t, font=tf, fill=LAVENDER); y += tstep
    y += int(title_px * 0.7)
    for head, lines, h in boxes:
        d.rounded_rectangle([M, y, W - M, y + h], radius=RADIUS, fill=LAVENDER)
        ty = y + PAD_Y
        d.text((M + PAD_X, ty), head, font=hf, fill=PURPLE); ty += hstep
        for item in lines:
            for ln in item:
                d.text((M + PAD_X, ty), ln, font=bf, fill=PURPLE); ty += bstep
            ty += 6
        y += h + GAP
    bottom = y - GAP
    assert bottom <= BOT
    return img, bottom


def main():
    os.makedirs(OUT, exist_ok=True)
    for body in (40, 38, 36, 34, 32):
        try:
            img, bottom = build(66, 38, body)
            break
        except AssertionError as e:
            print(body, e)
    else:
        raise SystemExit("no size fits")
    for _, items in BLOCKS:
        for it in items:
            assert "BUDGET" not in it.upper()
    img.save(os.path.join(OUT, "cheat-sheet-72h.jpg"), quality=95)
    print(f"body {body}px, block ends y={bottom}")


if __name__ == "__main__":
    main()
