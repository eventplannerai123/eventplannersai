"""THE AI FIX #2 (Thu 10 Dec) demo file: "Vendor Confirmations" (Google Sheet, brand look).

Broad tutorial (guide, Dec 6): vendors by ROLE only, no event type, guest count or date.
Asserted against the guide's figures: 8 vendors, 3 fully confirmed, 5 with something missing,
and every missing item named so the AI's one-email-per-vendor answer can be checked.
Prints the sheet rows as JSON; the sheet itself was created in Drive December 10 with
mcp__Google_Drive__create_file and filled with mcp__Google_Sheets__update_values.
"""
import json

VENDORS = [
    ("Caterer",       "Menu, arrival time, setup area",                      "Final dietary counts"),
    ("Florist",       "Arrival time, centerpiece count, invoice",            ""),
    ("Rentals",       "Item list, delivery window",                          "Pickup time after the event"),
    ("Audio visual",  "Equipment list, arrival and setup time",              "Power requirements, on-site tech contact"),
    ("Photographer",  "Hours, shot list, arrival time",                      ""),
    ("DJ",            "Arrival time, set times",                             "Do-not-play list sign-off"),
    ("Bar staff",     "Number of bartenders, arrival time",                  "Certificate of insurance, last-call time"),
    ("Transport",     "Pickup times, driver contact, vehicle count",         ""),
]
HEADER = ["Vendor", "Confirmed", "Still missing", "Status"]


def rows():
    out = [HEADER]
    for role, ok, missing in VENDORS:
        out.append([role, ok, missing or "Nothing, fully confirmed", "Missing" if missing else "Confirmed"])
    return out


def check():
    assert len(VENDORS) == 8, "guide: 8 vendors by role"
    full = [v for v in VENDORS if not v[2]]
    assert len(full) == 3, f"guide: 3 fully confirmed, got {len(full)}"
    assert len(VENDORS) - len(full) == 5
    roles = [v[0] for v in VENDORS]
    assert roles == ["Caterer", "Florist", "Rentals", "Audio visual", "Photographer", "DJ", "Bar staff", "Transport"]
    joined = " ".join(" ".join(v) for v in VENDORS).lower()
    for banned in ("guest", "wedding", "gala", "dinner", "date", "december", "$"):
        assert banned not in joined, f"broad tutorial: found {banned!r}"
    print(f"checks pass: {len(VENDORS)} vendors, {len(full)} fully confirmed, {len(VENDORS)-len(full)} missing something")


if __name__ == "__main__":
    check()
    print(json.dumps(rows(), ensure_ascii=False))
