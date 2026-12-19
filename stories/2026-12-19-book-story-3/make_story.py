"""Coloring book Story 3 of 3 (Sat 19 Dec): "Last week to order before Christmas." with the cover.

The cover is cropped from the committed Pinterest cover pin (pinterest/images/pin_07_cover.jpg, the book's own
artwork, no price or shop text in the crop): x 145..854, y 230..1148. Lavender ground, deep purple Poppins line in a
panel inside the top safe zone's edge, the cover centred with a soft shadow, and the bottom quarter (from y 1440)
clear for the two link stickers (Amazon, Etsy). Gift angle only; no sales count anywhere on the frame.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
PIN = os.path.join(HERE, "..", "..", "pinterest", "images", "pin_07_cover.jpg")
W, H = 1080, 1920
LAV, PURPLE, WHITE = (206, 203, 246), (60, 52, 137), (255, 255, 255)
P600 = os.path.join(HERE, "build", "fonts", "Poppins-600.ttf")
LINE = "Last week to order\nbefore Christmas."


def main():
    cover = Image.open(PIN).convert("RGB").crop((145, 230, 855, 1149))
    h = 860
    cover = cover.resize((int(cover.width * h / cover.height), h), Image.LANCZOS)
    img = Image.new("RGB", (W, H), LAV)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(P600, 70)
    lines = LINE.split("\n")
    step = 92
    ph = len(lines) * step + 70
    top = 240
    d.rounded_rectangle([60, top, W - 60, top + ph], radius=40, fill=PURPLE)
    y = top + 35
    for ln in lines:
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=WHITE)
        y += step
    cy = top + ph + 55
    cx = (W - cover.width) // 2
    sh = Image.new("RGBA", (cover.width + 120, cover.height + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([60, 70, 60 + cover.width, 70 + cover.height], fill=(60, 52, 137, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    img.paste(sh, (cx - 60, cy - 60), sh)
    img.paste(cover, (cx, cy))
    assert cy + cover.height <= 1440, cy + cover.height
    assert top >= 230
    out = os.path.join(HERE, "2026-12-19-book-story-3.jpg")
    img.save(out, quality=95)
    print(out, "cover ends y", cy + cover.height)


if __name__ == "__main__":
    main()
