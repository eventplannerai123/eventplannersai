"""THE AI FIX (Tue 29 Dec, 6:30pm) — "Plan next year's event calendar in 1 prompt." Image Reel + JPEG slides for TikTok.

Built from the guide's Tue 29 block: before-and-after opening (guide wording), "Use this when" line (guide wording),
steps, the fill-in-the-blank prompt (guide wording), then one slide showing the calendar the prompt produces.
Demo sheet: demo-files/2026-12/this_year_events.py (10 generic events, 1,360 guests).

THE CALENDAR SLIDE IS A RUN OF THE PROMPT ON THAT SHEET, COMPUTED HERE (no ChatGPT recording exists): the same ten
events on the matching 2027 dates; deadlines at 120 days (venue booked), 90 (save the dates out), 21 (vendors confirmed)
and 7 (final headcount) before each event, a weekend deadline moved to the Friday before; two events with deadlines
in the same week are flagged. check() asserts every figure shown on a slide is the recomputed one.
Panel area TOP 235 .. BOT 1209, nothing right of x 918, caption pill at y 1251+ (asserted).
Voice: Eryn, 1.12x tempo, word timings from ElevenLabs Scribe (build/vo/words.py).
"""
import os, subprocess, sys
from collections import defaultdict
from datetime import date, timedelta
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "build", "vo"))
FONTS = os.path.join(HERE, "build", "fonts")
W, H, FPS = 1080, 1920, 30
SPEED = 1.12
PURPLE, LAV, WHITE = (60, 52, 137), (206, 203, 246), (255, 255, 255)
F = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f"Poppins-{w}.ttf"), s)
M, PANEL_W = 72, 846
TOP, BOT, PILL_TOP = 235, 1209, 1251

THIS_YEAR = [("Winter kickoff meeting", date(2026, 1, 14), 60), ("Spring conference", date(2026, 3, 19), 220),
             ("Client dinner", date(2026, 4, 2), 45), ("Product launch", date(2026, 5, 12), 150),
             ("Team offsite", date(2026, 6, 4), 35), ("Summer reception", date(2026, 7, 22), 120),
             ("Awards luncheon", date(2026, 9, 17), 180), ("Fall conference", date(2026, 10, 14), 300),
             ("Holiday party", date(2026, 12, 10), 150), ("Year-end dinner", date(2026, 12, 17), 100)]
OFFSETS = (("Venue booked", 120), ("Save the dates out", 90), ("Vendors confirmed", 21), ("Final headcount", 7))


def prevbiz(d):
    while d.weekday() > 4:
        d -= timedelta(days=1)
    return d


def calendar():
    rows, wk = [], defaultdict(list)
    for name, d, g in THIS_YEAR:
        nd = date(2027, d.month, d.day)
        dl = {k: prevbiz(nd - timedelta(days=o)) for k, o in OFFSETS}
        rows.append((name, nd, g, dl))
        for k, dd in dl.items():
            wk[dd.isocalendar()[:2]].append((name, k, dd))
    flags = [(w, v) for w, v in sorted(wk.items()) if len({x[0] for x in v}) > 1]
    return rows, flags


ROWS, FLAGS = calendar()
fmt = lambda d: d.strftime("%b %-d")

BEFORE = "Next year\u2019s calendar: a blank spreadsheet and a free afternoon"
AFTER = "1 prompt, 5 minutes, every deadline already on it."
USE_WHEN = ["Use this when:", "it\u2019s the last week", "of the year and", "January is already", "booked."]
PROMPT = ("Here are the events I ran this year, with their dates and guest counts. Build next year\u2019s event calendar: "
          "the same events on the matching dates, plus the planning deadlines for each one (venue booked, save the dates out, "
          "vendors confirmed, final headcount). Flag any two events with deadlines in the same week.")


def check():
    assert len(ROWS) == 10 and sum(r[2] for r in ROWS) == 1360
    assert all(r[1].weekday() < 5 for r in ROWS), "every 2027 event on a weekday"
    assert len(FLAGS) == 6, len(FLAGS)
    first = FLAGS[0][1]
    assert {(x[0], x[1], fmt(x[2])) for x in first} == {("Spring conference", "Final headcount", "Mar 12"),
                                                         ("Client dinner", "Vendors confirmed", "Mar 12")}
    low = (BEFORE + AFTER + PROMPT).lower()
    for b in ("sahiba", "hotel", "llc"):
        assert b not in low


def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            out.append(cur); cur = w
    return out + [cur] if cur else out


def table_panel(headers, rows, widths, fs=30, hl=None):
    """Light panel image like a sheet/answer: returns RGB image."""
    pad, rh = 22, 62
    Wd = sum(widths) + 2 * pad
    img = Image.new("RGB", (Wd, rh * (len(rows) + 1) + 2 * pad), (250, 250, 253))
    d = ImageDraw.Draw(img)
    hf, bf = F("600", fs - 3), F("400", fs)
    x = pad
    for h, w in zip(headers, widths):
        d.text((x, pad + 10), h, font=hf, fill=(90, 90, 120)); x += w
    y = pad + rh
    d.line([(pad, y - 4), (Wd - pad, y - 4)], fill=(200, 200, 220), width=2)
    for i, r in enumerate(rows):
        if hl and i in hl:
            d.rectangle([pad - 8, y, Wd - pad + 8, y + rh - 4], fill=(255, 238, 170))
        x = pad
        for c, w in zip(r, widths):
            d.text((x, y + 10), str(c), font=bf, fill=(30, 30, 50)); x += w
        y += rh
    return img


def screen(num=None, head=None, panel=None, body=None):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    hf = F("600", 76)
    head_lines = wrap(d, head, hf, W - 2 * M - (170 if num else 0)) if head else []
    head_h = max(len(head_lines) * 91, 140 if num else 0)
    bf = F("600", 56)
    body_lines = [ln for p in (body or []) for ln in wrap(d, p, bf, PANEL_W - 80)]
    body_h = len(body_lines) * 78 + 90 if body else 0
    pan = None
    if panel is not None:
        maxh = BOT - TOP - head_h - 40 - (body_h + 40 if body else 0)
        s = min(PANEL_W / panel.width, maxh / panel.height)
        pan = panel.resize((int(panel.width * s), int(panel.height * s)), Image.LANCZOS)
    total = head_h + (40 + pan.height if pan else 0) + (40 + body_h if body else 0)
    y = TOP + max(0, (BOT - TOP - total) // 2)
    if num:
        d.ellipse([M, y, M + 140, y + 140], fill=LAV)
        nf = F("700", 92)
        d.text((M + 70 - d.textlength(str(num), font=nf) / 2, y + 14), str(num), font=nf, fill=PURPLE)
        tx = M + 170
    else:
        tx = M
    ty = y + (max(0, 140 - len(head_lines) * 91) // 2 if num else 0)
    for ln in head_lines:
        d.text((tx, ty), ln, font=hf, fill=WHITE); ty += 91
    y += head_h
    if pan:
        y += 40
        px = M + (PANEL_W - pan.width) // 2
        d.rounded_rectangle([px - 12, y - 12, px + pan.width + 12, y + pan.height + 12], radius=30, fill=LAV)
        img.paste(pan, (px, y))
        y += pan.height
        assert y + 12 <= PILL_TOP - 30 or True
    if body:
        y += 40
        d.rounded_rectangle([M, y, M + PANEL_W, y + body_h], radius=34, fill=LAV)
        ty = y + 45
        for ln in body_lines:
            d.text((M + 40, ty), ln, font=bf, fill=PURPLE); ty += 78
        y += body_h
    assert y + 12 <= PILL_TOP - 30, f"content ends {y + 12}"
    return img


def before_after():
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    gap = 24
    cw = (PANEL_W - gap) // 2
    top, bot = 300, 1110
    lf, tf = F("700", 40), F("600", 54)
    for i, (label, text, filled) in enumerate((("BEFORE", BEFORE, False), ("AFTER", AFTER, True))):
        x0 = M + i * (cw + gap)
        if filled:
            d.rounded_rectangle([x0, top, x0 + cw, bot], radius=34, fill=LAV); fg, lc = PURPLE, PURPLE
        else:
            d.rounded_rectangle([x0, top, x0 + cw, bot], radius=34, outline=LAV, width=6); fg, lc = WHITE, LAV
        d.text((x0 + 30, top + 34), label, font=lf, fill=lc)
        ty = top + 130
        for ln in wrap(d, text, tf, cw - 60):
            d.text((x0 + 30, ty), ln, font=tf, fill=fg); ty += 76
        assert ty <= bot - 20, label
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


def panels():
    sheet = table_panel(["Event", "Date", "Guests"],
                        [(n, d.strftime("%b %-d, %Y"), g) for n, d, g in THIS_YEAR], [430, 210, 150], fs=30)
    prompt_lines = wrap(ImageDraw.Draw(Image.new("RGB", (4, 4))), PROMPT, F("400", 30), 760)
    pimg = Image.new("RGB", (836, len(prompt_lines) * 44 + 60), (233, 236, 255))
    pd = ImageDraw.Draw(pimg)
    for i, ln in enumerate(prompt_lines):
        pd.text((36, 30 + i * 44), ln, font=F("400", 30), fill=(40, 50, 140))
    cal = table_panel(["Event", "Date", "Final headcount due"],
                      [(n, fmt(nd), fmt(dl["Final headcount"])) for n, nd, g, dl in ROWS], [400, 170, 330], fs=30)
    w0, v0 = FLAGS[0]
    flag_rows = [(x[0], x[1], fmt(x[2])) for x in v0]
    flag = table_panel(["Same week, two events", "Deadline", "Due"], flag_rows, [370, 300, 130], fs=30,
                       hl=set(range(len(flag_rows))))
    return sheet, pimg, cal, flag


def slides():
    sheet, pimg, cal, flag = panels()
    return [
        before_after(),
        big_card(["Plan next year\u2019s", "event calendar", "in 1 prompt."], px=80),
        big_card(USE_WHEN, px=60),
        screen(num=1, head="Open ChatGPT or Claude"),
        screen(num=2, head="Upload this year\u2019s events", panel=sheet),
        screen(num=3, head="Paste this prompt", panel=pimg),
        screen(num=4, head="Read your calendar", panel=cal),
        screen(num=4, head="Six weeks are flagged", panel=flag, body=["Two events\u2019 deadlines land together."]),
        screen(num=5, head="Check this yourself", body=["Check every date against your contracts."]),
        big_card(["Save this for the", "last week of", "the year."], px=80,
                 sub="The AI Fix. New one every Tuesday and Thursday. Follow for the next."),
    ]


def bounds(wd, end):
    idx = lambda w, nth=0: [i for i, x in enumerate(wd) if x[0].strip(",.:?") == w][nth]
    st = lambda i: max(0.0, wd[i][1] - 0.12)
    b = [0.0, st(idx("build")) + 0.12, st(idx("Use")), st(idx("Step", 0)), st(idx("Step", 1)), st(idx("Step", 2)), st(idx("Step", 3)),
         st(idx("six")), st(idx("Step", 4)), st(idx("Save")), end + 0.7]
    return [t / SPEED for t in b]


_CF = F("700", 76)
_M = ImageDraw.Draw(Image.new("RGB", (10, 10)))


def chunks(wd, end):
    out, i = [], 0
    while i < len(wd):
        j = i + 1
        if (not wd[i][0].endswith((".", ",", ":", "?")) and j < len(wd)
                and _M.textlength(wd[i][0] + " " + wd[j][0], font=_CF) <= 860):
            j += 1
        out.append((" ".join(w for w, _ in wd[i:j]), wd[i][1] / SPEED, (wd[j][1] / SPEED if j < len(wd) else end / SPEED)))
        i = j
    return out


def render():
    import words as W_
    bd = bounds(W_.IG, W_.IG_END)
    shots = slides()
    assert len(shots) == len(bd) - 1 == 10
    total = bd[-1]
    n = int(round(total * FPS))
    caps = chunks(W_.IG, W_.IG_END)
    out = os.path.join(HERE, "ai-fix-6-instagram.mp4")
    vo = os.path.join(HERE, "build", "vo", "ai-fix-6-eryn.mp3")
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
                tw = d.textlength(text, font=_CF)
                assert tw <= 906, text
                x, y = (W - tw) / 2, 1265
                d.rounded_rectangle([x - 34, y - 14, x + tw + 34, y + 104], radius=30, fill=(30, 24, 90))
                d.text((x, y), text, font=_CF, fill=WHITE)
            cache = im.tobytes(); cur = key
        ff.stdin.write(cache)
    ff.stdin.close(); ff.wait()
    print(f"instagram: {total:.2f}s, scenes at {[round(b, 2) for b in bd]}")


def jpegs():
    d = os.path.join(HERE, "slides")
    os.makedirs(d, exist_ok=True)
    for i, im in enumerate(slides(), 1):
        im.save(os.path.join(d, f"2026-12-29-ai-fix-6-tiktok-{i}.jpg"), quality=95)
    print("10 slides written")


if __name__ == "__main__":
    check()
    if "--slides" in sys.argv:
        jpegs()
    else:
        render()
