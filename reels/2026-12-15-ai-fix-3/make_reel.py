"""THE AI FIX #3 (Tue 15 Dec, 6:30pm) — "Set up next year's vendor payments in 1 prompt."

First AI Fix with the new opening (her instruction, 2026-12-13): 0-2s is a before-and-after screen
(left: the job the slow way and its time; right: one prompt, the time it takes, the result), then the
"Use this when" line, then the steps, one big numbered step per screen, word-by-word captions
throughout, end card with the series line.

Source: her Mon 14 Dec phone screen recording (Drive 1G6Z2SrkWkbq8BdnXo9mXWwyUU1RA49vQ, in December 15),
NOT in this repo. 1206x2622, no rotation -> crop=1206:2144:0:478. Beats are grabbed at native
resolution and cropped in 1080-space boxes scaled by 1206/1080, so the panels stay sharp.
Broad tutorial: no event type, guest count or vendor name in title, voiceover or caption.
Voice: Eryn, sped 1.12x (atempo); word timings come straight from ElevenLabs (build/vo/words.py).

Her Dec 9 note: dialogue panels slightly larger (about 10%). Panel area is TOP 235 .. 1209 (was 250 ..
1200) and the crops are tighter, so the text inside reads larger; the panel's lavender border ends by
y 1221, at least 30px above the caption pill (y 1251). Everything stays inside x 72..918.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "build", "vo"))
import words as W_

SRC = os.environ.get("AIFIX_SRC", "")
BEATS = os.path.join(HERE, "build", "beats")
FONTS = os.path.join(HERE, "build", "fonts")
W, H, FPS = 1080, 1920, 30
SPEED = 1.12
PURPLE, LAV, WHITE = (60, 52, 137), (206, 203, 246), (255, 255, 255)
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f"Poppins-{w}.ttf"), s)
CROP = "crop=1206:2144:0:478"          # native, no scale
K = 1206 / 1080                        # 1080-space -> native
M, PANEL_W = 72, 846                   # 72..918 keeps clear of the right 15%
TOP, BOT = 235, 1209
PILL_TOP = 1251
BEAT_T = (("files-prompt", 0.3), ("table", 17.0), ("monthly", 20.0), ("conflicts", 26.0))

# crops in 1080-space (x0, y0, x1, y1)
C_UPLOAD = (20, 0, 560, 360)
C_PROMPT = (55, 370, 940, 890)
C_TABLE = (30, 230, 1050, 1095)
C_MONTHLY = (30, 600, 1050, 1570)
C_CONFLICT = (20, 130, 1060, 1018)


def grab():
    os.makedirs(BEATS, exist_ok=True)
    for name, t in BEAT_T:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", SRC, "-frames:v", "1",
                        "-vf", CROP, os.path.join(BEATS, name + ".png")], check=True)


def fit_crop(path, box, maxh):
    im = Image.open(path).convert("RGB").crop(tuple(int(v * K) for v in box))
    s = min(PANEL_W / im.width, maxh / im.height)
    return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)


def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            out.append(cur); cur = w
    return out + [cur] if cur else out


def screen(num=None, head=None, panel=None, body=None, head_px=76):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    hf = F("600", head_px)
    head_lines = wrap(d, head, hf, W - 2 * M - (170 if num else 0)) if head else []
    head_h = max(len(head_lines) * int(head_px * 1.2), 140 if num else 0)
    pan = None
    if panel is not None:
        maxh = BOT - TOP - head_h - 40
        pan = fit_crop(panel[0], panel[1], maxh)
    bf = F("600", 60)
    body_lines, body_h = [], 0
    if body:
        body_lines = [ln for para in body for ln in wrap(d, para, bf, PANEL_W - 80)]
        body_h = len(body_lines) * 84 + 90
    total = head_h + (40 + pan.height if pan else 0) + (40 + body_h if body else 0)
    y = TOP + max(0, (BOT - TOP - total) // 2)
    if num:
        d.ellipse([M, y, M + 140, y + 140], fill=LAV)
        nf = F("700", 92)
        d.text((M + 70 - d.textlength(str(num), font=nf) / 2, y + 14), str(num), font=nf, fill=PURPLE)
        tx = M + 170
    else:
        tx = M
    ty = y + (max(0, 140 - len(head_lines) * int(head_px * 1.2)) // 2 if num else 0)
    for ln in head_lines:
        d.text((tx, ty), ln, font=hf, fill=WHITE); ty += int(head_px * 1.2)
    y += head_h
    if pan:
        y += 40
        px = M + (PANEL_W - pan.width) // 2
        d.rounded_rectangle([px - 12, y - 12, px + pan.width + 12, y + pan.height + 12], radius=30, fill=LAV)
        assert y + pan.height + 12 <= PILL_TOP - 30, f"panel border ends {y + pan.height + 12}"
        assert px - 12 >= M - 12 and px + pan.width + 12 <= 918 + 12
        img.paste(pan, (px, y))
        y += pan.height
    if body:
        y += 40
        d.rounded_rectangle([M, y, M + PANEL_W, y + body_h], radius=34, fill=LAV)
        ty = y + 45
        for ln in body_lines:
            d.text((M + 40, ty), ln, font=bf, fill=PURPLE); ty += 84
    return img


def before_after():
    """0-2s: left = the slow way and its time, right = one prompt, the time, the result (her wording)."""
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    gap = 24
    cw = (PANEL_W - gap) // 2
    top, bot = 300, 1110
    lf, tf = F("700", 40), F("600", 56)
    cols = (
        ("BEFORE", "Next year's vendor payments: 6 contracts, 2 hours of copying dates", False),
        ("AFTER", "1 prompt, 5 minutes, every due date on one sheet.", True),
    )
    for i, (label, text, filled) in enumerate(cols):
        x0 = M + i * (cw + gap)
        if filled:
            d.rounded_rectangle([x0, top, x0 + cw, bot], radius=34, fill=LAV)
            fg, lc = PURPLE, PURPLE
        else:
            d.rounded_rectangle([x0, top, x0 + cw, bot], radius=34, outline=LAV, width=6)
            fg, lc = WHITE, LAV
        d.text((x0 + 30, top + 34), label, font=lf, fill=lc)
        lines = wrap(d, text, tf, cw - 60)
        ty = top + 130
        for ln in lines:
            d.text((x0 + 30, ty), ln, font=tf, fill=fg); ty += 78
        assert ty <= bot - 20, f"{label} text overflows: {ty}"
    return img


def big_card(lines, px=92, sub=None):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    f = F("700", px)
    h = len(lines) * int(px * 1.25)
    y = 640 - h // 2 + 100
    pad = 50
    assert max(d.textlength(l, font=f) for l in lines) <= 936 - M - 50 - 20, lines
    d.rounded_rectangle([M, y - pad, W - M - 100 + 28, y + h + pad], radius=40, fill=LAV)
    for l in lines:
        d.text((M + 50, y), l, font=f, fill=PURPLE); y += int(px * 1.25)
    if sub:
        sf = F("600", 44)
        yy = y + pad + 50
        for ln in wrap(d, sub, sf, W - 2 * M - 100):
            d.text((M, yy), ln, font=sf, fill=LAV); yy += 62
    return img


def scenes(name):
    wd = W_.IG if name == "instagram" else W_.TT
    end = W_.IG_END if name == "instagram" else W_.TT_END
    idx = lambda w, nth=0: [i for i, x in enumerate(wd) if x[0] == w][nth]
    st = lambda i: max(0.0, wd[i][1] - 0.12)
    b = [0.0, st(idx("Use")), st(idx("Step", 0)), st(idx("Step", 1)), st(idx("Step", 2)),
         st(idx("Step", 3)), st(idx("monthly")) - 0.1, st(idx("It")), st(idx("Step", 4)),
         st(idx("The")), end + 0.7]
    return [t / SPEED for t in b], wd, end


def build_shots():
    p = lambda n: os.path.join(BEATS, n + ".png")
    return [
        before_after(),
        big_card(["Use this when:", "next year's contracts", "are signed and the", "deposits start", "in January."], px=60),
        screen(num=1, head="Open ChatGPT or Claude"),
        screen(num=2, head="Upload your contracts", panel=(p("files-prompt"), C_UPLOAD)),
        screen(num=3, head="Paste this prompt", panel=(p("files-prompt"), C_PROMPT)),
        screen(num=4, head="Read the schedule", panel=(p("table"), C_TABLE)),
        screen(num=4, head="Read the schedule", panel=(p("monthly"), C_MONTHLY)),
        screen(num=4, head="Read the schedule", panel=(p("conflicts"), C_CONFLICT)),
        screen(num=5, head="Check this yourself", body=["Check every amount against the contract."]),
        big_card(["The tracker is", "linked in my bio."], px=80,
                 sub="The AI Fix #3. New one every Tuesday and Thursday. Follow for the next."),
    ]


def chunks(wd, end):
    out, i = [], 0
    while i < len(wd):
        j = i + 1
        if not wd[i][0].endswith((".", ",", ":")) and j < len(wd) and j - i < 2:
            j += 1
        out.append((" ".join(w for w, _ in wd[i:j]), wd[i][1] / SPEED,
                    (wd[j][1] / SPEED if j < len(wd) else end / SPEED)))
        i = j
    return out


def render(name):
    bounds, wd, end = scenes(name)
    shots = build_shots()
    assert len(shots) == len(bounds) - 1
    total = bounds[-1]
    n = int(round(total * FPS))
    cf = F("700", 76)
    caps = chunks(wd, end)
    out = os.path.join(HERE, f"ai-fix-3-{name}.mp4")
    vo = os.path.join(HERE, "build", "vo", f"ai-fix-3-{name}-eryn.mp3")
    gain = float(os.environ.get("GAIN", "14.5"))
    limit = float(os.environ.get("LIMIT", "0.794"))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", vo,
                           "-filter_complex", f"[1:a]atempo={SPEED},volume={gain}dB,alimiter=limit={limit}:level=0,apad,atrim=duration={total:.3f}[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high", "-crf", "19",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k",
                           "-ar", "48000", "-t", f"{total:.3f}", out], stdin=subprocess.PIPE)
    cur, cache = None, None
    for f in range(n):
        t = f / FPS
        s = max(i for i in range(len(shots)) if bounds[i] <= t + 1e-9)
        text = next((c[0] for c in caps if c[1] <= t < c[2]), None)
        key = (s, text)
        if key != cur:
            im = shots[s].copy()
            if text:
                d = ImageDraw.Draw(im)
                tw = d.textlength(text, font=cf)
                x, y = (W - tw) / 2, 1265
                d.rounded_rectangle([x - 34, y - 14, x + tw + 34, y + 104], radius=30, fill=(30, 24, 90))
                d.text((x, y), text, font=cf, fill=WHITE)
            cache = im.tobytes(); cur = key
        ff.stdin.write(cache)
    ff.stdin.close(); ff.wait()
    print(f"{name}: {total:.2f}s, scenes at {[round(b, 2) for b in bounds]}")


if __name__ == "__main__":
    if "--grab" in sys.argv:
        grab()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for nm in (args or ["tiktok", "instagram"]):
        render(nm)
