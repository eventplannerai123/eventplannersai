"""Next Year Vendor Contracts, the demo file for THE AI FIX #3 (Tue 15 Dec).

Six vendor contracts for next year, by role only (no vendor names, no event type,
per the broad-tutorial rule), each with a deposit, a balance and due dates, all in
one Google Doc. The prompt asks the AI for one row per payment, sorted by due date,
totalled by month, and flagging any two payments due in the same week.

main() asserts every figure before she records, so the answer can be checked:
  * 6 contracts, 12 payments, grand total $45,400
  * each contract's deposit + balance equals its stated total
  * exactly TWO same-week pairs, and no other pair of payments within 7 days of each
    other (so "same week" cannot be read two ways and flood the answer with extra flags):
      - Jan 18 venue deposit + Jan 20 caterer deposit
      - May 26 caterer balance + May 28 photographer balance
  * monthly totals: Jan 7,000 / Feb 1,300 / Mar 1,600 / Apr 3,300 / May 28,300 / Jun 3,900
  * the first payments fall in January (the guide: "deposits start in January")

Run with python3 (stdlib only). Writes next_year_vendor_contracts.html, which Drive
converts to a Google Doc.
"""
import os
from collections import defaultdict
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
PURPLE, LAVENDER = "#3C3489", "#CECBF6"
EVENT = date(2027, 6, 12)  # a Saturday

# role, total, deposit, deposit due, balance, balance due
CONTRACTS = [
    ("Venue",         16000, 4000, date(2027, 1, 18), 12000, date(2027, 5, 14)),
    ("Caterer",       14500, 3000, date(2027, 1, 20), 11500, date(2027, 5, 26)),
    ("Florist",        5200, 1300, date(2027, 2, 12),  3900, date(2027, 6, 7)),
    ("Photographer",   4000, 1000, date(2027, 3, 5),   3000, date(2027, 5, 28)),
    ("DJ",             2400,  600, date(2027, 3, 22),  1800, date(2027, 5, 3)),
    ("Rentals",        3300, 1100, date(2027, 4, 9),   2200, date(2027, 4, 23)),
]


def fmt(d):
    return d.strftime("%B %-d, %Y")


def usd(n):
    return f"${n:,}"


def payments():
    out = []
    for role, total, dep, dep_due, bal, bal_due in CONTRACTS:
        out.append((role, dep, dep_due, "deposit"))
        out.append((role, bal, bal_due, "balance"))
    return sorted(out, key=lambda p: p[2])


def html():
    blocks = ""
    for role, total, dep, dep_due, bal, bal_due in CONTRACTS:
        blocks += (
            f'<h2 style="color:{PURPLE}">{role} contract</h2>'
            f'<p>Agreement for services on Saturday, {fmt(EVENT)[:-6]}, {EVENT.year}. '
            f'The total fee is <b>{usd(total)}</b>. A deposit of <b>{usd(dep)}</b> is due '
            f'<b>{fmt(dep_due)}</b> to hold the date. The remaining balance of <b>{usd(bal)}</b> '
            f'is due <b>{fmt(bal_due)}</b>. Payments are non-refundable once made.</p>'
        )
    return (f'<html><body style="font-family:Poppins,Arial,sans-serif;color:{PURPLE}">'
            f'<h1 style="color:{PURPLE}">Next Year Vendor Contracts</h1>'
            f'<p style="background:{LAVENDER};padding:8px 12px">Six signed vendor contracts for one event on '
            f'Saturday, {fmt(EVENT)[:-6]}, {EVENT.year}.</p>{blocks}</body></html>')


def main():
    assert len(CONTRACTS) == 6
    assert [c[0] for c in CONTRACTS] == ["Venue", "Caterer", "Florist", "Photographer", "DJ", "Rentals"]
    for role, total, dep, dep_due, bal, bal_due in CONTRACTS:
        assert dep + bal == total, f"{role}: {dep}+{bal} != {total}"
        assert dep_due < bal_due < EVENT, role
    pays = payments()
    assert len(pays) == 12
    assert sum(p[1] for p in pays) == sum(c[1] for c in CONTRACTS) == 45400
    # first payments are in January
    assert pays[0][2].month == 1 and pays[0][2].year == 2027
    # monthly totals
    months = defaultdict(int)
    for _, amt, d, _ in pays:
        months[d.month] += amt
    assert dict(months) == {1: 7000, 2: 1300, 3: 1600, 4: 3300, 5: 28300, 6: 3900}, dict(months)
    assert sum(months.values()) == 45400
    # exactly two same-week pairs; no other pair within 7 days
    same_week = set()
    for i in range(len(pays)):
        for j in range(i + 1, len(pays)):
            a, b = pays[i], pays[j]
            gap = (b[2] - a[2]).days
            iso_same = a[2].isocalendar()[:2] == b[2].isocalendar()[:2]
            if iso_same:
                same_week.add((a[0], a[3], b[0], b[3]))
            elif gap <= 7:
                raise AssertionError(f"ambiguous gap: {a} / {b}")
    assert same_week == {("Venue", "deposit", "Caterer", "deposit"),
                         ("Caterer", "balance", "Photographer", "balance")}, same_week
    # no vendor names, no event type, no real names
    h = html().lower()
    for banned in ("wedding", "gala", "conference", "bride", "harbor"):
        assert banned not in h, banned
    out = os.path.join(HERE, "next_year_vendor_contracts.html")
    open(out, "w", encoding="utf-8").write(html())
    print("assertions pass: 6 contracts, 12 payments, total $45,400, deposits start Jan 18,")
    print("monthly totals Jan 7,000 / Feb 1,300 / Mar 1,600 / Apr 3,300 / May 28,300 / Jun 3,900,")
    print("two same-week pairs: Jan 18+20 (venue, caterer deposits), May 26+28 (caterer, photographer balances)")
    print(f"wrote {os.path.basename(out)} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
