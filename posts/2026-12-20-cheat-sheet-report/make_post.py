"""Sun 20 Dec, 12:30pm — weekly cheat sheet: "The post-event report in 6 sections."

Third Sunday cheat sheet: one screen a planner would come back to, brand look, still-image Reel with music on
Instagram and Facebook, photo post on TikTok. The six sections are the guide's (the numbers, what worked, what to
change, vendor notes, budget against actual, decisions for next year); each one-line description is CC's DRAFT.
It carries her name as a 17-year planner, so SHE CHECKS EVERY LINE. No demo, no selling, no prompt, no CTA.
Deep purple #3C3489 ground, lavender #CECBF6 boxes, Poppins, content inside y 250-1440.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "slides")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
PURPLE, LAVENDER = (60, 52, 137), (206, 203, 246)
P400, P600, P700 = (os.path.join(FONTS, f"Poppins-{w}.ttf") for w in (400, 600, 700))
F = lambda p, s: ImageFont.truetype(p, s)
M, PAD_X, PAD_Y, GAP, RADIUS = 72, 36, 22, 18, 24
TOP, BOT = 250, 1440

TITLE = "The post-event report\nin 6 sections."
ITEMS = [
    ("The numbers", "Attendance, survey scores, and anything the client asked you to track."),
    ("What worked", "Two or three things worth repeating, with the proof."),
    ("What to change", "Each fix, and the reason for it."),
    ("Vendor notes", "Who was on time, who wasn\u2019t, and who to rebook."),
    ("Budget against actual", "Where you landed, line by line."),
    ("Decisions for next year", "What to keep, what to cut, what to test."),
]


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


def build(title_px, head_px, body_px):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    inner = W - 2 * M - 2 * PAD_X
    tf, hf, bf = F(P600, title_px), F(P700, head_px), F(P400, body_px)
    tstep, hstep, bstep = int(title_px * 1.16), int(head_px * 1.25), int(body_px * 1.34)
    boxes = []
    for head, body in ITEMS:
        lines = wrap(d, body, bf, inner)
        boxes.append((head, lines, hstep + len(lines) * bstep + 2 * PAD_Y))
    title = TITLE.split("\n")
    total = len(title) * tstep + int(title_px * 0.7) + sum(b[2] for b in boxes) + GAP * (len(boxes) - 1)
    assert total <= BOT - TOP, f"does not fit: {total} > {BOT - TOP}"
    y = TOP + (BOT - TOP - total) // 2
    for t in title:
        d.text((M, y), t, font=tf, fill=LAVENDER); y += tstep
    y += int(title_px * 0.7)
    for head, lines, h in boxes:
        d.rounded_rectangle([M, y, W - M, y + h], radius=RADIUS, fill=LAVENDER)
        ty = y + PAD_Y
        d.text((M + PAD_X, ty), head, font=hf, fill=PURPLE); ty += hstep
        for ln in lines:
            d.text((M + PAD_X, ty), ln, font=bf, fill=PURPLE); ty += bstep
        y += h + GAP
    bottom = y - GAP
    assert bottom <= BOT
    return img, bottom


def main():
    assert len(ITEMS) == 6 and "6 sections" in TITLE, "the count in the title matches the sections"
    for h, b in ITEMS:
        assert "COMMENT" not in (h + b).upper() and "PROMPT" not in (h + b).upper()
    for title_px, head_px, body_px in [(68, 40, 34), (66, 38, 33), (64, 36, 32), (62, 34, 30)]:
        try:
            img, bottom = build(title_px, head_px, body_px)
            break
        except AssertionError as e:
            print(title_px, e)
    else:
        raise SystemExit("no size fits")
    img.save(os.path.join(OUT, "cheat-sheet-report.jpg"), quality=95)
    print(f"title {title_px}px, body {body_px}px, block ends y={bottom}")


if __name__ == "__main__":
    main()
