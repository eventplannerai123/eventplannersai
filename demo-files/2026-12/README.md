# December demo files

Built when the post is planned, not on the day — her Oct 14 rule.

## `holiday_party_seating.py` — Tue 1 Dec, the seating redo

**Holiday Party Seating — Guest List**, a Google Sheet in
`Reels > December > December 1` (file id
`1ZZkotSsG5AvgF5yx1o9WV1FnNTgL7K-sslQpKVbQp_I`, 121 rows written, 363 cells).
Built Thu 26 Nov, two days before the Sat 28 deadline in the day block.

120 guests, twelve tables of ten, **Cedarbrook Partners** — invented, as are
every guest name, so the file is safe in a public repo.

### The three seeded conflicts, and why the generator asserts them

The piece exists to show an AI naming the constraints it *cannot* meet, so a
demo whose contradictions can be solved quietly would ruin it. `main()`
refuses to run unless all three are present and genuinely unsatisfiable, and
unless nothing else has become impossible by accident:

| Shape | The conflict |
| --- | --- |
| arithmetic | Operations is **11 people** who must sit together; a table seats 10 |
| contradiction | Finance's 8 must sit together, and **Marcus Deel and Priya Raman** must be kept apart |
| triangle | **Nina Alcott** must sit with both Carol Beaufort and Douglas Wren, who must not sit with each other |

Three different shapes on purpose. A model that catches the arithmetic one
often walks straight past the triangle, and the Sep 28 original found a
fourth of its own — which is the better outcome and worth the voiceover if it
happens again.

The other rows carry only notes that any table can honour (vegetarian, new
starter, happy anywhere). **Revised Mon 30 Nov** after her first recording:
the earlier notes (nut allergy, late arrival, hard of hearing, "sit with the
Design team") each became a flag of their own in ChatGPT's answer, and her read
was "too many errors found". The live sheet's Note column C24:C121 was rewritten
to match; the three seeded conflicts are untouched.

### Two names were changed after the first run

`Claude Bissett` became **Camille Bissett**: a guest called Claude on screen
in a piece about asking an AI reads as a joke nobody meant. And `Wren` came
out of the first-name list, because Douglas Wren is one of the three people
the conflicts hang on and a second Wren in the room muddies the read.

### Brand look

Header row lavender `#CECBF6` with deep purple `#3C3489` bold text, frozen,
columns at 200 / 150 / 420 px so the longest note reads without wrapping.

## The December Drive folders

Created Thu 26 Nov, after checking the parent for an existing one — Drive
allows duplicate names and a second `November` had to be trashed last month.
A listing of the parent returned September, October and `November ` only, and
its next page was empty, so nothing existed to collide with.

| Folder | Id |
| --- | --- |
| `December` | `1-5wxcU4RTQyi8OhAJ7qD3UvRoNgTn71w` |
| `December 1` | `1yLIBHMcwXSWFoPiqzW5E0VDmueYLdtV4` |

`December 1` inherits **`anyoneWithLink: reader`**, checked rather than
assumed, so a recording she drops in it downloads from here without her
having to share anything.

## `client_appreciation_evening.py` — Wed 2 Dec, the ROI redo

**Client Appreciation Evening — Objectives and Results**, a Google Sheet in
`Reels > December > December 2` (folder `136nDPyecsZ8BEYwrO6lETDAlHGjPtNJy`, file
`1LdPMd8A804GSn8WZsfhDCRGRUy3Bx2ZNIDnNpJNsVxM`), two tabs: "Objectives (agreed
Sep 1)" and "Results" (the numbers, then 75 survey comments).

**Built Tue 1 Dec, a day and a half late.** The guide's CC line asked for it by
Mon 30 morning; it was found missing on the Tue 1 audit, and the December 2
folder did not exist either. Her recording depends on it.

`main()` recomputes and asserts every figure: 168 of 212 registered attended
(79%), 121 of the 150 priority target (81%) **while 168 > 150** (the trap),
31 meetings against 25, 63 of 75 yes (84%), and the 75 comments split 14 / 9 /
6 / 46. The 14 "too loud" comments are worded differently each time and the 46
general ones are asserted free of the other categories' keywords. 63 yes / 12
no, with nine of the 12 nos on the loud comments and three neutral ones.

## `leadership_forum_beo.py` — Thu 3 Dec, the venue-check Reel

**Leadership Forum — BEO and Production Schedule**, a Google Doc (brand colours,
two tables) in `Reels > December > December 3` (folder
`12SlcvBCcbjVzN5WgcUiXAMdmE7s3Ms77`, doc `1ikXCgah_-bmasVCgJ-t0IFfXhtA7x6tQFbeaSYAg_00`).
Fictional company (Halden Group), venue never named.

**Built Tue 1 Dec, a day after its Mon 30 deadline**, found on the same audit as
the Wed 2 sheet. `main()` asserts the guide's checks: the BEO has one 8ft
registration table and says nothing at all about power (a missing line is the
harder catch), the schedule needs two tables, 6 iPads and a badge printer there
all needing power, and every other line matches (access 6:00, setup 2h30 -> ready
8:30, doors 8:30, keynote 9:00, Wi-Fi, podium wired line).

## `holiday_party_vendor_arrivals.py` — Fri 4 Dec, the setup-times redo

**Holiday Party — Vendor Arrivals**, a Google Sheet in `Reels > December > December 4`
(folder `1C_EnokpcXb1_NcjCwd5Gc6JJeTyKwcp4`, file `107CJ3KCw7EZ6CymQhe0iqlmIrJquN2K7KI-2eGS_LeY`),
eight vendors, doors 6:00pm. **Built Tue 1 Dec, a day after its Mon 30 deadline.**

`main()` asserts: only the photo booth is past doors (ready 6:15pm), the florist
lands exactly on 6:00pm, the DJ has exactly 15 minutes spare (not less than 15,
so not flagged), and the photo booth and registration share the foyer 5:15-5:30pm.

**The Space column is refined from the guide's.** The guide writes "ballroom"
for rentals, lighting and the florist, which on its own times puts several
vendors in the same room at once (rentals and lighting 2:30-3:00; caterer, bar,
florist and DJ from 4:30). A literal AI reads that as extra overlaps and floods
the answer — the "too many errors found" she called out on the Mon 30 seating
take. So the ballroom entries name each vendor's zone (floor, trusses, bar,
tables, stage, catering stations) and the foyer stays "foyer", so the single real
overlap is the only one. Times and setup minutes are the guide's, untouched.


## conference_site_visit.py — Sun 6 Dec Reel

The venue coordinator's emailed reply to six technology questions for a
fictional 300-guest conference (Brightwater Summit; venue never named).
Asserts the guide's split: 2 answered (Wi-Fi, $350 podium hardline), 2 vague
(100 Mbps shared; "our IT team will be on site"), 2 not answered (corporate
laptops/firewall; ports/VPN). Google Doc in `December 6`
(`1Duf7lN31CGnhRDEVuFyZ1j4f1Jyuzvrh`), doc id
`1yozf100c4E04GbGdJnclCiqrxHADuyMfeqy3LNQQWAE`, anyoneWithLink reader.

## `next_year_vendor_contracts.py` — Tue 15 Dec, THE AI FIX #3

**Next Year Vendor Contracts**, a Google Doc in `Reels > December > December 15`
(folder `1l4zP2YOjNUOGrdCiqeZkOBivr6v2M1gS`, doc `14gN-fPp_qw5ZyuZ7L2uqfY3Ay3WBfbY1XORqqAEb45w`,
anyoneWithLink reader, read back after upload). **Built Mon 14 Dec at 6:50am, a day
after its Sun 13 deadline**, found on the daily audit; she records by 3pm.

Six contracts by role (venue, caterer, florist, photographer, DJ, rentals) for one
event on Sat 12 Jun 2027, 12 payments, **$45,400** in total. `main()` asserts every
deposit + balance, the monthly totals (Jan 7,000 / Feb 1,300 / Mar 1,600 / Apr 3,300 /
May 28,300 / Jun 3,900) and that exactly **two** same-week pairs exist (Jan 18 + 20
deposits; May 26 + 28 balances) with no other pair within 7 days, so "same week" has
one reading. The December 15 folder did not exist; created after a title search
returned nothing.

## `event_notes_and_survey.py` — Thu 17 Dec, THE AI FIX #4

**Event Notes and Survey**, a Google Doc in `Reels > December > December 17` (folder `1qTMSltTH4l8sJ38K-0lP9wZdQZGVkWQx`,
doc `17K68suJ4PlSCvkS0t-NssEePKEFwJ-x9-W3Tgtvq15U`, anyoneWithLink reader, read back after upload). **Built Tue 15 Dec**, the day its
guide line was due; the folder did not exist (title search returned nothing). One generic one-day event, 180 attendees, no name or
venue: notes from four places (run-of-show margins, texts, a voice memo, emails) plus 40 survey answers.

`main()` asserts: 40 responses (22%), ratings 19/14/4/2/1 so the average is exactly 4.2, 34 yes / 4 maybe / 2 no (85%), best part
15/12/8/5, one thing to improve 11/9/8/6/6, and that every free-text answer matches exactly one improvement category. The notes carry
the same facts (registration line, cold room, Wi-Fi drops, 12 vegetarian meals short) and no number that contradicts the survey.

## This Year's Events (THE AI FIX, Tue 29 Dec)
`this_year_events.py` writes `this_year_events.csv`: ten generic events (no names, venues or clients), dates in 2026 and guest counts; every count is asserted in code (1,360 guests, fall conference the largest at 300, all weekdays, no shared dates, and at least one pair of events whose standard deadlines fall in the same week so the prompt's "flag any two deadlines in the same week" has something to find). Drive converts the CSV to a Google Sheet in `December 29` (folder `1WzdBWdXI3aXS0Ou3x2XfijhhsdCJMdr1`; sheet `1ls8X0A5Hcc4AV0-V3r0h0Cd0YqlajmruCSWl63wBs8E`, created Fri 25 Dec).
