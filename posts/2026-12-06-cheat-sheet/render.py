"""Assemble the Sun 6 Dec cheat-sheet Reel (12:30pm) for Instagram and Facebook.

One image held 10 seconds with its own bed (acoustic guitar, shaker, handclaps; its
own generation, never shared with another post). Sun 6's 6:30pm Reel is a voiceover
Reel with no bed. Instrumental checked: Scribe returned an empty transcript and the
spectrogram shows regular transients and no formants. Trimmed from 1.0s.
BED_DB set after measuring to -14 LUFS.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "slides", "cheat-sheet-72h.jpg")
RAW = os.path.join(HERE, "build", "music", "bed-raw.mp3")
W, H, FPS = 1080, 1920, 30
HOLD = 10.0
START = 1.0
BED_DB = float(os.environ.get("BED_DB", "0.9"))


def render():
    assert os.path.exists(IMG), IMG
    assert 8.0 <= HOLD <= 10.0
    out = os.path.join(HERE, "cheat-sheet-72h-instagram.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{HOLD:.3f}", "-i", IMG,
                    "-ss", f"{START}", "-t", f"{HOLD:.3f}", "-i", RAW, "-filter_complex",
                    f"[0:v]scale={W}:{H},fps={FPS},setsar=1[v];"
                    f"[1:a]afade=t=in:st=0:d=0.8,afade=t=out:st={HOLD-1.2:.2f}:d=1.2,"
                    f"volume={BED_DB}dB,alimiter=limit=0.891:level=0[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high",
                    "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{HOLD:.3f}", out], check=True)
    print(f"{HOLD:.2f}s hold, bed {BED_DB:+.1f} dB -> {os.path.basename(out)}")


if __name__ == "__main__":
    render()
