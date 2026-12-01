# Tue 1 Dec, 6:30pm — the holiday seating chart, redone (Reel)

Redo of the Sep 28 original (24 reach, a 40s Trial Reel with the payoff 42s in).
This is a regular feed Reel at ~17s that opens on the audit.

| File | | |
| --- | --- | --- |
| `seating-redo-instagram.mp4` | 1080x1920, 17.33s | -13.9 LUFS |
| `seating-redo-tiktok.mp4` | 1080x1920, 15.80s | -13.9 LUFS |

## Built from her SECOND recording, Mon 30 Nov

Her first take (Drive `1h91NWQBVXMvMyfDRpZJtWLQPWZ0Jw-1e`) read "too many errors
found" and wanted the output as a list or an Excel file. Two causes, both fixed
before the second take:

- **The guest list carried filler notes** (nut allergy, joining after the first
  course, hard of hearing, "sit with the Design team"), and ChatGPT turned each
  into a flag of its own. They came out of the live sheet (C24:C121) and the
  generator, so the only things left to find are the three seeded conflicts.
- **The prompt now asks for the chart "as a table with one row per table" and
  the unsatisfied notes as "a numbered list"** — the guide's Tue 1 Dec prompt
  without those two clauses is what produced one long prose answer. This is a
  deliberate edit to her guide's prompt, on her own feedback.

Second take (Drive `1JyUxZIeu5sW5Gjsr6dF8chp8JyipT3yy`, 49s, 1206x2622): the AI
named exactly the three seeded conflicts, each with the compromise stated.
Operations 11 vs a table of 10; Finance kept together except that Marcus is at
Table 2 and Priya at Table 3; Nina with Carol at Table 4 and Douglas at Table 5.

**The brief's predicted twist did not happen.** It expected the AI to split
Finance quietly. It stated the split outright, so the line is the brief's own
one: a chart that flags nothing is the one to distrust.

## The cut

Freeze frames with a slow push, highlights snapped to the ink by
`tools/cardkit.fit_highlight`. Crop `1206:2144:0:478` scaled to 1080x1920. Ad and
pop-up scan over the whole recording (bottom 560px every 2s): nothing. The raw
recording is not in this repo (public).

Eryn voiceover, one take each: 17.32s Instagram, 15.80s TikTok. TikTok opens
on the command hook ("Stop trusting a seating chart that flags nothing.").
No BUDGET line — a seating piece, not a money one; `make_cards.py` asserts it.
`make_beats.py` needs `SEAT_SRC` pointing at the recording.

## What went up

- Instagram Reel, Tue 1 Dec 6:31pm Eastern (media_product_type REELS): https://www.instagram.com/reel/DgbKjxqT4Fy/ (id 17951721261069444). Caption diffed against `build/caption-instagram.txt`: identical.
- Facebook video post id 1977872933619026 (FACEBOOK_CREATE_VIDEO_POST, file_url, same caption). Page feed read before posting: not already live; surfacing in the feed can take several read-backs.
- Source: commit-pinned 0c9a3e3, 1,541,592 bytes, 200 verified before the container.
