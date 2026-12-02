"""Four freeze frames from her Wed 2 Dec recording of the Thu 3 venue-check Reel.

THE RECORDING IS NOT IN THIS REPO. 48 MB of her screen, read from $VENUE_SRC.
Drive id 1FhjQQYTxXKE-TsFVQJufpXZKsiT_oQvP, in December 3.

Crop recomputed from the source: 1206x2622 iPhone capture, no rotation side
data, so 1206/0.5625 = 2144 tall, 478 off the top. Frames are pulled BY TIME
(the file is variable frame rate, so frame numbers are not reliable).

THE POP-UP: "Create richer images from your files / Get Plus" sits over the
bottom of the answer at about 19-20.5s, as section 5 scrolls in. She asked for
it gone ("Around step 5 remove the pop up that comes up"), so no beat is taken
from inside that window; b0 is t=20.7, the first clean frame that still shows
both flagged gaps. Every chosen frame is checked below for the pop-up's blue
"Get Plus" button.

Opens on the two flagged gaps (payoff first), then the prompt, then the AV and
Wi-Fi sections, then the AI's own "biggest concern".
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build", "beats")
SRC = os.environ["VENUE_SRC"]
CROP = "crop=1206:2144:0:478,scale=1080:1920:flags=lanczos"
POPUP = (19.0, 20.6)

BEATS = [
    ("b0-gaps",    20.7),   # 1 Significant Registration table count; 2 Significant Power requirements
    ("b1-prompt",   1.4),   # the sent prompt bubble, PDF chip above it
    ("b2-av-wifi", 15.0),   # "Important: the 2.5-hour AV setup window..." + "3. Wi-Fi and connectivity test sheet"
    ("b3-concern", 25.5),   # "My biggest concern: The two 8ft registration tables and the missing power provision"
]

# Amber highlights, snapped to the real ink by tools/cardkit.fit_highlight:
# (beat, seed_y inside the first line, lines to cover). Filled after the frames are looked at.
HIGHLIGHTS = {
    "b0-gaps":    [(555, 4), (1201, 2)],   # "Action: Venue owes you one table ... being provided"; "BEO: No registration power provision is documented."
    "b2-av-wifi": [(810, 5)],              # "Important: The 2.5-hour AV setup window ... flag any delays immediately."
    "b3-concern": [(702, 5)],              # "My biggest concern: The two 8ft registration tables and the missing power provision ..."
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
