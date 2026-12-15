"""Coloring book Story 1 of 3 (Tue 15 Dec): "For the bride who needs one quiet hour before the wedding."

HER OWN PHOTO, sent Tue 15 Dec: a colored page from the book (walkie-talkie, clipboard, phone, flowers, pencils)
on a stone-tile table. The source stays out of the repo (public); the script reads it from the path in
SRC. Gift angle only; no sales count anywhere on the frame.

Layout: 1080x1920, crop computed from the source (width = height * 0.5625, nothing stretched). The line sits in a
lavender panel over the uncolored top of the page (outline only, nothing she coloured is covered), inside the top
12% band's edge, and the bottom quarter is left clear for the two link stickers.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("BOOK_PHOTO", "")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
LAVENDER, PURPLE = (206, 203, 246), (60, 52, 137)
P600 = os.path.join(FONTS, "Poppins-600.ttf")
LINE = "For the bride who\nneeds one quiet hour\nbefore the wedding."
CX = int(os.environ.get("CX", "200"))
PANEL_X, PANEL_TOP, PANEL_BOT = 56, 236, 540


def base():
    im = ImageOps.exif_transpose(Image.open(SRC)).convert("RGB")
    ch = im.height
    cw = int(round(ch * 0.5625))
    assert CX + cw <= im.width, (CX, cw, im.width)
    return im.crop((CX, 0, CX + cw, ch)).resize((W, H), Image.LANCZOS)


def main():
    img = base()
    box = (PANEL_X, PANEL_TOP, W - PANEL_X, PANEL_BOT)
    band = img.crop(box).filter(ImageFilter.GaussianBlur(30))
    band = Image.blend(band, Image.new("RGB", band.size, LAVENDER), 0.9)
    mask = Image.new("L", band.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, band.size[0] - 1, band.size[1] - 1], radius=36, fill=255)
    img.paste(band, (PANEL_X, PANEL_TOP), mask)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(P600, 62)
    y = PANEL_TOP + 52
    for ln in LINE.split("\n"):
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=PURPLE)
        y += 84
    assert img.size == (W, H)
    out = os.path.join(HERE, "2026-12-15-book-story-1.jpg")
    img.save(out, quality=95)
    print(out)


if __name__ == "__main__":
    main()
