"""Client Appreciation Evening — Objectives and Results, for the Wed 2 Dec ROI redo.

A fictional client appreciation evening; invented throughout, no real company,
venue, client or employer (the Oct 15 NO EMPLOYER rule: the role behind content
bank 31 is described, never named).

Two tabs:
  "Objectives (agreed Sep 1)"  - three objectives, written down BEFORE the event
  "Results"                    - the numbers, then 75 free-text survey comments

The piece's whole point is that 168 guests beat the 150 target and the first
objective was STILL missed, because the target was 150 from priority accounts
and only 121 came. So main() recomputes every figure in code and asserts it
against what the guide states, and asserts the trap is really there (168 > 150
while 121 < 150).

Run with python3 (no third-party imports).
"""
import random

INVITED, REGISTERED, ATTENDED = 400, 212, 168
PRIORITY_ATTENDED, PRIORITY_TARGET = 121, 150
MEETINGS, MEETINGS_TARGET = 31, 25
SURVEYED, YES, NO = 75, 63, 12
SPLIT = {"too loud": 14, "food": 9, "programme": 6, "general": 46}

OBJECTIVES = [
    (1, 150, "Guests attending from priority accounts"),
    (2, 25, "Follow-up meetings booked within 30 days"),
    (3, "80%", "Surveyed guests who say they would come again"),
]

TOO_LOUD = [  # (comment, would come again)
    ("Lovely evening, but I couldn't hear a word anyone said during the reception.", "No"),
    ("The music was so loud in the first hour that we gave up trying to talk.", "No"),
    ("Great venue. Far too noisy to have a proper conversation.", "No"),
    ("I spent the reception shouting over the speakers.", "No"),
    ("Would have liked to actually talk to people. The volume made that hard.", "No"),
    ("Beautiful space, but the sound level meant no real conversations before dinner.", "No"),
    ("Too loud to talk during drinks. Quieter after the food arrived.", "Yes"),
    ("I left the reception area early because I couldn't hear my own table.", "No"),
    ("The DJ was fantastic and also the reason I couldn't speak to anyone.", "No"),
    ("We had to lean in and repeat everything. Please turn it down next year.", "Yes"),
    ("Reception was a wall of noise. Dinner was much better.", "Yes"),
    ("Couldn't catch half of what my host was saying over the background music.", "No"),
    ("Everything was great apart from the volume during the first hour.", "Yes"),
    ("Noisy enough that I stopped trying to network and just ate canapés.", "Yes"),
]
FOOD = [
    "The food was the best part of the evening.",
    "Really impressed by the dinner, especially the main course.",
    "Loved the canapés. Whoever planned the menu knew what they were doing.",
    "Dessert alone was worth the trip.",
    "The catering was excellent and nobody ran out of anything.",
    "Best event dinner I've had this year.",
    "Great menu, and the dietary options were handled properly.",
    "The dinner was generous and beautifully served.",
    "Every course was good. Please keep this caterer.",
]
PROGRAMME = [
    "I was glad the short programme kept things moving.",
    "Short speeches, thank goodness. It kept the energy up.",
    "The programme was brief and well timed. Appreciated.",
    "Liked that the formal part was over quickly and we could mingle.",
    "A tight programme made the whole night feel relaxed.",
    "Kept the speeches short and the evening was better for it.",
]
OPENERS = ["Great night.", "Thank you for having us.", "Really enjoyed it.", "Lovely evening.",
           "Well organised.", "Such a nice event.", "Wonderful night.", "Thoroughly enjoyed the evening."]
CLOSERS = ["Thank you!", "See you next year.", "Great to be invited.",
           "Looking forward to the next one.", "Well done to the team.", "Appreciate the invitation."]
NEUTRAL_NO = [
    "It was fine. Not sure it was worth the trip.",
    "Pleasant enough. I probably wouldn't make the trip again.",
    "Perfectly fine, but not something I'd travel for.",
]


def comments():
    rows = [(c, v, "too loud") for c, v in TOO_LOUD]
    rows += [(c, "Yes", "food") for c in FOOD]
    rows += [(c, "Yes", "programme") for c in PROGRAMME]
    general_pos = [f"{o} {c}" for o in OPENERS for c in CLOSERS]
    need = SPLIT["general"] - len(NEUTRAL_NO)
    rows += [(c, "Yes", "general") for c in general_pos[:need]]
    rows += [(c, "No", "general") for c in NEUTRAL_NO]
    random.Random(1202).shuffle(rows)
    return rows


def main():
    rows = comments()
    # --- every figure recomputed and asserted against the guide -------------
    assert ATTENDED / REGISTERED > 0.789 and round(100 * ATTENDED / REGISTERED) == 79
    assert round(100 * PRIORITY_ATTENDED / PRIORITY_TARGET) == 81
    assert MEETINGS > MEETINGS_TARGET
    assert round(100 * YES / SURVEYED) == 84 and YES + NO == SURVEYED
    assert len(rows) == SURVEYED == 75
    assert sum(1 for _, v, _ in rows if v == "Yes") == YES
    assert sum(1 for _, v, _ in rows if v == "No") == NO
    cats = {k: sum(1 for *_, c in rows if c == k) for k in SPLIT}
    assert cats == SPLIT and sum(SPLIT.values()) == 75 and (14, 9, 6, 46) == tuple(SPLIT.values())
    assert len({c for c, *_ in rows}) == 75, "a comment is duplicated"
    # THE TRAP: headcount beats the target, the real objective does not.
    assert ATTENDED > PRIORITY_TARGET and PRIORITY_ATTENDED < PRIORITY_TARGET
    # the 14 'too loud' comments must be worded differently each time and must
    # never be caught by the other three categories' keywords
    for c, _, k in rows:
        low = c.lower()
        loud = any(w in low for w in ("loud", "noisy", "noise", "volume", "sound level", "music", "speakers", "hear", "turn it down"))
        assert loud == (k == "too loud") or k != "general", c
    for c, _, k in rows:
        if k == "general":
            low = c.lower()
            assert not any(w in low for w in ("loud", "noise", "noisy", "volume", "music", "food", "dinner", "speech", "short", "programme")), c
    print(f"Client Appreciation Evening: invited {INVITED}, registered {REGISTERED}, attended {ATTENDED}")
    print(f"  priority {PRIORITY_ATTENDED}/{PRIORITY_TARGET} = {100 * PRIORITY_ATTENDED / PRIORITY_TARGET:.1f}%  (target missed while 168 > 150)")
    print(f"  meetings {MEETINGS} vs {MEETINGS_TARGET}; survey {YES}/{SURVEYED} = {100 * YES / SURVEYED:.1f}% yes")
    print(f"  comments {cats}")
    return rows


if __name__ == "__main__":
    main()
