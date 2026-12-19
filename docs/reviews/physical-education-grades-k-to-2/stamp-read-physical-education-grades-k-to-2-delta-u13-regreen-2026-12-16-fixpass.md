STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:13
RIPPLE: none

The change is a scale-wording switch only: the day 136 baseline, the movement-task and conduct marking guide, and the day 145 and 146 table rows now use shown, shown with help and not yet seen. The middle mark becomes "seen on some tries or only after a cue", which matches the K to 2 meaning in DEFAULTS.md, frame.md and scope-and-sequence.md. The conduct sentence ("shown with help if they do one") keeps its sense. The table rows match days.csv rows 145 and 146. No FIRM. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s13.md:53 | SOFT | For the conduct mark, "shown with help if they do one" stretches "help" to cover a partial handoff. The frame allows this (the middle mark covers partial performance), but the wording could add "or only after a prompt". | Optional: "shown with help if they do one or only after a prompt". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- DEFAULTS.md:11, frame.md:68 and scope-and-sequence.md:51 name the same three marks, with the middle mark covering partial or prompted performance.
- days.csv rows 145 and 146 (Check, codes SHAPE.S1.2.15; SHAPE.S2.2.5, school days 290 and 292, the same notes) match the unit's table rows.
- The day 136 baseline sentence is grammatical and still unscored. The 145 and 146 minutes are untouched (3+4+16+4+3 = 30).
Fixed and re-checked: none. unitplan.py check: PASS (s13.md, no edit).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:13": {"docs/courses/physical-education-grades-k-to-2/s13.md": "f783716f68802fbe"}} -->
<!-- read-kind delta -->
