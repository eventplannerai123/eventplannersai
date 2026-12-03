"""Four freeze frames from her Thu 3 Dec recording of the Fri 4 vendor-arrivals Reel.

THE RECORDING IS NOT IN THIS REPO. 41 MB of her screen, read from $SITE_SRC.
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
SRC = os.environ["SITE_SRC"]
CROP = "crop=1206:2144:0:478,scale=1080:1920:flags=lanczos"
POPUP = (-1.0, -1.0)   # none in this recording

BEATS = [
    ("b0-questions", 29.0),   # 6. Questions the venue has not actually answered: No answer x4, Unclear, Not provided
    ("b1-prompt",     2.0),   # the sent prompt bubble, PDF chip above it
    ("b2-firewall",  18.5),   # 2. Firewall, VPN and port restrictions: Unanswered, critical for the livestreamed keynote
    ("b3-assess",    38.6),   # My assessment: would not sign off yet
]

# Amber highlights, snapped to the real ink by tools/cardkit.fit_highlight:
# (beat, seed_y inside the first line, lines to cover). Filled after the frames are looked at.
HIGHLIGHTS = {
    "b0-questions": [(352, 2), (520, 2), (688, 2)],   # "Is there a firewall?", "Are VPNs restricted?", "Are any ports blocked?" -> No answer
    "b2-firewall":  [(376, 1), (592, 1)],             # section heading; "Critical for the livestreamed keynote."
    "b3-assess":    [(790, 6)],                       # "My assessment: I would not sign off ... showstoppers for the livestreamed keynote."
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
