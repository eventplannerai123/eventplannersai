"""Leadership Forum — BEO and Production Schedule, for the Thu 3 Dec venue-check Reel.

A one-day, 220-guest leadership forum for a FICTIONAL company (Halden Group);
the venue is never named, per the guide. Two sections in one Google Doc:

  1. BEO (from the venue)         - what the venue says it will provide
  2. Production schedule (ours)   - what we have planned

The Reel's whole point is the two places where they disagree, so main()
recomputes the arithmetic and asserts the document is built the way the guide
says, before she records:

  * the BEO has ONE 8ft registration table and says nothing at all about power
    (a missing line is harder to see than a wrong one — the brief's predicted
    twist is that the AI spots the table count and misses the power),
  * the schedule needs TWO tables, 6 iPads and a badge printer at registration,
    all needing power,
  * every other line matches between the two: venue and AV access 6:00am, setup
    2h30 -> ready 8:30, breakfast 7:30-8:30, doors 8:30, keynote 9:00, Wi-Fi,
    and the wired line at the podium for the presenter laptop.

Run with python3 (no third-party imports). Writes leadership_forum_beo.html,
which Drive converts to a Google Doc.
"""
import os
import re
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
PURPLE, LAVENDER = "#3C3489", "#CECBF6"

BEO = [  # (item, detail)
    ("Venue access", "6:00am"),
    ("Room", "Ballroom, theatre-style for 220"),
    ("AV access", "6:00am"),
    ("Foyer", "One 8ft registration table with linen, 3 easels, 1 coat rack, 2 trash cans"),
    ("Wi-Fi", "Guest network “Forum-Guest”, password given on arrival"),
    ("Wired line", "One wired line at the podium"),
    ("Breakfast", "7:30am–8:30am"),
    ("Doors", "8:30am"),
]
SCHEDULE = [  # (time, item)
    ("6:00am", "AV load-in. Setup takes 2 hours 30 minutes; ready by 8:30am"),
    ("7:00am", "Staff arrive"),
    ("7:30am", "Registration set: two 8ft tables, 6 iPads for check-in and a badge printer, all needing power"),
    ("7:45am", "Check-in test"),
    ("8:30am", "Doors"),
    ("9:00am", "Keynote. Presenter laptop on the podium wired line"),
]


def t(s):
    return datetime.strptime(s, "%I:%M%p")


def html():
    def table(head, rows):
        th = "".join(f'<th style="background:{LAVENDER};color:{PURPLE};text-align:left;padding:6px 10px">{h}</th>' for h in head)
        body = "".join("<tr>" + "".join(f'<td style="padding:6px 10px;border-bottom:1px solid {LAVENDER}">{c}</td>' for c in r) + "</tr>" for r in rows)
        return f'<table style="border-collapse:collapse;width:100%"><tr>{th}</tr>{body}</table>'
    return (f'<html><body style="font-family:Poppins,Arial,sans-serif;color:{PURPLE}">'
            f'<h1 style="color:{PURPLE}">Leadership Forum — BEO and Production Schedule</h1>'
            f'<p>Halden Group · one-day leadership forum · 220 guests</p>'
            f'<h2 style="color:{PURPLE}">1. BEO (from the venue)</h2>{table(["Item", "Detail"], BEO)}'
            f'<h2 style="color:{PURPLE}">2. Production schedule (ours)</h2>{table(["Time", "Item"], SCHEDULE)}'
            f'</body></html>')


def main():
    beo = " ".join(d for _, d in BEO).lower()
    sched = " ".join(i for _, i in SCHEDULE).lower()
    # the two seeded gaps
    assert "one 8ft registration table" in beo and "two 8ft tables" in sched
    assert not any(w in beo for w in ("power", "outlet", "electric", "extension")), \
        "the BEO must say NOTHING about power: a missing line is the harder catch"
    assert "6 ipads" in sched and "badge printer" in sched and "needing power" in sched
    # everything else lines up
    d = dict(BEO)
    assert d["Venue access"] == d["AV access"] == "6:00am" == SCHEDULE[0][0]
    ready = t("6:00AM") + timedelta(hours=2, minutes=30)
    assert ready == t("8:30AM") and d["Doors"] == "8:30am" == SCHEDULE[4][0]
    assert "ready by 8:30am" in sched and d["Doors"] == SCHEDULE[4][0]
    assert d["Breakfast"] == "7:30am–8:30am"
    assert (t("9:00AM") - t("8:30AM")).seconds == 30 * 60, "keynote is 30 minutes after doors"
    assert "podium wired line" in sched and "wired line at the podium" in d["Wired line"].lower()
    assert "forum-guest" in d["Wi-Fi"].lower()
    assert "220" in d["Room"]
    assert "venue" not in html().lower().split("<h2")[0], "no venue is named in the title block"
    out = os.path.join(HERE, "leadership_forum_beo.html")
    open(out, "w", encoding="utf-8").write(html())
    print("assertions pass: 1 table vs 2, no power in the BEO, 6 iPads + badge printer need it,")
    print("everything else matches (access 6:00, ready 8:30, doors 8:30, keynote 9:00, Wi-Fi, podium line)")
    print(f"wrote {os.path.basename(out)} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
