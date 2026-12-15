"""Event Notes and Survey, the demo file for THE AI FIX #4 (Thu 17 Dec): "Write the post-event report in 10 minutes."

One generic one-day event (no name, no venue, no event type beyond "one-day event"): messy notes from four places
plus 40 survey answers. The prompt asks for a one-page report: what went well, what to change next time, three numbers
from the survey, and decisions for next year.

main() asserts every survey count before she records, so the AI's three numbers can be checked:
  * 40 responses of 180 attendees (22%)
  * overall rating 1-5: 19 fives, 14 fours, 4 threes, 2 twos, 1 one -> sum 168, average exactly 4.2
  * would attend again: 34 yes, 4 maybe, 2 no -> 85% yes
  * best part: speakers 15, food 12, networking 8, venue 5
  * one thing to improve: registration line 11, room too cold 9, more breaks 8, Wi-Fi 6, nothing 6
  * the notes carry the same facts (registration line, cold room, Wi-Fi dropouts, 12 vegetarian meals short) and use no
    number that contradicts the survey
Writes event_notes_and_survey.html, which Drive converts to a Google Doc.
"""
import os, random
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PURPLE, LAVENDER = "#3C3489", "#CECBF6"
ATTENDEES = 180

NOTES = {
    "From my run-of-show margins": [
        "Doors 8:30. Registration line to the door until 9:10. Two tables, 6 iPads, badge printer jammed 8:50.",
        "Keynote started 9:12, twelve minutes late because of the line.",
        "Coffee ran out 10:20. Refilled 10:35.",
        "Lunch 12:15, hot and on time. Vegetarian short by 12 meals (28 counted, 40 asked for).",
        "Awards ran 15 over, 3:30 to 4:15.",
        "Load-out finished 6:15, twenty minutes early.",
    ],
    "From my text threads": [
        "AV: Wi-Fi dropped twice, about 11:05 and 1:40. Back within five minutes both times.",
        "Several people said the room was freezing before the first session. Facilities turned it up at 10:45.",
        "Photographer asked for a second shot list for the awards. Did not get one in time.",
        "Caterer: wants final counts 7 days out next time, not 3.",
    ],
    "From my voice memo": [
        "Speakers were the hit. People stayed for the last session, which never happens.",
        "Not enough breaks between sessions, people were asking where to sit down.",
        "Networking hour at the end was packed. Could have been longer.",
        "Check-in staff were great but outnumbered.",
    ],
    "From emails": [
        "Client: happy overall, wants the report by Friday, and wants to know the attendee count against the target.",
        "Client asked if the same format works for a half-day version next year.",
        "Venue: confirmed the same date next year is available if we hold it by January 15.",
    ],
}

BEST = ["Speakers"] * 15 + ["Food"] * 12 + ["Networking"] * 8 + ["Venue"] * 5
IMPROVE_TEXT = {
    "Registration line": ["The registration line was far too long.", "Check-in took far too long.", "Add more check-in staff or tables.",
                          "Long line at the registration desk.", "Registration needs a second line.", "Waited a long time to get my badge.",
                          "Check-in was slow.", "The line to register went out the door.", "Too few people on registration.",
                          "Registration was the only real problem.", "Badge printing was slow."],
    "Room too cold": ["The room was freezing.", "Too cold in the morning.", "Bring a jacket, it was very cold.", "The room was too cold until mid-morning.",
                      "Temperature was uncomfortable, too cold.", "Please fix the cold room.", "It was cold all morning.",
                      "Way too cold in the main room.", "The air conditioning was too strong."],
    "More breaks": ["More breaks between sessions, please.", "Needed more breaks.", "Sessions ran back to back, add breaks.",
                    "Longer breaks would help.", "I wanted more time between sessions.", "Add a break in the afternoon.",
                    "More breaks.", "Not enough time to sit down between sessions."],
    "Wi-Fi": ["The Wi-Fi dropped.", "Wi-Fi kept cutting out.", "Internet was unreliable.", "Better Wi-Fi.", "Wi-Fi dropped twice.", "Connection was patchy all day."],
    "Nothing": ["Nothing, it was great.", "Nothing to improve.", "Nothing comes to mind.", "Nothing, thank you.", "Nothing!", "Nothing, really."],
}
IMPROVE = [k for k, n in (("Registration line", 11), ("Room too cold", 9), ("More breaks", 8), ("Wi-Fi", 6), ("Nothing", 6)) for _ in range(n)]
RATING = [5] * 19 + [4] * 14 + [3] * 4 + [2] * 2 + [1] * 1
AGAIN = ["Yes"] * 34 + ["Maybe"] * 4 + ["No"] * 2


def survey_rows():
    rnd = random.Random(1217)
    r, a, b, i = RATING[:], AGAIN[:], BEST[:], IMPROVE[:]
    for x in (r, a, b, i):
        rnd.shuffle(x)
    used = Counter()
    rows = []
    for k in range(40):
        cat = i[k]
        text = IMPROVE_TEXT[cat][used[cat] % len(IMPROVE_TEXT[cat])]
        used[cat] += 1
        rows.append((k + 1, r[k], a[k], b[k], text, cat))
    return rows


def html():
    rows = survey_rows()
    th = lambda hs: "".join(f'<th style="background:{LAVENDER};color:{PURPLE};text-align:left;padding:5px 8px">{h}</th>' for h in hs)
    tr = "".join("<tr>" + "".join(f'<td style="padding:4px 8px;border-bottom:1px solid {LAVENDER}">{c}</td>' for c in row[:5]) + "</tr>" for row in rows)
    notes = ""
    for head, lines in NOTES.items():
        notes += f'<h3 style="color:{PURPLE}">{head}</h3><ul>' + "".join(f"<li>{l}</li>" for l in lines) + "</ul>"
    return (f'<html><body style="font-family:Poppins,Arial,sans-serif;color:{PURPLE}">'
            f'<h1 style="color:{PURPLE}">Event Notes and Survey</h1>'
            f'<p style="background:{LAVENDER};padding:8px 12px">One-day event, {ATTENDEES} attendees. My notes from four places, then the guest survey (40 responses).</p>'
            f'<h2 style="color:{PURPLE}">1. My event notes</h2>{notes}'
            f'<h2 style="color:{PURPLE}">2. Guest survey results (40 responses)</h2>'
            f'<table style="border-collapse:collapse;width:100%"><tr>{th(["#", "Overall (1-5)", "Attend again?", "Best part", "One thing to improve"])}</tr>{tr}</table>'
            f'</body></html>')


def main():
    rows = survey_rows()
    assert len(rows) == 40
    ratings = [r[1] for r in rows]
    assert Counter(ratings) == {5: 19, 4: 14, 3: 4, 2: 2, 1: 1}, Counter(ratings)
    assert sum(ratings) == 168 and sum(ratings) / 40 == 4.2
    assert Counter(r[2] for r in rows) == {"Yes": 34, "Maybe": 4, "No": 2}
    assert 34 / 40 == 0.85
    assert Counter(r[3] for r in rows) == {"Speakers": 15, "Food": 12, "Networking": 8, "Venue": 5}
    assert Counter(r[5] for r in rows) == {"Registration line": 11, "Room too cold": 9, "More breaks": 8, "Wi-Fi": 6, "Nothing": 6}
    # the free text must be unambiguous: each answer matches exactly one category's keywords
    kw = {"Registration line": ("registration", "check-in", "badge", "register"), "Room too cold": ("cold", "freezing", "temperature", "air conditioning"),
          "More breaks": ("break", "time between sessions", "sit down"), "Wi-Fi": ("wi-fi", "internet", "connection"), "Nothing": ("nothing",)}
    for _, _, _, _, text, cat in rows:
        hit = [c for c, ws in kw.items() if any(w in text.lower() for w in ws)]
        assert hit == [cat], (text, hit)
    assert round(40 / ATTENDEES * 100) == 22
    h = html().lower()
    for banned in ("wedding", "gala", "harbor", "forum", "$"):
        assert banned not in h, banned
    out = os.path.join(HERE, "event_notes_and_survey.html")
    open(out, "w", encoding="utf-8").write(html())
    print("assertions pass: 40 responses (22% of 180), average 4.2, 85% would attend again (34/4/2),")
    print("best part 15/12/8/5, improve 11/9/8/6/6, free text unambiguous")
    print(f"wrote {os.path.basename(out)} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
