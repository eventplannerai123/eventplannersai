"""Mon 14 Dec, about 9am TikTok photo post: the Tue 8 vendor invoice tutorial (The AI Fix #1)
as 5 slides: the before-and-after, then steps 1-4 with the prompt. The video version got 1 view on
TikTok, so this re-posts the same tutorial as a photo post (guide, Mon 14 block).

TikTok only: nothing goes to Instagram or Facebook (the Reel went up Tue 8). Slides 1080x1920,
deep purple #3C3489 ground, lavender #CECBF6 panels, Poppins. Content sits inside the safe zone:
y 250-1440, x 72-918 (clear of the top 12%, bottom 25% and right 15%). Every fact is from the live
Tue 8 Reel's caption: nothing added. No prompt/BUDGET CTA words other than the tutorial's own prompt.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "slides")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
PURPLE, LAVENDER, WHITE = (60, 52, 137), (206, 203, 246), (255, 255, 255)
P400, P600, P700 = (os.path.join(FONTS, f"Poppins-{w}.ttf") for w in (400, 600, 700))
F = lambda p, s: ImageFont.truetype(p, s)
LEFT, RIGHT = 72, 918
TOP, BOT = 250, 1440
PAD_X, PAD_Y, RADIUS, GAP = 36, 30, 28, 24
HANDLE = "@aiforeventplanners"

PROMPT = ("Here’s the signed [BEO / contract / proposal] and the vendor’s final invoice. "
          "Compare them line by line. List every charge on the invoice that isn’t in the [BEO] "
          "or is billed differently, with the amount and the line it contradicts, then total the difference.")


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, text, font, maxw, step, fill, x, y):
    for ln in wrap(d, text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill); y += step
    return y


def panel(d, y, head, body, hpx, bpx, fill=LAVENDER, hfill=PURPLE):
    inner = RIGHT - LEFT - 2 * PAD_X
    hf, bf = F(P700, hpx), F(P400, bpx)
    hl = wrap(d, head, hf, inner) if head else []
    bl = wrap(d, body, bf, inner)
    h = 2 * PAD_Y + len(hl) * int(hpx * 1.25) + len(bl) * int(bpx * 1.34)
    d.rounded_rectangle([LEFT, y, RIGHT, y + h], radius=RADIUS, fill=fill)
    ty = y + PAD_Y
    for ln in hl:
        d.text((LEFT + PAD_X, ty), ln, font=hf, fill=hfill); ty += int(hpx * 1.25)
    for ln in bl:
        d.text((LEFT + PAD_X, ty), ln, font=bf, fill=PURPLE); ty += int(bpx * 1.34)
    return y + h


def base():
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    hf = F(P400, 24)
    d.text(((W - d.textlength(HANDLE, font=hf)) / 2, H - 92), HANDLE, font=hf, fill=LAVENDER)
    return img, d


def slide_title(n):
    img, d = base()
    y = TOP + 20
    y = text_block(d, "Check any vendor invoice against the contract with AI.", F(P600, 70), RIGHT - LEFT, 86, WHITE, LEFT, y) + 40
    y = panel(d, y, "Before", "A vendor invoice, paid on trust.", 44, 40) + GAP
    y = panel(d, y, "After", "$530 of charges the contract never allowed, flagged and totalled.", 44, 40, fill=WHITE) + 0
    assert y <= BOT, y
    return img, y


def slide_step(n, head, body, bpx=46):
    img, d = base()
    y = TOP + 40
    d.text((LEFT, y), f"Step {n}", font=F(P600, 54), fill=LAVENDER); y += 100
    y = panel(d, y, head, body, 56, bpx)
    assert y <= BOT, y
    return img, y


def slide_prompt():
    img, d = base()
    y = TOP + 40
    d.text((LEFT, y), "Step 3", font=F(P600, 54), fill=LAVENDER); y += 100
    for bpx in range(44, 26, -1):
        probe = Image.new("RGB", (W, H)); pd = ImageDraw.Draw(probe)
        end = panel(pd, y, "Paste this prompt", PROMPT, 44, bpx)
        if end <= BOT:
            break
    y = panel(d, y, "Paste this prompt", PROMPT, 44, bpx)
    assert y <= BOT, y
    return img, y


def slide_read():
    img, d = base()
    y = TOP + 40
    d.text((LEFT, y), "Step 4", font=F(P600, 54), fill=LAVENDER); y += 100
    y = panel(d, y, "Read what it caught", "In my test it flagged $530 of charges the contract never allowed.", 50, 44) + GAP
    y = panel(d, y, "Then check it yourself", "If it flags extra guests, check your door count first. A guarantee is a minimum, not a maximum.", 46, 40, fill=WHITE)
    assert y <= BOT, y
    return img, y


def main():
    os.makedirs(OUT, exist_ok=True)
    slides = [
        ("1", slide_title(1)),
        ("2", slide_step(1, "Open ChatGPT or Claude.", "")),
        ("3", slide_step(2, "Upload two files.", "The signed contract (BEO) and the vendor’s final invoice.")),
        ("4", slide_prompt()),
        ("5", slide_read()),
    ]
    # step numbers: the title slide is slide 1, so the steps are Step 1, 2, 3, 4 on slides 2-5
    for n, (img, end) in slides:
        top = TOP + 20 if n == "1" else TOP + 40
        shift = ((TOP + (BOT - TOP - (end - top)) // 2) - top)
        band = img.crop((0, top - 10, W, end + 10))
        img2 = Image.new("RGB", (W, H), PURPLE)
        img2.paste(band, (0, top - 10 + shift))
        hf = F(P400, 24); d2 = ImageDraw.Draw(img2)
        d2.text(((W - d2.textlength(HANDLE, font=hf)) / 2, H - 92), HANDLE, font=hf, fill=LAVENDER)
        assert top + shift >= TOP - 10 and end + shift <= BOT + 10, (n, top + shift, end + shift)
        p = os.path.join(OUT, f"ai-fix-1-tiktok-{n}.jpg")
        img2.save(p, quality=95)
        print(n, "content", top + shift, "to", end + shift)


if __name__ == "__main__":
    main()
