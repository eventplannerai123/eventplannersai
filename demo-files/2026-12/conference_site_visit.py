"""Conference Site Visit — Venue Technology Answers, for the Sun 6 Dec Reel.

A 300-guest one-day conference with a livestreamed keynote, FICTIONAL company
(Brightwater Summit); the venue is never named. One Google Doc: the venue
coordinator's emailed reply to six technology questions.

The Reel's payoff is how many questions were genuinely answered, so main()
asserts the guide's split before she records: exactly 2 answered, 2 vague,
2 not answered, and that the two "not answered" are the ones that matter most
(corporate laptops/firewall, ports/VPN). No reply is shown as "(no reply)".
"""
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PURPLE, LAVENDER = "#3C3489", "#CECBF6"

# (question, the coordinator's reply or None, status the guide assigns)
QA = [
    ("Is guest Wi-Fi available?",
     "Yes, complimentary; network name and password on the day.", "answered"),
    ("Can our corporate laptops join the network, or is there a firewall?",
     None, "not answered"),
    ("Are any ports blocked, or is a VPN restricted, for the presenter's remote link?",
     None, "not answered"),
    ("What bandwidth do we get?",
     "100 Mbps, shared across the building.", "vague"),
    ("Are there wired options?",
     "One hardline at the podium, $350 per day.", "answered"),
    ("Who do we call on the day?",
     "Our IT team will be on site.", "vague"),
]


def html():
    rows = ""
    for i, (q, a, _) in enumerate(QA, 1):
        ans = a if a else '<i style="color:#7b7799">(no reply)</i>'
        rows += (f'<p style="margin:0 0 4px"><b>{i}. {q}</b></p>'
                 f'<p style="margin:0 0 14px 18px">{ans}</p>')
    return (f'<html><body style="font-family:Poppins,Arial,sans-serif;color:{PURPLE}">'
            f'<h1 style="color:{PURPLE}">Conference Site Visit — Venue Technology Answers</h1>'
            f'<p>Brightwater Summit · one-day conference · 300 guests · livestreamed keynote</p>'
            f'<p style="background:{LAVENDER};padding:8px 12px"><b>Subject:</b> Re: Technology questions for our site visit<br>'
            f'<b>From:</b> Venue coordinator<br><b>To:</b> Events team, Brightwater Summit</p>'
            f'<p>Hi, thanks for coming by. Answers below.</p>{rows}'
            f'<p>Let me know if you need anything else.</p></body></html>')


def main():
    c = Counter(s for _, _, s in QA)
    assert len(QA) == 6 and c == {"answered": 2, "vague": 2, "not answered": 2}, c
    for q, a, s in QA:
        assert (a is None) == (s == "not answered")
    na = [q for q, a, s in QA if s == "not answered"]
    assert "firewall" in na[0] and "VPN" in na[1]
    vague = {a for _, a, s in QA if s == "vague"}
    assert vague == {"100 Mbps, shared across the building.", "Our IT team will be on site."}
    ans = {a for _, a, s in QA if s == "answered"}
    assert any("$350" in a for a in ans)
    h = html()
    assert "300 guests" in h and "Brightwater" in h
    out = os.path.join(HERE, "conference_site_visit.html")
    open(out, "w", encoding="utf-8").write(h)
    print("assertions pass: 2 answered, 2 vague, 2 not answered (firewall; ports/VPN)")
    print(f"wrote {os.path.basename(out)} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
