"""THE AI FIX #2 (Thu 10 Dec, 6:30pm) — "Chase every vendor who hasn't confirmed, in 1 prompt."

The new AI Reel format (guide, Dec 6): 25-30s, one big numbered step per screen, prompt held
on screen 2s+, word-by-word captions throughout, end card "Save this for your next final
two weeks out." + "The AI Fix #2. New one every Tuesday and Thursday. Follow for the next."

Source: her Tue 8 Dec phone recording (Drive 1k4knwSuaqkZA8sMt4ygdWve-t7UpK_VL, in December 10), NOT in
this repo. 1206x2622, no rotation -> crop=1206:2144:0:478.
Broad tutorial: no event, guest count or date in title, voiceover or caption.
Voice: Eryn, sped 1.12x (atempo) to land near 28s; word timings scale with it.

Frames are composed in Python and piped to ffmpeg (raw rgb24), so captions can follow the
words exactly. Safe zones: nothing important in the top 12% (230px), right 15% (x>918)
or bottom 25% (y>1440); captions sit at y~1260-1380.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "build", "vo"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
import words as W_
import cardkit

SRC = os.environ.get("AIFIX_SRC", "")
BEATS = os.path.join(HERE, "build", "beats")
FONTS = os.path.join(HERE, "build", "fonts")
W, H, FPS = 1080, 1920, 30
SPEED = 1.12
PURPLE, LAV, WHITE = (60, 52, 137), (206, 203, 246), (255, 255, 255)
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f"Poppins-{w}.ttf"), s)
CROP = "crop=1206:2144:0:478,scale=1080:1920:flags=lanczos"
M, PANEL_W = 72, 846          # 72..918 keeps clear of the right 15%
TOP, BOT = 250, 1200


def grab():
    os.makedirs(BEATS, exist_ok=True)
    for name, t in (("files-prompt", 0.3), ("result", 16.0)):
        p = os.path.join(BEATS, name + ".png")
        raw = os.path.join(BEATS, name + "-raw.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", SRC, "-frames:v", "1",
                        "-vf", CROP, raw], check=True)
    # Highlights on the result frame, snapped to the real ink (never typed by hand).
    raw = os.path.join(BEATS, "result-raw.png")
    img = Image.open(raw).convert("RGB")
    for seed, lines in ((325, 2), (1017, 1)):    # "I found 5 vendors with outstanding confirmations." ; "1. Caterer — Final dietary counts"
        box = cardkit.fit_highlight(raw, seed, lines=lines, pad_y=6, name="result")
        cardkit.draw_highlight(img, box, 230, 1440, "result")
    img.save(os.path.join(BEATS, "result.png"))
    Image.open(os.path.join(BEATS, "files-prompt-raw.png")).save(os.path.join(BEATS, "files-prompt.png"))


def fit_crop(path, box, maxh):
    im = Image.open(path).convert("RGB").crop(box)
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


def screen(num=None, head=None, panel=None, body=None, big=None, head_px=76):
    """One 1080x1920 screen: deep purple, optional numbered badge + heading, optional panel."""
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    hf = F("600", head_px)
    y = TOP
    blocks_h = 0
    head_lines = wrap(d, head, hf, W - 2 * M - (170 if num else 0)) if head else []
    head_h = max(len(head_lines) * int(head_px * 1.2), 140 if num else 0)
    pan = None
    if panel is not None:
        maxh = BOT - TOP - head_h - 40
        pan = fit_crop(*panel[:2], maxh=panel[2] if len(panel) > 2 else maxh) if False else fit_crop(panel[0], panel[1], maxh)
    body_h = 0
    bf = F("600", 60)
    body_lines = []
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
        img.paste(pan, (px, y))
        y += pan.height
    if body:
        y += 40
        d.rounded_rectangle([M, y, M + PANEL_W, y + body_h], radius=34, fill=LAV)
        ty = y + 45
        for ln in body_lines:
            d.text((M + 40, ty), ln, font=bf, fill=PURPLE); ty += 84
    assert y <= BOT + 20 + body_h, f"screen runs to {y}"
    return img


def big_card(lines, px=92, sub=None):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    f = F("700", px)
    h = len(lines) * int(px * 1.25)
    y = 640 - h // 2 + 100
    pad = 50
    wmax = max(d.textlength(l, font=f) for l in lines)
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
    end = (W_.IG_END if name == "instagram" else W_.TT_END)
    idx = lambda w, nth=0: [i for i, x in enumerate(wd) if x[0] == w][nth]
    st = lambda i: max(0.0, wd[i][1] - 0.12)
    b = [0.0, st(idx("Use")), st(idx("Step", 0)), st(idx("Step", 1)), st(idx("Step", 2)),
         st(idx("Step", 3)), st(idx("Step", 4)), st(idx("Save")), end + 0.7]
    return [t / SPEED for t in b], wd


def build_cut(name):
    base = {k: os.path.join(BEATS, v) for k, v in (("fp", "files-prompt.png"), ("res", "result.png"))}
    hook = ("Chase every vendor who hasn't confirmed, in 1 prompt." if name == "instagram"
            else "Stop writing vendor follow-ups one at a time.")
    shots = [
        screen(head=hook, panel=(base["res"], (30, 250, 1060, 1100)), head_px=66),
        big_card(["Use this when:", "you're two weeks out", "and half your vendors", "have gone quiet."], px=60),
        screen(num=1, head="Open ChatGPT or Claude"),
        screen(num=2, head="Upload your vendor list", panel=(base["fp"], (0, 0, 1080, 330))),
        screen(num=3, head="Paste this prompt", panel=(base["fp"], (30, 300, 1050, 900))),
        screen(num=4, head="Read the emails: one per vendor", panel=(base["res"], (30, 250, 1060, 1100))),
        screen(num=5, head="Check this yourself",
               body=["If a vendor already told you something by phone, AI doesn't know.", "Delete that line before you send."]),
        big_card(["Save this for", "two weeks out."], sub="The AI Fix #2. New one every Tuesday and Thursday. Follow for the next."),
    ]
    return shots


def chunks(wd, end):
    """Two words per caption (one if the word ends a sentence early); each lasts until the next."""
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
    bounds, wd = scenes(name)
    shots = build_cut(name)
    total = bounds[-1]
    n = int(round(total * FPS))
    cf = F("700", 76)
    caps = chunks(wd, bounds[-2] + 0.6 * SPEED)
    d0 = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    out = os.path.join(HERE, f"ai-fix-2-{name}.mp4")
    vo = os.path.join(HERE, "build", "vo", f"ai-fix-2-{name}-eryn.mp3")
    gain = float(os.environ.get("GAIN", "14.5"))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", vo,
                           "-filter_complex", f"[1:a]atempo={SPEED},volume={gain}dB,alimiter=limit=0.841:level=0,apad,atrim=duration={total:.3f}[a]",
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
    print(f"{name}: {total:.2f}s, scenes at {[round(b,2) for b in bounds]}")


if __name__ == "__main__":
    if "--grab" in sys.argv:
        grab()
    for nm in (sys.argv[1:] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ["tiktok", "instagram"]):
        render(nm)
