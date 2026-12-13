# Wed 9 Dec — test Reel (Instagram only): "17 years planning events. Signs you'd get along with me."

Her six lines (see `lines.txt`): the list Reels' look, one image held 10 seconds. **Silent audio track on purpose**: she adds a trending song in the Instagram app when she uploads with the test (Trial) toggle on, and CC cannot attach Instagram audio. A baked-in bed would play under her song.

- Image: `slides/trial-signs.jpg` (text block ends y=1392, inside the safe zone). `make_post.py` asserts six lines and no CTA words.
- Cut: `trial-signs-instagram.mp4`, 10.00s, 1080x1920, 30fps.
- Caption: `build/caption.txt`. It ends on a "send this" line, not a question (Nov 29 decision).
- **Instagram only.** A test Reel goes to TikTok only if it passes about 200 views after 72 hours (Sat 12); then it is shared to everyone and posted on TikTok. The guide's caption line says "trial, Instagram only", so nothing goes to Facebook from here.
- Her upload: Wed 9 morning from her phone, Trial on, trending song added. Read after 72 hours.

## Live as a test Reel (Thu 10 Dec)
The first upload (9:46am) went up without music, so she deleted it and reposted at 9:49am from the app with Trial on and a trending song. Confirmed from the API: https://www.instagram.com/reel/DgxZ97CRvgY/ (id 18124254269100475, REELS, `is_shared_to_feed: false`, caption matches build/caption.txt). Check views at 72 hours (Sun 13 Dec, about 9:49am; Mon 14 is the working day); about 200 views or more means share to everyone and post to TikTok.

## 72-hour read (Sun 13 Dec, about 1:20pm)
App "Trial insights" shows **64 views** (her screenshot and figure); the API shows 28 views, 27 reached (the known gap: use the app number for a trial). Under about 200, so it is left as it is: not shared to everyone, not posted on TikTok.
