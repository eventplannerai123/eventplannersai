"""This Year's Events, the demo sheet for THE AI FIX (Tue 29 Dec): "Plan next year's event calendar in 1 prompt."

Ten generic events by type and month only (no names, no venues, no clients, no employers), each with its date, weekday
and guest count. The prompt asks for next year's calendar on the matching dates plus planning deadlines for each event
(venue booked, save the dates out, vendors confirmed, final headcount) and flags any two events with deadlines in the
same week.

main() asserts, before she records:
  * exactly 10 events, one date each, all in 2026 and all dated before Thu 24 Dec (this year's events, already run)
  * guest counts sum to 1,360 and the largest event is the fall conference at 300
  * every event falls on a weekday, and no two events are on the same date
  * the weekday column matches the real calendar
  * at least one pair of events sits close enough that a standard deadline for one (final headcount, 7 days out) lands
    in the same week as a standard deadline for the other (vendors confirmed, 21 days out), so the prompt's "flag any
    two deadlines in the same week" has something to find
Writes this_year_events.csv, which Drive converts to a Google Sheet.
"""
import csv, os
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))

EVENTS = [
    ("Winter kickoff meeting", date(2026, 1, 14), 60),
    ("Spring conference", date(2026, 3, 19), 220),
    ("Client dinner", date(2026, 4, 2), 45),
    ("Product launch", date(2026, 5, 12), 150),
    ("Team offsite", date(2026, 6, 4), 35),
    ("Summer reception", date(2026, 7, 22), 120),
    ("Awards luncheon", date(2026, 9, 17), 180),
    ("Fall conference", date(2026, 10, 14), 300),
    ("Holiday party", date(2026, 12, 10), 150),
    ("Year-end dinner", date(2026, 12, 17), 100),
]


def iso_week(d):
    y, w, _ = d.isocalendar()
    return (y, w)


def main():
    assert len(EVENTS) == 10
    assert len({e[1] for e in EVENTS}) == 10, "no two events on the same date"
    assert all(e[1].year == 2026 and e[1] < date(2026, 12, 24) for e in EVENTS)
    total = sum(e[2] for e in EVENTS)
    assert total == 1360, total
    assert max(EVENTS, key=lambda e: e[2])[0] == "Fall conference" and max(e[2] for e in EVENTS) == 300
    assert all(e[1].weekday() < 5 for e in EVENTS), "weekday events only"
    # the prompt's overlap check must have something to find: a final-headcount deadline (7 days out) of one event
    # in the same week as a vendors-confirmed deadline (21 days out) of another
    pairs = []
    for a in EVENTS:
        for b in EVENTS:
            if a is b:
                continue
            if iso_week(a[1] - timedelta(days=7)) == iso_week(b[1] - timedelta(days=21)):
                pairs.append((a[0], b[0]))
    assert pairs, "no overlapping deadline weeks"
    path = os.path.join(HERE, "this_year_events.csv")
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Event", "Date", "Weekday", "Guests"])
        for name, d, n in EVENTS:
            w.writerow([name, d.strftime("%b %-d, %Y"), d.strftime("%A"), n])
        w.writerow([])
        w.writerow(["Total guests", "", "", total])
    print("ok", len(EVENTS), "events,", total, "guests; overlapping deadline weeks:", pairs)


if __name__ == "__main__":
    main()
