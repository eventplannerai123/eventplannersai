# Mon 4 Jan 2027, 6:30pm — THE AI FIX #7 (January remake): "Doors at 7pm: every vendor's arrival time, worked backwards, in 1 prompt."

Remake of the Oct 28 timeline Reel (264 reach). New title, new caption, 2-second before-and-after opening, steps, end card. Built Sat 26 Dec; **not yet approved or scheduled** (send Sun 3 Jan morning).

| | |
| --- | --- |
| Instagram cut | `ai-remake-vendor-arrivals-instagram.mp4`: 38.1s, 1080x1920, 30fps, -14.0 LUFS, true peak -1.4 dBFS, 1,887,313 bytes |
| TikTok cut | `ai-remake-vendor-arrivals-tiktok.mp4`: 35.2s, -14.0 LUFS, -1.7 dBFS, 1,734,569 bytes |
| Captions | `build/caption-instagram.txt`, `build/caption-tiktok.txt` (hook sentence first; no link, so no "link in bio") |
| Voice | Eryn (`kdnRe2koJdOK4Ovxn2DI`, `eleven_v4`), one take each, 41.9s / 38.6s raw, 1.12x tempo, flow `b6urfjY8j70N7TlOBMBg` |

- Source: her Sat 10 Oct recording, Drive `October 10`, `ScreenRecording_10-10-2026 4-44-55 AM_1.MP4` (id `1X2uDEO97yuVVWOUzl6fb57kaAjAiDDEK`, 57.6 MB, 1206x2622, 60fps, 31.4s). Not in this repo. Panels are native-pixel crops of frames at 6.0s (prompt), 10.5s (order), 12.0s (rentals 1:00), 14.0s (AV 1:30), 14.5s (caterer 2:00), 16.0s (florist 3:30), 27.0s (key rule). Every crop ends above y=2200, so the Asana ad (rides in from about 26s at the bottom) is never in frame; the last frame is the end card.
- Everything on screen is quoted from the recording: 1:00 PM rentals "First in" (1 hr 30 min, target finish 2:30 PM), 1:30 PM AV (2 hr 30 min), 2:00 PM caterer (1 hr initial setup), 3:30 PM florist (1 hr 30 min, target finish 5:00 PM), and the key rule about the guest entrance.
- The prompt in the caption is the exact prompt typed in the recording (checked against the frame at 6.0s). The guide asks for "a fill-in-the-blank prompt": step 2 tells her audience to swap in their own doors time, guest count and vendors; a bracketed template version was not made so the prompt stays the one shown on screen.
- Caption layout follows the recent AI Fix captions (title, numbered steps with the prompt inside step 2, save line, follow line, five hashtags), not the older "AI Prompt:" block.
- Opening: TikTok before-and-after holds 2.1s. Instagram holds it 2.5s, then a title card until the first sentence ends (the benefit sentence runs 4.8s at tempo).
- Before-and-after copy: BEFORE "Working back from doors by hand for 6 vendors: about 1 hour" (illustrative, the same device as #3's "2 hours of copying dates"); AFTER "1 prompt, 1 minute, every vendor's arrival time in order." (the recording shows the full answer in about 30s).
- Voiceover says "audio visual", never "AV". No employer, client or name anywhere.
- Series line on the end card: "The AI Fix #7. New one three times a week. Follow for the next."
- Build: `AIFIX_SRC=<recording> python3.13 make_reel.py --grab [instagram|tiktok]`.

## Voiceover (Instagram)
Here's how to get every vendor's arrival time, worked backwards from doors, in one prompt. Use this when doors open at seven and six vendors need the same ballroom. Step one. Open ChatGPT or Claude. Step two. Paste this prompt, with your doors time, guest count and vendors. Step three. Read the order. It puts rentals first, at one o'clock, with audio visual at one thirty and the caterer at two. Step four. Read how long each setup takes, and when each one has to finish. Step five. Check the key rule: no vendor uses the guest entrance once the room is being dressed. Ask the venue for a service entrance. Save this for your next load-in.

(TikTok replaces the first sentence with "Stop guessing who loads in first.")

## Posting plan
Send to her Sun 3 Jan morning. Instagram 6:30pm Mon 4 Jan from a one-shot task; Facebook the same slot. TikTok cut and caption go to her the moment she approves. Check the Dec 4 vendor-arrivals Reel is not too close in subject (that one used an uploaded vendor sheet; this one is the original prompt-only timeline).

## Dec 30 revision (her note: "increase the font a slight bit, mainly for the cut and paste sections")
Heading 76→84px, body 60→66px, word-caption pill 76→84px, and the ChatGPT panels widened from 846 to 884px (right edge still at x 918), which enlarges the pasted prompt and answer text about 4-5%. Both cuts re-rendered; audio unchanged (-14.0 LUFS). Instagram 38.12s, TikTok 35.18s. Drive copies renamed `-v2`; the first uploads stay in `January 4`.
- Second pass (same day, "the white cut-outs can be bigger"): blank side margins trimmed from each ChatGPT crop so the text fills the panel; the pasted-prompt panel is about 15% larger. The answer panels (full-width paragraphs) are limited by the width inside the right-15% safe zone, so they grew only slightly. Drive copies `-v3`.
