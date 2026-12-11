"""Fri 11 Dec test Reel (Instagram only): "Load-in at 8:00am. Doors at 4:00pm."

Format copied from the source Reel (a timed run of load-in-day beats, clock time on each),
in our list look: deep purple ground, lavender boxes, Poppins. Beats appear one at a time.
THE TIMES ARE HERS: CC drafted them Thu 10 Dec; she moved load-in to 8:00am and shifted
everything except doors open by two hours. No footage, no names, no CTA, no prompt.
Silent audio track: she adds a trending song in the Instagram app.
"""
import os, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build", "frames")
FONTS = os.path.join(HERE, "build", "fonts")
W, H = 1080, 1920
PURPLE, LAVENDER, WHITE = (60, 52, 137), (206, 203, 246), (255, 255, 255)
P400, P600 = (os.path.join(FONTS, f"Poppins-{w}.ttf") for w in (400, 600))
F = lambda p, s: ImageFont.truetype(p, s)
M, PAD_X, PAD_Y, GAP, RADIUS = 72, 40, 30, 26, 26
HANDLE = "@aiforeventplanners"

TITLE = ["Load-in at 8:00am.", "Doors at 4:00pm."]
BEATS = [
    ("8:00am", "Load-in starts"),
    ("9:40am", "The truck arrives"),
    ("11:00am", "Tables go up"),
    ("1:00pm", "Audio visual check"),
    ("3:00pm", "Client walkthrough"),
    ("4:00pm", "Doors open"),
]
TITLE_PX, BOX_PX = 76, 44
TOP, BOTTOM = 250, 1440


def frame(n):
    img = Image.new("RGB", (W, H), PURPLE)
    d = ImageDraw.Draw(img)
    tf, tb, bf = F(P600, TITLE_PX), F(P600, BOX_PX), F(P400, BOX_PX)
    tstep = int(TITLE_PX * 1.16)
    bh = int(BOX_PX * 1.34) + 2 * PAD_Y
    total = len(TITLE) * tstep + int(TITLE_PX * 0.8) + len(BEATS) * bh + GAP * (len(BEATS) - 1)
    assert total <= BOTTOM - TOP, total
    y = TOP + (BOTTOM - TOP - total) // 2
    for ln in TITLE:
        d.text((M, y), ln, font=tf, fill=WHITE)
        y += tstep
    y += int(TITLE_PX * 0.8)
    for i, (t, label) in enumerate(BEATS):
        if i < n:
            d.rounded_rectangle([M, y, W - M, y + bh], radius=RADIUS, fill=LAVENDER)
            d.text((M + PAD_X, y + PAD_Y), t, font=tb, fill=PURPLE)
            d.text((M + PAD_X + 230, y + PAD_Y), label, font=bf, fill=PURPLE)
        y += bh + GAP
    d.text(((W - d.textlength(HANDLE, font=F(P400, 24))) / 2, H - 92), HANDLE, font=F(P400, 24), fill=LAVENDER)
    end = y - GAP
    assert end <= BOTTOM, end
    return img


def main():
    joined = " ".join(TITLE + [a + " " + b for a, b in BEATS]).lower()
    for banned in ("budget", "prompt", "chatgpt", "link in bio", "gumroad", "comment ", "trial", " av "):
        assert banned not in joined, banned
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    durs = [1.4] + [1.3] * (len(BEATS) - 1) + [2.9]   # title, five beats, last beat held
    lst = []
    for n in range(0, len(BEATS) + 1):
        p = os.path.join(OUT, f"f{n}.png"); frame(n).save(p)
        lst.append((p, durs[n]))
    with open(os.path.join(OUT, "list.txt"), "w") as f:
        for p, dur in lst:
            f.write(f"file '{p}'\nduration {dur}\n")
        f.write(f"file '{lst[-1][0]}'\n")
    total = sum(durs)
    out = os.path.join(HERE, "load-in-instagram.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "list.txt"),
                    "-f", "lavfi", "-t", f"{total}", "-i", "anullsrc=r=48000:cl=stereo",
                    "-vf", "scale=1080:1920,fps=30,setsar=1,format=yuv420p", "-c:v", "libx264", "-profile:v", "high",
                    "-crf", "19", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", f"{total}", out], check=True)
    print(f"{total:.1f}s -> {os.path.basename(out)}")


if __name__ == "__main__":
    main()
