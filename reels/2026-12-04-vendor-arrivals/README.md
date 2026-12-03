# Fri 4 Dec — doors at 6, the photo booth arrives at 5:15 (setup-times redo, Reel, 6:30pm)

**STATUS: visuals and captions built Thu 3 Dec; the voiceover is BLOCKED.** Her ElevenLabs account was deleted (the connector is refused and elevenlabs.io says "Your account has been deleted"); a restore request was sent to ElevenLabs support Thu 3 Dec. `render.py` is ready: when `build/vo/vendor-arrivals-{instagram,tiktok}-eryn.mp3` exist, set `TOTAL`, `PLAN` durations and `GAIN_DB`, then render.

Built from her recording (Drive `1AcuVLyejCOYkDXBEeuxat_a9VD4VU836`, `December 4`, 41 MB, 22.8s, 1206x2622). Not in the repo. No pop-up in this one (scanned at 1s intervals).

- **Beats:** b0 flagged vendors (photo booth critical 6:15; florist exactly 6:00), b1 sent prompt, b2 foyer-overlap table, b3 recommendations (florist 4:00 instead of 4:30).
- **What the AI did:** it caught all three seeded problems (photo booth late, florist no buffer, foyer overlap); the brief's predicted twist (it misses the foyer) did not happen. It left the DJ unflagged with exactly 15 minutes, "acceptable under your less-than-15-minute threshold", which is correct against the prompt's rule.
- **On-screen hooks (her Dec 2 rule):** IG "Catch the vendor who won't be ready by doors."; TikTok "Check every vendor's setup time before doors."; the guide's number line is the caption's second line. End card is the guide's takeaway. No BUDGET line.
- **Voiceover must open on the benefit** and say "audio visual" not "AV" if it comes up; draft IG line: "Here's how to catch the vendor who won't be ready by doors. I gave ChatGPT every vendor's arrival and setup time and asked who won't be ready. It caught the photo booth finishing at 6:15, the florist with no buffer, and two teams in the foyer at once. Save this for your next holiday party."
