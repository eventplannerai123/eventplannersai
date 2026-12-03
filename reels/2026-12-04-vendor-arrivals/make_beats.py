"""Four freeze frames from her Thu 3 Dec recording of the Fri 4 vendor-arrivals Reel.

THE RECORDING IS NOT IN THIS REPO. 41 MB of her screen, read from $VENDOR_SRC.
Drive id 1AcuVLyejCOYkDXBEeuxat_a9VD4VU836, in December 4.

Crop recomputed from the source: 1206x2622 iPhone capture, no rotation side
data, so 1206/0.5625 = 2144 tall, 478 off the top. Frames are pulled BY TIME
(the file is variable frame rate, so frame numbers are not reliable).

NO POP-UP: scanned the whole 22.8s recording at 1s intervals (and the chosen
frames at full size); nothing sits over the answer. (Thu 3's recording had the
ChatGPT "Get Plus" card at about 19-20.5s; this one does not.)

Opens on the flagged vendors (payoff first), then the prompt, then the foyer
conflict table, then the AI's own recommendations.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build", "beats")
SRC = os.environ["VENDOR_SRC"]
CROP = "crop=1206:2144:0:478,scale=1080:1920:flags=lanczos"
POPUP = (-1.0, -1.0)   # none in this recording

BEATS = [
    ("b0-flags",   14.2),   # 1 Photo booth critical (6:15); 2 Florist tight turnaround (exactly 6:00); 2 Shared-space conflict
    ("b1-prompt",   1.4),   # the sent prompt bubble, PDF chip above it
    ("b2-foyer",   15.8),   # Shared-space conflict table: foyer 5:15-5:30, registration vs photo booth
    ("b3-recs",    22.6),   # 4. My recommendations + the DJ's exactly-15-minute buffer
]

# Amber highlights, snapped to the real ink by tools/cardkit.fit_highlight:
# (beat, seed_y inside the first line, lines to cover). Filled after the frames are looked at.
HIGHLIGHTS = {
    "b0-flags": [(258, 1), (612, 2)],   # "Will be 15 minutes late."; florist "exactly 6:00 PM. No contingency time whatsoever."
    "b2-foyer": [(362, 1), (706, 3)],   # table row 5:15-5:30 (both setting up); "Problem: Both teams ... foyer simultaneously"
    "b3-recs":  [(346, 3)],             # "2. Florist: Request arrival by 4:00 PM instead of 4:30 PM, creating a 30-minute buffer."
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
    for name, t in BEATS:
        assert not (POPUP[0] <= t <= POPUP[1]), f"{name} at {t}s is inside the pop-up window"
        raw = os.path.join(OUT, f"{name}-raw.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", SRC, "-frames:v", "1",
                        "-vf", CROP, os.path.join(OUT, f"{name}.png")], check=True)
        print(f"{name:12s} t={t}s")
    highlight()


if __name__ == "__main__":
    main()
