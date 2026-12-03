"""Render the Fri 4 Dec site-visit Reel, both cuts.

From her recording of Thu 3 Dec (Drive 1AcuVLyejCOYkDXBEeuxat_a9VD4VU836, in
December 4): the AI flagged the photo booth (ready 6:15, 15 minutes after doors),
the florist (ready at exactly 6:00, no buffer) and the foyer overlap between
registration and the photo booth, drafted the walk-through note, and noted the
DJ's exactly-15-minute buffer. No pop-up in this recording.

Freeze frames with a slow push; highlights snapped by tools/cardkit.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build")
BEATS = os.path.join(BUILD, "beats")
CARDS = os.path.join(BUILD, "cards")

W, H, FPS = 1080, 1920, 30
PUSH = 1.04

PLAN = {
    "instagram": [("b0-questions", 3.30), ("b1-prompt", 4.70),
                  ("b2-firewall", 6.00), ("b3-assess", 3.55)],
    "tiktok":    [("b0-questions", 4.50), ("b1-prompt", 4.50),
                  ("b2-firewall", 5.00), ("b3-assess", 3.79)],
}
VO = {"instagram": "site-visit-instagram-eryn.mp3", "tiktok": "site-visit-tiktok-eryn.mp3"}
TOTAL = {"instagram": 17.55, "tiktok": 17.79}
HOOK = {"instagram": "hook-instagram", "tiktok": "hook-tiktok"}
END = {"instagram": "end-instagram", "tiktok": "end-tiktok"}
END_LEN = {"instagram": 3.0, "tiktok": 2.8}
GAIN_DB = {"instagram": 12.6, "tiktok": 12.4}


def windows(plan):
    t, out = 0.0, []
    for _, d in plan:
        out.append((t, t + d))
        t += d
    return out, t


def seg(i, dur):
    w, h = int(W * PUSH) // 2 * 2, int(H * PUSH) // 2 * 2
    return (f"[{i}:v]scale={w}:{h}:flags=lanczos,"
            f"crop={W}:{H}:{(w - W) // 2}:'(ih-{H})*(t/{dur:.3f})',fps={FPS},setsar=1[v{i}]")


def preview(name):
    from PIL import Image
    plan = PLAN[name]
    os.makedirs(os.path.join(BUILD, "preview"), exist_ok=True)
    for idx, cardname in ((0, HOOK[name]), (len(plan) - 1, END[name])):
        base = Image.open(os.path.join(BEATS, plan[idx][0] + ".png")).convert("RGBA")
        over = Image.open(os.path.join(CARDS, cardname + ".png")).convert("RGBA")
        Image.alpha_composite(base, over).convert("RGB").save(
            os.path.join(BUILD, "preview", f"{name}-{idx}-{cardname}.jpg"), quality=92)


def render(name):
    plan = PLAN[name]
    wins, total = windows(plan)
    assert abs(total - TOTAL[name]) < 0.05, f"{name} runs {total:.2f}s, VO is {TOTAL[name]}s"
    assert 15.0 <= total <= 20.0
    assert plan[0][0] == "b0-questions", "must open on the flagged vendors (payoff first)"
    assert min(d for _, d in plan) >= 2.5

    ins, filt = [], []
    for i, (beat, dur) in enumerate(plan):
        ins += ["-loop", "1", "-t", f"{dur:.3f}", "-i", os.path.join(BEATS, beat + ".png")]
        filt.append(seg(i, dur))
    chain = "".join(f"[v{i}]" for i in range(len(plan)))
    filt.append(f"{chain}concat=n={len(plan)}:v=1:a=0[body]")

    cards = [(HOOK[name], 0.0, 2.3), (END[name], wins[-1][1] - END_LEN[name], wins[-1][1])]
    n = len(plan)
    last = "body"
    for j, (cardname, a, b) in enumerate(cards):
        ins += ["-i", os.path.join(CARDS, cardname + ".png")]
        filt.append(f"[{last}][{n + j}:v]overlay=0:0:eof_action=repeat:repeatlast=1:"
                    f"enable='between(t,{a:.3f},{b:.3f})'[ov{j}]")
        last = f"ov{j}"

    ins += ["-i", os.path.join(BUILD, "vo", VO[name])]
    filt.append(f"[{n + len(cards)}:a]volume={GAIN_DB[name]}dB,alimiter=limit=0.841:level=0,"
                f"apad,atrim=duration={total:.3f}[aout]")
    out = os.path.join(HERE, f"site-visit-{name}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins +
                   ["-filter_complex", ";".join(filt), "-map", f"[{last}]", "-map", "[aout]",
                    "-c:v", "libx264", "-profile:v", "high", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", f"{total:.3f}", out], check=True)
    print(f"{name}: {total:.2f}s -> {os.path.basename(out)}")


if __name__ == "__main__":
    import sys
    for name in ("tiktok", "instagram"):
        preview(name)
        if "--preview" not in sys.argv:
            render(name)
