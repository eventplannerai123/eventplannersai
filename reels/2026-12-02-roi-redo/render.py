"""Render the Wed 2 Dec ROI redo, both cuts.

Redo of the Oct 27 ROI Reel (reach 22). The original opened on an opinion; this
one opens on the miss: Objective 1, Not met, 121 / 150, with "168 guests came.
The goal was 150. We still missed it." over it. From her recording of Tue 1 Dec
(Drive 1QJy7ncVpIzjgOUkkFoyZP57p91wu05IP, in December 2): the AI marked
objective 1 not met, objective 2 met (31 vs 25), objective 3 met (84% vs 80%),
and found the reception was too noisy to network in. Never names the employer.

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
    "instagram": [("b0-objective1", 4.40), ("b1-prompt", 2.60),
                  ("b2-overall", 3.00), ("b3-noise", 6.67)],
    "tiktok":    [("b0-objective1", 5.40), ("b2-overall", 3.00),
                  ("b1-prompt", 2.60), ("b3-noise", 5.43)],
}
VO = {"instagram": "roi-redo-instagram-eryn.mp3", "tiktok": "roi-redo-tiktok-eryn.mp3"}
TOTAL = {"instagram": 16.67, "tiktok": 16.43}
HOOK = {"instagram": "hook-instagram", "tiktok": "hook-tiktok"}
END = {"instagram": "end-instagram", "tiktok": "end-tiktok"}
END_LEN = {"instagram": 3.0, "tiktok": 2.8}
GAIN_DB = {"instagram": 14.0, "tiktok": 14.2}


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
    assert plan[0][0] == "b0-objective1", "must open on the objective-1 miss (payoff first)"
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
    out = os.path.join(HERE, f"roi-redo-{name}.mp4")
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
