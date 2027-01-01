# Tue 5 Jan 2027, 6:30pm — THE AI FIX #8 (January AI remake): "Nine vendors still owed money. See every payment, in date order, with 1 prompt."

Remake of the Nov 3 deposit-tracker Reel (132 reach). The month's first selling post: ends on "The tracker is linked in my bio."
(Dec 13 decision, no "Comment BUDGET"; TikTok caption says "link in bio"). Status: both cuts built, **not yet approved, not posted**.

| | |
| --- | --- |
| Instagram | `ai-remake-deposit-tracker-instagram.mp4` — 32.77s, 1080x1920, 30fps, -13.6 LUFS, peak -1.6 dBFS, 1,643,650 bytes |
| TikTok | `ai-remake-deposit-tracker-tiktok.mp4` — 32.98s, 1080x1920, 30fps, -13.8 LUFS, peak -1.7 dBFS, 1,649,996 bytes |
| Captions | `build/caption-instagram.txt`, `build/caption-tiktok.txt` (new wording; old Nov 3 caption not reused; follow line on both) |
| Voice | Eryn (`kdnRe2koJdOK4Ovxn2DI`, `eleven_v4`), one generation per cut, 1.12x tempo; scripts in `build/voiceover-scripts.txt` |

- Source: her Sat 31 Oct phone recording (Drive `12zjg0Y67z4ZlrQDO6SXaVQsgtob6lFFB`, folder October 24), not in this repo. 1206x2622, 60fps,
  38.6s. Crop `1206:2144:0:478`; five freeze-frame stills (0.5s/7.0s/2.0s/15.0s/17.6s/23.0s) — every frame in the export is built from
  those stills, all viewed; no ad in any of them.
- Facts on screen, all read off the recording: $74,940 contracted, $28,225 paid, $46,715 still owed, 37.7% paid; transportation $1,350
  due Nov 1, venue $6,000 Nov 13; $7,350 due in the next 30 days. **"Nine vendors" is true**: the sheet lists ten vendors and the
  stationery is paid in full ($1,900 of $1,900), so nine are still owed.
- Opening before-and-after screen holds 3.2s (Instagram) / 3.5s (TikTok), not 2.0s, because the first voiceover sentence ends there
  (same as #3's 2.4-2.7s).
- The panels show the recording as typed ("a March 13 wedding", "Today is October 24"); the caption's prompt is the fill-in-the-blank
  version ([event date], [today's date]) with "wedding" generalised to "event".
- Panel area y 235-1209, caption pill y 1265, everything inside x 72-918 (asserted in `make_reel.py`).
- Overlap: the Dec 15 AI Fix #3 (vendor payments, tracker linked in bio) is a close cousin; this one starts from a sheet upload, not contracts.
- Build: `AIFIX_SRC=<recording> python3.13 make_reel.py --grab [instagram|tiktok]`.

## Panel check (Fri 1 Jan)
Frames checked after the Dec 30 re-render: panels are centred between the top safe zone and the caption pill, and the before-and-after opening fills the width like Mon 4. The long prompt panel is height-limited, so it is narrower (about 600px) than the 884px width used for short panels; it can't grow without crowding the caption pill. Everything stays left of x 918.
