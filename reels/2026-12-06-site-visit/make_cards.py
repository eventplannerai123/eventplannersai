"""Overlay cards for the Fri 4 Dec vendor-arrivals Reel ("Doors at 6. The photo booth needs an hour.").

Brand palette: lavender #CECBF6 ground, deep purple #3C3489 text, Poppins 600,
the machinery of the Nov 23 RSVP redo and the Dec 1 seating redo.

The hooks state what the video helps them do (her Dec 2 rules: the words on
screen pull them in, not only the voice). The guide's number line ("Doors at 6.
The photo booth needs an hour. It arrives at 5:15.") moves to the caption's second
line. TikTok takes the command-style hook. NO BUDGET line (not a money piece).

END CARD IS THE GUIDE'S TAKEAWAY, UNCHANGED: "Do the maths before the
walk-through, not at doors."

PLACEMENT: b0's highlights end about y 720, its next heading is at y 1040, so
the hook sits at y=740; b3's florist highlight ends about y 500, so the end card
goes at y=1000.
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
    "hook-instagram": ("Catch the tech questions\nyour venue never\nanswered.", 1060, 54),
    "hook-tiktok":    ("Ask the venue these\ntech questions\nbefore you sign.", 1060, 54),
    "end-instagram":  ("Wi-Fi isn't the question.\nAsk if the client's\nlaptops can get on it.", 300, 50),
    "end-tiktok":     ("Wi-Fi isn't the question.\nAsk if the client's\nlaptops can get on it.", 300, 50),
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
