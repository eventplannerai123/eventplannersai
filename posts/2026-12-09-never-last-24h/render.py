"""Assemble the Wed 9 Dec planner list Reel (12:30pm) for Instagram and Facebook.

One image held 10 seconds with its own bed (plucky ukulele, light bass, shaker, finger
snaps; its own generation, not shared with Wed 9's other post, which is a voiceover
Reel with no bed). Instrumental checked: Scribe returned an empty transcript and the
spectrogram shows regular plucked transients and no formants. Trimmed from 1.0s with
0.8s/1.2s fades. BED_DB set after measuring to -14 LUFS.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "slides", "never-last-24h.jpg")
RAW = os.path.join(HERE, "build", "music", "bed-raw.mp3")
W, H, FPS = 1080, 1920, 30
HOLD = 10.0
START = 1.0
BED_DB = float(os.environ.get("BED_DB", "-0.3"))


def render():
    assert os.path.exists(IMG), IMG
    assert 8.0 <= HOLD <= 10.0
    out = os.path.join(HERE, "never-last-24h-instagram.mp4")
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
