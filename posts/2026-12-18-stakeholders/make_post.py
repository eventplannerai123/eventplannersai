"""Fri 18 Dec, 12:30pm — "Two kinds of senior stakeholder. Only one of them gets a no."

Planner-feelings image Reel from content bank 30 (her Oct 15 answer and her follow-up that sharpened it): her own
method, in her own words. No true moment is stated: this is her rule, not a story. Never names a principal, an
employer or a client (she named two real principals in conversation; they must not reach a piece). Headline
Poppins SemiBold white, three short lavender paragraphs, handle small at the bottom; nothing in the top 12%,
bottom 25% or right 15%. DRAFT: hers to edit; nothing here goes live until she approves it.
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

HEADLINE = "Two kinds of senior\nstakeholder. Only one\nof them gets a no."
LINES = [
    "With one, I listen all the way through, then answer the concern underneath the ask.",
    "With the people the event can\u2019t happen without, I never say no. I move heaven and earth to make it possible.",
    "Treating their request as a negotiation is the mistake.",
]
TEASER = ""


def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            out.append(cur); cur = w
    if cur: out.append(cur)
    return out


def build():
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    maxw = W - 2 * M
    top, bottom = 250, 1440
    bf, tf = F(P400, 40), F(P400, 32)
    for px in range(64, 40, -2):
        hf = F(P600, px)
        head = []
        for l in HEADLINE.split("\n"):
            head += wrap(d, l, hf, maxw)
        if len(head) == 3:
            break
    else:
        raise SystemExit("headline does not fit")
    print("headline px", px)
    hs, bs, ts = 74, 56, 46
    blocks = [wrap(d, t, bf, maxw) for t in LINES]
    tease = wrap(d, TEASER, tf, maxw) if TEASER else []
    total = len(head) * hs + 60 + sum(len(b) * bs for b in blocks) + 44 * (len(blocks) - 1) + (70 if tease else 0) + ts * len(tease)
    y = top + (bottom - top - total) // 2
    for l in head:
        d.text((M, y), l, font=hf, fill=WHITE); y += hs
    y += 60
    for b in blocks:
        for l in b:
            d.text((M, y), l, font=bf, fill=LAVENDER); y += bs
        y += 44
    if tease:
        y += 26
    for l in tease:
        d.text((M, y), l, font=tf, fill=WHITE); y += ts
    end = y
    f = F(P400, 24)
    d.text(((W - d.textlength(HANDLE, font=f)) / 2, H - 92), HANDLE, font=f, fill=LAVENDER)
    return img, end


def check():
    j = (HEADLINE + " ".join(LINES) + TEASER).lower()
    for b in ("budget", "prompt", "link in bio", "gumroad", "comment ", "mr ", "ceo", "vp "):
        assert b not in j, b
    print("checks pass")


if __name__ == "__main__":
    check()
    os.makedirs(OUT, exist_ok=True)
    img, end = build()
    assert end <= 1440, end
    img.save(os.path.join(OUT, "stakeholders.jpg"), quality=95)
    print("ends y=", end)
