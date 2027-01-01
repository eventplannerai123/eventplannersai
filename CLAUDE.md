# Working in this repo

This repo holds the website plus the daily Reels for **@aiforeventplanners**.
Each finished piece lives in `reels/YYYY-MM-DD-slug/` with its two cuts, the
card generator, and a README recording what shipped.

The authoritative source is the author's September guide (a .docx they
upload per session). The rules below are the parts that govern rendering
and posting, copied here so they survive between sessions — the guide
itself records that relying on a per-session upload has caused rules to be
missed. **If the uploaded guide and this file disagree, the guide wins, and
update this file to match.**

## How to reply to her (standing instruction, 2026-09-30)

She asked for this twice, so it is a rule, not a preference.

- **Be as concise as possible.** No walls of text, no restating what she
  already knows, no narrating the work. Lead with the answer.
- **Keep the technical detail out of the reply.** ffmpeg numbers, loudness
  figures, filter names and timestamps belong in the reel README and the
  commit message, not in chat. Mention a number only when she has to act on
  it or decide something with it.
- **One thing per reply. This is the rule broken most often** (her
  instruction, 2026-10-18: "tell me one thing at a time"; again 2026-10-19:
  "you are giving me way to much information at one time we discussed this
  before"). Concretely, in a normal reply:
  - **answer the question asked, and stop.** Do not append the other open
    items, the caveats, or the reasoning unless she asks for them.
  - **no tables** unless she asked to see numbers.
  - **no bulleted caveat list.** If something genuinely qualifies the answer,
    it is one sentence inside the answer, or it waits.
  - **the action list is the one next thing**, not a roundup. Carrying four
    open items forward every reply is the same failure as a wall of text.
  - Things that are done need no narration at all. A log entry, a struck
    guide line, a commit — none of that goes in the reply.

  The failure mode is always the same: the work genuinely had several parts,
  so the reply reports all of them. She does not want the report. Put the
  parts in the README and the commit message, which is what they are for, and
  tell her the one thing she has to act on.

- **"Nothing" is never the whole answer when something is coming** (her
  instruction, 2026-10-27: "Dont say theres nothing for me to do if theres
  something for me to do moving forward"). On Mon 26 she asked whether she was
  supposed to post anything to TikTok that day. The answer was no, and that was
  correct for Monday — the guide's Mon 26 block assigns her nothing, because the
  ticket-allocation cut went up on Sat 25. But Tuesday's TikTok was already
  built and sitting in the repo, and she got a flat "no" one evening and a file
  the next morning with nothing connecting the two.

  So when the answer for today is nothing, **say when the next one is in the
  same breath.** "Nothing today, tomorrow's is the ROI rebuild and I'll send it
  in the morning" is one line and it is the whole answer. A bare "no" is
  accurate and still wrong, because the question she is actually asking is
  whether anything is waiting on her — not whether today's row is empty.

  This is the one case where one-thing-at-a-time does not mean one date. It
  does not license a roundup: it is today's answer plus the next thing that
  needs her, and nothing else.

  **And an empty row is worth flagging as an empty row.** TikTok is daily, so
  Mon 26 having no TikTok piece was a gap in the schedule rather than a day off.
  Report it as a gap, so she can decide, instead of reporting it as "nothing to
  do".

- **ANYTHING SHE HAS TO APPROVE GOES TO HER IN THE MORNING, NEVER THE EVENING**
  (her instruction, 2026-11-17: "always send me things in the morning to approve
  not the evening moving forward"). It is a standing rule, and it overrides the
  "show Sahiba <day> evening" wording that sits in most of the guide's CLAUDE
  CODE lines — those were written before she said this, and the rule governs
  rather than the line.

  **In practice it means a day earlier, not a later hour.** A piece for
  Wednesday is sent Tuesday morning, not Tuesday evening, because the Sun 8
  morning-TikTok rule still stands: the TikTok goes up about 9am, before that
  day's Instagram post, so the cut has to be approved before that morning. Send
  it the previous morning and she has the whole day; send it the previous
  evening and the approval and the 9am slot are hours apart.

  **The reason, in her words: "i normally dont work in the evenings."** So an
  evening hand-over is not a slightly worse time, it is a message she reads the
  next day — which is why Fri 23 Oct's cut lapsed. Nothing that needs her
  should be sent after the working day, and nothing should be planned on the
  assumption she will look at it that night.

  It also follows what already works. On 2026-11-17 she asked for Wednesday's
  slides at 8am rather than waiting for the evening hand-over the guide
  specified, approved them within the hour, and scheduled both TikToks before
  9am.

  **What this does NOT change: the 6:30pm post itself.** That slot is automated
  through a one-shot task and needs nothing from her at the time — only the
  approval, which now happens the previous morning.

- **ALWAYS GIVE THE PROMPT when asking her to record a demo** (her instruction,
  2026-12-02: "always give the prompt"). The recording task is "open the file,
  paste this prompt", so the prompt goes in the same message, copy-ready, taken
  verbatim from the guide's "Prompt to paste" line. A task that points her back
  to the guide for the prompt has not been given to her.

  **And make it easy to copy** (her instruction, 2026-12-02: "make sure the
  prompt is always easy to copy"). Put it alone in a code block, with no `>`
  quote marks, no label inside the block and no surrounding quotation marks, so
  one tap on her phone copies exactly the text to paste and nothing else.

- **Keep INSTRUCTIONS short** (her instruction, 2026-12-07: "keep instructions more concise moving forward"). When telling her to do something, give the action, the time and the file, nothing else: "Post the photo at about 12:30pm today, caption below." No reasons, no background, no second sentence unless she must decide something. Steps are only spelled out for something she has never done.

- **SEND HER A DRAFT FIRST, ALWAYS** (her instruction, 2026-12-07: "send me a draft first always moving forward"). When a piece needs her words or her facts (answers, lists, captions in her voice, anything the guide asks her to "send CC"), write a draft and send that for her to edit or approve. Never ask her to write it from a blank page. The draft is a starting point only: it never states a true moment or quote as hers until she approves it.

- **EVERY INSTRUCTION COMES WITH ITS OWN FILE AND CAPTION IN THE SAME MESSAGE** (her instruction, 2026-12-18: "give me the file and the caption with each instruction"). When the step is "post / schedule this", attach the file and paste the caption in that same message, in a code block, every time, even if it was sent earlier. One step per message, and no step that points back to an earlier message for its file or caption. Also: **move slower**: one step, wait for her, then the next (her words, same day).

- **THE CAPTION GOES IN ITS OWN CODE BLOCK IN THE CHAT MESSAGE, ALWAYS** (her instruction, 2026-12-31: "make sure the caption is always in a copy bubble"). A caption written into the `SendUserFile` caption field shows as plain text with no copy button. Put the files in `SendUserFile` with a one-line instruction, then the caption alone in a fenced code block in the reply text itself, no label inside the block.

- **NEVER USE HER NAME IN POSTS OR CAPTIONS** (guide, Dec 18, feelings-carousel rule). The "my year in events" carousel (last week of December) waits until she says; its plan and draft slides are in `posts/2026-12-28-my-year-in-events/README.md`.

- **End with a clear action list** — hers separated from this session's, with
  dates, **when there is genuinely more than one thing outstanding and she has
  asked for the picture.** Otherwise the last block is one line.
- **Spell out anything she has not done before**, step by step, including
  where to click. Do not assume a setting is findable just because it is
  named.
- **Always give times in Eastern** (her instruction, 2026-10-15: "always tell
  me eastern"). Never quote UTC to her, and never leave a time unconverted
  because the scheduling tool stores it in UTC. Say "6:30pm" — if the UTC
  figure matters at all, it goes in the README or the commit message.
  **Eastern is UTC−4 (EDT) until Sun 1 Nov 2026, then UTC−5 (EST).** A
  scheduled task set before that date and firing after it will land an hour
  later in her day than intended, so re-check anything standing when the clocks
  change.

## Every AI Fix opens on a 2-second before-and-after screen (her instruction, 2026-12-13)

> "From now on, every AI Fix opens on a 2-second before-and-after screen."

Standing for every AI Fix (Tue and Thu) from AI Fix #3 on: 0–2s is a before-and-after screen (left: the job the slow way, with its time; right: one prompt, the time it takes, the result), then the "Use this when" line, then the steps. The guide's Tue 15 and Thu 17 blocks already spell each one out.

## Send her one thing at a time to approve (her instruction, 2026-12-13)

When several pieces are ready for approval, send the first, wait for her answer, then send the next. Never a batch of approvals in one message.

## She posts The AI Fix herself, and schedules it in the app (her instruction, 2026-12-10)

> "next time send me the post in the morning and i scan schedule it i believe"

After AI Fix #2 went to her at 6:30pm Thu 10 (the file and caption sent at the slot itself), she said to send it **in the morning** so she can schedule it in Instagram's own scheduler (with Translate reel on). So for each AI Fix (Tue and Thu): send the Instagram file and caption **in the morning of the day** (or earlier, with the approval), not at 6:30pm. The Facebook task still fires at 6:30pm and checks the Page feed first; if her scheduled Instagram post has already cross-posted to the Page, it posts nothing.

## EVERY hand-over goes to her in the morning (her instruction, 2026-12-11: "hand things to me in the morning always")

This is the Nov 17 approval rule stated again, and it is wider than approvals: **every file, caption or task she has to act on is sent in the morning**, never at the slot and never in the evening. That includes the AI Fix Instagram file and caption, every TikTok file and its caption (the morning of the day before, so she can schedule it), and the Facebook-only slots' notices. The 6:30pm and 12:30pm posts themselves still run from their one-shot tasks; only what needs her hands goes in the morning. Why it keeps failing: on Thu 10 Dec the AI Fix #2 file and caption were sent at 6:30pm, she posted it the next morning with no caption, and its TikTok had gone to her at 12:30pm the day before and was not confirmed.

## Rebuild every test Reel that did not perform (her instruction, 2026-12-13)

> "we should always rebuild test reels that didnt perform well moving forward"

A test Reel that stays under about 200 views after 72 hours is not left to die: **rebuild it with a different spin and test it again**, the same list or idea in a new frame (new title, a number or time in it, a new closing line, a different angle for the same audience), and send the draft to her in the morning first (draft-first rule). First case: Wed 9's "17 years planning events. Signs you'd get along with me" got 64 views in the app, and became Mon 14's "6 signs you've been planning events too long." (`posts/2026-12-14-signs-too-long`). Read the app's "Trial insights" number, not only the API's (the app showed 64, the API 28). Log both the first result and the rebuild's in the README, so the recap can compare the spins.

## Test Reels can be scheduled in advance in the app (her find, 2026-12-13)

She scheduled Mon 14's test Reel ("6 signs you've been planning events too long.") from the Instagram app the evening before, with Trial on: "great news is trial reels can be scheduled in advance". So **send the test Reel the morning before, and she schedules it for about 9:30am** rather than posting it by hand that morning. Still hers, still in-app only: nothing about this lets a trial be published from here. Confirm after the slot from the API (`is_shared_to_feed` false) as before.

## The Dec 15 Vendor Payment System Reel does NOT end on "Comment BUDGET" (her decision, 2026-12-13: "drop it")

She asked whether a BUDGET keyword made sense on a piece about next year's bookings going into the payment tracker (deposits and due dates, not a budget), with ManyChat paused. Decision: **drop the "Comment BUDGET" ending**. The Reel ends on "The tracker is linked in my bio." (TikTok and Instagram, the bio points at the Gumroad tracker). The guide's December plan line is changed to match. This resolves the "Comment BUDGET" contradiction listed in the Dec 7 section for this Reel.

## The guide changed over the weekend (her message, Mon 7 Dec 2026). THIS SECTION GOVERNS where it disagrees with anything below.

**1. The guide is split by month.**

- The Working Guide (`1x8jXHHNOOl9ipDO5u7ZEfbtiG9ABor_zrEYal56Xtrg`) holds only the **current month's days** (December). Its top now reads: how the guide is written, the daily calendar, **"CURRENT PLAN — rules in force (December)"**, standing rules, content bank, weekly recaps.
- **"NOVEMBER — the plan (approved Oct 31)" is gone.** Read "CURRENT PLAN — rules in force (December)", the standing rules and the week's day blocks.
- **Archives**, both in the AI for Event Planners Drive folder (`1sUzhmx2-oM7HeZZ3Z1_e0rlAgFZL7J0p`): "AI for Event Planners — November Archive" `1gpIYBvqlKsSJLPnHvNQV-BcEkN6PZCUqEW__H5mZLyY` and "AI for Event Planners — October Archive" `1DMMuxaPV-qtZRKTbwaruVJEVmOUQEOJVTxuBT0JijbM` (checked 2026-12-07, both readable).
- **The Sunday recap moves a month's days into its archive after the month ends.** Never move days myself and never add an earlier month's days back into the Working Guide.
- **The daily audit looks back into the archive** for any day before this month.
- A guide file read is now about 1.8M characters, not 2.2M, so line indices shifted on Dec 7. **A strike batch built from a read taken minutes earlier landed in the wrong paragraph that day** (a note went into the Sep 29 growth-rules paragraph): read, then batch immediately, then verify text AND style, as already written below.

**2. Pinterest is over and ManyChat is paused.** Pinterest stopped after Tue 1 Dec: the pins up stay up, **post nothing new** and do not run `pinterest/2026-pin-schedule-v7.csv`. ManyChat is paused until there are more buyers: do not check it, do not attach automations, do not send the "browser Claude attaches BUDGET" brief. A guide line that still says "Comment BUDGET" is a contradiction to flag to her, not to build.

**3. How the guide is written** (rule 4 of "How this guide is written", Dec 7). Use it for any day block I write or edit:

- YOU lines are plain step-by-step instructions: what to do, when, where to tap. No internal labels (decision numbers, content bank numbers, file paths, task IDs).
- Anything viewers see or hear (on-screen text, captions, voiceovers) is in complete sentences a stranger understands the first time.
- No teasers for other posts. A follow line only names the same post's own series.
- Plain names: **"test Reel"** (not Trial Reel), **"joint Reel"** (not collab). The Instagram app's own "Trial" toggle may still be named when she has to tap it.

**4. Content decisions in force.**

- **The AI Fix**, Tue and Thu 6:30pm: broad AI tutorials, not tied to a specific event. The first second shows what the post helps with, then the steps one at a time, with a fill-in-the-blank prompt.
- **Every title has a number or a time** in it, such as hours saved.
- **Test Reels, three a week (Mon, Wed, Fri):** they copy formats that work in the event-planning niche, trending audio added by her in the app. A test Reel that passes about 200 views is shared to everyone and posted on TikTok.
- Planner feelings and list Reels keep 12:30pm; the Sunday cheat sheet is 12:30pm.
- **At most one selling post a week, no consulting posts, no new giveaway until a joint Reel has run.**
- **She is never on camera.** Voiceovers are always ElevenLabs (Eryn).

**5. The weekly recap NO LONGER runs by itself.** She turned the scheduled task (`trig_01Yb3YpfsAF4ArmK6ZviGeiL`, disabled, prompt kept) off on Mon 7 Dec to save usage ("i can just ask on my own on sundays"). She asks for it on Sundays; it covers Saturday to Saturday, pulls live Instagram, TikTok and Gumroad numbers and writes the next week's days (and archives a finished month). The daily task does **not** write next week's days; on a Sunday with no days written for the coming week it says so in one line so she can ask. If she asks this session for the recap, run it from the disabled task's stored prompt.

**6. Still in force:** one instruction lives on one date only; anything she approves goes to her in the morning; everything goes to both platforms; run `tools/handover.py` before every TikTok hand-over; read the doc right before editing and make all edits in one batch.

**Contradictions found in the guide on 2026-12-07, reported to her, NOT resolved by me** (they are her text): the Posting-time rule still says TikTok "for the rest of November" and "approved the evening before", against the Approval-time rule's morning-a-day-earlier; Growth rule 2 still tells CC to set up a ManyChat "Comment PROMPT" auto-reply; the December line "around Tue 15 Dec, Vendor Payment System Reel 3 … ends Comment BUDGET" needs ManyChat; the list-Reel paragraph still says the caption "ends on a question" while the Nov 29 decision says "Send this to the planner who…"; the Trial Reels heading and several day blocks still say "Trial Reel" against the plain-names rule; the old "Daily Instagram rule (from Oct 12)" still describes a CC carousel every day.

**TikTok has a bio link from Mon 7 Dec 2026** (business verification approved; she saw "you can add one now" under Edit profile). The link the guide names for it is `https://aiforeventplanners.gumroad.com/l/epbvxs`. **She confirmed it is added (Mon 7 Dec):** TikTok captions and cards that said "on my Instagram" now say **"link in bio"**; Instagram captions are unchanged. Pieces already built keep their wording. She is on a TikTok business account now ("Switch to personal account" shows in settings), which is expected. **DECIDED Mon 7 Dec: she keeps the business account** for the bio link, knowing a business account only gets TikTok's commercial music library (a personal account gets every sound, trending ones included). Do not re-propose switching back. Her Instagram is a creator account (`MEDIA_CREATOR`, checked 2026-12-07), which is why Instagram still offers top-40 music.

## Dec 24 update: the guide now runs to Thu 31 Dec, the ADA Reel moved to Mon 28, and January has a weekly rhythm

- **Nothing posted Mon 21 to Wed 23 because Tue 22's AI Fix was never scheduled in the app and I stood the Facebook task down** (her Instagram post was not there, and she had not replied to the morning step). She asked on Thu 24 to "check the posting tasks": the earlier ones had all fired; Tue 22's was the only gap. Rule from this: **a piece the guide assigns to CC ("schedule Instagram and Facebook for 6:30pm") is posted from here by its own one-shot task, created as soon as she approves it. Do not leave an AI Fix to her in-app scheduling unless she says so.**
- **The ADA Reel ("What planners assume vs what the ADA says.") is Mon 28 at 6:30pm** (guide, Dec 24: "moved from Tue 22, which didn't post"). I had set up a post for Thu 24 6:30pm on her "post it" that morning, then her later message said Mon 28; I deleted the Thursday task (`trig_01U2Sa2h...`) to avoid a double post and created `trig_01Aeq3cKfUMAUmdVCFsiBfgz` for Mon 28 6:30pm.
- **Sat 26** two-column "What my family thinks I do at the holiday party vs what I actually do" (draft built, `posts/2026-12-26-holiday-party`; send Sat 26 morning). **Tue 29** AI Fix plan next year's calendar (demo sheet "This Year's Events" by Mon 28 in Drive `December 29`). **Wed 30** "My year in events" carousel (plan in `posts/2026-12-28-my-year-in-events/README.md`; one question at a time for slides 7-9 by Mon 28). **Thu 31** "Things event planners are leaving in this year" carousel (draft 8 slides Tue 29, send Wed 30).
- **January weekly rhythm (agreed Dec 24, guide Thu 31 block):** Mon two-column + test Reel; Tue AI Fix using a product; Wed feelings carousel; Thu AI Fix; Fri optional carousel + test Reel; Sat two-column; Sun no post and the weekly recap (cheat sheet only the first Sunday of the month). The first Sunday recap of January moves December into its archive. Captions end on the share line and the follow line ("New here? 17 years in events. I show planners the AI shortcuts that give their evenings back."). **Never her name in a post or caption.**

## The day starts at 6:47am without her (set up 2026-10-25)

She asked for it outright: "how can we set it up so that you start working on
each day's things at 7 AM on your own without me". A scheduled task,
**"Daily 7am start"** (`trig_01APRHqCysmbMyy5pELStpeX`), fires into this session
every morning and works the day's block: read the guide, check what is actually
live, build everything that does not need her, carry forward what was missed,
run Pinterest if there is a queue, strike what became true, and send her the one
thing she has to act on.

- **It fires at 6:47am, not 7:00.** Scheduled tasks bunch on the hour and get
  delayed by server traffic, so it is pulled thirteen minutes early — the work
  is ready *at* seven rather than starting then.
- **The cron carries `CRON_TZ=America/New_York`**, so it follows her clock
  through the 1 Nov switch to EST on its own. A UTC-anchored schedule would
  have slipped to 7:47am in her day that morning.
- **It posts nothing she has not approved.** Instagram and Facebook wait for
  her go-ahead in the conversation, every time, and TikTok is always hers. The
  task removes the waiting, not the approval. **Amended 2026-10-25:** where she
  or the guide has already approved a piece, the task schedules it rather than
  re-asking — her Oct 19 rule is that a scheduled item must never lapse, and
  under the new posting-time rule the evening Reel slot is 6:30pm, long after
  the task has finished running.
- **An evening post needs a one-shot task that fires into THIS session.** A
  fresh-session task is given no connectors, so it cannot reach Instagram or
  Facebook at all; it can only send a message. Found out on 2026-10-25 setting
  up a phone reminder, which came back with exactly that warning.

**What it does not fix:** the failures of Fri 23 and Sat 24 were not timing.
Friday's cut was built and shown and then left to lapse when she did not reply;
Saturday's post was never built at all. A 7am start only helps if the day's
whole block gets worked, so the task reads the block rather than the thread.

## The posting tasks run on Sonnet from 2026-11-19

She asked whether she could drop to Claude Pro, and her usage screen that
afternoon read **20% of the weekly limit with one day to go**. Pro is a fifth
of Max, so that week would have been roughly a whole Pro week — at the ceiling,
with the 6:30pm post as the thing that breaks first. The decision: stay put,
cut the spend, and look at the same screen next Thursday.

Her instruction, one word: **"Switch"**. So every one-shot posting task now
carries `model: claude-sonnet-5-5` — Thu 19, Fri 20 (both slots), Sat 21 and
Sun 22. The work they do is mechanical: check what is live, build a container,
publish, read it back, commit, push.

**The 6:47am daily task stays on Opus.** It reads the day's block, decides what
is missing, writes captions and scripts, and audits her open lines — the
judgement, which is the half worth paying for.

**IT DID NOT TAKE, AND THE TEST IS DONE.** The Thu 19 6:30pm fire ran and
`get_session` reported `last_served_model: claude-opus-5`. That is exactly what
`update_trigger` warns: a task bound to a persistent session keeps that
session's model. **The stored `claude-sonnet-5-5` on all five posting tasks is
inert** — it is left in place because it costs nothing and would bite if the
binding ever cleared, but nothing about tonight's cost changed.

So the model of a task that fires into this session is not a lever at all. The
two that remain, neither tried yet:

- **Switch this session's own model.** One setting, and everything follows it —
  including the 6:47am building, which is the half worth paying for. Hers to
  choose, not something to do quietly.
- **Give the posting slots their own Sonnet session** and point the tasks at it
  with `persistent_session_id`. The open question is connectors: a
  *fresh-session* task gets none (Oct 25), but a session created deliberately
  with `create_session` in this environment may keep them. **Test that on
  something that is not a live post before a 6:30pm slot depends on it** — the
  posting path is the one thing that must not be experimented on.

A fresh-session task is not the workaround: it gets no connectors, so it cannot
reach Instagram or Facebook at all. That is the Oct 25 finding and it still
holds.

**RE-CHECKED THU 26 NOV, AND THE ANSWER IS SETTLED: STAY ON MAX.** Her screen
read **20% of the weekly limit with one day to go** — the same figure as Nov 19,
to the percentage point. Two identical weeks a week apart is a stable number
rather than a one-off, which is what the re-check existed to establish.

The arithmetic is the whole answer. Pro is a fifth of Max, so **20% of a Max
week is one entire Pro week**. Not close to the ceiling: exactly on it, with
nothing left for a re-render, a rebuild, or a week with two giveaways in it.
And the thing that breaks first when the limit binds is the 6:30pm post.

So the Nov 19 question is closed and does not need re-asking off the same
numbers. **The one lever that would actually cut the bill is switching this
session's own model**, which is hers and was put to her as a choice. The stored
`claude-sonnet-5-5` on the five posting tasks stays inert, for the reason above.

**SWITCHED TO SONNET, THU 26 NOV 2026, ~1:44pm EASTERN.** Her words: "Let's do
sonnet", then "I changed it" after running `/model claude-sonnet-5-5` herself —
it cannot be set from inside the session, which is why it was hers to do.
`get_session` confirmed it the same minute: `session_context.model` and
`external_metadata.model` both read `claude-sonnet-5-5`, with
`user_switched_model` set. `last_served_model` still read `claude-opus-5` at
that moment, because it only updates on the next served turn — so the proof is
the next fire, not that reading.

**This is a one-week test, not a permanent change.** Look at the same usage
screen Thu 3 Dec. The question it answers: does Sonnet bring 20% of Max down
far enough that Pro becomes safe? "Far enough" means well under 10%, since Pro
is a fifth of Max and a week at 20% is already exactly one Pro week.

**What to watch, because the switch is not free.** The 6:47am task is the half
that needs judgement — reading the day's block, writing captions and scripts,
auditing her open lines — and it now runs on Sonnet. Watch for the
Nov 25 failure shape in particular: a line carrying her own written decision
reported to her as open, because the audit read formatting and not text. If the
audit starts missing things Opus caught, say so on Thu 3 Dec rather than
absorbing it, and let her weigh the saving against it.

She sent the screenshot twice, a minute apart and from two different exports —
the same duplicate-share behaviour as the `October 31` Drive uploads. Compare
the numbers, not the file hashes, before treating a second send as new
information.

**RE-CHECKED MON 7 DEC 2026, AFTER A FULL WEEK ON SONNET: STAY ON MAX.** Her usage screen read **12% of the weekly limit used, resetting Fri 2:00 AM**, with roughly half the week gone (the week runs Fri 2am to Fri 2am), so the pace is about 25%, not below 10%. Sonnet did not bring usage down; this week also carried heavy building, so the number is not a clean test, but it gives no basis for Pro (a Pro week is about 20% of a Max week). Do not re-ask off these figures. I should have asked for this screenshot on Thu 3 Dec as planned and did not; it was asked on Mon 7 Dec.

**RE-CHECKED THU 10 DEC 2026: STAY ON MAX.** Her usage screen read **19% of the weekly limit at day 7 of 7** (resets Fri 2:00 AM), after the Miami rental watch was deleted. Pro is about a fifth of Max, so 19% is roughly one whole Pro week, right at the ceiling. Do not re-ask off these figures.

**RE-CHECKED THU 17 DEC 2026: STAY ON MAX.** Her usage screen read **13% of the weekly limit at day 7 of 7** (resets Fri 2:00 AM): Claude Code 8%, Chats 1%, Cowork 4% (the Miami watch is gone). Down from 19% on Thu 10 Dec, which carried the job-application work. Pro is about a fifth of Max, so 13% is roughly two thirds of a Pro week, too tight for the Pro rule (well under 10%). The weekly check task (`trig_01R6r7gVsh4sKiaemGQLG3pb`, Thu 9:41am) stays. Do not re-ask off these figures.

**CHECKED FRI 1 JAN 2027 (screenshot sent after the reset, so not a reading of the week just ended): 0% of the weekly limit at day 1 of 7, resets Jan 8 2:00 AM.** Holiday usage counts half toward limits until Jan 3. It cannot answer the Pro question; the Thu 31 Dec check found no reading before the reset. Ask for the next screenshot on Thu 7 Jan (day 7 of 7), after the holiday 2x ends, and compare then. Stay on Max until then.

**Usage split, Mon 7 Dec 2026:** of the 12%, Claude Code (this session) was 38%, Chats 4% and **Cowork 58%**. The only active Cowork tasks were the weekly content recap and a **daily "Miami Dec-Feb rental price watch" (7:47pm, on her laptop)**, which she **paused and deleted** that day as the likely heavy one. Restarting this session weekly would not help much (it is about 5% of the week). A reminder (`send_later`) fires Thu 10 Dec 8:15am to ask for a fresh usage screenshot and re-answer the Pro question. Do not re-create the rental watch unless she asks.

## The travel week, as she revised it twice on 2026-10-25

**She is back Wed 28**, not Thu 29 — her second message supersedes "I can start
posting regularly on October 29". So only **Mon 26 and Tue 27** run without her.

**Every evening Reel is 6:30pm Eastern to Instagram and Facebook.** Her
calendar, which replaces every earlier version of this week:

| Day | Piece | State |
| --- | --- | --- |
| Mon 26 | ticket allocation | existing cut, approved, scheduled from here |
| Tue 27 | **ROI rebuild** — show her the hook, a one-word yes is enough | **blocked**: needs her Sep 1 master, see below |
| Wed 28 | sandwich carousel (morning) + timeline Reel (6:30pm) | carousel to build; timeline cut exists, scheduled from here |
| Thu 29 | **headcount** — regular Reel, not a trial | **built**, both cuts, first Eryn piece |
| Fri 30 | coloring book part 2 | build it, no filming needed |
| Sat 31 | expense report Reel | she records Thu 29 |
| Sun 1 Nov | boxes Reel | she records Fri 30 |
| Tue 3 Nov | deposit tracker redo | she records by Mon 2 |

**Her rule: each moved piece's full instructions now live only on its new
date.** So read the day it is on, not the day it used to be on — the old blocks
are gone rather than duplicated.

**The three recording-dependent pieces are back on, with dates.** They were
moved to "November" on the first pass; her second message pins them to Sat 31,
Sun 1 Nov and Tue 3 Nov, each with the day she records. The deposit tracker's
voiceovers are **already regenerated in Eryn** and sit beside the retired
Vanessa pair at `reels/2026-10-24-deposit-tracker-file/build/vo/` — use the
`-eryn` files. **Nothing is still waiting on the recording but the recording.**

**Clock change: Sun 1 Nov.** Eastern goes to UTC-5 that morning, so a 6:30pm
Eastern post is **23:30 UTC** from Sun 1 Nov onwards and 22:30 UTC before it.
The Sun 1 Nov boxes Reel is the first one on the far side of that line.

### Tue 27's ROI rebuild is blocked, and not on a recording

The Sep 1 ROI report Reel (instagram.com/reel/Dcvz867jBRq/) predates this repo,
so its 1080x1920 master is in neither the repo nor Drive — checked `October 27`
(`1msxf_33KpyY5efAjXqyykArjljXZ0Vxd`) on Oct 25, which holds only the packing
list. A rebuild changes the first 3 seconds and keeps the rest of the edit
byte-identical, so it has to start from that master. **She has to drop the
Instagram cut into `October 27`**, full size. It is a file copy rather than a
recording, which is why it is askable in a week when she cannot film — but she
is away until Wed 28 and the slot is Tue 27, so it has to be asked for now.

**Fetched 2026-10-26, and it confirms the Oct 15 finding exactly.** She could
not find her own copy and sent the permalink, so the CDN route was run end to
end: `INSTAGRAM_GET_IG_USER_MEDIA` paged back to media id `18146376565557032`
for its `media_url`, then `GOOGLEDRIVE_UPLOAD_FROM_URL` pulled it server-side
past the egress block into `October 27` as
`2026-09-01-roi-report-INSTAGRAM-CDN-720.mp4` (Drive id
`17Kli8UTQM6038X5QPMyOQa79x6kCIY0V`).

What came back is **720x1280, 19.5s, 871 kbps** — two-thirds the resolution and
a second-generation encode. The URL says so before you even download it: its
`vencode_tag` reads `xpv_progressive.INSTAGRAM.CLIPS.C3.720`. **Read that tag
and save yourself the fetch.**

So the route works and the file is useless for a rebuild. Upscaling 720 to 1080
softens the whole picture, and this piece is a **screen recording** — fine text
edges, the worst case for an upscale. A rebuild exists to measure whether a new
hook moves skip rate, so a softer picture ruins the one number it is for, and
it would sit visibly below everything else on the grid either way.

**The master has to come from her.** Phone camera roll, whatever she edited in,
Dropbox — anywhere but Instagram. The copy now in `October 27` is kept only so
nobody re-runs this fetch expecting a different answer.

And when she sends it, **check it is the Instagram cut, not the TikTok one.**
On Oct 15 the first two files sent were the TikTok cut and a 220x480 compressed
capture. The two cuts are paced differently in the middle, not just at the hook.

The approved hook is already settled (Sahiba, Oct 16, "2 is good"): **"If you
didn't define success before the event, you can't prove it after."** Opening
frame: the finished one-page report. **Never name the employer** anywhere in
the piece, caption or overlay.

### Thu 29's headcount Reel is built, and it is the first Eryn piece

She asked to see it before it posts. Both cuts are in
`reels/2026-10-29-headcount/` with a README; the build notes worth carrying:

- **Only 3 of the 5 source seconds are usable.** `IMG_1005.MOV` opens on a
  letterboard carrying the event's name, which is barred the same way a client
  name is, so the cut starts at 2.00s after it leaves frame. That is why the
  slowdown is heavier than the brief's "about 60%".
- **The optional Oct 7 conference b-roll is not used** — it is nowhere in Drive
  that this session can find, and the Wed 21 brief calls it "a bonus, not
  something Friday depends on".
- It never ran as a trial, or at all: checked against the last 25 Instagram
  items, where the only `is_shared_to_feed: false` post is the Oct 12 event
  brief. The guide's Wed 21 block claims it was "edited Oct 21"; it was not.

### She is flying Mon 26 to Wed 28. Post everything, ask nothing.

Her instruction, 2026-10-25, verbatim: **"so from now until wednesday you are
posting everything without my input, i dont want to hear you missed it."**

That is a standing go-ahead for Mon 26, Tue 27 and Wed 28 — the only blanket one
there has ever been, and it expires on Wed 28. It does not extend past that date
and it does not change the rule for any later piece: from Thu 29 nothing
publishes without her words again.

Everything in those three days is already approved and scheduled, each as a
one-shot task firing into this session:

| When | Piece | Task |
| --- | --- | --- |
| Mon 26, 6:30pm | ticket allocation | `trig_01ScroGDDVUW6oY3FfVLrYVk` |
| Tue 27, 6:30pm | ROI rebuild, **Vanessa cut** | `trig_01XJAWjVWRkMRTyW5b7t53yc` |
| Wed 28, 9:07am | dry sandwich carousel | `trig_01ALmi3vXmuwjYfXtBxu9xMa` |
| Wed 28, 6:30pm | timeline Reel | `trig_01CaAs9gM7oYPAENXNsoS6E8` |

Pinterest runs off the 6:47am task from `2026-pin-schedule-v7.csv`, two a day.

**The failure she is pre-empting is the Fri 23 / Sat 24 one**: a piece built and
shown, then left to lapse because she did not reply. With a blanket go-ahead
there is nothing left to wait for, so a missed slot would be nobody's fault but
this session's. Each task checks the live account first, because the one thing
worse than missing a post is posting it twice.

**Her handover rule for the week:** every TikTok cut goes to her with its
caption pasted into the reply, ready to post. If she does not post it, leave it
— she is on a plane, and the Sunday recap catches it.

### Fri 30's coloring book Reel — where its source actually is

Looked up 2026-10-26 so Friday does not start from nothing. The brief says to
build it from "photos Sahiba already has … plus slow pans across pages of the
interior PDF".

- **The interior PDF is there**: `CalmBeforeTheAisle_interior_102pp.pdf`, Drive
  id `1Ner_-szB1ZOCT3RWsiztpXS06VulJK4l`, 5.2 MB, in the `Coloring book` folder
  (`1Gbh4_MI50jvHGQeY9FPBQ5MjnRiU5Uj7`). The sampler is beside it at
  `1F16xxZ33LPV_mjaTpCAiceHp717_Dtm0`.
- **`story_etsy_book/` is not under `Coloring book`** — that folder holds the
  two PDFs, the `pintrest` subfolder and one test PNG. The brief's photos are
  somewhere else, so find them before Friday rather than on the day.
- Drive `October 30` (`1_jR3HyaU4hMJgRwf4DvufuIKuvPn_f-m`) holds only the
  `Last Year — Survey, Agenda and Budget` demo doc, which belongs to the
  carousel that moved to November, not to the book Reel.

**The PDF alone can carry the piece** if the photos stay missing: 30-40s of slow
pans across real pages is the half of the brief that is definitely available.
Say so rather than letting Friday stall on the half that is not.

## The working guide is a Google Doc (from 2026-09-30)

**"AI for Event Planners — Working Guide"**, doc id
`1x8jXHHNOOl9ipDO5u7ZEfbtiG9ABor_zrEYal56Xtrg`. It replaces the per-session
.docx, and **no local copy is kept** — read the section you need from the live
doc at the start of each task and make every update in the doc itself.

Read and write were both verified on 2026-09-30 through Composio's
`googledocs` connection (account `googledocs_malter-azoch`).

- Read with `GOOGLEDOCS_GET_DOCUMENT_PLAINTEXT`. The doc is ~87k characters,
  so the response goes to the workbench; pull out the one section you need
  there rather than into chat.
- **Never append to the very end.** The doc finishes with a bulleted list, so
  an append becomes a bullet, and deleting its text leaves an empty bullet
  behind. Insert into the right section instead.

**Cross tasks off in the doc as they are finished** (her instruction,
2026-10-12: "as you go along in the guide can you start crossing off the things
you have completed"). The guide's own Oct 1 convention: every task under YOU and
CLAUDE CODE is a checkbox, she ticks hers, and "Claude Code and Claude.ai can't
tick boxes through the API, so when they finish a task they strike the line
through and add '✅ done' with the date. A struck-through line means done,
whoever did it." So check for strikethrough before starting anything.

- `GOOGLEDOCS_REPLACE_ALL_TEXT` **cannot do this** — it only changes text, and
  the convention needs real strikethrough formatting. Use
  `GOOGLEDOCS_UPDATE_EXISTING_DOCUMENT` (batchUpdate) with an `insertText` for
  the marker and an `updateTextStyle` carrying `strikethrough: true`.
- Index ranges come from `GOOGLEDOCS_GET_DOCUMENT_BY_ID`. **Walk tables too** —
  a plain pass over `body.content` paragraphs found 851 of the doc's 1034 and
  missed the task lines entirely, because much of the guide sits in table cells.
- Per line, one batch of two requests: `insertText` at `end - 1` (before the
  paragraph's newline), then `updateTextStyle` over `start` to
  `end - 1 + len(marker)`. The marker `" ✅ done Oct 12"` is 14 units; compute it
  rather than hard-coding. Operations run in order, so the style range is
  measured against the post-insert text.
- **Do the highest index first.** An insert shifts every index after it, so
  working top-down invalidates the ranges you already measured.
- **And re-read the document between batches.** Descending order protects a
  batch from itself; it does nothing about the batch before it. On 2026-10-29 a
  second batch was built from indices measured *before* a first batch had
  inserted two 14-unit markers lower down, so every target was 28 units short.
  The damage was not an error message — the call returned success — it was:
  both markers spliced mid-sentence ("The m ✅ done Oct 29ain comparison"), a
  strikethrough that spilled onto the previous task line and the "CLAUDE CODE"
  heading above it, and the Pinterest line's last 28 characters torn off and
  welded onto the end of an inserted paragraph. **One read, one batch**, or
  recompute from a fresh read before the next one.
- **The structured read is also available locally.** `mcp__Google_Docs__read_doc`
  is too large to return inline, so it saves the whole JSON to a file under the
  session's `tool-results/` directory and prints the path — which is better than
  Composio's route, because the Composio sandbox that *holds* the saved response
  is not always the sandbox the workbench then runs in, and on 2026-10-29
  `/mnt/files/mex/` came back missing three times in a row. Walk the local file
  with python instead: paragraphs are under `content.tabs[].documentTab.body.content`,
  and table cells still have to be walked.
- **"One read, one batch" is not enough, because SHE edits the doc too.** On
  2026-11-03 a batch built from a read taken minutes earlier hit a line she had
  just added a parenthetical to: the marker spliced into the middle of her own
  words ("guide PDF  ✅ done Nov 3attached)") and the strikethrough covered only
  the first run, leaving the rest of the sentence plain. The batchUpdate
  returned six empty replies and no error. So the rule is **read, then batch
  immediately**, and treat a long gap — a conversation, a build, anything —
  as a reason to re-read first. The repair is one batch of three: insert the
  marker at the real paragraph end (highest index first), `deleteContentRange`
  the 13 units of the stray one, then re-style the whole paragraph.
- Verify by re-reading the paragraph and checking `textStyle.strikethrough` is
  `True`, not by trusting the batchUpdate reply — it returns empty objects on
  success either way. **Check the paragraph's TEXT as well as its style**: a
  marker that landed mid-sentence still reads as "struck" on the runs it
  touched, and only the text shows the splice.

**Strike it when it becomes true, not only when you do it.** The misses are
always the same shape: a task finishes on a *later* turn than the one that
touched it, and the moment passes. On 2026-10-14 an audit found two — the Mon 12
question of the day, struck only once she answered it two turns later, and the
Tue 13 TikTok carousel, which stayed "scheduled" until she confirmed it the next
day. So strike on the confirming message, not on the building one.

**Audit the week's blocks EVERY DAY** (her instruction, 2026-10-29: "make sure
you do this daily moving forward"). She asked for the week's outstanding items
and then made the check standing, so it is part of the 6:47am task now, not
something that waits to be asked for. Walk every task line in the recent day
blocks and print struck/unstruck — it takes one pass and it is the only way to
catch the ones that went true quietly. Her instruction is "as you go along",
and going along includes going back.

**Report HER open lines, not this session's.** The audit exists so she knows
what is waiting on her, so the output is the unstruck YOU lines for the days
that have already passed, with the optional ones marked optional. A line that
only *reads* like a task is not one — Mon 26's YOU block is the single sentence
"Nothing to check today", which is a note and will sit unstruck forever.

**The October strikethroughs are not a reliable record, and the daily audit
has to allow for it.** A full pass over every October YOU line on 2026-10-31
returned open items on 25 of 31 days, and most were false: back-catalogue
TikToks confirmed in `docs/TIKTOK-POSTED.md` but never struck, Pinterest
batches that demonstrably ran, conference clips she plainly filmed. Six of the
clearest were struck that day against the TikTok log. So when the audit fires,
**check an unstruck line against the records before carrying it to her** —
`docs/TIKTOK-POSTED.md`, `pinterest/README.md`, the live accounts — rather than
reading the doc as the truth.

**AND READ THE LINE'S TEXT, NOT JUST ITS STRIKETHROUGH.** On 2026-11-25 the
Fri 27 giveaway-fallback line was reported to her as an open question. It was
not open: she had answered it **in the line itself on Nov 23**, in her own
words, under a "✅ Decided Nov 23 (Sahiba)" marker — she had simply not applied
strikethrough formatting, which she has no easy way to do. The audit read
`textStyle.strikethrough` and nothing else, so a line carrying her own written
decision came through as unanswered, and she was asked the same question twice
and gave a different answer the second time.

So before carrying any unstruck line to her, **search its text for `✅`,
"Decided", "Done", "Answered" or a date in her voice.** A line that contains
its own answer is finished whatever its formatting says — and where her two
answers differ, the later one governs, but say so rather than silently
switching: her Nov 23 answer had a consequence attached (unclaimed books
rolling into the Mon 30 hat giveaway, and Monday's Reel rewritten for two
winners) that her Nov 25 answer removes without mentioning.

Three classes of line are never worth reporting:

- **Stories.** They expire in 24 hours, nothing reports back, and an old one
  can be neither verified nor done. Six October Story lines sit unstruck
  forever; report only the current day's.
- **Lines a later decision superseded.** Mon 19's "Edit IMG_0853 in ChatGPT"
  was overtaken that same day when de-branding moved in-house.
- **"Caption to paste" and "How:" lines**, which sit inside the YOU block and
  read like tasks. Filter on the opening words.

**Only strike what actually happened as written.** On 2026-10-12 her own line
"Record the site-report screen recording — PLANNED TRIAL, upload it yourself"
was left unstruck: she recorded it, but the piece had become the event-brief
piece and she uploaded it as a regular Reel, not a trial. Half-done against a
changed brief is hers to judge.

**But a scheduled TikTok counts as done** (her instruction, 2026-10-30: "if
something is scheduled you can consider it done"). That reverses what this file
said from Oct 12 — "scheduled is not posted" — which was this session's rule
rather than hers. When she says she has scheduled a piece, strike the line with
a `✅ scheduled <date>` marker rather than `✅ done`: it crosses the task off,
which is what she asked for, and still records that nothing has been read back.
`docs/TIKTOK-POSTED.md` keeps the row as scheduled for the same reason.

**Question of the day.** Ask it at the start of every session, plus any
earlier ones still unanswered, and write her answer straight into the doc's
career content bank as a new numbered item — hook, the true story, the AI
shortcut — then mark that day's question answered with the date. Claude.ai
reads the answers from this doc, so an answer that stays in chat is lost.

**Take the next item number from the highest one in the bank, never from the
question list.** They do not line up: the bank also holds extras she adds by
hand, such as item 16 on 2026-09-30 ("They were told exactly which entrance.
They still used the wrong one."), which answers no daily question. On
2026-09-30 the bank ran 1-16, so the next item was 17 while only three daily
questions had been answered. As of 2026-10-15 it runs **1–31** (17-19 came from
her 2007 internship paper; 20-22 from her Oct 4 budget answer; 23-24 from her
Oct 4 site-visit answer; 25 from her Oct 7 runny-eggs remark; 26 she added
herself on Oct 7, "Every conference has the dry sandwich lunch"; 27-29 from her
Oct 12 staff-briefing answer; 30 from her Oct 15 senior-stakeholder answer;
31 from her Oct 15 ROI answer), so the next new item is 32.

**Never name an employer, and that includes one she names herself.** On
2026-10-15 her ROI answer opened with a company name and she said in the same
breath not to use it ("dont use the company name"). Item 31 carries the story
with the role described instead — "a corporate role running high-profile client
and broker events" — and a standing NO EMPLOYER note, because the risk is not
her forgetting, it is this session copying her words through to a caption or an
overlay. The same applies to clients: on the same day she named two principals
in conversation, and item 30 records the distinction they illustrate without
either name. **She adds items by
hand, so re-read the bank's highest number from the live doc rather than
trusting this line.**

Write the range with an **en dash**, as the bank does elsewhere ("items 20–22").
The Oct 12 entry went in with an em dash and had to be corrected.

**One answer can be several items.** Her Oct 4 answer to "the most common
reason an event budget goes over" named three distinct causes — no contingency
line, an unpriced rain plan, and year-on-year inflation — and she said so
herself: "could actually lead into 3 pieces of content". Each became its own
numbered item rather than one crowded entry, because the bank is a source of
individual pieces. Mark the question answered with the range (items 20-22).

The same happened again that day: her site-visit answer gave a firewall
question and, filed under "other", hidden venue fees — items 23 and 24. **Her
"other" items are bank material too**, even when they do not answer the
question asked.

**Check which questions are already marked answered before asking.** The Oct 1,
2 and 3 questions were all answered on Sep 30 in one sitting, so on Oct 2 the
next unanswered one was **Sun 4 Oct** — the one she asked to be given on
Sunday. A day whose question is already answered has nothing to ask.

## Everything for a post lives in one Drive folder (reorganised 2026-10-14)

Drive started on 2026-10-01 as a place for finished cuts, so she stops saving
them to a hard drive. **On 2026-10-14 the author reorganised it**: a post's
whole life now sits in one folder — her screen recordings, prompt files and
photos alongside the finished cuts. **The old Screenrecordings folder is empty
and no longer used.**

**Folders go by the date the post goes out, not the date she recorded.** The
Oct 14 recording of the annoyed-email piece lives in `October 15`, because that
is when it posts.

| | |
| --- | --- |
| Parent | `AI for Event Planners — Reels & Screen Recordings`, id `1GFs9qwlVHq6Pdo0LEX0TG5lFN4ipmtax` |
| Month | `October`, id `1gCWHchI1_mvS7eQiQmGDlp6H8P8i59Qg` |
| Nov | `November ` — **note the trailing space in the title** — id `1nENfiitkVU06xQsAuPKINBKTj3RliX--`, **she created it herself** on 2026-10-30 along with `November 1` (`1X_r1inNwS894c7GssykYiVgVs2d0XS-p`), where she dropped the boxes recording. Week one, all made here: `November 2` `1R4sJIJF6iSEW3w3tiz1qZN5bCFEeAsVW`, `3` `15XBdhQwnclMrFUlcP-HvJuN-RuxZKGOx`, `4` `1otzgv_rwUJm1qLwGlnNlnGiPezCi_pOx`, `5` `1iH1FrGOq5cfqHBSY23AUSw_UJ0fJUqV_`, `6` `1CQ3AvEmakzfPRg8NzBBRD9PBt3aagHm1`, `7` `11aJzyj1Bnn_8y5xoAmzx5miKuhMxqj5l`. **Look the month folder up before creating one at the start of a month** — a second `November` was created here half an hour after hers and had to be trashed, because Drive allows duplicate names and `GOOGLEDRIVE_CREATE_FOLDER` will happily make one. `GOOGLEDRIVE_DELETE_FOLDER` does not exist; `mcp__Google_Drive__trash_file` takes a folder id and works |
| Dec | `December`, id `1-5wxcU4RTQyi8OhAJ7qD3UvRoNgTn71w`, made 2026-11-26 after
listing the parent and finding only September, October and `November ` (and an
empty next page, because a one-page listing proves nothing). `December 1` is
`1yLIBHMcwXSWFoPiqzW5E0VDmueYLdtV4`, and it inherits `anyoneWithLink: reader`
— checked with `get_file_permissions`, not assumed, because a folder that does
not inherit it makes the curl route return a sign-in page instead of her file |
| Dec 2 | `December 2` is `136nDPyecsZ8BEYwrO6lETDAlHGjPtNJy`, made 2026-12-01 under `December` after listing the parent twice (page two empty) and finding only `December 1`. It was due Mon 30 and had been missed. It inherits `anyoneWithLink: reader`, checked on the sheet inside it |
| Dec 4 | `December 4` is `1C_EnokpcXb1_NcjCwd5Gc6JJeTyKwcp4`, made 2026-12-01 under `December`; it holds the Fri 4 vendor-arrivals sheet |
| Dec 6 | `December 6` is `1Duf7lN31CGnhRDEVuFyZ1j4f1Jyuzvrh`, made 2026-12-01 under `December`; it holds the Sun 6 site-visit doc |
| Dec 5 | `December 5` is `17jY2lLy0oGqykGEOnih4hx40OzugiCWX`, made 2026-12-03 under `December` (listed first: no other `December 5`); it holds the Sat 5 bed and files |
| Dec 3 | `December 3` is `12SlcvBCcbjVzN5WgcUiXAMdmE7s3Ms77`, made 2026-12-01 under `December`; it holds the Thu 3 demo doc and the two small-luxuries Trial Reels |
| Nov 30 | `November 30` is `1QqBWP_5Jv33nM8b93mgw23QpxeyHJYrZ`, made 2026-11-27 for the hat
footage she films by Sat 28. Searched for it first by parent and title, and
checked `anyoneWithLink: reader` after creating it |
| Days | `October 1`–`19`, `21`, `23`, `25`–`30` exist; create the rest as the schedule reaches them. `October 19` is `1wlB2Pyy8tfd5CqHIzYgWGKTe3FeE6H5-`, made 2026-10-19 with Composio's `GOOGLEDRIVE_CREATE_FOLDER` (`name` and `parent_id` — **not** `folder_name`, which is rejected), and its `parents` was checked against the month id rather than trusted from the reply, which does not include it. `October 17` is `1tqjkG8iGyX6ZMmeBti-oH09Fo1A2rtVR`, made 2026-10-17 with `mcp__Google_Drive__create_file` (mimeType `application/vnd.google-apps.folder`, `parentId` the month) — it inherits the month's link-sharing, so a file dropped in it is readable from here straight away |
| Naming | finished cuts `YYYY-MM-DD-slug-instagram.mp4` and `-tiktok.mp4`; carousel slides `YYYY-MM-DD-slug-instagram-1.jpg` … `-5.jpg` and the same for `-tiktok-`; her own files keep their own names |

**Convert every photo of hers to JPEG, and put the JPEG in the folder** (her
instruction, 2026-10-25: "photo needs to be converted to jpeg always do that").
Her phone saves HEIC, which Instagram cannot take and most things here cannot
open. On Oct 25 the hat photo was converted for the carousel and the JPEG was
never filed, so Drive still held only `prompt-responsibly-hat.HEIC` — while the
guide's own YOU line for that day asked for `prompt-responsibly-hat.jpg`.
**Converting is half the job; the JPEG going back to the day folder is the
other half.**

**A post's files go in the folder for the day the post BELONGS TO** (her
instruction, 2026-10-25: "if this was a post from saturday put it in saturdays
folder"). The Sat 24 industry-truth post was built and published on Sun 25, and
its images went to neither folder until she asked. They belong in `October 24`,
because that is the day whose block carries the piece — not the day it happened
to go out late, and not the day it was built.

**"Finished cuts" means carousel slides too.** On 2026-10-16 the runny eggs
carousel was built, approved and committed, and the Drive upload was skipped
entirely — she had to ask, "i dont see the carosel saved to the files". The
cause was this table reading as a rule about mp4s. It is not: **every finished
file for a post goes to its day folder**, slides included, and a carousel means
ten uploads, both sets. Do it as part of the build, not when asked.

She calls the parent "AI for Event Planners — Reels" in conversation; its real
title carries "& Screen Recordings" on the end. **The id is what matters** —
Drive allows duplicate names, so look a folder up rather than matching a string.

`October 1` is `1I9q3H4T29ZoMeDt72CYik_ck-oqxhDzG` and `October 15` is
`1LTWK7D8rNsRwell3OKUFUPq7K6whUsOY`. `October 31` is
`16UUW2lQ9YnjyZGZyN71zOuUnQfoHJsu2` — **she created it herself** on 2026-10-30
and dropped the expense report recording, the finished xlsx and the receipt
photos into it, then sent the folder link with no other message. So a bare
Drive link from her is a day folder to go and read, not something to ask about.
The rest are not listed here.

**She uploads in duplicate, and it is not an error to flag.** The `October 31`
folder holds the 92,963,548-byte screen recording twice under one name, and
both receipt photos twice. Match on `fileSize` plus title before treating two
entries as two files; the phone's share sheet evidently fires twice.

At the start of each month, create the month folder under the parent and its
day subfolders, and record the month id here.

**Demo files are built when the post is planned, not on the day** (her Oct 14
rule, restated in the November plan). The generators live in
`demo-files/YYYY-MM/` and **every total is recomputed in code and asserted
against the figure the guide states** — a demo whose arithmetic does not hold
ruins the Reel it exists for. `reportlab` is not installed here; `python3 -m
pip install --break-system-packages reportlab` gets it, and `pdftoppm -r 70
-png` renders the pages for a visual check, which is as necessary as checking
a Reel export.

Those files are **invented throughout — no real client, venue or employer** —
which is what makes them safe in a public repo, and they have to be there:
`GOOGLEDRIVE_UPLOAD_FROM_URL` needs a `raw.githubusercontent.com` URL to fetch
from, and a filename with spaces and em dashes must be percent-encoded in the
URL while the `name` argument stays human-readable.

**`GOOGLEDRIVE_LIST_FILES` silently ignores its `query`.** On 2026-10-14 three
different `'<id>' in parents` queries each returned the same 100 files — the
whole of My Drive — which would have supported any conclusion at all. Nothing
in the response says the filter was dropped. **Use
`mcp__Google_Drive__search_files`** instead, which honours `parentId = '<id>'`
and `createdTime > '<RFC3339>'`, and returns `parentId` per file so the answer
can be checked. `GOOGLEDRIVE_FIND_FOLDER` is fine for folders — it does return
`parents`. `GOOGLEDRIVE_GET_FILE_METADATA` does **not** return parents at all.

**`GOOGLEDRIVE_FIND_FILE` ignores its `name` argument the same way** — found
2026-10-31 looking for a photo she had asked for. It returned "No search
criteria provided. Returning all accessible files (showing 100 of potentially
more files)" and 100 unrelated files, and that answer was read as "the file is
not in Drive". It was not a search at all. **A Composio Drive call that says it
is returning everything has not filtered anything**, so read the preamble before
reading the list.

**`mcp__Google_Drive__search_files` uses `title`, not `name`** — `name` is
rejected outright with "Unsupported query field", and a bare phrase is too.
`title = 'Event photos'` and `title contains 'IMG_0853'` both work, so a file
can be found by name from here in one call. Folder scope is `parentId = '<id>'`
and it pages 5-10 files at a time behind `nextPageToken`, so a one-page listing
of a big folder proves nothing.

**Her loose photos live in Drive `Event photos`** (`1koNqzsop2GsuEUVdvC0bHtQuwyusrr6a`),
and that is now her standing instruction — 2026-10-31, "its in the event photos
google drive folder. always check there". It is the second time that folder has
caught this session out: the Oct 16 runny eggs photo, and now the Oct 31 one.
Check it by id before saying any photo of hers is missing or gone.

**So check Drive before telling her something is missing** — rule 6 of the Oct 5
video lessons. On 2026-10-14 she asked "are you sure its not already in the
folder" about footage this session had just asked her to film. It was not
there, but the first listing used to check was the broken one above.

**She does not need to paste a Drive link any more** (settled 2026-10-16, when
she asked outright: "do i stil need to copy and paste the screen recording link
from google drive each tim or are you able to grab it directly"). **She does
not.** She drops the file into the day folder and says so; this session finds
it and downloads it.

Why it works: the `October` month folder carries **`role: reader, type: anyone`**
— "Anyone with the link — Viewer" — and every day folder and every file created
inside inherits it. Verified on Oct 16 against `October`, `October 18` and her
20.6 MB screen recording in it, all three returning the same permission.

- Find it with `mcp__Google_Drive__search_files` and `parentId = '<day folder>'`.
- Download it with
  `curl -L "https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t"`.
  Check the bytes match Drive's `fileSize` and that it is not a sign-in page.
- **`mcp__Google_Drive__download_file_content` caps at 10 MB** and refuses
  anything larger, which is most recordings. The curl route has no such cap —
  20.6 MB came down whole on Oct 16.
- **If a future folder is not shared, the curl route silently returns a Google
  sign-in page instead.** Check `mcp__Google_Drive__get_file_permissions` for
  `type: anyone` before concluding a file is missing or broken, and ask her to
  share it rather than guessing.

**Use `GOOGLEDRIVE_UPLOAD_FROM_URL`** (Composio, account
`googledrive_hasty-charer`) with the cut's `raw.githubusercontent.com` URL —
the same one Meta fetches from. Drive pulls it server-side, so no bytes pass
through the session. Push to the repo first, or the URL will not resolve.

**A changed file can upload STALE.** On 2026-11-11 a rebuilt .xlsx was
re-uploaded from its `main` raw URL: `curl` here returned the new 178,241
bytes and Drive's server-side fetch stored the old 178,557, from a CDN edge
still holding the previous blob. Nothing in the response says so. **Re-upload
a changed file from a commit-pinned URL** —
`raw.githubusercontent.com/<owner>/<repo>/<sha>/<path>`, with `git rev-parse
HEAD` for the sha — which is immutable and cannot be stale, and check the
returned `size` against the local file every time.

**Its field names are `source_url`, `name` and `parent_folder_id`** — not
`file_url`, and not `parent_id`. On 2026-10-04 `parent_id` was passed and
**silently ignored**: the call reported success and the file landed in the root
of My Drive instead of the day folder. A wrong `source_url`/`name` fails loudly;
a wrong parent does not. **Check `parents` in the response against the folder id
you asked for**, not just `size`. The stray copy was trashed and the file
re-uploaded.

**Moving a file between Drive folders IS possible — use Composio's
`GOOGLEDRIVE_MOVE_FILE`** (`file_id` plus `add_parents`; it removes the current
parent for you). The native connector cannot:
`mcp__Google_Drive__update_file` takes no `addParents`/`removeParents` and is
rejected with "Unknown name", which is what this file wrongly generalised into
"this session cannot move a file" after the 2026-10-16 runny eggs photo landed
in `Event photos`. One connector's gap is not the account's.

**`mcp__Google_Drive__create_file` takes `title`, not `name`** — `name` comes
back as "Unknown name: name". With `mimeType: application/vnd.google-apps.spreadsheet`
and `parentId` it creates a Google Sheet directly in the right folder, which is
how the Nov 4 budget was made; `mcp__Google_Sheets__update_values` then fills
it, and that one takes no `valueInputOption` either — a formula string in the
values is evaluated anyway.

**Do not use the inline-upload route for video.** Both the native Drive
connector's `create_file` and Composio's `GOOGLEDRIVE_UPLOAD_FILE` take the
bytes inside the call: base64 adds a third, so a 6.8 MB cut becomes 9.1 M
characters, and `GOOGLEDRIVE_UPLOAD_FILE` caps at 5 MB anyway. Every finished
cut so far is larger than that.

Verify by comparing the returned `size` to the local file. Started 2026-10-01
with the vendor quotes pair, both exact.

## Render rules

- **1080x1920, ratio exactly 0.5625.** Verify with ffprobe before calling an
  export finished; never leave raw screen-recording dimensions.
- **Check `stream_side_data=rotation` before planning any crop on a phone
  clip.** On 2026-10-07 both of her conference clips reported 1920x1080 and read
  as landscape, which would have meant a 608-wide centre slice upscaled 1.78x.
  They carry `rotation=-90` and decode as 1080x1920 — already the output frame.
  `-show_entries stream=width,height` alone is misleading for anything shot on a
  phone.
- **Compute the crop from the source, don't reuse numbers.** Height =
  width / 0.5625, and set the y-offset so the status bar and the red
  recording dot fall off the top while the ChatGPT input bar stays at the
  bottom, where the platform UI covers it anyway. A y-offset of 0 leaves
  the recording dot in frame. For the usual 1206x2622 iPhone capture that
  is **`crop=1206:2144:0:478`** — 478 off the top, nothing off the bottom.
  Those numbers hold only for a 1206-wide source; a different device
  silently breaks them, so recompute when the capture size changes. The
  guide's duplicate `:0:0` rule was deleted on 2026-09-21, so this is now
  the only crop rule — but it is still compute-from-source, not a fixed
  string to paste blindly.
- 30 fps out, H.264 high, CRF 19, `+faststart`, AAC 192k at 48 kHz.
- **Voiceover to -14 LUFS.** Measure the source with a loudnorm first pass
  and feed the measured values back in, rather than a single dynamic pass.
- The screen recordings carry a silent audio track. The voiceover is the
  only audio.
- **THE VOICE IS ERYN, NOT VANESSA — her change, 2026-10-25, effective
  immediately.** "Eryn - Hyper Real, Conversation, Natural, Authentic",
  voice id **`kdnRe2koJdOK4Ovxn2DI`**, model **`eleven_v4`**, default
  settings, speed 1.0. Her samples are in Drive under
  `Event planners AI > Voice tests` (`1-Eryn.mp3`). She says the guide is
  updated everywhere, so **Vanessa (`8DzKSPdgEQPaK5vKG0Rs`) is retired** and
  appears below only as the history of what already shipped.

  Verified here on 2026-10-25: both the voice id and `eleven_v4` are live in
  this workspace, and the first Eryn generation came back clean. `eleven_v4`'s
  schema exposes no `speed` parameter at all, so speed 1.0 is simply the
  default and nothing needs passing.

  **Every cut already published keeps Vanessa** — the same rule as captions.
  Nothing is re-rendered to swap the voice.

  **A REBUILD KEEPS THE VOICE OF THE PIECE IT REBUILDS** (her decision,
  2026-10-26: "make the whole thing vanessa its too noticable"). A rebuild
  replaces only the opening line, so an Eryn opening over a Vanessa body switches
  voice three seconds in, and she could hear it immediately. The Tue 27 ROI
  rebuild went out in Vanessa throughout.

  So the rule is **one voice per piece, and the piece decides which**: Eryn for
  anything built fresh, the original's voice for a rebuild of a Vanessa-era cut.
  Her Oct 25 message named the ROI rebuild as an Eryn piece, which is what
  prompted building both — that instruction was written before the clash was
  visible, and this supersedes it for rebuilds only.

  **Render both when the question is live**, as on Oct 26: two cuts differing in
  nothing but the opening voice let her settle it in one word instead of a
  round trip.

- **`elevenlabsusercontent.com` IS BLOCKED BY THIS SESSION'S EGRESS** (found
  2026-11-03, `connect_rejected`, "gateway answered 403 to CONNECT"). The
  generation succeeds and returns a `content_url`; curling it here does not.
  **Route it through Drive**, the same trick as the Instagram CDN: Composio's
  `GOOGLEDRIVE_UPLOAD_FROM_URL` fetches the mp3 server-side into a day folder,
  and `drive.usercontent.google.com` is allowed, so it comes down from there.
  The content URL carries an `Expires` stamp about two hours out, so do it in
  the same sitting.
- **Getting to -14 LUFS takes about +12 dB, not the measured difference.**
  Eryn comes out of `eleven_v4` around **-22.8 LUFS with peaks at -0.9 dBTP** —
  a crest factor of 22 dB, so the limiter eats most of a naive gain. On
  2026-11-03 the arithmetic gain of +8.8 dB landed at -15.7 after
  `alimiter=limit=0.841:level=0`, and it took **+12.3 dB** to measure -13.95.
  Sweep the gain and measure rather than computing it once; three renders
  settle it.
- **Generate both voiceovers here — standing instruction from 2026-09-24.**
  The author used to record the Instagram one herself and leave the TikTok
  one to this session; she asked for both to be generated from now on. Neither
  script depends on the footage, so both can be made as soon as the day's
  script is settled, before the recording exists.
- **Check the day's script length before generating.** The guide's per-day
  scripts have twice run short for a 40-50s day — 66 words on Sep 24 and 64
  on Sep 26, about 25s, which would leave ~20s of silence. Extend a short
  script by narrating what the output actually shows, as the Sep 24 rewrite
  did.

  **Eryn's rate: she was right, and the same two scripts in both voices prove
  it.** She said Eryn is "a little faster than Vanessa (about 3 words a
  second)". Measured on the deposit tracker's two scripts, generated in both
  voices from identical text:

  | Script | Vanessa | Eryn |
  | --- | --- | --- |
  | 84 words | 28.79s (2.92 w/s) | **26.24s (3.20 w/s)** |
  | 88 words | 30.12s (2.92 w/s) | **28.48s (3.09 w/s)** |

  So **about 3.1 w/s for Eryn on a real-length script**, against Vanessa's 2.92
  — roughly 5-9% faster, exactly "a little".

  **An earlier note in this file said her figure was wrong. It was not; the
  measurement was.** That reading came from a single 19-word clip that ran
  7.28s, or 2.61 w/s, and was written up as evidence against 3 w/s. It is not:
  a short clip carries proportionally more lead-in and tail silence, so its
  words-per-second always reads low. The clip was fine and the inference was
  bad — **never characterise a voice from one short generation.**

  Planning figures: **~3.1 w/s over about 20s, ~2.6 w/s under about 10s.** Both
  are starting guesses. The rule that actually decides anything is unchanged:
  generate, `ffprobe` the file, and compare it to the slot before building
  around it.

## Video lessons from Oct 5 (the guide's own, apply to every video)

Added to the guide on 2026-10-05 as six standing rules. They replace several
things below rather than sitting alongside them, so read this block first.

1. **Every video needs sound that tells the story** — an ElevenLabs voiceover
   (**Eryn** from 2026-10-25, default settings; the guide still says Vanessa in
   places she has not reached yet, and the voice change is the newer
   instruction), or, for an overlay-led piece, overlays that
   carry the whole story alone. **This ends the silent quick piece.** The Oct 6
   cancellation piece was built silent to the old spec and she said it "made no
   sense without sound"; the guide was rewritten the same day.
2. **Tell it in order: the prompt first as the setup** (what she asked, zoomed
   on the question), then the key lines of the answer, then the biggest
   takeaway as a big overlay at the end. **Never cut the prompt — "a video
   without the original prompt makes no sense" (Sahiba, Oct 5).**
   **This file had this rule backwards from Oct 5 to Oct 10**, recorded as
   "open on the biggest takeaway, not on the prompt", which is its opposite.
   Re-read from the live guide on 2026-10-10 and corrected. Nothing was
   mis-built on it — the Oct 6 rebuild opened on the prompt because her brief
   said so, and the Oct 7 piece had no prompt to show — but it would have
   wrecked the next quick piece. **Read rule 2 from the guide, not from
   memory.**
3. **Zoom: every highlighted line fills about 85% of the width, in the middle of
   the frame. Freeze frames, never scrolling footage.**
4. **Safe zones for TikTok and Reels: nothing important in the top 12%, the
   bottom 25%, or the right 15%**, where the app's tabs, caption and buttons sit.
5. **Clean every screen recording**: crop off the phone status bar (time, red
   recording dot) and the app's input bar, and cut any ad that appears in the
   answer.
6. **Check before assuming.** Look at the calendar, the live accounts or Drive
   before saying something is undone, open or still to post.

   **Rule 6 covers asking her for things, not just reporting on them** (her
   instruction, 2026-10-19: "You should always look first before asking me").
   On Mon 19 Oct she was asked to edit `IMG_0853` and replied "I don't have
   that photo. What are you talking about" — the filename had been copied
   out of the guide without looking it up. It was in her Drive the whole
   time, in `Event photos`, and one `GOOGLEDRIVE_FIND_FILE` call found it.
   Worse, the next message asked *her* to open it and say whether it was the
   right shot, which is the same failure twice.

   So before handing her any task that names a file: **find the file, open
   it, and look at it.** Only then say what is needed, and say it in terms
   of what is actually in frame. A filename from the guide is a pointer, not
   a thing she will recognise.

   **And where the task can be done here, do it rather than hand it over**
   (her instruction, 2026-10-19: "You can do it on your own"). The same day,
   told the photo needed its branding removed, she was asked whether she
   wanted to do it in ChatGPT — she did not. **De-branding her photos runs
   from here**, with ElevenLabs `creative_edit_image` (`gpt-image-2.5-sunburst`
   for a reference-driven edit): create a flow, `creative_create_asset_upload`
   → PUT the bytes → `creative_finalize_asset_upload` with the `flow_id`, then
   edit with that node as `connect_from`. Pick the best of the four variations
   here rather than making her choose.

   The guide's YOU lines assign work on the assumption this session cannot do
   it. Where that assumption is now wrong, **take the task**, and tell her what
   was done rather than what is needed from her.

   **Build without being asked, especially when she is away** (her
   instruction, 2026-10-19: "You can do it on your own"; sharpened 2026-10-21:
   **"you need to be doing things i cant when im away"**). On Wed 21 she was
   travelling; Pinterest ran on its scheduled task and the day's Instagram
   carousel was never built at all, because nothing in the conversation
   prompted it. That is the failure she is describing. **Her absence is when
   the building should happen, not when it stops** — read the day's block,
   build what it specifies, and have it ready and shown by the time she
   surfaces.

   Posting is still hers to approve. Building, editing, de-branding, writing
   captions, filing to Drive and committing are not.

   **This does not touch the posting rule.** Nothing is published without her
   explicit go-ahead, ever, whatever else this session does on its own.

Two honest notes on applying these, from the build they came out of:

- **85% of the width is often a reduction, not a magnification.** When the
  answer text runs nearly the full width of the capture — which it usually does
  — those lines already occupy about 96% of the frame, and no crop can enlarge
  them without clipping words. What makes a line read as zoomed is **isolating**
  it: lift the passage onto its own panel and throw the rest of the frame out of
  focus hard. At a light blur the same sentence stays legible behind the panel
  and the frame looks like two copies of itself.
- **Rule 2 makes the opening-shot check matter more, not less.** The cut opens
  on the prompt, so the recording still has to show it. A recording that starts
  after the send tap is still a problem, and the sent prompt bubble is usually
  the better frame to open on anyway — it holds the whole prompt, where the
  input box holds only the first few lines.

## Frame every video with what it helps a planner do (her instruction, 2026-12-01)

> "We should be framing all videos moving forward with what this will help XYZ
> planner do."

Said on the Wed 2 ROI redo, after she heard a voiceover that opened on the
numbers ("A hundred and sixty-eight guests came...") and then a second one that
opened on the ask ("I asked ChatGPT: met or not met?") — both told her what the
AI did and neither said who it was for. Her first note the same hour: "it's not
getting to the point of what you're asking it to do."

So **the voiceover's FIRST sentence names the planner and the job**: "Reporting
results to a client?", "Seating a 120-person party?", "Chasing a vendor's late
deposit?" — the situation a planner is in, then what the AI does for it, then the
result. The same goes for the caption's first two lines and the TikTok hook. The
guide's overlay lines (which open on a number or a moment) stay as written; the
framing goes in the spoken line and the caption, not over the top of them.

**Sharpened Wed 2 Dec: say what it will help them DO, specifically, because
that is what gets saves** (her words on the Thu 3 venue-check Reel: "opening with
what the video is going to help them do specifically so we get more saves").
"Walking into a venue for load-in?" names a situation and was not enough; the
opening sentence has to be the benefit: "Here's how to catch what the BEO missed
before load-in." Close the voiceover with "Save this for your next ..." and put
the same benefit in the caption's second paragraph.

**The words ON SCREEN do the same job, not just the voice** (her note on the
same Reel, later on Wed 2 Dec: "the words on the screen should pull them into
what they are about to see"). This reverses the sentence further up that leaves
the guide's overlay lines as written: where the guide's hook is a number or a
moment, the on-screen hook becomes the benefit ("How to catch what the BEO
missed before load-in.") and the guide's line moves to the caption's second
line. The first two seconds of text and the first sentence of voice say the
same promise.

**And say "audio visual", never "AV", in a voiceover** (same day: "the voice over
is saying a/v weird"). Written out in captions and overlays it reads fine; the
voice mangles it.

Applies to **every Reel and caption from Tue 1 Dec onward**, TikTok and
Instagram alike, and to the list posts and planner-feelings images only as far as
a caption line can carry it. It does not retire the 6-second payoff ceiling: the
framing is a question of a few words, not a preamble.

## Make the on-screen ChatGPT panels a little larger (her instruction, 2026-12-09)

> "next time make the dialoge boxes slightly larger but make sure theres enough room to read the captions still"

On THE AI FIX Reels (`reels/2026-12-08-ai-fix-1`, `reels/2026-12-10-ai-fix-2`), the panel that shows the ChatGPT screen (the prompt, the email) is "the dialogue box". From AI Fix #3 on, build it **slightly larger** (about 10%): in `make_reel.py` raise the panel area (`TOP`/`BOT`, currently 250 and 1200) to roughly 235 and 1235 and let the panel scale up with it. **The word-by-word caption pill starts at y=1251 and must stay fully clear**: keep at least 30px between the bottom of the panel and the top of the pill, and still keep everything out of the right 15% (x>918). Check the exported frames for both the panel screens and the caption overlap, not just the preview.

## Keep Story link text short (her instruction, 2026-12-04)

> "make the link text shorter next time it dosnt let you go to two lines"

Instagram's link sticker text will not wrap onto a second line. On Fri 4 Dec the
guide's Story text ("Just got engaged? Fifty quiet pages for the loudest season
of your life.") did not fit, and she had to shorten it herself. So when writing
any Story line or link-sticker label, keep it to **one short line (about five
words)** — "Just got engaged?" — and put the rest in the Story's own text overlay,
not the sticker.

## No two TikToks in the same hour (her instruction, 2026-12-04)

> "why do we have two tik toks going out on the same time on sunday"

On Fri 4 Dec both Sunday hand-overs (the site-visit Reel and the cheat sheet photo
post) went to her as "about 9am", because the cheat sheet had no TikTok time in
the guide and the earlier hand-over's wording was copied. Before sending any TikTok
file, **write down every TikTok already scheduled for that date** and give the new
one a different slot. Defaults: Reel's cut about 9am; a photo post that mirrors a
12:30pm Instagram post at 12:30pm; anything else that day about 3pm. A day with
three (Sunday: Reel, cheat sheet, hook-test winner) gets 9am, 12:30pm and 3pm.
The guide's Sun 6 and the cheat-sheet lines carry this now.

## Timing rules

- **Everything is 15-20s from Oct 1.** The October plan sets one target for
  every piece. A day's brief still overrides it, but no piece is long by
  default any more.
- **The length test is over — it measured nothing.** It ran Sep 23-30 on
  named days (short: 23, 25, 29; long: 24, 26, 30) and the October plan
  dropped it: short days averaged 25 views and long days 23, but both sat
  inside a decline that halved reach mid-test, so the comparison is
  worthless. At three Instagram posts a week it would be three against
  three, which is not enough either. Recorded so it is not re-run in the
  belief it was never tried.
- **The 6-second payoff ceiling was never part of the length test** and is
  unaffected by dropping it. It applies to every piece at every duration.
- **Time to payoff must stay under 6 seconds** — everything before the
  reveal, combined. This is a hard ceiling from real watch-time data and is
  the rule most often missed. The Sep 12 reel shipped at 6.5s and broke it.
- The generating section needs a **visible beat of 2.5-3s minimum**, sped
  to 2-3x, about 4 seconds. **This is what gets sacrificed first when the
  setup is crowded, and it shows.** On Sep 29 a four-beat setup - prompt,
  lawn plan, empty hall, generating - left each beat about a second under
  the 6-second ceiling, and the author said the piece "flips to the rain
  plan floorplan way too fast". The fix is to drop a setup beat, not to
  shave the generating one: three beats at a readable speed beat four
  flashing past. Check what the reveal itself already says before keeping a
  setup shot - that day's diagram was captioned with the indoor dimensions,
  so the empty-hall shot was redundant.
- If the real generating phase runs much longer than that and is visually
  static, take a **representative slice** rather than compressing the whole
  thing, and say so in the reply.
- Hold the reveal at normal speed so it is readable. A freeze on the final
  frame is fine; a long silent tail is not, so prefer the lower end of the
  duration range when the voiceover is short.

## Structure and overlays

- **Two separate cuts every time**, never one file posted twice. Instagram
  takes the narrative hook; TikTok takes a genuinely different command-style
  hook ("Stop doing X") and slightly different pacing.
- **Build the TikTok cut first.** Round 6 briefs say so outright: TikTok is
  the primary discovery platform now, so its cut is not a derivative of the
  Instagram one.
- Footage in motion from frame one. **Never open on a static title card.**
- Only two text overlays: the hook at 0:00-0:02 and the end card. **No
  rolling mid-video captions** — transcription-synced captions were tested
  and made retention worse.
- **Round 6 (Sep 23-30) dropped the end card**: every brief in it said "end on
  the output itself, not an end card asking for a comment". The October
  plan's six Instagram briefs continue this — each specifies a hook overlay
  at 0:00-0:02 and nothing else. The two-overlay rule is the written default;
  in practice every current brief overrides it down to one.
- **The quick-piece format was rewritten on 2026-10-05** and is no longer
  silent. It is **15-20s**: open on the prompt as the setup (0:00-0:04, zoomed
  on the question, with an overlay saying what was asked), then 2-3 key lines
  of the answer as zoomed, highlighted freeze frames, then the biggest takeaway
  as a big overlay at the end. A **30-40 word voiceover this session writes
  from the takeaway**, shown to her with the edit. No scrolling, no end card.
  The caption's first line states the takeaway, then the full prompt as typed,
  then four hashtags, no CTA. **A quick piece gets one cut, not two** — but
  that cut is no longer TikTok-only. Under the Oct 12 daily rule every TikTok
  also goes to Instagram, and on 2026-10-15 the annoyed-email quick piece was
  scheduled as the evening's **second Instagram post**, the same file and the
  same caption, hashtags included, posted from here to Instagram and Facebook
  after the day's main piece. So: one cut, three platforms, TikTok by her hand
  and the other two from here.
- **Never post both cuts to the same platform** — near-identical posts
  split engagement.
- Hooks must name a concrete scenario, number or timeframe immediately.
  Abstract superlatives and vague teases both measured badly.
- Prefer broader "event" framing in the opening hook line even when the
  demo content is sector-specific ("a $85,000 event just wrapped", not "a
  $85,000 corporate summit"). Say "event planner", not "wedding planner",
  in general self-identification. Neither overrides genuinely
  wedding-specific content, hashtags or research scope.
- **Transformation is a hypothesis, not the house format** (downgraded by the
  October plan, 2026-09-28). A messy real input visibly becoming a structured
  output on screen. It was written in on 2026-09-20 off three posts — 83, 110
  and 155 reach — and every transformation piece since has gone 28, 19, 16,
  13, 8. The pattern did not hold. Keep making them, because they are good
  pieces, but **stop treating the format as the explanation for anything**,
  and do not enforce a quota of them.
- **The build-story format is the one being tested now.** The best Instagram
  post of the week by a distance was the coloring book build story — 90 views,
  79 reach, against a weekly average of 29. Not a demo: a personal, honest
  account of making something, including what went wrong. The AI-makes-mistakes
  piece is what tests whether it repeats; it **moved from Wed 7 to Fri 9** and
  Headcount moved to the following week.
- **"B-roll of real work" means the artefact the piece is about.** The Oct 7
  build used her conference footage — an empty ballroom, a corridor, a drinks
  table — and she rejected it: "No this isn't good content." The execution was
  fine; the footage was generic, and a build story is personal by definition.
  When a piece is about a seating chart, a floor plan or a budget, the footage
  has to show **that artefact**. Check what the voiceover is about before
  accepting whatever footage is to hand, and say so rather than building it.
- **No more than two wedding-specific pieces in any seven.** The account is
  "event planner", and Round 5 drifted to four weddings in a row.
- Use only the author's uploaded footage. No stock, no generated visuals.
  Their own output files (a floor plan PNG, say) are fine when they send one.
  **An AI edit of her own photo is not a generated visual** — the guide itself
  specs those edits (the Event Photo Shortlist carries an EDIT line per file),
  and from 2026-10-19 they run from here rather than from her. The rule bars
  substituting invented imagery for her real work; it does not bar removing a
  logo from a photograph she took.
- **Branding: look at the whole frame, not just the obvious piece.** On
  2026-10-19 the shortlist's edit line for `IMG_0853` covered only "the wall of
  portraits and all lettering", and the frame also carried a client-branded
  runner down the front of the check-in table and a named room sign above the
  door. The client's name is as barred as the employer's, so an edit line out
  of the shortlist is a starting point to be checked against the actual
  picture, never a complete spec.
- **Her raw footage never goes into this repo. The repo is public** — the
  `raw.githubusercontent.com` URLs Meta and Pinterest fetch from only work
  because it is — so committing source media publishes attendees' faces, a
  named venue and any third-party branding in frame. Only finished cuts belong
  here. `.gitignore` carries the rule as of 2026-10-07, after a commit of her
  conference b-roll was correctly blocked as an out-of-place publication; it had
  been staged purely to give Drive a URL to fetch from, which is not a good
  enough reason.
- **So raw source cannot be filed to Drive from here.** The upload-from-URL
  route needs a public URL, and the inline routes are base64 — a 1.5 MB photo
  becomes 2 MB of characters and `GOOGLEDRIVE_UPLOAD_FILE` caps at 5 MB and
  wants an `s3key` rather than a path. **Finished cuts still upload normally**,
  because those are committed. Anything else she wants archived in Drive, she
  adds from her phone.

## The brand palette is LAVENDER AND DEEP PURPLE, not cream and maroon

She caught this on 2026-10-25: "i thought we went back to purple". She was
right, and it had been wrong for weeks.

The guide's **Carousel image production standard** is explicit:

> Build natively at 1080×1350 using code, not Canva/cropped references. Brand
> system on every slide: lavender background #CECBF6, deep purple text #3C3489,
> Poppins (Bold for headlines, Medium/Light for body), EP✦ wordmark, numbered
> badge, bottom bar with handle and logo. **Never another colour scheme.**

The same palette is set again for industry-truth posts. When a day's brief says
"daily carousel (rule at the top), brand look", *that* is the brand look.

**What went wrong:** every carousel built in this session used a cream
(`#F5F1E8`) and maroon (`#7A2A36`) palette with DejaVu Serif — Oct 18 runny
eggs, Oct 21 wrong entrance, Oct 22 setup times, Oct 25 prompt responsibly, all
published. Each generator copied the one before it and described the result as
"the house style", and **this file never carried the palette at all**, so there
was nothing to check the copy against. The guide said it the whole time.

- **Poppins is not installed here.** Fetch the weights from Google Fonts
  (`fonts.googleapis.com/css2?family=Poppins:wght@400;600;700` then the
  `fonts.gstatic.com` .ttf URLs it returns) and commit them under the piece's
  `build/fonts/`. SIL Open Font License.
- **Poppins has no glyph at U+2726**, so a literal "EP✦" renders a tofu box.
  Draw the star as a polygon beside the "EP".
- A published carousel's images cannot be swapped. Taking one down and
  reposting is hers to decide, never a silent fix.

**Her decision, 2026-10-25: "keep it up, lavendar moving forward".** The four
cream carousels stay live — nothing is taken down or reposted — and everything
from the Oct 24 industry-truth post onwards is in the real palette. So the grid
carries a visible seam, and that is deliberate rather than an oversight to
correct later.

## Posting

**Cadence from Oct 1 (October plan, written 2026-09-28).** Daily Instagram
posting is over.

| | Frequency | Days |
| --- | --- | --- |
| Instagram | **3 a week** | Mon, Wed, Fri — plus Thu Oct 1 to start |

**The guide's day-by-day table governs, not the Mon/Wed/Fri shorthand.** Week
one is Thu 1, Sat 3, Mon 5, Wed 7 — so **Fri 2 Oct has no Instagram Reel at
all**, and Sat 3 is an extra single photo (the Future of AI pinned post), which
the guide says is placed on a Saturday precisely so it does not take a
Mon/Wed/Fri slot. Read the day's row before assuming a weekday is a posting
day.
| TikTok | daily | every day |
| Facebook | whatever this session posts | automatic |
| Pinterest | 2 pins a day | from Fri Oct 2 |

Why: Instagram reach fell every day of the week to Sep 28 — 79, 38, 28, 19,
16, 13, 8, averaging 29 against 53 the week before. Five weeks of daily
posting with almost no engagement is the likeliest cause. TikTok over the
same week averaged 77 views and grew 62 to 73 followers against Instagram's
281 to 284: twice the reach and three times the growth on a quarter of the
base.

**DECIDED 2026-10-12: back to daily. The test failed.** Deduplicated weekly
viewers went **203 (7 posts) to 64 (3 posts)** — down 68% against a post count
down 57%, and per-post reach fell too, 29.0 to 21.3. Called two days early
because the second week carried zero feed posts and could not change it.

The mechanism, which is the part worth keeping: the baseline week's seven posts
summed to 201 and its deduplicated weekly figure was 203 — **the same number**,
so their audiences barely overlapped. Reach on this account is **additive in
posts**. Posting less can only concentrate an audience that is doubling up, and
this one never was.

It does not follow that daily was working: reach fell 79 to 8 across the
baseline week itself. Volume and per-post decline are two separate problems and
this test only measured the first. **Full write-up in
[`docs/OCT-CADENCE-TEST.md`](docs/OCT-CADENCE-TEST.md).** She is updating the
guide's cadence section; re-read it before planning a week.

**The decision rule is pre-registered in
[`docs/OCT-CADENCE-TEST.md`](docs/OCT-CADENCE-TEST.md)** — written 2026-09-30,
before any data existed, because the plan says "if reach has not improved"
without saying improved against what, and the two candidate baselines (201 and
371) are not equivalent tests. Read that file on Oct 14 rather than
re-deciding what counts as a pass. Two things it fixes that are easy to get
wrong: the baseline is **201**, and the metric is Instagram's **deduplicated
weekly accounts reached**, never the sum of per-post reach.

Honest caveat worth repeating rather than burying: reach was already sliding
before the change, so a recovery cannot be cleanly attributed to posting less.

**POSTING TIME, REWRITTEN AGAIN FOR NOVEMBER (her plan, approved 2026-10-31).
This replaces the Oct 25 split below.**

> **Every Instagram post goes out at 6:30pm Eastern — Reels, carousels and
> image posts alike. One Instagram post a day.** In October the morning
> carousels reached 12–31 and the 6:30pm Reels 190–250, so the morning slot is
> gone. Reels Mon, Tue, Thu, Fri; carousel or Reel Wed and Sun; the
> planner-life image Sat. Every Instagram post also goes to Facebook. TikTok
> gets everything, plus the back catalogue.

So there is no 6-hour two-post gap left to satisfy: there is only one post a
day. **6:30pm Eastern is 23:30 UTC from Sun 1 Nov**, when Eastern becomes EST.

**EVERYTHING GOES TO BOTH PLATFORMS — her instruction, 2026-11-07: "Rewrite the
plan so that it goes to TikTok as well. Everything should go to both
platforms."** The gap was the planner-feelings second posts: the Nov 4 rule
specified them as Instagram and Facebook only, so the Fri 6 one went nowhere
near TikTok until she posted it herself the next day and said so. There is now
no post type that is one-platform. A piece built here produces an Instagram
post from this session and a file plus caption handed to her for TikTok, image
posts included.

The guide is updated in both places it mattered: the second-posts rule in the
November plan, and the per-day line that reads "CC builds and posts to
Instagram and Facebook", which now also says to send her the image and caption
for TikTok.

**TIKTOK IS MORNINGS FROM MON 9 NOV — her decision at the Sun 8 recap,
"Mornings and no to the ad".** About 9am Eastern, every day, for the rest of
November.

What it changes in practice: **the TikTok now goes up before that day's
Instagram post**, so every cut has to exist and be approved the evening
before. A 9am reminder is never the first time a file gets built.

The honest state of the evidence, for the record rather than for her: the test
did not run as designed. Three of the six slots went up in the other arm, so it
was four mornings (216, 165, 189, 312 — mean 221) against two evenings (173,
130 — mean 152), and the two evening posts were the oldest of the six and still
the lowest two. Mornings are ahead on a weak, scrambled signal, which she chose
to act on. **The cause of the scrambling is worth more than the result**: the
slots live in the guide and this repo, not in her TikTok scheduler, so they get
matched from memory at the moment she uploads.

**And the ad test is dead — "no to the ad".** Not run, not to be re-proposed
off the same numbers. `products/vendor-payment-system/README.md` keeps why the
original $10/day shape was impossible (TikTok's USD floor is $20/day or $140
for seven days) so nobody rebuilds the case from scratch.

*The week-1 test, as it was set up (her instruction, 2026-10-31):* she posts
TikTok by hand, so each slot was a one-shot task firing into this session that
sent her the file with the caption pasted into the message:

| Slot | Days | UTC | Task |
| --- | --- | --- | --- |
| 6:30pm Eastern | Mon 2, Thu 5, Fri 6 | 23:30 | `trig_011zGHXimFN9CQkEYZK88SqD`, `trig_011wQRgx9XUT5rbygLznb5vi`, `trig_01TC4A4CUA3MNoMfWYwjhzAw` |
| 9am Eastern | Tue 3, Wed 4, Sat 7 | 14:00 | `trig_0188cLh7RMoxYubPLaVQYfmU`, `trig_01Haqj4rMYfgDYxhZLvuPFZW`, `trig_01J2dT2bNVTT3AYFNYBWpL11` |

**A morning slot means the cut has to exist and be approved the night before**,
because that TikTok goes up *before* the same day's Instagram post. A 9am
reminder is never the first time the file gets built — her words: "for the
morning ones, have the cut ready the night before."

Honest caveat for the recap, not for her reply: **time and format are
entangled again.** The three morning slots are a Reel, a carousel and an image;
so are the evening three, but not in the same order. Three against three is
also too few to separate from noise. Report the six numbers, say what they do
and do not show, and let her decide.

---

*The Oct 25 rule, kept because the reasoning behind the evening slot still
holds:*

**POSTING TIME, REWRITTEN BY HER ON 2026-10-25. This replaced the 9am rule.**
It is a new rule at the top of the guide, so it governs:

> Posting-time rule (Oct 25): Instagram Reels post at 6:30pm. Carousels and
> image posts go out in the morning (about 9am) and go to TikTok the same
> morning. Two Instagram posts on the same day are at least 6 hours apart,
> never back to back. Before posting to TikTok, check the last 10 videos so
> nothing goes up twice. Based on Oct 1–25: evening posts averaged 134 reach,
> daytime posts 29.

So: **format decides the time, not whether it is the day's first post.** A Reel
is an evening post even when it is the only thing that day — which is the exact
opposite of the rule this file carried from Oct 16 to Oct 25 ("a day with one
Instagram post is a morning post, full stop"). That one came from her Oct 16
message and is now superseded by her own numbers.

**The 6-hour gap is a hard constraint on a two-post day.** A 9am carousel and a
6:30pm Reel is 9.5 hours, so the ordinary shape is fine; what it bars is
stacking two posts in the same part of the day.

**Check the last 10 TikTok videos before every TikTok post.** Her reason is a
real duplicate: the Oct 12 consultation-notes video went up a second time on
Oct 17. The check belongs in the handover too — the file goes to her, so the
check has to happen before it is sent, not after it is posted.

**What this does and does not settle.** 134 against 29 is a 4.6x gap, far
outside anything this account could resolve from a two-arm test, so the
decision is sound and the morning-vs-evening test stays closed — it is answered,
not reopened. The honest caveat, which belongs in the record rather than in a
reply to her: **time and format are entangled in that comparison.** Nearly every
evening post in Oct 1–25 was a Reel and nearly every daytime post was a carousel
or a single image, so the 4.6x could be the slot, the format, or both. Nothing
to act on — her rule assigns Reels to the evening either way — but do not quote
134-vs-29 as proof that the *hour* is what moved it.

The older material is still worth keeping: morning was the **only** thing the
published research agreed on for a B2B audience, and 9-11am is where 61% of the
account's first 56 posts went. The studies contradict each other on nearly
everything else — [`docs/POSTING-TIMES.md`](docs/POSTING-TIMES.md) — and the
unrun test's pre-registration is in
[`docs/POSTING-TIME-TEST.md`](docs/POSTING-TIME-TEST.md). Read those for
context, not for the current rule.

**Facebook cannot be measured at all.** It deprecated reach and impressions
in its API in November 2025, it has 7 followers, and every reaction on every
post is the author's own. Keep posting there because it costs nothing —
but **do not report on it** and do not spend manual time on it.

**Who posts what — the author restated this on 2026-09-24 and it has had to
be said more than once, so read it before assuming a piece is yours:**

| Goes out as | Who posts it |
| --- | --- |
| **Anything to TikTok** — the day's cut, the back catalogue, anything a brief calls a "repost to TikTok" | **The author.** Build the file, hand it over with its caption, never upload it. |
| **Anything that is a Trial Reel** | **The author.** Edited in the Claude.ai chat, uploaded with the in-app toggle. |
| Instagram feed Reels and Facebook | This session, after explicit approval. |
| An Instagram **repost** on a trial day | This session in principle — but ask first. Sep 27's was cancelled outright. |

The wording in a brief does not change this: what matters is the platform
and whether it is a trial, not how the line is phrased. **The author is
re-editing the guide as of 2026-09-24 because its Round 6 blocks are
confusing on exactly this point** — two reposts filed under one day, trial
and non-trial posts described in adjacent paragraphs. Until the new guide
lands, treat anything ambiguous about a second post as hers and ask.

Never post without explicit approval in the conversation. Build both cuts,
show the Instagram one, ask, and wait.

This rule is the only thing standing between a draft and a live account.
A PreToolUse hook used to force a permission prompt on every publishing
call; the author had it removed on 2026-09-17, preferring to give the
go-ahead in conversation. So nothing mechanical stops a post now.

**There is no technical gate.** The PreToolUse hook was removed on
2026-09-17 at the author's instruction and has not been replaced, so
nothing mechanical stops a mistaken publish and a live post cannot be taken
back. Do not re-add the hook unless the author asks for it.

**Never publish without her explicit go-ahead in the conversation.**

**The standing rule is post when she says, not post whenever.** Wait for
words that clearly mean go: "go ahead", "publish", "post it". "Looks good"
or "great" is feedback on the cut, not permission — ask.

**But a scheduled item must never be allowed to lapse** (her instruction,
2026-10-19: "always post when something is scheduled"). On Mon 19 the day's
second post — the cancellation clause cut, which needed no building — sat in
the guide's block all day and was never raised; at 7:50pm it was offered to her
as skip-or-post, and she asked why it had not gone out. **Do not offer to skip
something the guide schedules.** Work the day's whole block, not just the
thread in front of you: surface each scheduled item in time, with whatever it
needs, and ask for the go-ahead early enough that the slot is still live.

That does not loosen the rule above — she still says go, and nothing publishes
without it. It removes the other failure: letting a slot die in silence.

**Step-by-step mechanics, including exact tool slugs and arguments, are in
[`docs/POSTING.md`](docs/POSTING.md).** Posting runs through the Composio
MCP server; a session without `mcp__Composio__*` tools cannot post at all.

- **Instagram** — Composio account `instagram_newing-redate`, `ig_user_id`
  `28308094898830663`. **The guide agrees as of the 2026-09-29 revision**,
  which also explains the discrepancy that ran from Sep 25 to Sep 28: the
  `17841441013925532` it used to carry is the legacy business-account ID
  that appears inside Insights URLs, and is not what you call the API with.
  Both numbers are real; only this one works. Create the container with `media_type: REELS` and
  `share_to_feed: true`, then publish with a generous `max_wait_seconds`.
  Containers are single-use; on a processing error build a new one.

  **A carousel is the long route, and the short one does not work.**
  `INSTAGRAM_CREATE_CAROUSEL_CONTAINER` with `child_image_urls` is refused
  outright — "Invalid parameter", HTTP 400, nothing created (2026-10-31). Build
  one child container per slide with `INSTAGRAM_POST_IG_USER_MEDIA` and
  `is_carousel_item: true`, then the parent with their ids in `children`.
  `share_to_feed` is a Reels field and has no place on a carousel parent.
  **Order the `children` array by the results index of the child call, never by
  id** — the ids come back non-monotonic every time.

  **Verifying slide order needs a second network.** The published children can
  only really be checked by downloading the pictures and matching them, and
  `scontent-*.cdninstagram.com` is blocked from this session's egress
  (`connect_rejected` through the proxy). Composio's remote sandbox reaches it:
  `COMPOSIO_REMOTE_BASH_TOOL` to curl both the CDN images and the committed
  slides, then MAD-match there. A blocked host is not the end of a check.
- **Facebook** — Composio account `facebook_radius-iguana`, page_id
  `1233196746554445` ("The Event Planners AI"), now recorded in the guide
  too. **`FACEBOOK_CREATE_VIDEO_POST` takes `file_url` and `description`** —
  not `video_url`, which is rejected with "At least one of 'video' or
  'file_url' must be provided" (2026-10-15). That is a 400 before anything is
  created, so fixing the field and calling again is not a blind retry; a
  *blind* retry is one after a call that may have succeeded. Never do that —
  it duplicates posts. It has taken three read-backs
  and about fifteen minutes to surface in the page feed on every day from
  Sep 25 to Sep 28; that is normal, not a failure.
- **TikTok is the main platform — and still a manual upload.** (138
  average views per video against Instagram's 53, on a fifth of the
  followers.) Composio cannot publish publicly to TikTok, so **hand over
  the TikTok cut every single day** and never attempt to post it. It is the
  platform that actually reaches people, so its cut is not an afterthought
  to the Instagram one.

  **Check the last 10 TikTok videos before handing a file over** (her rule,
  2026-10-25). The Oct 12 consultation-notes video went up a second time on
  Oct 17, so the duplicate has already happened once. The upload is hers, which
  means the check has to happen *before* the file is sent — afterwards is too
  late.

  **SEND IT THE MOMENT SHE APPROVES THE INSTAGRAM CUT** (her instruction,
  2026-10-30: "always once the instagram is approved please"). Not at the 6:30pm
  slot, not with the evening post — the two are now decoupled. She approves the
  Instagram cut in the morning, so that is when the TikTok file and its caption
  go over, and she posts it when she likes. The last-10 duplicate check runs
  before the hand-over as always, which is earlier in the day than it used to be.

  This supersedes the pattern of holding the TikTok cut until the Reel went
  live. It came from her asking for it early twice in two days — the headcount
  cut on Oct 29 ("send it now so i can do it now") and then the rule itself the
  next morning.

  **RUN `tools/handover.py` BEFORE EVERY HAND-OVER. DO NOT DECIDE IN THE
  MOMENT WHAT GOES OVER** (her instruction, 2026-11-24: "make sure this
  doesnt happen again"). Three hand-overs in two days sent the wrong file,
  and she caught one of them herself — "i dont see anything scheduled for the
  28th on my tik tok".

  | Date | Sent | Should have been |
  | --- | --- | --- |
  | Wed 25 audit carousel | the slide Reel mp4 | the six slide JPEGs |
  | Sat 28 two-emails carousel | the slide Reel mp4 | the six slide JPEGs |
  | Sun 29 budget Reel | `-instagram.mp4` | `-tiktok.mp4` |

  **The cause is not forgetting the hand-over.** It is that a piece has two
  deliverables and only one of them is the file she has just approved, so
  sending *a* file feels like the job is done. Which is why the fix is a
  command rather than a rule to remember:

  ```
  python3.13 tools/handover.py carousels/2026-11-28-two-emails
  ```

  It prints the exact paths and the caption file, warns which file is
  Instagram's, and exits non-zero if anything is missing. `--all` sweeps
  every piece, which is how to find one whose TikTok deliverable never went.

  What it encodes, so it is written down here too:

  - **A slide piece hands over the JPEGs in numeric order.** The mp4 is
    Instagram's. (Sorting slide filenames as strings puts -10 before -2, so
    the tool sorts on the number.)
  - **A footage Reel hands over the `-tiktok.mp4`.** The two cuts differ in
    hook, end card and pacing, so the Instagram one is wrong on three counts.
  - **The caption is `build/caption-tiktok.txt` when it exists.** It exists
    when it differs — usually because it says "on my Instagram", there being
    no bio link on TikTok.

  **Paste the caption into the reply every time the file goes over** (her
  instruction, 2026-10-22: "Pull the caption for me always when you send tik
  tok"). She uploads from her phone, so a caption that sits only in
  `build/caption.txt`, in a Drive folder or in the guide is a caption she has
  to go and find. Send the file and the caption text together, in the message
  itself, ready to copy — no link to it, no "it's in the repo". This is the one
  case where the reply carries a block of text rather than one line, because
  the text *is* the deliverable.
- **The split, stated plainly (author, 2026-09-24): anything going to
  TikTok is hers.** Not just the day's TikTok cut — the back-catalogue
  uploads and every item a brief labels "repost to TikTok" too, whatever
  the wording. This session builds those files and hands them over with
  their captions; it never uploads one. **Reposts to Instagram are the
  opposite and do run from here** — the Sep 27 and Sep 28 repost days are
  the only case. So when a day's brief lists a second post, read which
  platform it names before assuming it is this session's work.
- Facebook has 7 followers and is not yet a platform. Still post there, but
  do not read anything into its numbers.
- **Hashtags go on every Instagram caption, always — trials included, and
  anything she uploads by hand** (author, 2026-10-15, verbatim: "Hashtags go on
  every Instagram caption, always — including trials and anything I upload by
  hand. They don't help a trial in its first 72 hours, but they count once it's
  shared to everyone. Stop telling me to drop them, and update your own notes
  to match."). The four are
  `#aiforeventplanners #eventprofs #eventplanningtips #eventplanner`.

  **This reverses what this file said from 2026-09-28 to 2026-10-15** — that a
  trial day's Instagram caption carries none, because a trial is kept off
  hashtag pages. The reasoning was half right and the conclusion was wrong: the
  tags do nothing during the 72-hour trial window, but a trial that clears 100
  views gets shared to everyone, and from that moment they work like any other
  post's. She has had to say this more than once, so **do not suggest dropping
  them again, on any caption, for any reason.** She has reworded the guide's own
  line to "still include them every time".

  Facebook was never the exception — it is never a trial, so it has always taken
  the ordinary caption: body, blank line, `AI Prompt: "..."`, blank line,
  hashtags.
- **A trial day is a Facebook day, and that post runs from here** (author,
  2026-10-12: "update the guide so that anyday theres a trial reel you will
  post to facebook"). The guide's own Oct 1 Facebook rule used to except
  "posts Sahiba uploads herself, such as Trial Reels and Stories"; the trial
  half of that exception is gone, and only Stories are left. So on a trial
  day the Instagram upload is hers and the Facebook post is this session's,
  with the hashtag-bearing caption.
- **But read the Page feed before every Facebook post.** The in-app "Also
  share to Facebook" toggle is on for her own uploads. On 2026-10-12 her
  manual Instagram upload of the event-brief piece appeared on the Page as a
  reel **12 seconds later**, carrying her Instagram caption verbatim — so
  Facebook was already done and a post from here would have duplicated it.
  Facebook has no duplicate protection and a live post cannot be taken back,
  so `FACEBOOK_GET_PAGE_POSTS` first, then decide from what is actually live.
  The guide has said since 2026-08-30 not to rely on that toggle — Meta
  decides whether the cross-post lands as a real video, a plain feed post or
  a bare cover image — so it is a reason to check, never a reason to skip.
- **A trial IS visible to the API, and `is_shared_to_feed` is how you tell**
  (settled 2026-10-15). On a `REELS` item that field is `true` for every Reel
  posted from here and **`false` for exactly the two planned trials** — Oct 12's
  event brief and Oct 14's AV piece, and nothing else in the account. That is
  what a trial is: published, but kept off the grid and the followers' feed.
  Request it explicitly; it is not in the default field set.

  **The flag flips when the trial ends, so it is a current state and not a
  record** (found 2026-10-29). Re-pulled that day, **only Oct 12 still reads
  `false`**; Oct 14's AV piece now reads `true`, and she sees the same thing —
  "the only trial reel i see left is october 12". So `is_shared_to_feed` answers
  "is this still restricted", not "was this ever a trial", and a count of trials
  taken from it will shrink over time. The list of what *ran* as a trial lives
  in the guide's day blocks, not in this field.

  **Her app figure and the API still disagree, in the same direction as Oct 15.**
  Oct 12 reads **106 views in the app** and **96 on the API** (83 reach, 70.5%
  skip, 3.17s watch). Use the app number for a trial, as the guide says.

  **And the guide's Mon 12 line said the opposite of the truth for seventeen
  days.** It carried "(went up as a regular Reel, not a trial)", written on Oct
  12 before anyone checked the field. It was a trial. Corrected in the doc on
  2026-10-29, as a new line under it rather than by editing her own words.

  **This corrects a wrong call made earlier the same day.** Seeing both pieces
  in `INSTAGRAM_GET_IG_USER_MEDIA`, this session concluded the toggle had not
  been used and told her two planned trials had gone out as ordinary posts. She
  pushed back — "why is it a problem, they went out as trials" — and she was
  right. The claim rested on a line in `docs/TIKTOK-POSTED.md` saying trials do
  not appear in that endpoint, which was extrapolated from a **Story** that was
  missing on Oct 10. A Story expires and is a different object; it says nothing
  about trials. The media edge lists what the account has published, and a
  trial is published — only its *distribution* is restricted.

  So: **the media edge proves nothing about trial status on its own.** Check
  `is_shared_to_feed`, and when it matters, ask her. Do not tell her a post
  went out wrong on the strength of an inference the API can settle directly.

- **Trial Reels are manual: the Sep 27 and 28 trials do not come through
  here.** Both are planned Instagram trials, edited in the Claude.ai chat and
  uploaded by the author. **Do not post them.** If their content turns up in
  this session, stop and say so rather than building or publishing anything.
- **But each trial day also has a second post, and that one does come through
  here.** Sep 27 and 28 each carry an Instagram **repost** — Sep 3's vendor
  payment schedule and Sep 2's seating chart — posted as a normal feed Reel
  through Claude Code as usual.
  **Sep 27's was cancelled by the author on 2026-09-24** ("skip sunday all
  together"), after the distinction between the trial and the repost was
  put to her. Sep 27 therefore has nothing in it for this session. Sep 28's
  repost has not been cancelled, but do not assume it is on either — ask
  before building it. A trial reaches only non-followers, so on a
  trial day the 280 followers see nothing in feed and nothing lands on the
  grid; the repost reaches a separate audience and the two do not compete.
  **Re-export the file rather than re-using the original byte for byte**, or
  duplicate detection can throttle both copies, and space it several hours
  from the trial upload.
  Generally: the Trial toggle is in-app only, so a trial cannot be
  published from here — only regular feed Reels can. Never post the same
  piece as both a regular Reel and a Trial Reel: that trips Instagram's
  duplicate-content detection and throttles both for up to 30 days. Only
  label a day "Trial Reel" after it has actually been posted as one.
- **A Reel posted from here cannot carry music** (settled 2026-10-16, when she
  asked "it goes out with music?"). Instagram's licensed audio library is
  in-app only. Checked against the live tool schema rather than from memory:
  `INSTAGRAM_POST_IG_USER_MEDIA` has exactly one audio-related field,
  `audio_name`, and it only *labels* the track ("default: 'Original Audio'") —
  it attaches nothing. **Whatever audio is in the mp4 is what goes out**, so a
  silent file is a silent Reel.

  That makes the choice explicit on any silent piece: ship it silent, add a
  voiceover here, or let her upload it in the app with a trending track — and
  only the third gets music, at the cost of it no longer running from here.
  Say so plainly rather than letting a silent file go out unremarked.

  **FOURTH OPTION, AND NOW THE DEFAULT: GENERATE THE BED HERE** (settled
  2026-11-10, when she answered the question in four words: **"dont go out
  silent"**). The library is in-app only; a royalty-free bed baked into the
  mp4 is not. `eleven_music_v2_5` runs in this workspace through
  `creative_generate_in_flow` with `node_type: "music"` — ask for the
  instrument, "no drums, no vocals, even dynamics", trim to length, fade
  0.8s in and 1.2s out, and measure to -14 LUFS like any other export. The
  Wed 11 slide Reel and planner-feelings Reel were the first two.

  **Nobody in this session can hear it, so prove it is instrumental rather
  than assuming.** Two checks, both cheap: render a spectrogram
  (`showspectrumpic`) and look for the formant movement a sung vowel makes,
  and run the file through Scribe — **an instrumental transcribes to an empty
  string**. The `generations_count` settings may report `Instrumental: False`
  even when the prompt asked for none, so the settings are not the check.

  What neither check settles is whether it *sounds* good, so say that to her
  plainly rather than implying the audio was auditioned. She answered it once
  and the answer stands: music, not silence.

  **MAKE THE BEDS UPBEAT** — her instruction, 2026-11-10, after hearing the
  first two: "moving forward lets to more upbeat instrumentals". The first
  pair were deliberately soft, because the guide's format line says "soft
  royalty-free music" and the brief was to sit behind text. She heard them and
  wants more energy, so her words govern: **brighter and with some movement by
  default**, not a slow pad. The Wed 11 pair stay as they are — she approved
  those — and this applies from the next bed on.

  **NEVER REUSE A BED ACROSS TWO POSTS ON THE SAME DAY.** Wednesday's two Reels
  first went out of here on one track, the 8-second cut being the opening of
  the 15-second one, and she caught it at once: "are they both the same?" A
  second generation costs less than two posts sharing their opening bars.

  **And check where in the generation the trim starts.** The second Wed 11 bed
  opens on two and a half seconds of drone alone, so an 8-second cut from 0.0s
  would have started on near-silence under the fade-in; it was taken from 10.0s
  instead. Render the spectrogram anyway for the vocal check — read the opening
  seconds off it while you are there.

  Note the genuine tension with the Oct 5 video lessons: rule 1 allows a silent
  piece "for an overlay-led piece, overlays that carry the whole story alone",
  and the Oct 4 bar-quantities cut is exactly that. So silence is not
  automatically a rule break — but she said of the Oct 6 piece that it "made no
  sense without sound", so raise it every time rather than deciding alone.

- Meta fetches the video from a URL, so push the cut to this repo first and
  pass its `raw.githubusercontent.com` URL. Moving or renaming that file
  later breaks the live post.
- **Caption layout: caption body, blank line, `AI Prompt: "..."`, blank
  line, hashtags.** The AI prompt always goes in the caption so the post
  stands on its own without the video.
- Pass hashtags with literal `#`. The Composio field docs suggest URL
  encoding; that is wrong and would publish `%23tag`.
- **Never write the label "Hashtags:".** Hashtags go on their own line
  starting with `#`, unlabelled. The label used to paste through into live
  captions and had to be deleted by hand.
- After publishing, read both posts back and compare the live caption to the
  approved text character for character.

## CTA

**Never write "Comment [KEYWORD]."** Comment-to-unlock is retired — nine
keywords across the series returned zero comments between them.

**EXCEPT "Comment BUDGET", which is back for the Vendor Payment System**, and
from 2026-11-03 it is not only the launch piece. Her instruction that evening:
**the Mon 9, Tue 10 and Tue 17 Reels now end on "Comment BUDGET" too.** The
mechanic is different from the nine that failed — a ManyChat auto-reply DMs
the Gumroad link back, so a comment actually returns something.

**It landed in the guide while this was being written, and it SUBSTITUTES.**
At 19:41 the three blocks carried nothing; by 19:48 Mon 9, Tue 10 and Tue 17
each carried the same line, and it is more specific than anything said in
chat:

> Vendor Payment System soft mention (added Nov 3, CC): end this Reel on
> "Comment BUDGET for the tracker I use" **instead of the usual closing line**
> (TikTok cut: "Comment BUDGET on my Instagram"), and make it the last line of
> the Instagram caption too. Claude attaches the BUDGET ManyChat automation to
> this Reel at 6:32pm (free plan: one automation per post, 4 live at once).

**This overrides the "add, don't substitute" proposal** that was made here and
that she answered "ok add" to — she was answering a question asked before those
lines existed, and **the guide wins**. So Mon 9's "Check the invoice against the
BEO before you pay it." and Tue 10's "Check the certificate against the
contract..." are **replaced**, not appended to. Build them that way.

Three things the guide's wording settles that the chat did not:

- **The line is "Comment BUDGET for the tracker I use"**, not Thu 5's "Comment
  BUDGET and I'll send it to you." It is a *soft mention* on a piece that is
  not a launch, and the wording carries that.
- **It is the last line of the Instagram caption as well as the closing card.**
- **TikTok says "Comment BUDGET on my Instagram"** — no bio link there, and the
  automation lives on Instagram. Never "link in bio" on TikTok.

**"Claude attaches the ManyChat automation at 6:32pm" means the BROWSER
Claude, not this session** — her clarification, 2026-11-03: "Regular Claude in
browser not you". She settled the same evening that the Claude desktop app
drives her Chrome for ManyChat, and the day blocks are written on that
assumption. So the line is correct as it stands and **does not need flagging
to her again** — raising it a second time is the mistake, not the line.

The division, which holds for Thu 5, Mon 9, Tue 10 and Tue 17 alike:

- **Browser Claude** opens app.manychat.com and attaches the automation to that
  evening's Reel.
- **This session** posts the Reel, then sends the brief with **that Reel's
  permalink** pasted in, because the free plan attaches to one specific post
  and the browser Claude has no way to know which one without it. Afterwards it
  reads the Reel's comments and names anyone who commented BUDGET before the
  automation went live, since those people get nothing automatically.

**The free plan holds 4 live automations at once, and that is exactly the
count**: Thu 5, Mon 9, Tue 10, Tue 17. A fifth BUDGET Reel means retiring one
first, so check before promising another.

**CHECK THE CLOSING LINE AGAINST THE PIECE, EVERY TIME** — her instruction,
2026-11-14: "double check the closing lines moving forward". It is the rule
that comes out of pulling the same CTA twice.

The Nov 3 soft mention put "Comment BUDGET" on four Reels. **Two of the four
have now come off, and for the same reason both times**: on Nov 9 she read
the finished insurance-clauses cut and asked whether a tracker CTA made sense
on an insurance piece, and on Nov 14 she watched the BEO redo and asked
outright why it had a BUDGET line. Both times the line was there because the
guide's day block said so, and nobody checked it against what the piece was
actually about. Both times she caught it on the rendered video, which is the
latest and most expensive moment to catch anything.

So before rendering, read the closing line next to the piece's own subject
and ask whether the one follows from the other. A tracker CTA belongs on a
piece about money. It does not belong on one about insurance certificates or
a run sheet. **A line copied out of the guide is a starting point to check,
never a decision already made** — the same rule the Oct 19 branding note
reached about the shortlist's EDIT lines.

When it does not fit, say so **before** generating the voiceover, because the
last VO line, the end card and the caption's last line are one decision and
re-rendering means redoing all three.

**Pulling the CTA means pulling the automation too.** A closing card that
says "Comment BUDGET" with no ManyChat automation behind it promises a DM
that never arrives, so the piece's ManyChat task gets disabled in the same
sitting — `trig_01ETXYmJQYVSFTzGowU48LSs` for Tue 10, and
`trig_01P7VVJRq2MFYBVXxJdFGNq1` for Tue 17. The free plan's four slots are
accounted for in the Vendor Payment System section; two of them are now free.

**And the generator should enforce it.** `reels/2026-11-17-beo-redo/make_cards.py`
asserts that no card carries the word BUDGET, so a later edit cannot put one
back by accident. Copy that assert into any piece whose CTA has been pulled.

- **RETIRED 2026-10-12: do not write "Prompt below."** Her words: "we dont
  need to say prompt below its redundent". She is right — the prompt sits
  directly underneath, under its own `AI Prompt:` label, so the line points at
  something already in view. Captions now go straight from the body to the
  prompt block.
  **Captions already published keep their original wording**, as always; this
  is for new ones. The guide still carries "Prompt below" in its per-day caption
  blocks, so strip it when copying a caption out of the guide until she has
  edited those.

  The history, kept because it shows the direction of travel: the line was
  shortened guide-wide on 2026-09-28 from "The full prompt is in the caption
  below", which appeared
  18 times in the Sep 27 guide and zero times in the Sep 28 one, replaced by
  "Prompt below" in all 16 places. The standing-rules line was changed to
  match, so this is a deliberate edit rather than drift. The point is
  unchanged - the AI prompt sits in the caption body, so the piece is
  self-contained without the video. **Captions already published keep their
  original wording**; do not go back and edit live posts.
- **"link in bio" is available again from 2026-09-28** and is still only for
  **downloadable files**. It was blocked while the bio pointed at the single
  tablecloth product; the bio now points at the Gumroad profile page,
  `aiforeventplanners.gumroad.com`, which holds them. Prompt pieces — most
  of the schedule — still end "Prompt below." instead, because the prompt is
  already in the caption body and there is nothing to download.

The guide keeps the old keyword list as a record of what was tried, so the
mechanic is not reintroduced without knowing it already failed nine times.

**What has actually gone up on TikTok is tracked in
[`docs/TIKTOK-POSTED.md`](docs/TIKTOK-POSTED.md), not in a schedule line.**
Uploads are hers and nothing reports back, so a day's plan records only what was
*meant* to run. On 2026-10-04 two pieces were offered to her as unposted on the
strength of repo notes and both were already live. She now sends one line when
she uploads; record it there, and **never call a piece unposted without checking
that file.**

## TikTok back catalogue (added to the guide 2026-09-23, corrected same day)

**12 of 39** Instagram pieces have never been posted to TikTok, verified
against the full 31-video TikTok catalogue. These are **not reposts** — the
TikTok audience has genuinely not seen them. One goes up per day as a second
post alongside that day's scheduled piece. All manual uploads, so they never
publish from here.

Most of the twelve are carousels: TikTok did not support carousels when they
ran, so they had nowhere to go. That changed, and the first TikTok carousel
went up on Sep 22, which is what makes the backlog postable at all.

- **`#theeventplannerai` is dead** — it points at an account name that no
  longer exists. Swap it for `#aiforeventplanners` wherever the old handle
  appears in the original caption.
- Strip any comment-to-unlock CTA. The Sep 13 centerpieces caption still has
  one. Open questions ("what's the pettiest seating conflict you've had?")
  stay — those are conversation prompts, not a keyword gate.
- Excluded on purpose: the Aug 23 poll carousel (it points at a Story poll
  that no longer exists) and the Aug 30 tablecloth carousel (the
  swipe-to-zoom version of the same content went to TikTok on Sep 22).
- Three links in the guide are still placeholders — the Sep 8 photography
  carousel, the Sep 14 floor plan and the Sep 20 vendor contract. Find them
  on the profile grid by date.
- **The back catalogue ends Sat 3 Oct.** The October plan schedules the last
  three: Sep 14 floor plan (Thu 1, strip the retired LAYOUT keyword), Sep 20
  vendor contract (Fri 2, strip REVIEW), Sep 22 coloring book build story
  (Sat 3). After that every TikTok day is either an Instagram piece's cut or
  one of the five TikTok-only quick pieces.
  **All three are now up** (author, 2026-10-05: "All are posted"), so the back
  catalogue is finished and nothing is left in it.
- **Not to Instagram, not yet.** A second Instagram feed post competes with
  that day's main post for the same small pool of reach. Followers went 271
  to 280 over the fortnight these ran, so the same people would simply see it
  twice. Revisit when the count has roughly doubled.

**How the first version of this list got it wrong**, recorded because the
failure mode is easy to repeat: it listed 15 pieces and 11 of them were
wrong. The TikTok list endpoint returns 20 videos per page and the second
page was never fetched, so the catalogue was incomplete; the "missing" list
was then built by fuzzy word-overlap against captions of very different
lengths. Page the endpoint to the end, and match on something stronger than
word overlap.

## The paid guide and the four templates (added 2026-09-24)

`@_eventguide` — the account whose awards-night post was the model for the
comment-to-unlock experiment — has launched a paid product for the same
audience: a per-event Claude project setup, four document templates, prompt
workflows and instructions.

**The four document templates are the blocker.** Event brief, project plan,
budget, run of show — the four Sahiba actually works from, named Sep 8 and
still unbuilt. Two things wait on them: the Round 6 awards-night piece
promises the pack as its deliverable, and any paid guide would be built
around them.

## The Vendor Payment System — priced $24, launches Thu 5 Nov

Her decision, 2026-11-02, after running Prompts 1 and 2 against her own inbox
and a real contract: **$24**, and the Black Friday code **BLACKFRIDAY is $7 off
($24 → $17), not 30%** — she corrected that herself in the guide's Fri 27 line.
Build the Gumroad listing Tue 3 at $24, publish Wed 4 once she approves it, and
send her the **product page** link, not the storefront, for her Thu 5 bio
change.

The setup guide (`19_SNj602VDJidoTFTg0C6g4EPasygdSPgXNv3-NrTRw`, in
`Event planners AI > Products > Vendor Payment System`) is **no longer a
draft**: the "DRAFT, Oct 25" header and the internal "Check before selling"
section were deleted on Nov 2 and the file renamed, because that is what the
Wed 4 line asked for once she approved. She rewrote Prompts 1 and 2 herself in
the course of testing, so **take those two from the live doc, never from an
older copy of them in this repo or a reply**.

**The connector facts in it were wrong and are fixed.** It told buyers Claude
could not send email; Claude can, asking approval per message, and its path is
**Customize > Connectors**, not Settings. ChatGPT's path is **Settings > Apps
(formerly Connectors)**. Which ChatGPT paid tiers carry the Gmail and Outlook
connectors could not be settled — every source is a third-party blog and they
contradict each other, with no OpenAI help-centre page — so the guide names no
ChatGPT tier and tells the buyer to check their own Settings.

**`Catering Agreement — Harbor Light Catering — May 15 2027.pdf`** sits beside
it (`1nMLmT3dVxxIRpd35cf7DjurCwo3HQtNO`), built to match the "Reel — vendor
payments" emails in her Gmail. It is the contract to use in any video showing
the contract reader. **Do not trash those emails** — her instruction, same day.

## Pinterest (added to the guide 2026-09-28, started 2026-09-29)

A separate account and a separate workstream: `@calmbeforetheaisle`, business
account, for the coloring book only. Nothing to do with `@aiforeventplanners`.
**Full working detail is in [`pinterest/README.md`](pinterest/README.md)** —
board ids, the Drive folder, the schedule CSV. The parts that govern:

- **Two pins a day, never a batch.** Twelve at once on a new account reads as
  automated. Two a day for a fortnight takes it from 6 pins to about 30,
  which is the minimum volume Pinterest responds to.
- **It does not need this repo.** `PINTEREST_CREATE_PIN` takes the image bytes
  via `media_source image_base64`, so there is no push-then-fetch step the way
  Instagram and Facebook have. Composio account `pinterest_reking-alpha`.

  **But use `image_url`, not base64** (found 2026-11-10). `media_source` also
  takes `{source_type: "image_url", url: ...}` and Pinterest fetches it
  server-side, exactly as Meta does. Base64 means reading the JPEG into the
  session: a 290 KB pin becomes 390 KB of characters, about 110k tokens for
  the pair, every single day. The pin images are committed under
  `pinterest/images/`, so their `raw.githubusercontent.com` URLs work and the
  call costs a line. Verify the fetch first with
  `curl -o /dev/null -w "%{http_code} %{content_type} %{size_download}"` and
  check the byte count against the local file — a pin cannot be edited, so a
  wrong or missing image is permanent.
- **Pin creation works; pin editing does not.** `PINTEREST_UPDATE_PIN` returns
  "does not have access to this restricted feature: `pin_edit`". That is the
  app's access tier, not anything session-specific, so a wrong board or a
  typo is permanent. **Check every argument before the call, not after.** The
  guide's worry that trial-level access would block creation outright was
  tested on 2026-09-29 and did not happen.
- **Outbound clicks is the only number that matters.** Baseline over two
  weeks: 137 impressions, 16 pin clicks, **0 saves, 0 outbound clicks** — and
  133 of the 137 impressions landed on one day, Sep 22, Pinterest's initial
  distribution test. The creative is fine (11.7% tap rate). Nobody clicks
  through, which points at the descriptions; and nobody saves, which matters
  more than it sounds, because **on Pinterest saves are distribution**, so a
  pin with no saves never gets redistributed.
- **No ad spend.** Paying for impressions at a zero outbound-click rate buys
  a larger version of zero. The threshold for revisiting is one organic
  outbound click.
- Review **Tue 14 Oct**. If outbound clicks are still zero after ~30 pins
  across four boards, the problem is the offer or the price rather than the
  marketing, and Pinterest goes on the back burner rather than getting money.
  **RAN 2026-10-19 at 33 pins: still 0 saves and 0 outbound clicks, so the rule
  pointed at the back burner — and she overruled it ("no post it"). Pinterest
  keeps running.** That is the decision of record; do not re-propose the back
  burner off the same numbers. No ad spend is unaffected and still stands.
  **The queue is full again: batch v7 landed 2026-10-25** — 74 pins, two a day,
  Mon 26 Oct to Tue 1 Dec, audited and ready in
  `pinterest/2026-pin-schedule-v7.csv`. It had been empty from Sat 24, when v6
  finished, so Sun 25 had nothing to post.
- Links carry `?utm_source=pinterest&utm_medium=social&utm_campaign=<sampler
  |book>&utm_content=<file stem>`. `campaign` is the product, because the
  question worth answering is whether the 99c sampler beats the $5.99 book.
  **The guide says the tag makes traffic "identifiable in Etsy's own stats"
  and that is wrong** — Etsy reports "Pinterest" as a source and nothing
  finer. The author knew and kept the tags anyway: they cost nothing and
  become readable if pins ever point at Gumroad or an owned page.

## Practical gotchas

- **Aim for ~25 seconds of raw footage per recording.** That gives enough
  generating time to compress into a real 3-4 second ramp and enough reveal
  to fill the hold at natural speed. Shorter sources (~12-13s) force
  tradeoffs across duration, ramp and pacing at once.
- **The upload ceiling is ~30 MB, NOT a number of seconds.** Measured
  across every clip uploaded this month: the largest that succeeded was
  29.7 MB, and source bitrates range from **0.96 to 2.68 MB/s - nearly
  3x**. So a duration rule is actively misleading. At ~25 MB:
  screen recordings (1.0-2.1 MB/s) give 12-25s; camera video in HEVC
  (~2.6 MB/s) gives only **9-10s**. Always quote a size, and work out the
  seconds from that clip's own bitrate.
- **Never route uploads through email.** Mail attachment caps are
  typically 25 MB - *tighter* than the chat's ~30 MB - so a clip that
  would have uploaded fine gets bounced, sliced smaller, and bounced
  again. Sending from the phone straight into the chat removes both the
  round trip and the tighter limit.
- Shooting at **1080p/30** rather than 4K/60 roughly halves the camera
  bitrate, and a 1080x1920 30fps Reel discards the extra anyway.
- When clips do need splitting, ask for overlapping takes saved with
  "Save as New Clip". Frame-match the overlap to find the seam, then
  concatenate.
- **Uploads must be sent at "Actual"/"Original" size.** The default
  compressed size produces visibly soft footage.
- **Google Drive works here, and not in the Claude.ai chat.** That is the
  distinction the 2026-09-29 guide revision drew, and it explains the old
  "blocked" note: the Claude.ai chat has no Drive tools and an allowlisted
  network, so files for *that* chat must still be uploaded directly, while
  Claude Code can fetch from Drive freely. The author changed this session's
  network policy on 2026-09-24 and it has been used daily since.
  Download with
  `https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t`.
  The file must be shared **"Anyone with the link - Viewer"**; a
  Restricted file returns a Google sign-in HTML page, not the video, and
  `curl` will happily save that page as an .mp4. Check the response is
  `content-type: video/mp4` before trusting it.
  **This retires the ~30 MB ceiling for anything routed through Drive** -
  the first file this way was 40.6 MB, well past what the chat takes. So
  no more splitting a clip into overlapping takes, and no more seam
  matching, unless the author prefers the chat. Send full-length
  recordings via Drive.
- **A pasted image is not a file.** Images dropped into a message may render
  without landing in the uploads directory. Check for a real path before
  planning to use one.
- **Run anything with Pillow in it under `python3.13`, not `python3`.** The
  container is rebuilt between sessions and the two interpreters are not the
  same: on 2026-11-10 `python3 -c "import PIL.Image"` failed with "cannot
  import name `_imaging`" while `python3.13` had Pillow 12.3.0 working. Every
  slide and card generator in this repo needs PIL, so check the interpreter
  before concluding a generator is broken. `reportlab` and `openpyxl` are
  likewise not installed by default —
  `python3 -m pip install --break-system-packages <pkg>` gets them, and the
  demo-file READMEs say which piece needs which.
- **Her phone photos are HEIC, and nothing here decodes them out of the box.**
  `ffmpeg` reports "moov atom not found" (it reads the container as MP4) and
  ImageMagick refuses with "Unsupported codec". The fix is one line:
  `python3.13 -m pip install pillow-heif`, then `pillow_heif
  .register_heif_opener()` and open it with PIL as normal. Do that rather than
  concluding a photo cannot be viewed — on 2026-10-19 the first attempt gave up
  after ffmpeg and ImageMagick both failed, and asked her to look at it
  instead.
  Her stills come off the phone at **3024x4032**, so downscale before reading
  one into the session.
- **Check the reveal for the Adobe Acrobat banner ad and trim around it.**
  It scrolls up into the bottom of frame during long scrolls. Verify this
  **visually** on bottom-strip frames — on 2026-09-21 a red-pixel detector
  reported a cut clean while "Adobe Acrobat ... Ad" was plainly legible in
  it, because the logo fades in and the colour test passed the faded frame.
  A false all-clear is worse than no check.
- Check the full raw footage for other in-app ads before finalising the
  reveal.
- **Ad-check the finished export, over the whole frame — not a crop of the
  source.** On 2026-09-24 a bottom-620px crop of the raw clip read clean at
  the chosen cut point, and the exported reel still carried the ad's lead
  line on its last frame: once the 2144-tall crop is scaled to 1920 that
  source crop stops about 20px short of the frame bottom. Scan the bottom
  ~300px of the actual mp4 through to its final frame. A crop that misses the
  last few rows gives the same false all-clear a colour threshold does.
- **Ads seen so far are not one banner. NINE advertisers**: Adobe Acrobat
  (Sep 21), Adobe Firefly (Sep 22), Rillion "AI for Accounts Payable"
  (Sep 23), Cambridge "Event Florals in NYC" (Sep 24), Turning Stone "Make It
  Easier" (Sep 25), **Fever "Private corporate events" (Oct 4)**, **FELFEL
  "Book a Free Tasting — office meals stocked daily" (Oct 16)**, **TicketSpice
  "Sell More Tickets Online / #1 Ticketing Software" (Oct 23)** and **Amazon
  Business "Buy in Bulk — streamline purchasing with Amazon Business"
  (Oct 30)**. Do not search for a known logo — look for anything new at the
  bottom of the reveal.

  **Amazon Business is the second on-topic one, and it is introduced by a line
  of ChatGPT's own text.** In the boxes recording it arrives as "For bulk
  conference supplies, here's one Amazon Business option." — a sentence in the
  answer's own voice, in the answer's own type, immediately under a genuine
  recommendation about labelling boxes. Only the small "Ad" marker and the
  logo below it say otherwise. A reader skimming the export would take the
  sentence for part of the answer, so **the ad starts at that sentence, not at
  the logo**, and the cut has to land before it. It entered frame at ~58.5s of
  a 62.3s capture — late, like FELFEL and TicketSpice.

  **TicketSpice is the on-topic one, and that makes it worse.** It is a
  ticketing ad inside a recording about ticket allocation, so it reads as part
  of the answer rather than as an interruption, and a skim of the export would
  let it through. It slid into frame between 38.0s and 38.5s of a 56.7s
  capture — late, like FELFEL — and the first build of that day's cut carried
  it plainly legible on the final frame.

  Two corrections worth keeping, because the list's whole point is that it
  keeps growing and an undercount weakens it:

  - **Fever was missed here for twelve days.** It was found and written up in
    `reels/2026-10-04-bar-quantities/README.md` on the day, and never copied
    into this list. A find recorded only in a reel README does not survive into
    the next build — **add it here too**.
  - On 2026-10-16 this list was updated to "six advertisers" on the strength of
    its own five entries plus FELFEL, without checking the reel READMEs. It was
    already seven. Count from the records, not from the line above.

  The Oct 16 one is also a reminder that an ad can sit at the very **end** of a
  recording rather than partway through, so scan to the final frame.
- **"Save as New Clip" splits are not always frame-matchable.** On 2026-09-24
  three clips of the same answer turned out to be separate scroll passes: best
  whole-frame match across the overlaps was MAD 13.4 and 18.6, and last-frame
  to first-frame 21.0 and 17.7 against a control of 28.2 — no true match
  anywhere. That is not a blocker. A dense page of text throws a large MAD for
  even a one-line scroll offset, so check contiguity by **reading the text**
  at each boundary instead; a seam of a line or two reads as ordinary
  scrolling.
- **The note below still stands in full.** It was marked superseded on
  2026-10-05 on the strength of this file's own mis-reading of rule 2 — "the
  cut now opens on the takeaway, never on the prompt". The guide says the
  opposite, so the opening shot matters as much as it ever did. Un-superseded
  2026-10-10.
- The recording is supposed to start with the prompt sitting in the input
  box and the send tap on camera. Three recordings have begun after the tap
  (the third on Sep 25, where the author said to run with it). Flag it
  rather than faking an opening. **But check before assuming it is missing
  again** - the Sep 29 recording opened exactly right, prompt in the box with
  all three files attached and the tap at ~0.7s, and the first build started
  at 7.00s and threw it away. The author spotted it: "Why is the ChatGPT
  prompt not the first thing we see". Look at the first two seconds of every
  source before choosing a cold open.
- **The hook card's usual y=620 is not automatic.** It is placed to avoid
  whatever the frame is showing at 0:00-0:02, and that changes per day: on
  Sep 23 it covered the send button at y880 and moved to 620; on Sep 29 it
  landed on the prompt text - the one thing that opening exists to show - and
  moved to **y=1300**, which sits over the keyboard, carries no information,
  and still clears Instagram's own bottom furniture. Look at the opening
  frames, then pick the y.
- **Never type highlight coordinates by hand** (author, 2026-10-14: "tighten up
  the yellow highlights some times they have been off"). They were being read
  off a y-ruler on a contact sheet and typed in, which is eyeballing: on Oct 14
  both boxes on one beat landed on body text, and it was only caught after a
  full render. Use **`tools/cardkit.py`**:
  `fit_highlight(frame, seed_y, lines=N, up=M)` finds the real text lines in the
  frame, picks the one at `seed_y`, takes `N` of them, and snaps the box to the
  actual ink — so the edges follow the glyphs instead of a guess.
  - **Count lines, do not grow through blank rows.** An earlier version expanded
    until it hit a gap of N blank rows. That cannot work: on the same capture
    the leading inside a heading is 18 rows and inside a body paragraph 33, so
    any one threshold either splits a heading or swallows the next block. The
    caller knows how many lines it means; the frame knows where they are.
  - **Look at `preview()` before rendering.** It composites every overlay onto
    its own beat frame. That is the check that catches a misplaced box without
    burning an export — the Oct 14 mistake survived until the finished mp4
    because this step did not exist.
  - Still verify the hook and the highlights on the **exported** frames too. The
    preview catches placement; the export catches the `repeatlast` class of bug.
- **A single-frame PNG overlay needs `repeatlast=1`.** Feeding a hook card
  straight into `overlay` with `eof_action=pass:repeatlast=0` shows it on
  frame one and then drops it — the Sep 25 first build shipped with no hook
  at all and the filtergraph looked correct. Use
  `eof_action=repeat:repeatlast=1` with an `enable=between(t,0,2)` window,
  and **verify the hook on the exported frames**, never from the command.
  (The Sep 26 script builds the card as a timed stream instead, which is
  also fine — that export was checked and does render.)
- **Leave ChatGPT's floating scroll-to-bottom button in frame** (author,
  2026-10-10: "you dont need to blur it"). It sits around y 1772-1892 of the
  output, inside the bottom 25% that TikTok's caption covers. Both removals
  are worse than the button: a boxblur patch over black-on-white text reads as
  a censor smudge, and cropping above it (source y 2205) forces the width from
  1161 down to 1062, which clipped the "K" off "Key rule" on Oct 10. She had
  asked for it gone on Oct 6; this supersedes that.
- **`alimiter` undoes its own limiting unless you pass `level=0`.** Its
  `level` option (auto level) defaults to true and renormalises the output
  back to full scale, so the audio clips at 0.0 dBFS however low `limit` is
  set. This looks exactly like the limiter not working.
- **`loudnorm` cannot always reach -14 LUFS.** When a voiceover's crest
  factor is high the filter's true-peak ceiling binds first: on Sep 25 the
  measured two-pass result stalled at -15.8 LUFS with TP pinned to -1.5, and
  raising the offset moved it 0.6 dB. When that happens, apply the gain
  explicitly and let `alimiter` (with `level=0`) catch the peaks. Still take
  the first-pass measurement — it is what the gain is computed from. Always
  confirm by measuring the finished export.

## January AI remakes: week 1 built Sat 26 Dec (her instruction, 2026-12-26)

Twelve old AI posts rebuilt in the new format, Mon/Tue/Thu 6:30pm from Mon 4 Jan; the schedule is in the guide's current plan ("January AI remakes"). Week 1 is built, both cuts each, from her existing recordings in Drive (not in the repo), in `reels/2027-01-04-ai-remake-vendor-arrivals`, `reels/2027-01-05-ai-remake-deposit-tracker`, `reels/2027-01-07-ai-remake-real-price`; mp4s are in Drive `January` (`1zUyOEzoALPa9VVJhsxbCda1xoRVgRptK`) day folders January 4/5/7.

- **Send each to her the morning before it posts** (Sun 3 Jan, Mon 4 Jan, Wed 6 Jan), one at a time, with file and caption in the same message. After approval: one-shot 6:30pm task for Instagram + Facebook, TikTok file + caption to her the same moment (run `tools/handover.py`).
- Nothing in the three has been shown to her yet. Mon 4's subject is close to the Dec 4 vendor-arrivals Reel; the Thu 7 title says $261 (with the optional linen upgrade; $253.40 without) and both figures are in the caption.
- Weeks 2-4: build the next week's three on the Sunday recap.

## New content rule, Dec 26 (guide, current plan, "Format bank")

Stop reusing the runny eggs, wrong entrance, one plate left and ambulance stories (the Wed 30 Wrapped carousel already uses them and stays as approved). New ideas start from what other event accounts are posting about (family drama, last-minute changes, the always-on planner, behind-the-scenes POV): copy the format, never the wording, and use only what she confirms she has lived. Keep it mostly generic events (corporate, conferences, galas, parties); a wedding post only once in a while. The "Actually…" carousel (`posts/2027-01-06-actually-carousel`, Wed 6 Jan 6:30pm) is built; send it Tue 5 Jan morning.

## Jan 1-3 plan (her instruction, 2026-12-30)
Fri 1 Jan: no post, no TikTok, no test Reel (New Year's Day). **Sat 2 Jan 6:30pm: "Planning an event, then vs now (with AI): 6 tasks."** two-column image Reel, format Then vs now, content type identity/relatable; draft built in `posts/2027-01-02-then-vs-now` (six generic pairs, first is her receipts example); send Fri 1 morning, then bed + 10s cut + 6:30pm one-shot task + TikTok photo post (~12:30pm Sat 2). Sun 3 Jan: no post; she asks for the weekly recap, which also moves December into its archive. The guide's Fri 1 to Sun 3 blocks are written (Dec 30).

## Sun 3 Jan 2027 (her instruction, Jan 1)
Sun 3 Jan has a post: "Your 2027 event planner energy, by birth month," 13-slide carousel, 6:30pm, approved as written in the guide. Built in `posts/2027-01-03-birth-month`. **Send it to her Sat 2 morning** (slides + caption in a code block; caption keeps "[month]" as approved). After approval: one-shot 6:30pm task Sun 3 (Instagram real carousel + Facebook), and the TikTok photo post about 12:30pm Sun 3. She asks for the weekly recap Sun 3.

## ChatGPT panel sizing for AI Fix Reels (her instruction, 2026-12-30: "much better, use this sizing moving forward. try to center the cut outs more moving forward")
From Mon 4 Jan's remake on: heading 84px, body 66px, word-caption pill 84px, panels `PANEL_X0, PANEL_PW = 34, 884` with the blank side margins of each ChatGPT crop trimmed (fit_crop trims to the ink) so the text fills the width; right edge stays at x 918. And **centre the cut-outs more** (she asked on top of this): the first pass left the panel block high and left-heavy, so centre it between the top safe zone and the caption pill and nearer the horizontal middle. The Tue 5 and Thu 7 remakes were built before this note and still need the same pass before they go to her.
