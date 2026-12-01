"""Assemble the two Thu 3 Dec hook-test Reels ("Small luxuries..."), A and B.

The same image layout, the same five lines, and THE SAME BED under both: this
is a test of the title alone, exactly as the Nov 24 advice-burn pair held the
bed constant. (The Nov 10 rule against one bed under two posts the same day is
about two DIFFERENT pieces; here the pair is one experiment.) The bed is new —
warm plucked guitar, tambourine and a walking bass — and differs from Wed 2's
12:30pm list Reel's piano groove.

Instrumental, checked both ways: spectrogram (regular transients, no sweeping
formants) and Scribe (empty transcript). Trim from 1.0s (the first second ramps
up from -17 dB), 9.0s, 0.8s fade in, 1.2s fade out.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
BED = os.path.join(HERE, "build", "music", "bed-9s.wav")
W, H, FPS = 1080, 1920, 30
HOLD = 9.0
BED_DB = 0.3


def render(v):
    img = os.path.join(HERE, "slides", f"small-luxuries-{v}.jpg")
    assert os.path.exists(img), img
    assert 8.0 <= HOLD <= 10.0
    out = os.path.join(HERE, f"small-luxuries-{v}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{HOLD:.3f}", "-i", img,
                    "-i", BED, "-filter_complex",
                    f"[0:v]scale={W}:{H},fps={FPS},setsar=1[v];"
                    f"[1:a]volume={BED_DB}dB,alimiter=limit=0.891:level=0[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high",
                    "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", out], check=True)
    print(f"{v}: {HOLD:.2f}s, bed {BED_DB:+.1f} dB -> {os.path.basename(out)}")


if __name__ == "__main__":
    for v in ("a", "b"):
        render(v)
