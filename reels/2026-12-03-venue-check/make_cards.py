"""Overlay cards for the Thu 3 Dec venue-check Reel ("Doors at 8:30. Check-in runs on 6 iPads.").

Brand palette: lavender #CECBF6 ground, deep purple #3C3489 text, Poppins 600,
the machinery of the Nov 23 RSVP redo and the Dec 1 seating redo.

The Instagram hook is the guide's own overlay line; TikTok takes a command-style
one. NO BUDGET line (not a money piece), asserted below.

THE END CARD IS THE GUIDE'S TAKEAWAY, UNCHANGED: "Check the BEO against your
schedule the night before, not at the registration table."

PLACEMENT: b0's highlights sit about y 520-840 and 1170-1310, so the hook goes
between them at y=870; b3's highlight runs to about y 1050, so the end card goes
below it at y=1080.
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
    "hook-instagram": ("Doors at 8:30.\nCheck-in runs on 6 iPads.\nThe BEO has no power\nat registration.", 870, 44),
    "hook-tiktok":    ("Event planners:\ncheck the BEO\nagainst your schedule.", 870, 52),
    "end-instagram":  ("Check the BEO against\nyour schedule the night\nbefore, not at the\nregistration table.", 1080, 46),
    "end-tiktok":     ("Check the BEO against\nyour schedule the night\nbefore, not at the\nregistration table.", 1080, 46),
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
