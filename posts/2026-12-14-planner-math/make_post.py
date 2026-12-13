"""Mon 14 Dec, 6:30pm — "Event planner math." Image Reel.

Same look as the planner list Reels: deep purple ground, lavender boxes, Poppins,
held 8–10 seconds with soft music on Instagram and Facebook; TikTok takes the image
as a photo post. Six lines, each "what it says = what it means".

DRAFT LINES, from the guide's Mon 14 block. Hers to edit: nothing here is stated
as her experience until she approves it.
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
TITLE = "Event planner math."

# (what it says, what it actually means)
LINES = [
    ("A 15-minute setup", "45 minutes."),
    ("The final headcount", "version 4."),
    ("Doors at 7pm", "the first guest arrives at 6:40pm."),
    ("A “quick call”", "40 minutes."),
    ("Run of show, final", "run of show, final, final 2."),
    ("One small change", "a new floor plan."),
]

PAD_X, PAD_Y, GAP, RADIUS = 38, 26, 22, 26
TOP, BOTTOM = 250, 1440          # safe zone: clear of the top 12% and bottom 25%


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur] if cur else lines


def layout(d, title_px, box_px):
    inner = W - 2 * M - 2 * PAD_X
    lf, rf = F(P400, box_px), F(P600, box_px)
    step = int(box_px * 1.34)
    boxes = []
    for left, right in LINES:
        a = wrap(d, left, lf, inner)
        b = wrap(d, "= " + right, rf, inner)
        boxes.append((a, b, (len(a) + len(b)) * step + 2 * PAD_Y))
    total = int(title_px * 1.16) + int(title_px * 0.7) + sum(b[2] for b in boxes) + GAP * (len(boxes) - 1)
    return lf, rf, step, boxes, total


def build():
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    for title_px in range(96, 43, -2):
        box_px = max(30, int(title_px * 0.5))
        lf, rf, step, boxes, total = layout(d, title_px, box_px)
        if total <= BOTTOM - TOP and all(len(a) == 1 and len(b) == 1 for a, b, _ in boxes):
            break
    else:
        raise SystemExit("does not fit")
    y = TOP + (BOTTOM - TOP - total) // 2
    d.text((M, y), TITLE, font=F(P600, title_px), fill=WHITE)
    y += int(title_px * 1.16) + int(title_px * 0.7)
    for a, b, h in boxes:
        d.rounded_rectangle([M, y, W - M, y + h], radius=RADIUS, fill=LAVENDER)
        ty = y + PAD_Y
        for ln in a:
            d.text((M + PAD_X, ty), ln, font=lf, fill=PURPLE); ty += step
        for ln in b:
            d.text((M + PAD_X, ty), ln, font=rf, fill=PURPLE); ty += step
        y += h + GAP
    y -= GAP
    hf = F(P400, 24)
    d.text(((W - d.textlength(HANDLE, font=hf)) / 2, H - 92), HANDLE, font=hf, fill=LAVENDER)
    return img, title_px, box_px, y


def check():
    assert len(LINES) == 6, "six lines"
    joined = (TITLE + " " + " ".join(a + " " + b for a, b in LINES)).lower()
    for banned in ("budget", "prompt", "chatgpt", "link in bio", "gumroad", "comment ", " av "):
        assert banned not in joined, banned


def main():
    check()
    os.makedirs(OUT, exist_ok=True)
    img, tpx, bpx, end = build()
    assert end <= BOTTOM, end
    p = os.path.join(OUT, "planner-math.jpg")
    img.save(p, quality=95)
    print(f"title {tpx}px, boxes {bpx}px, ends y={end} -> {p}")


if __name__ == "__main__":
    main()
