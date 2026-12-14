"""Wed 16 Dec, 12:30pm — "17 years in. Green flags in a client." Image Reel (the day's only post).

Same look as the planner list Reels: deep purple ground, lavender boxes, Poppins, held 10 seconds with
soft music on Instagram and Facebook; TikTok takes the image as a photo post. Five lines.

The five lines are the guide's Wed 16 draft, approved by Sahiba on Mon 14 Dec ("yes approved") without edits.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "slides")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
PURPLE, LAVENDER, WHITE = (60, 52, 137), (206, 203, 246), (255, 255, 255)
P400 = os.path.join(FONTS, "Poppins-400.ttf")
P600 = os.path.join(FONTS, "Poppins-600.ttf")
F = lambda p, s: ImageFont.truetype(p, s)
M = 72
HANDLE = "@aiforeventplanners"
TITLE = ["17 years in.", "Green flags in a client."]
LINES = [
    "They tell you the real budget on the first call.",
    "They answer the headcount question with a number.",
    "They sign the contract the week you send it.",
    "They trust the vendor you recommend.",
    "They ask, “Did you eat?”",
]
PAD_X, PAD_Y, GAP, RADIUS = 40, 30, 26, 28
TOP, BOTTOM = 250, 1440          # safe zone: clear of the top 12% and bottom 25%


def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            out.append(cur); cur = w
    return out + [cur] if cur else out


def layout(d, title_px, box_px):
    inner = W - 2 * M - 2 * PAD_X
    bf = F(P600, box_px)
    step = int(box_px * 1.32)
    boxes = [(wrap(d, t, bf, inner),) for t in LINES]
    hs = [len(b[0]) * step + 2 * PAD_Y for b in boxes]
    title_h = len(TITLE) * int(title_px * 1.18) + int(title_px * 0.6)
    return bf, step, boxes, hs, title_h, title_h + sum(hs) + GAP * (len(hs) - 1)


def build():
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    for title_px in range(84, 43, -2):
        box_px = int(title_px * 0.62)
        bf, step, boxes, hs, title_h, total = layout(d, title_px, box_px)
        if total <= BOTTOM - TOP:
            break
    else:
        raise SystemExit("does not fit")
    y = TOP + (BOTTOM - TOP - total) // 2
    for ln in TITLE:
        d.text((M, y), ln, font=F(P600, title_px), fill=WHITE); y += int(title_px * 1.18)
    y += int(title_px * 0.6)
    for (lines,), h in zip(boxes, hs):
        d.rounded_rectangle([M, y, W - M, y + h], radius=RADIUS, fill=LAVENDER)
        ty = y + PAD_Y
        for ln in lines:
            d.text((M + PAD_X, ty), ln, font=bf, fill=PURPLE); ty += step
        y += h + GAP
    y -= GAP
    hf = F(P400, 24)
    d.text(((W - d.textlength(HANDLE, font=hf)) / 2, H - 92), HANDLE, font=hf, fill=LAVENDER)
    return img, title_px, box_px, y


def main():
    assert len(LINES) == 5
    joined = (" ".join(TITLE) + " " + " ".join(LINES)).lower()
    for banned in ("budget flexible", "prompt", "chatgpt", "link in bio", "gumroad", "comment "):
        assert banned not in joined, banned
    os.makedirs(OUT, exist_ok=True)
    img, tpx, bpx, end = build()
    assert end <= BOTTOM, end
    p = os.path.join(OUT, "green-flags.jpg")
    img.save(p, quality=95)
    print(f"title {tpx}px, boxes {bpx}px, ends y={end} -> {p}")


if __name__ == "__main__":
    main()
