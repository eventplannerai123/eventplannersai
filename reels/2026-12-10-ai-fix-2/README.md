# Thu 10 Dec, 6:30pm — THE AI FIX #2: "Chase every vendor who hasn't confirmed, in 1 prompt."

Second AI Reel. Two cuts: Instagram 29.2s, TikTok 28.5s, 1080x1920, about -13.8 / -13.5 LUFS, true peak -1.3. Broad tutorial: no event, guest count or date in the title, voiceover or caption.

- Source: her Tue 8 Dec **phone** recording (Drive `1k4knwSuaqkZA8sMt4ygdWve-t7UpK_VL`, in December 10; not in this repo), 1206x2622, 60fps HEVC, 32s. Crop `1206:2144:0:478`. She sent the guide's "computer" instruction as a phone recording, same as AI Fix #1 (the guide line was corrected to "phone").
- File on screen: "Vendor Confirmations" (Google Sheet, `demo-files/2026-12/vendor_confirmations.py`; the app attached it as a PDF). Result: 5 vendors with something missing, 3 skipped as fully confirmed (florist, photographer, transport). One email per vendor, each naming the single missing item.
- Frames: prompt box + PDF tile at 0.3s; the **caterer's email** at 18.5s (subject "Final Dietary Counts – Follow-Up", "Just following up… confirm the final dietary counts by [date]?") with the missing-item sentence highlighted by `tools/cardkit`, used for the hook and step 4. (First build showed only the AI's summary line; she said the emails did not show, so it was rebuilt Tue 8 Dec.) No ad or pop-up in the frames used. The recording also shows a PDF viewer at about 2-12s; not used.
- Voice: Eryn, `eleven_v4`, 1.12x tempo; word timings straight from ElevenLabs (`build/vo/words.py`). IG opens "Here's how to chase every vendor who hasn't confirmed, in one prompt."; TikTok opens "Stop writing vendor follow-up emails one at a time."
- Captions: `build/caption-instagram.txt`, `build/caption-tiktok.txt` (TikTok has no bio-link line; the series line names the same series only).
- Build: `AIFIX_SRC=<recording> python3.13 make_reel.py [--grab] [instagram|tiktok]`.

## Posting plan
- She posts the Instagram cut herself Thu 10 at 6:30pm with Translate reel on (same as AI Fix #1). Facebook from here at 6:30pm after checking the Page feed.
- TikTok cut: she schedules for about 12:30pm Thu 10 (guide line).

## Facebook (Thu 10 Dec, 6:30pm)
Her Instagram post was not up at 6:30pm, so the Facebook task posted: video post id 2612362876241788 (Page feed read-back to follow; it can take about 15 minutes to appear). Her Instagram post is hers, from her phone with Translate reel on; permalink to be added when it is up.

## Instagram (Fri 11 Dec, 9:53am)
She posted it herself on Fri 11 (not Thu 6:30pm as planned): https://www.instagram.com/reel/Dgz_PVaK_qm/ (id 17918557782280360, REELS, shared to feed, regular post). It went up with no caption; she was asked to add the caption from build/caption-instagram.txt by editing the post. Whether Translate reel was on is unconfirmed.
Caption edited in by her and read back: matches build/caption-instagram.txt except the last hashtag reads `theaifix` (no #); Instagram would not let her add the # and she left it (same as AI Fix #1).
