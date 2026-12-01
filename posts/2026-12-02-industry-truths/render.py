"""Assemble the Wed 2 Dec planner list Reel for Instagram and Facebook.

Same format as the Wed 25 Nov list Reel: one image held 9 seconds with music.
**Its bed is new** (a staccato-piano and plucked-bass groove with finger snaps,
not Nov 25's guitar riff with handclaps), and Wed 2's other post is a voiceover
Reel with no bed, so her Nov 10 rule — never one bed under two posts on the
same day — holds trivially.

Instrumental, checked both ways: the spectrogram shows regular transients and
no sweeping formants, and Scribe returned an empty string. The generation's own
settings report "Instrumental: False" either way, so they are not the check.
Trim starts at 1.0s (the first second ramps up from -20 dB), 9s long, +1.3 dB into the limiter for -14.1 LUFS, 0.8s fade
in and 1.2s fade out.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "slides", "industry-truths.jpg")
BED = os.path.join(HERE, "build", "music", "bed-9s.wav")
W, H, FPS = 1080, 1920, 30
HOLD = 9.0
BED_DB = 1.3


def render():
    assert os.path.exists(IMG), IMG
    assert 8.0 <= HOLD <= 10.0
    out = os.path.join(HERE, "industry-truths-instagram.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{HOLD:.3f}", "-i", IMG,
                    "-i", BED, "-filter_complex",
                    f"[0:v]scale={W}:{H},fps={FPS},setsar=1[v];"
                    f"[1:a]volume={BED_DB}dB,alimiter=limit=0.891:level=0[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high",
                    "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", out], check=True)
    print(f"{HOLD:.2f}s hold, bed {BED_DB:+.1f} dB -> {os.path.basename(out)}")


if __name__ == "__main__":
    render()
