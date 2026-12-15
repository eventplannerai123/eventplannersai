# Tue 15 Dec, 6:30pm — THE AI FIX #3: "Set up next year's vendor payments in 1 prompt."

Third AI Reel and the first with the 2-second before-and-after opening (her Dec 13 rule). Two cuts, 1080x1920:
Instagram 28.4s (-14.2 LUFS, true peak -1.7), TikTok 28.6s (-14.2 / -1.7). The week's one selling post: ends on
"The tracker is linked in my bio." (Dec 13 decision, no "Comment BUDGET").

- Source: her Mon 14 Dec phone recording (Drive `1G6Z2SrkWkbq8BdnXo9mXWwyUU1RA49vQ`, in December 15; not in this repo),
  1206x2622, 60fps HEVC, 32s, recorded 9:12am. Crop `1206:2144:0:478`. The answer is correct against the demo
  doc: 12 payments, $45,400, monthly totals, and both same-week weeks (Jan 18-24, May 24-30). No ad in the frames used.
- Demo file: "Next Year Vendor Contracts" (Google Doc, `demo-files/2026-12/next_year_vendor_contracts.py`, totals asserted).
- Screens: before-and-after (guide text, verbatim) -> "Use this when" -> 1 open ChatGPT or Claude -> 2 upload (the file chip)
  -> 3 paste the prompt -> 4 read the schedule (table, monthly totals, same-week conflicts) -> 5 check each amount -> end card.
- Dialogue panels about 10% larger (her Dec 9 note): crops tighter, panel area y 235-1209; the build asserts the panel border
  ends at least 30px above the caption pill (y 1251) and inside x 72-918.
- Voice: Eryn, `eleven_v4`, 1.12x tempo, word timings from ElevenLabs (`build/vo/words.py`). The guide's script was extended with
  "Step one..five" (as in #1 and #2) and a line on what the answer shows, to land at 28s; the closing line follows the Dec 13
  decision ("The tracker is linked in my bio."), not the guide's older "Want the tracker already built? It's in my bio."
- Opening: the before-and-after screen holds about 2.4-2.7s, not 2.0s, because the first voiceover sentence ends there.
- Captions: `build/caption-instagram.txt` (the guide's caption, verbatim), `build/caption-tiktok.txt` (hook sentence first, "link in bio").
- Build: `AIFIX_SRC=<recording> python3.13 make_reel.py [--grab] [instagram|tiktok]`.

## Posting plan
- Instagram cut: she schedules it in the app for 6:30pm Tue 15 with Translate reel on. Facebook from here at 6:30pm after
  checking the Page feed. TikTok cut: she posts about 12:30pm Tue 15.

## Instagram (scheduled Mon 14 Dec)
She approved the Instagram cut Mon 14 ("yes") and **scheduled** it in the app for 6:30pm Tue 15 — her word, "scheduled" (Translate reel on was in the instruction; not confirmed from here). Permalink to be added once it is up; the Facebook task `trig_01RvAy9AUEJfVsiW9f6fxz2m` fires at 6:30pm and checks the Page feed first.

## What actually happened Tue 15 Dec
Her scheduled Instagram post went up at **6:30am** (11:30 UTC), not 6:30pm, **with no caption**: https://www.instagram.com/reel/Dg97O7UyY8h/ (id 18034944968688721, REELS, shared to feed). Her Mon test Reel also landed 12 hours off (9:30pm Mon instead of 9:30am), so the AM/PM in the app's scheduler is the likely cause for both. It cross-posted to the Facebook Page at 6:30am with no message (video 4318929288398911); the Facebook task `trig_01RvAy9AUEJfVsiW9f6fxz2m` was **deleted** so it would not post a second copy. She kept the post up and edited the caption in at about 7am; read back, it matches `build/caption-instagram.txt` character for character. The Facebook copy still has no caption (not worth manual time: Facebook is unmeasurable).
