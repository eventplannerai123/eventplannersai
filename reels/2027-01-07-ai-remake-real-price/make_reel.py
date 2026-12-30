"""AI remake, Thu 7 Jan 2027, 6:30pm — "$185 a person, they said. The real number was $261." (remake of the Mon 2 Nov venue-fees Reel).

Format of THE AI FIX #3: 0-2s before-and-after screen, then the "Use this when" line, then one big numbered
step per screen, word-by-word captions, end card with the series line.

Source: her Sat 31 Oct phone screen recording (Drive 1i5AaW3RIFpBoUgmbvI_ZRq5szvU8_m8y, in November 2), NOT in
this repo. 1206x2622, no rotation -> crop=1206:2144:0:478. Beats are grabbed at native resolution and cropped in
1080-space boxes scaled by 1206/1080. Voice: Eryn, one generation, sped 1.12x (atempo); word timings from ElevenLabs.
Build: REAL_SRC=<recording> python3.13 make_reel.py [--grab] [--preview] [instagram|tiktok]
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "build", "vo"))
import words as W_

SRC = os.environ.get("REAL_SRC", "")
BEATS = os.path.join(HERE, "build", "beats")
FONTS = os.path.join(HERE, "build", "fonts")
W, H, FPS = 1080, 1920, 30
SPEED = 1.12
PURPLE, LAV, WHITE = (60, 52, 137), (206, 203, 246), (255, 255, 255)
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f"Poppins-{w}.ttf"), s)
CROP = "crop=1206:2144:0:478"          # native, no scale
K = 1206 / 1080                        # 1080-space -> native
M, PANEL_W = 72, 846                   # 72..918 keeps clear of the right 15%
TOP, BOT = 265, 1275
PANEL_X0, PANEL_PW = 40, 878   # panels wider (her Dec 30 note); right edge stays at x 918
PILL_TOP = 1305
BEAT_T = (("sent", 3.0), ("proposal", 5.2), ("fees", 22.5), ("details", 28.0), ("bill", 32.0), ("real", 36.0))

# crops in 1080-space (x0, y0, x1, y1)
C_PROPOSAL = (20, 60, 1060, 640)
C_SENT = (230, 300, 1060, 1440)
C_FEES = (20, 380, 1060, 1160)
C_DETAILS = (30, 525, 1060, 895)
C_BILL = (30, 640, 1060, 1500)
C_REAL = (30, 380, 1060, 800)


def grab():
    os.makedirs(BEATS, exist_ok=True)
    for name, t in BEAT_T:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", SRC, "-frames:v", "1",
                        "-vf", CROP, os.path.join(BEATS, name + ".png")], check=True)


def fit_crop(path, box, maxh):
    im = Image.open(path).convert("RGB").crop(tuple(int(v * K) for v in box))
    # trim blank side margins so the text fills the panel (her Dec 30 note: bigger cut-outs)
    mask = im.convert("L").point(lambda v: 255 if v < 150 else 0)
    bb = mask.getbbox()
    if bb:
        left, right = max(0, bb[0] - 16), min(im.width, bb[2] + 16)
        if right - left > im.width * 0.55:
            im = im.crop((left, 0, right, im.height))
    s = min(PANEL_PW / im.width, maxh / im.height)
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


def screen(num=None, head=None, panel=None, body=None, head_px=84):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    hf = F("600", head_px)
    head_lines = wrap(d, head, hf, W - 2 * M - (170 if num else 0)) if head else []
    head_h = max(len(head_lines) * int(head_px * 1.2), 140 if num else 0)
    pan = None
    if panel is not None:
        maxh = BOT - TOP - head_h - 70
        pan = fit_crop(panel[0], panel[1], maxh)
    bf = F("600", 66)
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
        px = PANEL_X0 + (PANEL_PW - pan.width) // 2
        d.rounded_rectangle([px - 12, y - 12, px + pan.width + 12, y + pan.height + 12], radius=30, fill=LAV)
        assert y + pan.height + 12 <= PILL_TOP - 30, f"panel border ends {y + pan.height + 12}"
        assert px - 12 >= 20 and px + pan.width + 12 <= 918 + 12
        img.paste(pan, (px, y))
        y += pan.height
    if body:
        y += 40
        d.rounded_rectangle([M, y, M + PANEL_W, y + body_h], radius=34, fill=LAV)
        ty = y + 45
        for ln in body_lines:
            d.text((M + 40, ty), ln, font=bf, fill=PURPLE); ty += 84
    return img


def before_after(name):
    """0-2s: left = the slow way and its time, right = one prompt, the time, the result."""
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    gap = 24
    cw = (PANEL_W - gap) // 2
    top, bot = 300, 1110
    lf, tf = F("700", 40), F("600", 54)
    if name == "instagram":
        cols = (("BEFORE", "They said $185 a person. 6 pages of fine print, 1 hour adding up fees.", False),
                ("AFTER", "1 prompt, 2 minutes. The real number was $261.", True))
    else:
        cols = (("BEFORE", "Stop adding up venue fees by hand: 6 pages, 1 hour.", False),
                ("AFTER", "1 prompt, 2 minutes. Every fee in one table.", True))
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
            d.text((x0 + 30, ty), ln, font=tf, fill=fg); ty += 76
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
    b = [0.0, 2.0 * SPEED, st(idx("Use")), st(idx("Step", 0)), st(idx("Step", 1)), st(idx("Step", 2)),
         st(idx("Step", 3)), st(idx("The", 0)), st(idx("The", 1)), st(idx("or", 1)),
         st(idx("Step", 4)), st(idx("Save")), end + 0.7]
    return [t / SPEED for t in b], wd, end


def build_shots(name):
    p = lambda n: os.path.join(BEATS, n + ".png")
    return [
        before_after(name),
        big_card(["Find every fee", "outside the", "per-person rate", "in 1 prompt."], px=76),
        big_card(["Use this when:", "a venue quotes", "a price per person", "and you need the", "real total."], px=60),
        screen(num=1, head="Open ChatGPT or Claude"),
        screen(num=2, head="Upload the proposal", panel=(p("proposal"), C_PROPOSAL)),
        screen(num=3, head="Paste this prompt", panel=(p("sent"), C_SENT)),
        screen(num=4, head="Read the table", panel=(p("fees"), C_FEES)),
        screen(num=4, head="Read the table", panel=(p("details"), C_DETAILS)),
        screen(num=4, head="Read the table", panel=(p("bill"), C_BILL)),
        screen(num=4, head="Read the table", panel=(p("real"), C_REAL)),
        screen(num=5, head="Check this yourself", body=["Check each fee against the page it names."]),
        big_card(["Save this for", "your next venue", "proposal."], px=76,
                 sub="The AI Fix #9. A new one every Monday, Tuesday and Thursday. Follow for the next."),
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
    shots = build_shots(name)
    assert len(shots) == len(bounds) - 1
    total = bounds[-1]
    n = int(round(total * FPS))
    cf = F("700", 84)
    caps = chunks(wd, end)
    out = os.path.join(HERE, f"ai-remake-real-price-{name}.mp4")
    vo = os.path.join(HERE, "build", "vo", "real-price-eryn.mp3")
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
                x, y = (W - tw) / 2, 1319
                d.rounded_rectangle([x - 34, y - 14, x + tw + 34, y + 104], radius=30, fill=(30, 24, 90))
                d.text((x, y), text, font=cf, fill=WHITE)
            cache = im.tobytes(); cur = key
        ff.stdin.write(cache)
    ff.stdin.close(); ff.wait()
    print(f"{name}: {total:.2f}s, scenes at {[round(b, 2) for b in bounds]}")


if __name__ == "__main__":
    if "--grab" in sys.argv:
        grab()
    if "--preview" in sys.argv:
        os.makedirs(os.path.join(HERE, "build", "preview"), exist_ok=True)
        for nm in ("instagram", "tiktok"):
            for k, im in enumerate(build_shots(nm)):
                if nm == "tiktok" and k > 0:
                    continue
                im.save(os.path.join(HERE, "build", "preview", f"{nm}-{k:02d}.png"))
        sys.exit(0)
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for nm in (args or ["tiktok", "instagram"]):
        render(nm)
