"""Coloring book Story 2 of 3 (Thu 17 Dec): "50 wedding pages to color: a gift for the bride-to-be." with a flip-through of 3 pages.

HER OWN PHOTOS (Drive `Coloring book`, IMG_3933 / IMG_3941 / IMG_3927, sent Tue 15 Dec): the coloured fan-bouquet page, the open book,
and the walkie-talkie page. Sources stay out of the repo (public); the script reads them from BOOK_DIR (HEIC converted to JPEG).
Three 1080x1920 frames, 2.4s each with a 0.3s cross-fade (a flip), the same line over all three, silent audio track (she can add a song in the app).
Gift angle only; no sales count. Bottom quarter is left clear for the two link stickers.
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("BOOK_DIR", "")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
LAVENDER, PURPLE = (206, 203, 246), (60, 52, 137)
P600 = os.path.join(FONTS, "Poppins-600.ttf")
LINE = "50 wedding pages to color:\na gift for the\nbride-to-be."
# (file, x offset as a fraction of the width, panel top)
FRAMES = [("IMG_3933.jpg", 0.10, 236), ("IMG_3941.jpg", 0.125, 236), ("IMG_3927.jpg", 0.126, 236)]
PANEL_X, PANEL_H = 56, 290


def frame(name, fx, top):
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, name))).convert("RGB")
    cw = int(round(im.height * 0.5625))
    x0 = int(fx * im.width)
    assert x0 + cw <= im.width, (name, x0, cw, im.width)
    img = im.crop((x0, 0, x0 + cw, im.height)).resize((W, H), Image.LANCZOS)
    box = (PANEL_X, top, W - PANEL_X, top + PANEL_H)
    band = img.crop(box).filter(ImageFilter.GaussianBlur(30))
    band = Image.blend(band, Image.new("RGB", band.size, LAVENDER), 0.9)
    mask = Image.new("L", band.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, band.size[0] - 1, band.size[1] - 1], radius=36, fill=255)
    img.paste(band, (PANEL_X, top), mask)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(P600, 58)
    y = top + 38
    for ln in LINE.split("\n"):
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=PURPLE); y += 74
    return img


def main():
    paths = []
    for i, (n, fx, top) in enumerate(FRAMES, 1):
        p = os.path.join(HERE, "build", f"frame{i}.jpg")
        frame(n, fx, top).save(p, quality=95); paths.append(p)
    hold, xf = 2.4, 0.3
    inputs = sum((["-loop", "1", "-t", f"{hold + xf}", "-i", p] for p in paths), [])
    fc = ("[0:v][1:v]xfade=transition=slideleft:duration=%s:offset=%s[a];[a][2:v]xfade=transition=slideleft:duration=%s:offset=%s[v]"
          % (xf, hold, xf, 2 * hold))
    total = 3 * hold + xf
    out = os.path.join(HERE, "2026-12-17-book-story-2.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-f", "lavfi", "-t", f"{total}", "-i", "anullsrc=r=48000:cl=stereo",
                    "-filter_complex", fc + f";[v]fps=30,format=yuv420p,setsar=1[vv]", "-map", "[vv]", "-map", "3:a",
                    "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "128k",
                    "-t", f"{total}", out], check=True)
    print(out, total)


if __name__ == "__main__":
    main()
