# Mon 30 Nov — Vendor Payment System, Black Friday last day (Reel, 6:30pm)

Built Sat 28 Nov, ahead of the Sun 29 morning hand-over, from her Nov 17
laptop recording (`Recording 2026-11-17 093505.mp4`, Drive `November 19`,
`1j38a5lpcihL09cpz2-v9nzu3lrA5gqgd`). No new recording needed, as the block says.

| File | | |
| --- | --- | --- |
| `tracker-blackfriday-instagram.mp4` | 1080x1920, 17.40s | -14.1 LUFS |
| `tracker-blackfriday-tiktok.mp4` | 1080x1920, 19.40s | -14.0 LUFS |

Payoff first: the coloured tracker with "$17 until midnight." over it from
frame one, then the paste, the three flag colours, a price card carrying the
code, and the CTA. TikTok adds a 2s address card, because TikTok has no bio
link. Same crops as the Thu 19 piece, so the whole sheet shows and the
Reminder log tab never does.

- Voiceover Eryn (`kdnRe2koJdOK4Ovxn2DI`, `eleven_v4`), one take each:
  38 words IG 16.59s, 43 words TikTok 17.40s. Cut points from `silencedetect`.
- **The code is $7 off, never a percentage** ($24 -> $17); `make_cards.py`
  asserts it. BLACKFRIDAY runs to 2026-12-01T04:59Z = 11:59pm Eastern Mon 30.
- **Closing line checked against the piece**: a money product, "Comment BUDGET"
  belongs. ManyChat is paused since Nov 22, so BUDGET comments are answered by
  hand, not by automation.
- `render.py` needs `TRACKER_SRC` pointing at the folder with `r4.mp4`.
- ElevenLabs' CDN is blocked here; the mp3s came down through Drive.

## Filed

Drive `November 30` (`1QqBWP_5Jv33nM8b93mgw23QpxeyHJYrZ`), uploaded from commit
641641d with `size` checked: Instagram `1j3m5NiYnkKs0HdhUeFbn22CFiiCJwxdQ`
(3,401,760), TikTok `16JturpE7zp2em3BGPT-Pj403IfGYJH1Y` (3,472,707). Two working
voiceover mp3s also sit in that folder (the route out of ElevenLabs' blocked
CDN) and could not be trashed from here — the caller has no permission on
files the other connector created.

**Not yet approved or scheduled.** Goes to her Sun 29 morning with the hat Reel;
the Mon 30 6:30pm Instagram and Facebook slot needs a one-shot task once she
approves. Pinterest for Sat 28 posted 6:48am (pins 109, 110).

## What went up

Mon 30 Nov 6:31pm ET. Instagram Reel https://www.instagram.com/reel/DgYlxYchbgQ/ (media 18150930835605867, `REELS`, shared to feed). Facebook video 1089676177430607. Commit-pinned source 641641d. Live caption diffed against `build/caption-instagram.txt`: identical. ManyChat paused, so BUDGET comments are answered by hand.
