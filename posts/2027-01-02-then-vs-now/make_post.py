"""Sat 2 Jan 2027, 6:30pm — "Planning an event, then vs now (with AI): 6 tasks."

Format: Then vs now (Format bank item 6). Content type: identity / relatable. Two-column image Reel like Sat 19 and Sat 26:
one image held 10 seconds with a music bed and no voiceover on Instagram and Facebook; TikTok takes the same image as a photo
post. Deep purple #3C3489 frame, lavender #CECBF6 panels, Poppins. THE SIX PAIRS ARE A CC DRAFT FOR SAHIBA TO EDIT (generic
planner tasks, no names, no venue, no client); the last pair is highlighted.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "slides")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
PURPLE, LAVENDER, WHITE = (60, 52, 137), (206, 203, 246), (255, 255, 255)
P400, P600 = (os.path.join(FONTS, f"Poppins-{w}.ttf") for w in (400, 600))
F = lambda p, s: ImageFont.truetype(p, s)
M, GAPX, GAPY = 48, 20, 16
HANDLE = "@aiforeventplanners"
TITLE = "Planning an event,\nthen vs now (with AI):\n6 tasks."
LEFT_HEAD, RIGHT_HEAD = "Planning an event then", "Planning an event now (with AI)"
ROWS = [
    ("Taping receipts to paper to fax them.", "Photographing receipts so AI builds the expense report."),
    ("Copying vendor dates by hand.", "Pasting in contracts and getting every due date."),
    ("Writing the run of show from scratch.", "Pasting in details and getting a first draft."),
    ("Retyping the guest list for every vendor.", "One list, reformatted for each vendor."),
    ("Chasing vendors one email at a time.", "Every follow-up drafted at once."),
    ("Rebuilding last year\u2019s budget from scratch.", "Uploading last year\u2019s budget, with increases flagged."),
]
PAD_X, PAD_Y, RADIUS = 26, 24, 24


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


def build(body_px):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    colw = (W - 2 * M - GAPX) // 2
    inner = colw - 2 * PAD_X
    bf, bfb = F(P400, body_px), F(P600, body_px)
    step = int(body_px * 1.30)
    rows = []
    for said, meant in ROWS:
        ll, rl = wrap(d, said, bfb, inner), wrap(d, meant, bf, inner)
        rows.append((ll, rl, max(len(ll), len(rl)) * step + 2 * PAD_Y))
    tpx = 62
    tf, tl, tstep = F(P600, tpx), TITLE.split("\n"), int(56 * 1.16)
    hf = F(P600, int(body_px * 0.92))
    head_h = int(body_px * 0.92 * 1.5)
    total = len(tl) * tstep + 34 + head_h + 12 + sum(r[2] for r in rows) + GAPY * (len(rows) - 1)
    top, bottom = 250, 1440
    assert total <= bottom - top, f"does not fit: {total}"
    y = top + ((bottom - top) - total) // 2
    for ln in tl:
        d.text((M, y), ln, font=tf, fill=WHITE); y += tstep
    y += 34
    d.text((M + 4, y), LEFT_HEAD, font=hf, fill=LAVENDER)
    d.text((M + colw + GAPX + 4, y), RIGHT_HEAD, font=hf, fill=LAVENDER)
    y += head_h + 12
    last = len(rows) - 1
    for i, (ll, rl, h) in enumerate(rows):
        lx, rx = M, M + colw + GAPX
        d.rounded_rectangle([lx, y, lx + colw, y + h], radius=RADIUS, fill=LAVENDER)
        d.rounded_rectangle([rx, y, rx + colw, y + h], radius=RADIUS, fill=WHITE if i == last else LAVENDER)
        ty = y + PAD_Y
        for ln in ll:
            d.text((lx + PAD_X, ty), ln, font=bfb, fill=PURPLE); ty += step
        ty = y + PAD_Y
        for ln in rl:
            d.text((rx + PAD_X, ty), ln, font=bf, fill=PURPLE); ty += step
        y += h + GAPY
    y -= GAPY
    hdl = F(P400, 24)
    d.text(((W - d.textlength(HANDLE, font=hdl)) / 2, H - 92), HANDLE, font=hdl, fill=LAVENDER)
    return img, y


def main():
    assert len(ROWS) == 6 and ROWS[0][0].startswith("Taping receipts") and "with AI" in TITLE
    joined = (TITLE + " " + " ".join(" ".join(r) for r in ROWS)).lower()
    for banned in ("chatgpt", "gumroad", "link in bio", "comment ", "sahiba", "llc", "hotel"):
        assert banned not in joined, banned
    for body_px in range(44, 25, -1):
        try:
            img, end_y = build(body_px); break
        except AssertionError:
            continue
    else:
        raise SystemExit("does not fit")
    assert end_y <= 1440, end_y
    img.save(os.path.join(OUT, "then-vs-now.jpg"), quality=95)
    print(f"body {body_px}px, ends y={end_y}")


if __name__ == "__main__":
    main()
