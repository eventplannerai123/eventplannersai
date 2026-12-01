"""Holiday Party — Vendor Arrivals, for the Fri 4 Dec setup-times redo.

A 200-guest company holiday party, doors 6:00pm, eight vendors, invented
throughout (the guide asks for "invented vendor names"; none is a real
business). Columns: vendor, arrival, setup time they told us (minutes), space.

THE THREE THINGS THE REEL IS ABOUT, and main() asserts each one:
  * only the photo booth is NOT ready by doors (ready 6:15, 15 minutes after),
  * the florist lands exactly on 6:00 with no buffer,
  * the photo booth and registration share the foyer from 5:15 to 5:30.
AND THREE THINGS IT MUST NOT BE ABOUT: the DJ has exactly 15 minutes to spare,
which is NOT "less than 15", so it must not be flagged; and no other pair of
vendors may share a space at the same time, or the AI will report overlaps the
brief never meant.

**THE SPACE COLUMN IS REFINED FROM THE GUIDE'S, DELIBERATELY.** The guide writes
"ballroom" for rentals, lighting and the florist, which on the guide's own
times would put rentals and lighting in the same room from 2:30 to 3:00 and the
caterer, bar, florist and DJ together from 4:30 to 5:30. A literal reading by
the AI flags all of those, and the Nov 30 recording of the seating redo taught
what that does: "too many errors found". So the ballroom entries name the
zone each vendor actually works in (floor, trusses, bar, tables, stage,
catering stations); the foyer entries stay "foyer" so the one real overlap is
the only overlap. Times and setup minutes are the guide's, untouched.

Run with python3 (no third-party imports).
"""
from datetime import datetime, timedelta

DOORS = "6:00pm"
VENDORS = [  # vendor, arrival, setup minutes, space
    ("Rentals (tables, chairs, linens)", "1:00pm", 120, "ballroom floor"),
    ("Lighting", "2:30pm", 90, "ballroom trusses"),
    ("Caterer", "3:30pm", 120, "kitchen and catering stations"),
    ("Bar", "4:00pm", 75, "ballroom bar"),
    ("Florist", "4:30pm", 90, "ballroom tables"),
    ("DJ", "5:00pm", 45, "ballroom stage"),
    ("Registration (our staff)", "5:00pm", 30, "foyer"),
    ("Photo booth", "5:15pm", 60, "foyer"),
]
GUIDE_READY = ["3:00pm", "4:00pm", "5:30pm", "5:15pm", "6:00pm", "5:45pm", "5:30pm", "6:15pm"]


def t(s):
    return datetime.strptime(s, "%I:%M%p")


def fmt(d):
    return d.strftime("%-I:%M%p").lower()


def ready(arrival, minutes):
    return t(arrival) + timedelta(minutes=minutes)


def main():
    doors = t(DOORS)
    rows = []
    for name, arr, mins, space in VENDORS:
        r = ready(arr, mins)
        rows.append((name, arr, mins, space, r, (doors - r).total_seconds() / 60))
    # the guide's own ready times, in order
    assert [fmt(r[4]) for r in rows] == GUIDE_READY, [fmt(r[4]) for r in rows]
    late = [r[0] for r in rows if r[4] > doors]
    assert late == ["Photo booth"], late
    assert ready("5:15pm", 60) - doors == timedelta(minutes=15)
    florist = next(r for r in rows if r[0] == "Florist")
    assert florist[4] == doors and florist[5] == 0
    dj = next(r for r in rows if r[0] == "DJ")
    assert dj[5] == 15, "the DJ has exactly 15 minutes to spare, so is NOT flagged"
    tight = [r[0] for r in rows if r[5] < 15]       # late or <15 min spare
    assert sorted(tight) == ["Florist", "Photo booth"], tight
    # space clashes: exactly one pair, registration and the photo booth, 5:15-5:30
    clashes = []
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a, b = rows[i], rows[j]
            if a[3] == b[3]:
                lo, hi = max(t(a[1]), t(b[1])), min(a[4], b[4])
                if lo < hi:
                    clashes.append((a[0], b[0], fmt(lo), fmt(hi)))
    assert clashes == [("Registration (our staff)", "Photo booth", "5:15pm", "5:30pm")], clashes
    print("assertions pass: only the photo booth is past doors (6:15pm); the florist lands exactly on 6:00pm;")
    print("the DJ has 15 minutes spare and is not flagged; the only shared space is the foyer, 5:15-5:30pm")
    return [["Vendor", "Arrival", "Setup time they told us (minutes)", "Space"]] + \
           [[n, a, m, s] for n, a, m, s, *_ in rows]


if __name__ == "__main__":
    import json
    print(json.dumps(main(), ensure_ascii=False))
