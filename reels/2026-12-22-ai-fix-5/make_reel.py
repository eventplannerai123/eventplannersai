"""THE AI FIX #5 (Tue 22 Dec, 6:30pm) — "What planners assume vs what the ADA says." Image Reel + 8 JPEG slides for TikTok.

Built exactly as the guide's Tue 22 block is written (approved by Sahiba Dec 17): opening slide, six two-column slides
(left "What planners assume", right "What's actually true"), one prompt slide. EVERY SLIDE LINE IS THE GUIDE'S WORDING,
UNCHANGED (each was checked against ADA.gov and the court case). Free admission for aides stays "industry best practice",
never "the law" (asserted below). Eryn voiceover reads each pair, 1.12x, word-by-word captions on the Reel only.
Panel area TOP 235 .. BOT 1209, nothing right of x 918, caption pill at y 1251+ (asserted).
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "build", "vo"))
import words as W_

FONTS = os.path.join(HERE, "build", "fonts")
W, H, FPS = 1080, 1920, 30
SPEED = 1.12
PURPLE, LAV, WHITE = (60, 52, 137), (206, 203, 246), (255, 255, 255)
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f"Poppins-{w}.ttf"), s)
M, PANEL_W = 72, 846
TOP, BOT, PILL_TOP = 235, 1209, 1251

OPENING = "6 accessibility rules every event planner should know."
LEFT_LABEL, RIGHT_LABEL = "What planners assume", "What\u2019s actually true"
PAIRS = [
    ("The aide buys a ticket like everyone else.",
     "Industry best practice is to admit aides free. A federal court has required a museum to do exactly that."),
    ("Ask for proof before selling an accessible seat.",
     "You can\u2019t require proof of disability. You can ask the buyer to confirm the seat is needed."),
    ("Accessible seats can cost more.",
     "They can\u2019t cost more than other seats in the same section, fees included."),
    ("Their friends can sit somewhere else.",
     "Up to 3 companions can buy seats in the same row, next to the accessible seat."),
    ("Ask to see the service dog\u2019s paperwork.",
     "Staff can ask only two questions: is the dog required because of a disability, and what task is it trained to do?"),
    ("The guest brings their own interpreter.",
     "Effective communication, such as an ASL interpreter or captions, is generally on the business or event, at no charge to the guest."),
]
PROMPT = ("Here\u2019s my event plan: [venue, ticketing, registration form, agenda]. Check it against ADA basics for events: "
          "accessible entrance and route, restrooms, seating and companion seats, service animal policy, effective communication "
          "(captions, interpreters), and a way for guests to request accommodations. List anything missing and how to fix it, "
          "and flag anything I should confirm with the venue or a lawyer.")

# the wording rule: aides are "industry best practice", never "the law"
assert "industry best practice" in PAIRS[0][1].lower()
assert "the law" not in " ".join(a + " " + b for a, b in PAIRS).lower()


def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            out.append(cur); cur = w
    return out + [cur] if cur else out


def opening():
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    f = F("700", 84)
    lines = wrap(d, OPENING, f, PANEL_W - 80)
    step = int(84 * 1.22)
    h = len(lines) * step
    y = (TOP + BOT) // 2 - h // 2 - 40
    pad = 56
    d.rounded_rectangle([M, y - pad, M + PANEL_W, y + h + pad - 10], radius=40, fill=LAV)
    for ln in lines:
        d.text((M + 40, y), ln, font=f, fill=PURPLE); y += step
    assert y + pad <= PILL_TOP - 30
    return img


def pair_slide(i):
    left, right = PAIRS[i]
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    gap = 24
    cw = (PANEL_W - gap) // 2
    px = 36
    body = F("400", 41)
    step = 55
    lab = F("600", 32)
    ll, rl = wrap(d, left, body, cw - 2 * px + 8), wrap(d, right, body, cw - 2 * px + 8)
    ph = max(len(ll), len(rl)) * step + 2 * 40
    lab_h = 90
    total = lab_h + ph
    y0 = TOP + (BOT - TOP - total) // 2
    for k, (label, lines) in enumerate(((LEFT_LABEL, ll), (RIGHT_LABEL, rl))):
        x0 = M + k * (cw + gap)
        d.text((x0 + 6, y0), label, font=lab, fill=WHITE if k else LAV)
        top = y0 + lab_h - 20
        d.rounded_rectangle([x0, top, x0 + cw, top + ph], radius=30, fill=LAV)
        ty = top + 40
        for ln in lines:
            d.text((x0 + px - 4, ty), ln, font=body, fill=PURPLE); ty += step
        assert top + ph <= BOT, (i, top + ph)
    # right-column heading is brighter so the true side reads as the answer
    n = F("700", 26)
    d.text((M + PANEL_W - d.textlength(f"{i + 1} of 6", font=n), y0 - 56), f"{i + 1} of 6", font=n, fill=LAV)
    return img


def prompt_slide():
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    hf = F("700", 64)
    bf = F("400", 37)
    step = 51
    lines = wrap(d, PROMPT, bf, PANEL_W - 2 * 36)
    ph = len(lines) * step + 2 * 40
    total = 90 + 30 + ph
    y = TOP + (BOT - TOP - total) // 2
    d.text((M, y), "Paste this prompt", font=hf, fill=WHITE)
    y += 120
    d.rounded_rectangle([M, y, M + PANEL_W, y + ph], radius=30, fill=LAV)
    ty = y + 40
    for ln in lines:
        d.text((M + 36, ty), ln, font=bf, fill=PURPLE); ty += step
    assert y + ph <= BOT, y + ph
    return img


def slides():
    return [opening()] + [pair_slide(i) for i in range(6)] + [prompt_slide()]


def bounds():
    wd = W_.IG
    pl = [i for i, x in enumerate(wd) if x[0] == "Planners"]
    then = [i for i, x in enumerate(wd) if x[0] == "Then"][0]
    st = lambda i: max(0.0, wd[i][1] - 0.15)
    b = [0.0] + [st(i) for i in pl] + [st(then), W_.IG_END + 0.7]
    return [t / SPEED for t in b]


_CF = F("700", 76)
_MEASURE = ImageDraw.Draw(Image.new("RGB", (10, 10)))


def chunks(wd, end):
    out, i = [], 0
    while i < len(wd):
        j = i + 1
        if (not wd[i][0].endswith((".", ",", ":", "?")) and j < len(wd)
                and _MEASURE.textlength(wd[i][0] + " " + wd[j][0], font=_CF) <= 860):
            j += 1
        out.append((" ".join(w for w, _ in wd[i:j]), wd[i][1] / SPEED,
                    (wd[j][1] / SPEED if j < len(wd) else end / SPEED)))
        i = j
    return out


def render():
    bd = bounds()
    shots = slides()
    assert len(shots) == len(bd) - 1 == 8
    total = bd[-1]
    n = int(round(total * FPS))
    cf = F("700", 76)
    caps = chunks(W_.IG, W_.IG_END)
    out = os.path.join(HERE, "ai-fix-5-instagram.mp4")
    vo = os.path.join(HERE, "build", "vo", "ai-fix-5-instagram-eryn.mp3")
    gain = float(os.environ.get("GAIN", "14.5"))
    limit = float(os.environ.get("LIMIT", "0.794"))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", vo,
                           "-filter_complex", f"[1:a]atempo={SPEED},volume={gain}dB,alimiter=limit={limit}:level=0,apad,atrim=duration={total:.3f}[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high", "-crf", "19",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k",
                           "-ar", "48000", "-t", f"{total:.3f}", out], stdin=subprocess.PIPE)
    cur, cache = None, None
    for f in range(n):
        t = f / FPS
        s = max(i for i in range(len(shots)) if bd[i] <= t + 1e-9)
        text = next((c[0] for c in caps if c[1] <= t < c[2]), None)
        key = (s, text)
        if key != cur:
            im = shots[s].copy()
            if text:
                d = ImageDraw.Draw(im)
                tw = d.textlength(text, font=cf)
                assert tw <= 846 + 60, text
                x, y = (W - tw) / 2, 1265
                d.rounded_rectangle([x - 34, y - 14, x + tw + 34, y + 104], radius=30, fill=(30, 24, 90))
                d.text((x, y), text, font=cf, fill=WHITE)
            cache = im.tobytes(); cur = key
        ff.stdin.write(cache)
    ff.stdin.close(); ff.wait()
    print(f"instagram: {total:.2f}s, scenes at {[round(b, 2) for b in bd]}")


def jpegs():
    d = os.path.join(HERE, "tiktok-slides")
    os.makedirs(d, exist_ok=True)
    for i, im in enumerate(slides(), 1):
        im.save(os.path.join(d, f"2026-12-22-ai-fix-5-tiktok-{i}.jpg"), quality=95)
    print("8 slides written")


if __name__ == "__main__":
    if "--slides" in sys.argv:
        jpegs()
    else:
        render()
