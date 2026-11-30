"""Overlay cards for the Tue 1 Dec seating-chart redo.

Brand palette: lavender #CECBF6 ground, deep purple #3C3489 text, Poppins 600,
as on the Nov 23 RSVP redo, whose card machinery this copies.

NO BUDGET LINE, AND THE ASSERT KEEPS IT THAT WAY. A seating chart is not a
money piece; her Nov 14 rule is to check the closing line against the piece.

THE END CARD IS THE TWIST, WRITTEN FROM WHAT THE ANSWER ACTUALLY DID. The
brief predicted the AI would quietly split the group that had to stay together.
It did not stay quiet: all three conflicts are named, with the compromise
stated for each, and the Finance split is stated outright ("Marcus is at Table
2, and Priya is at Table 3"). So the line is the brief's own, the one worth
saying: a chart that flags nothing is the one to distrust.

PLACEMENT IS MEASURED AGAINST THE BEAT UNDERNEATH; render.py composites each
card onto its beat before anything is exported.
- b0 holds the audit; its two highlights sit at y 426-498 and 924-996, so the
  hook goes below them at y=1180, over bullet text.
- b4's highlight is the Nina line at y ~1281-1340, so the end card sits above
  it, at y=1000.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build", "cards")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
LAVENDER = (206, 203, 246)
PURPLE = (60, 52, 137)
P600 = os.path.join(FONTS, "Poppins-600.ttf")

CARDS = {
    "hook-instagram": ("120 guests. 12 tables.\n3 conflicts it didn’t hide.", 1180, 50),
    "hook-tiktok":    ("Stop trusting a seating chart\nthat flags nothing.", 1180, 46),
    "end-instagram":  ("A chart that flags nothing\nis the one to distrust.", 1000, 56),
    "end-tiktok":     ("A chart that flags nothing\nis the one to distrust.", 1000, 56),
}
PAD_X, PAD_Y = 44, 34
FLOOR = 1440


def card(text, px):
    f = ImageFont.truetype(P600, px)
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lines = text.split("\n")
    lw = max(probe.textlength(l, font=f) for l in lines)
    lh = int(px * 1.30)
    w, h = int(lw) + PAD_X * 2, lh * len(lines) + PAD_Y * 2
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=28, fill=LAVENDER + (255,))
    y = PAD_Y
    for l in lines:
        d.text(((w - d.textlength(l, font=f)) / 2, y), l, font=f, fill=PURPLE)
        y += lh
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, (text, _, _) in CARDS.items():
        assert "BUDGET" not in text, f"{name} carries a BUDGET line"
    for name, (text, top, px) in CARDS.items():
        c = card(text, px)
        bottom = top + c.size[1]
        assert top >= 240, f"{name} starts at {top}, inside the top 12%"
        assert bottom <= FLOOR, f"{name} ends at {bottom}, past {FLOOR}"
        assert c.size[0] <= W - 40, f"{name} wider than the frame ({c.size[0]})"
        frame = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        frame.paste(c, ((W - c.size[0]) // 2, top), c)
        frame.save(os.path.join(OUT, name + ".png"))
        print(f"{name:16s} {c.size[0]}x{c.size[1]} at y={top}, bottom {bottom}")


if __name__ == "__main__":
    main()
