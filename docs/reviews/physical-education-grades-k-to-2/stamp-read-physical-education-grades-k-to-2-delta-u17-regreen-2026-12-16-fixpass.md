STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:17
RIPPLE: none

The diff switches the marking scale to shown, shown with help, not yet seen (field 5 marking line, day 190 response, day 189 table row) and rewrites the day 189 visit timing (field 5 and field 7) into two "response waves" where one child speaks per wave and the rest must sign each team-talk step in paced ten-second intervals. The scale switch is correct and agrees with DEFAULTS.md and frame.md (shown with help covers partial or prompted work). The wave design could not run with one adult: with one oral speaker per wave, 12 children (plus 4 closure and opening turns) can say the five steps, and the text itself sends the remainder to a second adult or the lead; no step signs are taught in the unit, so speaking children have no real signed route. Fixed by returning to one-at-a-time private accounts that fit the three-minute visit.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s17.md:38 | FIRM | Day 189 knowledge waves let one child speak per wave; the rest must sign five untaught steps. About 14 of 30 children cannot be heard in the minutes without a second adult (the line admits it). | Five private 20-second accounts, others marching out of earshot; 50 + 100 + 30 = 180 s; closure for any unfinished account. |
| s17.md:86 | FIRM (same fault) | "Use the two response waves" pointed at the removed waves. | "Hear the accounts one child at a time as in field 5 and mark each as it is given." |
| s17.md:88 | FIRM (same fault) | 20-minute path: one 50-second screened wave for five complete accounts, extra speakers sent to "concurrent access". | 25 s motor + 5 x 15 s private accounts + 20 s = 120 s; unfinished accounts at closure. |
| s17.md:52 | SOFT | "Partial sequences are shown with help, no relevant step is not yet seen" is a comma splice. | Not changed. |

Counts: 3 FIRM (one fault in three lines), 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- 30-minute day 189: 3 + 2 + 3 + 18 + 2 + 2 = 30; six visits of 180 s; new visit 50 + 5 x 20 + 30 = 180 s.
- 20-minute path: 2 + 1 + 2 + 12 + 2 + 1 = 20; six 120-s visits = 12 min; 25 + 75 + 20 = 120 s.
- Meets answer for row 7 is about 25 words, roughly 12 to 15 s of child speech, fits 20 s.
- Scale wording matches DEFAULTS.md line 11, frame.md Assessment and the days.csv day 189 note.
Fixed and re-checked:
1. s17.md:38 day 189 visit rewritten to individual private accounts.
2. s17.md:86 day 189 marking sentence pointed to the individual accounts.
3. s17.md:88 20-minute check visit re-timed with private 15-second accounts.
unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s17.md

<!-- read-hashes {"unit:physical-education-grades-k-to-2:17": {"docs/courses/physical-education-grades-k-to-2/s17.md": "ab28522b971c37ee"}} -->
<!-- read-kind delta -->
