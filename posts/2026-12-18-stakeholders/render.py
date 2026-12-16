"""Fri 18 Dec planner-feelings Reel: the slide held 10s with its own bed (plucked ukulele, soft piano,
brushed snare, hand percussion, walking bass; its own generation, not shared with any other post).
Trimmed from START with 0.8s/1.2s fades. BED_DB set after measuring to about -14 LUFS."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "slides", "stakeholders.jpg")
RAW = os.path.join(HERE, "build", "music", "bed-raw.mp3")
W, H, FPS, HOLD = 1080, 1920, 30, 10.0
START = float(os.environ.get("START", "1.0"))
BED_DB = float(os.environ.get("BED_DB", "3.0"))
LIM = os.environ.get("LIM", "0.63")
out = os.path.join(HERE, "stakeholders-instagram.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{HOLD:.3f}", "-i", IMG,
                "-ss", f"{START}", "-t", f"{HOLD:.3f}", "-i", RAW, "-filter_complex",
                f"[0:v]scale={W}:{H},fps={FPS},setsar=1[v];"
                f"[1:a]afade=t=in:st=0:d=0.8,afade=t=out:st={HOLD-1.2:.2f}:d=1.2,"
                f"volume={BED_DB}dB,alimiter=limit={LIM}:level=0[a]",
                "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high",
                "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{HOLD:.3f}", out], check=True)
print(f"{HOLD:.2f}s, bed {BED_DB:+.1f} dB")
