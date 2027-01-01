# Thu 7 Jan 2027, 6:30pm — AI remake #9: "$185 a person, they said. The real number was $261."

Remake of the Mon 2 Nov venue-fees Reel (`reels/2026-11-02-venue-fees`, 195 reach), in the AI Fix #3 format: a 2-second
before-and-after screen, a "Find every fee…" title card, the "Use this when" line, one big numbered step per screen, word-by-word
captions, end card. Series line on the end card: "The AI Fix #9. A new one every Monday, Tuesday and Thursday." (Mon 4 Jan #7, Tue 5 #8.)

**Status: both cuts built. Not yet shown to Sahiba (send the morning before, Wed 6 Jan). Nothing posted.**

| | |
| --- | --- |
| Instagram | `ai-remake-real-price-instagram.mp4`, 37.70s, 1080x1920, 30fps, H.264 High, 1,834,343 bytes, -14.0 LUFS, peak -1.7 dBFS |
| TikTok | `ai-remake-real-price-tiktok.mp4`, 37.70s, same specs, 1,827,434 bytes, -14.0 LUFS, peak -1.7 dBFS |
| Voice | Eryn (`kdnRe2koJdOK4Ovxn2DI`, `eleven_v4`), ONE generation (flow `WkZhNLcQD40yZJ9Asl74`), 41.48s raw, 1.12x tempo; word timings straight from ElevenLabs (`build/vo/words.py`) |
| Captions | `build/caption-instagram.txt`, `build/caption-tiktok.txt` (new text; only the guide's title line is shared with the old caption) |
| Script | `build/voiceover-script.txt` |

- Source: her Sat 31 Oct phone recording, Drive `1i5AaW3RIFpBoUgmbvI_ZRq5szvU8_m8y` (in `November 2`), 1206x2622, 60fps, 40.4s; not in this repo.
  Crop `1206:2144:0:478`; panels are stills grabbed at 3.0 / 5.2 / 22.5 / 28.0 / 32.0 / 36.0s (`build/beats`). Demo file: `Venue Proposal — Winter Gala.pdf`
  (Drive `10H1B2BXJlzWkfF_s6-de7aAoS_hK4IQi`, invented venue). The venue's name is not shown on screen.
- Voiceover scratch copy: Drive `January 7` (`1UoBspHp8lFlnaKzYVBrwXKkgzayzbejg`), `2027-01-07-ai-remake-real-price-vo-eryn.mp3`, id `1OqvGfepLgCELroPUy7F0BYyZda5MX3FW`.
- Build: `REAL_SRC=<recording> python3.13 make_reel.py [--grab] [--preview] [instagram|tiktok]`.

## The numbers, checked against the recording
- Headline $185 x 180 = $33,300; fees outside it: linen upgrade $1,450 (optional), coat check $720, cake cutting $630, service charge 22% = $7,326,
  bartenders $525, security $780, administrative fee 7% = $2,331 ("separate from the 22% service charge … explicitly says it is not a gratuity"), overtime $1,200+.
- Bill as billed (coat check and cake in, no linen upgrade, no overtime): **$45,612 = $253.40 a person**. With the linen upgrade: **$47,062 = $261.46 a person**.
- **"$261" is only true with the optional linen upgrade.** The title and the Instagram opening screen use "$261"; the voiceover and both captions say both
  figures ($253 a person, or $261 with the upgrade) so the post is not misleading.

## Differences between the cuts
Same voiceover, same panels. TikTok opens on a command-style screen ("Stop adding up venue fees by hand: 6 pages, 1 hour." / "1 prompt, 2 minutes. Every fee in one table.");
Instagram opens "They said $185 a person. 6 pages of fine print, 1 hour adding up fees." / "1 prompt, 2 minutes. The real number was $261." Only one voiceover was generated (the brief said one take), so the TikTok cut does not have a different spoken hook.

## Notes
- The first spoken sentences run 6s, so after the 2-second before-and-after screen a "Find every fee outside the per-person rate in 1 prompt." card holds until "Use this when" (the guide's opening order is otherwise unchanged).
- The "1 hour" / "2 minutes" on the opening screen are illustrative, like the guide's other before-and-after lines; the recording's answer arrived in about 30 seconds.
- No ad in any frame used: every panel is a still checked whole (`beats` as grabbed, whole-frame), and the exports are built only from those stills plus drawn cards. Bottom of every crop is above y=1500 (1080-space), clear of the input bar and the scroll button.
- Panel crops: dialogue panels keep the Dec 9 "slightly larger" rule (TOP 235 / BOT 1209, caption pill y 1251, everything inside x 72-918).

## Panel check (Fri 1 Jan)
Frames checked after the Dec 30 re-render: panels are centred between the top safe zone and the caption pill, and the before-and-after opening fills the width like Mon 4. The long prompt panel is height-limited, so it is narrower (about 600px) than the 884px width used for short panels; it can't grow without crowding the caption pill. Everything stays left of x 918.
