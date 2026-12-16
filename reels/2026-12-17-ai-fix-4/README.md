# Thu 17 Dec, 6:30pm — THE AI FIX #4: "Write the post-event report in 10 minutes."

Fourth AI Reel (the second with the 2-second before-and-after opening). Two cuts, 1080x1920: Instagram 26.6s (-14.1 LUFS, true peak -1.8),
TikTok 27.2s (-13.9 / -1.7). Broad tutorial: no event type, venue or guest count in the title, voiceover or caption.

- Source: her Tue 15 Dec phone recording (Drive `1GCUoJlDkmc-jBvfVGEF7KvbOdsT-Zi1o`, in December 17; not in this repo), 1206x2622, 27s, recorded
  10:35am, a day early (the guide asked for Wed 16 by 3pm). Crop `1206:2144:0:478`. No ad in the frames used.
- Demo file: "Event Notes and Survey" (Google Doc, `demo-files/2026-12/event_notes_and_survey.py`, counts asserted).
- What the answer shows: a "Post-Event Report" with What Went Well, What to Change Next Time, **Guest Survey: Three Key Numbers**, Decisions for
  Next Year, an overall assessment. **It runs well over the prompt's 300 words (about 370), and its third "survey" number (40 vegetarian meals
  requested vs 28 provided) comes from the notes, not the survey.** Neither is hidden: the step-5 line is "Check every number against the survey."
  Because of the length, the voiceover says "Read the report: what worked, what to change, the numbers, and the decisions for next year" instead of the
  guide's "You get one page" (not true of this answer). Also added "Step one... five" (as in #1-#3) and a closing "Save this for your next wrap-up."
- Screens: before-and-after (guide text, verbatim) -> "Use this when" -> 1 open -> 2 upload (file chip) -> 3 paste the prompt -> 4 read the report (top,
  three numbers, decisions) -> 5 check every number -> end card with the series line.
- Panels about 10% larger (her Dec 9 note), border at least 30px above the caption pill, inside x 72-918 (asserted in the build).
- Voice: Eryn, `eleven_v4`, 1.12x, word timings from ElevenLabs (`build/vo/words.py`). TikTok opens "Stop writing post-event reports from scratch."
- Captions: `build/caption-instagram.txt` / `build/caption-tiktok.txt` (the guide's caption, identical for both).
- Build: `AIFIX_SRC=<recording> python3.13 make_reel.py [--grab] [instagram|tiktok]`.

## Posting plan
She schedules the Instagram cut in the app for 6:30pm Thu 17 (Translate reel on; check AM/PM: her Dec 14-15 scheduled posts both landed 12 hours off).
TikTok cut: about 12:30pm Thu 17. Facebook: her in-app post cross-posts; no separate task needed (the Dec 15 one was deleted for that reason).

## Scheduled (Wed 16 Dec)
She approved the Instagram cut Wed 16 ("approved") and **scheduled** it in the app for 6:30pm Thu 17 — her word, "instagram is scheduled as well" (PM was in the instruction; not confirmed from here, so read it back Thu 6:30pm and check it is not 6:30am). The TikTok cut is scheduled for about 12:30pm Thu 17. No Facebook task: her in-app post cross-posts; read the Page feed Thu evening and the caption read-back on Instagram, since the Tue 15 post went up with no caption.
