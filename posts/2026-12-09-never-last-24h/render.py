"""Assemble the Fri 4 Dec planner list Reel for Instagram and Facebook.

One image held 9 seconds with music. Its bed is its own generation (bright marimba
and pizzicato groove with finger snaps); Fri 4's other post (6:30pm vendor-arrivals
Reel) is a voiceover Reel with no bed, so her Nov 10 rule, never one bed under
two posts on the same day, holds. BED_DB is set after measuring.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "slides", "rules-i-break.jpg")
BED = os.path.join(HERE, "build", "music", "bed-9s.wav")
W, H, FPS = 1080, 1920, 30
HOLD = 9.0
BED_DB = 0.9


def render():
    assert os.path.exists(IMG), IMG
    assert 8.0 <= HOLD <= 10.0
    out = os.path.join(HERE, "rules-i-break-instagram.mp4")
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
