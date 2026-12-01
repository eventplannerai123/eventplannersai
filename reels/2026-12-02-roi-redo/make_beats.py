"""Five freeze frames from her Mon 30 Nov SECOND recording of the Tue 1 Dec seating redo.

THE RECORDING IS NOT IN THIS REPO. 90 MB of her screen, read from $SEAT_SRC.
Drive id 1JyUxZIeu5sW5Gjsr6dF8chp8JyipT3yy, in December 1.

Crop recomputed from the source: 1206x2622 iPhone capture, 60fps, no rotation
side data, so 1206/0.5625 = 2144 tall, 478 off the top.

**THIS IS THE SECOND TAKE.** Her first (Drive 1h91NWQBVXMvMyfDRpZJtWLQPWZ0Jw-1e)
read "too many errors found" and wanted the output as a list or an Excel file.
Both fixes: the filler notes in the guest list that the AI had turned into
flags of their own were removed, and the prompt now asks for a table and a
numbered list. This take names exactly the three seeded conflicts.

Ad- and pop-up-checked over the whole recording: bottom 560px every 2 seconds.
Nothing.

OPENS ON THE CONSTRAINT AUDIT, per the Tue 1 Dec block: the frame where
"There are three conflicts" and all three numbered headings are on screen.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build", "beats")
SRC = os.environ["SEAT_SRC"]
CROP = "crop=1206:2144:0:478,scale=1080:1920:flags=lanczos"

BEATS = [
    ("b0-objective1", 1290),   # t=21.5  Objective 1: Not met, 121 / 150, 80.7%
    ("b1-prompt",      156),   # t=2.6   the sent prompt bubble, PDF chip above it
    ("b2-overall",    1170),   # t=19.5  "Two of the three objectives were met"; the reception was too noisy
    ("b3-noise",      1572),   # t=26.2  Responses 38, 46, 50, 55: the volume comments
]


# Amber highlights, snapped to the real ink by tools/cardkit.fit_highlight (never
# typed by hand): (beat, seed_y inside the first line, lines to cover).
HIGHLIGHTS = {
    "b0-objective1": [(637, 1), (1145, 3)],   # "121 / 150"; "attracted 168 ... only 121 came from priority accounts"
    "b2-overall":    [(1004, 3)],              # "the reception was too noisy for meaningful conversation and networking"
    "b3-noise":      [(756, 3)],               # Response 46: "The noise was so significant that the guest stopped trying to network."
}
SAFE_TOP, SAFE_BOT = 230, 1440


def highlight():
    import sys
    sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
    from PIL import Image
    import cardkit
    for name, spots in HIGHLIGHTS.items():
        path = os.path.join(OUT, f"{name}.png")
        raw = os.path.join(OUT, f"{name}-raw.png")
        if not os.path.exists(raw):
            os.replace(path, raw)
        img = Image.open(raw).convert("RGB")
        for seed, lines in spots:
            box = cardkit.fit_highlight(raw, seed, lines=lines, pad_y=4, name=name)
            cardkit.draw_highlight(img, box, SAFE_TOP, SAFE_BOT, name)
        img.save(path)


def main():
    os.makedirs(OUT, exist_ok=True)
    frames = [n for _, n in BEATS]
    assert len(set(frames)) == len(frames)
    order = sorted(range(len(BEATS)), key=lambda i: frames[i])
    expr = "+".join(f"eq(n\\,{n})" for n in sorted(frames))
    tmp = os.path.join(OUT, "_pass%02d.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC,
                    "-vf", f"select='{expr}',{CROP}", "-vsync", "0", tmp], check=True)
    got = sorted(f for f in os.listdir(OUT) if f.startswith("_pass"))
    assert len(got) == len(BEATS), f"{len(got)} frames came out, not {len(BEATS)}"
    for slot, i in enumerate(order, start=1):
        name, n = BEATS[i]
        os.replace(os.path.join(OUT, f"_pass{slot:02d}.png"), os.path.join(OUT, f"{name}.png"))
        print(f"{name:13s} frame {n}  t={n / 60:6.2f}s")
    highlight()


if __name__ == "__main__":
    main()
