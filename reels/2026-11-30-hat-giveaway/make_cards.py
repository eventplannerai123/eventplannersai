"""Mon 30 Nov — overlay cards for the Prompt Responsibly hat giveaway Reel.

Her portrait phone clip fills the frame, so the hook is a floating lavender
#CECBF6 band with deep purple #3C3489 Poppins, clear of the top 12%, and only
the end card is full frame. Hook is the guide's own line: "Giveaway: a Prompt
Responsibly hat + my coloring book". The closing line is spoken as well as shown.

She is not in frame anywhere (her Nov 23 rule: no face, no person); the
generator cannot check that, the exported frames were looked at instead.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build", "cards")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
LAVENDER = (206, 203, 246)
PURPLE = (60, 52, 137)
P400 = os.path.join(FONTS, "Poppins-400.ttf")
P700 = os.path.join(FONTS, "Poppins-700.ttf")
F = lambda p, s: ImageFont.truetype(p, s)
M = 72
HANDLE = "@aiforeventplanners"

HOOK = "Giveaway: a Prompt\nResponsibly hat +\nmy coloring book"
END_IG = "Comment your best\nAI shortcut."
END_TT = "Comment your best AI\nshortcut on my Instagram."
BAND_TOP = 250


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def hook_card():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = F(P700, 70)
    lines = HOOK.split("\n")
    step = int(70 * 1.22)
    pad = 44
    bh = len(lines) * step + pad * 2 - int(70 * 0.22)
    d.rounded_rectangle([M - 28, BAND_TOP, W - M + 28, BAND_TOP + bh], radius=34, fill=LAVENDER + (242,))
    y = BAND_TOP + pad - 8
    for ln in lines:
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=PURPLE)
        y += step
    return img


def end_card(text):
    img = Image.new("RGBA", (W, H), LAVENDER + (255,))
    d = ImageDraw.Draw(img)
    for px in range(96, 47, -2):
        f = F(P700, px)
        lines = []
        for para in text.split("\n"):
            lines += wrap(d, para, f, W - 2 * M)
        if len(lines) == len(text.split("\n")):
            break
    else:
        raise SystemExit("the end card does not fit")
    step = int(px * 1.20)
    y = (H - len(lines) * step) // 2
    for ln in lines:
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=PURPLE)
        y += step
    hf = F(P400, 26)
    d.text(((W - d.textlength(HANDLE, font=hf)) / 2, H - 92), HANDLE, font=hf, fill=PURPLE)
    return img, px


def check():
    allt = HOOK + END_IG + END_TT
    assert "BUDGET" not in allt, "no tracker CTA on a giveaway"
    assert "link in bio" not in END_TT.lower()
    assert "Instagram" in END_TT, "TikTok sends them to the Instagram post"
    assert "hat" in HOOK and "coloring book" in HOOK, "the prize is the hat PLUS one book"
    assert "1 " not in HOOK and "two" not in allt.lower(), "one winner, one hat and one book"
    assert BAND_TOP >= int(H * 0.12)
    print("checks pass: hat + coloring book in the hook, no BUDGET, TikTok points at Instagram")


def main():
    check()
    os.makedirs(OUT, exist_ok=True)
    hook_card().save(os.path.join(OUT, "hook.png"))
    for name, text in (("end-instagram", END_IG), ("end-tiktok", END_TT)):
        img, px = end_card(text)
        img.save(os.path.join(OUT, f"{name}.png"))
        print(name, px)


if __name__ == "__main__":
    main()
