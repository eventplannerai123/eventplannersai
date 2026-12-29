# Tue 29 Dec, 6:30pm — THE AI FIX: "Plan next year's event calendar in 1 prompt."

Image Reel (`ai-fix-6-instagram.mp4`, 30.0s, 1080x1920, -13.9 LUFS, peak -1.6 dBFS) plus 10 JPEG slides for TikTok (`slides/`). Built Mon 28 Dec from the guide's Tue 29 block.

- Opening: before-and-after screen (guide wording) held 2.0s, then a title card until "Use this when" (guide wording), steps 1-5, one slide showing the calendar, end card with the series line.
- Demo sheet: "This Year's Events" (Drive `December 29`, 10 generic events, 1,360 guests; `demo-files/2026-12/this_year_events.py`).
- **The calendar slides are a run of the prompt computed in `make_reel.py`, not a ChatGPT recording** (none exists): the same ten events on the matching 2027 dates; deadlines 120/90/21/7 days out (venue booked, save the dates out, vendors confirmed, final headcount), weekend deadlines moved to the Friday before; six weeks have two events' deadlines together (first: Mar 12, Spring conference final headcount and Client dinner vendors confirmed). `check()` asserts all of it. Deadlines for the Jan-Mar 2027 events fall in 2026 (some already past); the slide shows only the final-headcount column.
- Voice: Eryn, one generation (32.7s raw, 1.12x). Longer than the guide's "about 20 seconds" because the steps are read one by one, as in AI Fix #3.
- Caption: `build/caption.txt` (the guide's, plus the follow line).
- Series line says "every Tuesday and Thursday"; January adds Monday remakes, so update it from Mon 4 Jan.

## Live (Tue 29 Dec, 6:31pm Eastern)
- Instagram: https://www.instagram.com/reel/DhjQw-xBto4/ (id 17963661420324158, REELS, shared to feed); caption read back and matches `build/caption.txt` character for character.
- Facebook video post id 1567241372121733.
- Video commit-pinned at 0b2faa41227cffea4f1092e37c43b26c7eb96002 (1,451,999 bytes).
