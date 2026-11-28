"""Assemble the Mon 30 Nov hat giveaway Reel, both cuts.

HER FOOTAGE, FILMED SAT 28: IMG_0466.mov, 9.62s, 1920x1080 flagged
rotation=-90 so it decodes as 1080x1920 and needs no crop. It pans from the
laptop to the hat and the hat only arrives about 5s in, so PAYOFF FIRST means
opening on the hat: the last 3.4s (6.2-9.62) play first, then the whole move
from the laptop to the hat at 1.2x, then the end card. NOT IN THIS REPO: the
repo is public and her raw clip stays out of it; set HAT_SRC to a local copy.

Cut points come from the voiceover's own pauses: the closing clause ("comment
the AI shortcut...") starts at about 7.9s IG / 8.4s TikTok, the end card lands
under it and holds past the last word.
"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.join(HERE, "build", "cards")
VO = os.path.join(HERE, "build", "vo")
SRC = os.environ.get("HAT_SRC", "")
W, H, FPS = 1080, 1920, 30
HOOK_UNTIL = 2.0
HAT_FIRST = (6.20, 3.42)          # start, length, 1.0x
PAN = (0.00, 7.40, 1.2)           # whole move laptop -> hat, sped 1.2x
GAIN_DB = {"instagram": 12.3, "tiktok": 12.1}
CARD = {"instagram": 4.20, "tiktok": 4.50}


def render(cut):
    footage = round(HAT_FIRST[1] + PAN[1] / PAN[2], 3)
    card = CARD[cut]
    total = round(footage + card, 3)
    out = os.path.join(HERE, f"hat-giveaway-{cut}.mp4")
    vo = os.path.join(VO, f"hat-{cut}-eryn.mp3")
    fc = (
        f"[0:v]trim=start={HAT_FIRST[0]}:duration={HAT_FIRST[1]},setpts=PTS-STARTPTS,"
        f"scale={W}:{H},fps={FPS},setsar=1[a];"
        f"[0:v]trim=start={PAN[0]}:duration={PAN[1]},setpts=(PTS-STARTPTS)/{PAN[2]},"
        f"scale={W}:{H},fps={FPS},setsar=1[b];"
        f"[a][b]concat=n=2:v=1:a=0[v];"
        f"[1:v]scale={W}:{H},setsar=1[hook];"
        f"[v][hook]overlay=0:0:eof_action=repeat:repeatlast=1:enable='between(t,0,{HOOK_UNTIL})'[vh];"
        f"[2:v]scale={W}:{H},fps={FPS},setsar=1,trim=duration={card},setpts=PTS-STARTPTS[card];"
        f"[vh][card]concat=n=2:v=1:a=0[vout];"
        f"[3:a]volume={GAIN_DB[cut]}dB,alimiter=limit=0.841:level=0,apad,atrim=duration={total}[aout]"
    )
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC,
                    "-loop", "1", "-t", f"{HOOK_UNTIL + 0.1}", "-i", os.path.join(CARDS, "hook.png"),
                    "-loop", "1", "-t", f"{card}", "-i", os.path.join(CARDS, f"end-{cut}.png"),
                    "-i", vo, "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
                    "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", f"{total}", out], check=True)
    print(f"{cut}: footage {footage:.2f}s + card {card:.2f}s = {total:.2f}s")


if __name__ == "__main__":
    assert SRC, "set HAT_SRC to a local copy of IMG_0466.mov"
    for c in ("instagram", "tiktok"):
        render(c)
