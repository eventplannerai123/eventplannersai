# Tue 8 Dec, 6:30pm — THE AI FIX #1: "How to check any vendor invoice with AI."

First of the new AI Reel format (guide, Dec 6). Two cuts, both 31.1s, 1080x1920, -14.1 / -13.8 LUFS, TP -1.3.
Broad tutorial: no event, guest count or date in the title, voiceover or caption.

- Source: her Dec 6 recording (Drive `1AKxpCF7IQtpiNnbNrgK-n_cgkH94xAOR`, in December 8; not in this repo). 1206x2622, no rotation; crop `1206:2144:0:478`. Files on screen are the Nov 9 BEO and invoice, renamed "BEO (signed)" and "Final invoice" in Drive `December 8`.
- Result she recorded: the AI found three discrepancies, two direct contradictions (cake cutting $420 waived in the BEO; bar extension $110 with no signed addendum) = **$530 disputed, corrected total $18,910.00**, and noted the four extra guests ARE permitted by the BEO. That is the step-5 check line.
- Screens: hook over the finished result (0-3.6s IG 4.3s), "Use this when: the final invoice arrives.", steps 1-5 one per screen (prompt held ~2.5s on step 3), end card with the series line. Highlights snapped by `tools/cardkit` (never typed). Word-by-word captions (two words at a time) follow the VO timings, bottom of the safe zone (y 1265).
- Voice: Eryn, `eleven_v4`, atempo 1.12 to land at 31s (34.1s as generated). Two scripts, first sentence differs: IG "Here's how to check any vendor invoice against the signed contract in thirty seconds." / TikTok "Stop paying vendor invoices before you check them against the contract." On-screen hooks match.
- No pop-up and no ad in the frames used (only two source beats).
- `make_reel.py` builds both cuts (needs `AIFIX_SRC` pointing at the recording; `--grab` re-extracts the frames). `build/vo/words.py` holds the ElevenLabs word timings.
- Captions: `build/caption-instagram.txt`, `build/caption-tiktok.txt` (guide's format: job, numbered steps with the full prompt in step 3, the step-5 check, "Save this for…", "Send this to the planner who…").

## Instagram translation test (Sun 6 Dec; her decision "1": she posts this one herself)
She scheduled it herself in the Instagram app for 6:30pm Tue 8 Dec with **Translate reel** on and **all 8 languages** selected (the guide said Hindi and Spanish; the app offered 8 and she picked all). Findings from setup: (1) first attempt said the original audio was too low (checked the Original audio slider); (2) at first the app showed only "Translate reel" with no language choice, then offered 8; (3) **no preview of the translations was available**, so nothing could be checked before it goes out; (4) scheduling stayed available with translation on. Measure after: reach and the share of viewers outside the US against the week's other Reels. Facebook runs from `trig_01SCDpweg9dbvcKXU9a39zzj` (Facebook only).

## Live (Tue 8 Dec, 6:30pm)
- Instagram (posted by her at 6:30pm, translation test): https://www.instagram.com/reel/DgtMG7fyQNq/ (REELS).
- Facebook: cross-posted from her Instagram upload 15 seconds later (https://www.facebook.com/reel/1149451337685085/), so the 6:30pm Facebook task correctly posted nothing. Whether Translate reel was on is not visible from the API; ask her.
- The live caption ends `#eventplanner theaifix` (the # before the last tag was lost in the paste); not editable on a live post.
