STATUS: PASS
RIPPLE: none
Line: delta ss:physical-education-grades-k-to-2

Read docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md in full and data/plans/physical-education-grades-k-to-2/days.csv
(every grade 2 day, 161 to 240, in full with goals and the health/SEL-facing notes; K days 60, 61, 113, 115 for the
health K links) against the frame as it stands (unchanged by read 1: 0 FIRM, no edit) and the current rows of
data/progressions/physical-education.csv grade 2 and data/progressions/health.csv grade K (whole new slices in the
frame's parent diff, so every row treated as possibly changed). All 15 grade 2 rows are taught and checked in the
units and days the frame gives; each day's owned and `~` codes match the row's standard field; retrieval matches
assumes; row notes hold in the days: dry-land water only with the row's skill task (life jacket and reach rescue) and
knowledge task (one rule, one swimming idea), health's water rules and energy-snack sort retrieved first (days 229,
193), team talk in health's five conflict steps word for word (days 183, 185, 189), stretch only after the warm-up and
at naming level, tag with no elimination, private goals, no body or food judgment. Day 60 retrieves health's
k-pa-move-every-day fact and the calm-down card's K and grade 1 forms agree with k-meh-calm-body. Timing and weeks
unchanged. `python3 -X utf8 scripts/sequence.py check physical-education-grades-k-to-2`: 0 failures. No hard fault.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| days.csv day 199 (and scope-and-sequence.md:240) | SOFT | Unit 18's knowledge prompt (pick a snack and a drink, say what to drink while playing) is not the row's named task (sorts a picture set into "gives energy for play"); same as the frame's SOFT, checks PE's taught part, no contradiction | Follows any frame change; else none |
| days.csv day 219 | SOFT | `retrieves` lists g1-dance-ideas, which g2-dance-sequence does not assume (only g1-dance-moves); harmless extra retrieval | Optional: drop g1-dance-ideas or keep as review |
| days.csv day 230-231, 233 | SOFT | The throw rescue is taught beyond the row's reach rescue (not assessed); matches the frame | None needed |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: none
The read found 0 FIRM. Fixed in the scope and re-checked: none

<!-- read-hashes {"ss:physical-education-grades-k-to-2": {"data/plans/physical-education-grades-k-to-2/days.csv": "6a4b5b8947787d32", "docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md": "e7cb37915e9a2e35"}} -->
<!-- read-kind delta -->
