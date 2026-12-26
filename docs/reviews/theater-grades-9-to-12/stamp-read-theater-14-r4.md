STATUS: PASS
Line: unit theater-grades-9-to-12 14

The plan as it now stands is byte for byte the copy tested in the third read, so exactly the three lines named there changed since that read (103, 196 and 203) and nothing else did. Those lines were read again against their guide, the scene and the rules around them. For the rest of the plan this report carries the findings of the third read, which covered every line of the same text. No FIRM fault is left. One SOFT gap remains.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/theater-grades-9-to-12/s14.md:202 | SOFT | replay and place | The row for one scene left out has the gap just closed in line 203: a student who owes a moment of their own on day 433 is told to stay inside, while owed moments are played outside. | Swap `On day 433 the student stays inside with the class's tasks while moments are replayed outside.` for `On day 433 the student stays inside with the class's tasks while moments are replayed outside, unless the moment is their own.` |

Counts: 0 FIRM, 1 SOFT.

For the layer above: none.
For the layers below: section plans print the model issue page as it now stands, and hold replays on day 433 outside the door.

Checked in this read:
- Line 103, the issue page, against the `TH:Re9.1.IIIc` guide. The model has all five pieces: the issue and its line; a person and how it could affect them; a side with a reason from the scene ("At midnight there is no town to sweep for"); the other side with its reason ("My grandfather painted it"); a comparison with because ("Nobody asked me about the name"). The page frame now asks for the "how" in (2). The change adds a line of speech to the model, and its 2 minutes on day 419 still hold.
- Line 196, the late-work rule. A second try at a debate uses the Enfield page's issue, which can be argued from unit 11's scene. The model's own issue stays unused, and a swap student has something new to write. The order of open work and the rule on the two unseen works are unchanged.
- Line 203, the Enfield company on day 433. A member who owes a moment plays it outside; it agrees with day 431's clock and with the late-work rule. Nobody has a scene read aloud to them.
- The day list against days.csv (goal, kind, codes): 35 rows, none differ. "Bare feet" there is with the lead and is not counted.
- The fix above was tested on a copy: the old text occurs once, and the file check gives 0 failures. It is in field 5, which is not counted.

Carried from the third read, same text:
- Every clock, full and short, adds to 45, and the short-path rounds and teacher minutes of days 411, 419 and 427 fit.
- Samples agree with their guides. Cue sheets, evenings of marking, the goal map, the error register and safe use agree with the rest.
- Leave-outs, day by day on both paths, and a late asker: hold, apart from the row above.
- *Sovereignty*: claims are attributed, both sides are given, the Cherokee Nation is written of as living, no line of the play is copied, and the content notes match in English and Spanish.
- Pages: 25 opened in the second read and 2 in the third. None was opened again for this read, since no sourced claim changed. Arena Stage's own page (browser check) and the closed sites were not opened.
Not checked: section plans, days, items (none written).
unitplan.py check: 0 failures on s14.md (1,573 words counted, cap 1,600).

<!-- read-hashes {"unit:theater-grades-9-to-12:14": {"docs/courses/theater-grades-9-to-12/s14.md": "a46107568f166751"}} -->
