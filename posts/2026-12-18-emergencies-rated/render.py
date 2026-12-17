"""Fri 18 Dec test Reel: the emergencies-rated image held 10s with a SILENT audio track.

She adds a trending song in the Instagram app when she uploads (CC cannot attach Instagram
audio), so no bed is baked in; a bed under her chosen song would play two tracks at once.
"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "slides", "emergencies-rated.jpg")
OUT = os.path.join(HERE, "emergencies-rated-instagram.mp4")
HOLD = 10.0
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{HOLD}", "-i", IMG,
                "-f", "lavfi", "-t", f"{HOLD}", "-i", "anullsrc=r=48000:cl=stereo",
                "-vf", "scale=1080:1920,fps=30,setsar=1", "-c:v", "libx264", "-profile:v", "high",
                "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", OUT], check=True)
print("rendered", os.path.basename(OUT))
