"""Overlay cards for the Wed 2 Dec ROI redo ("168 guests came. The goal was 150.").

Brand palette: lavender #CECBF6 ground, deep purple #3C3489 text, Poppins 600,
the machinery of the Nov 23 RSVP redo and the Dec 1 seating redo.

The Instagram hook is the guide's own overlay line; TikTok takes a command-style
one. NO BUDGET line (the guide: "this isn't a money piece"), asserted below.

THE END CARD IS THE GUIDE'S TAKEAWAY, UNCHANGED: "Set the success measures before
the event. Report against those, not the headcount." The brief's predicted twist
(that the AI would mark objective 1 met because 168 > 150) DID NOT HAPPEN: it
marked it Not met, 121 / 150, and the survey comments gave it the second catch,
that the reception was too noisy to network in. So the spoken last line is
rewritten around that, as the brief's own twist line asks; the takeaway stands.

PLACEMENT: b0's two highlights sit at y 603-681 and 1122-1311, so the hook goes
between them at y=760; b3's highlight is y 732-921, so the end card goes below
it at y=1010.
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
    "hook-instagram": ("168 guests came.\nThe goal was 150.\nWe still missed it.", 760, 52),
    "hook-tiktok":    ("Event planners:\nstop reporting\nthe headcount.", 760, 56),
    "end-instagram":  ("Set the success measures\nbefore the event. Report\nagainst those, not\nthe headcount.", 1010, 50),
    "end-tiktok":     ("Set the success measures\nbefore the event. Report\nagainst those, not\nthe headcount.", 1010, 50),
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
