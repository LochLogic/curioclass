STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:11
RIPPLE: none

Re-read after the fourth set of fixes, against the text as it stands now. The short-day line now says "Reoffer unseen turns on 121", which is clearer than "misses", since a missed hit is not a missed turn.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s11.md:57 | SOFT | "Show your settled restart" hints at the settling step it scores. The term is taught, so the item still works. | Optional. "Your partner's return fell short. Show what you do before you start again." Change item s11-X117a (items.csv:400) and u11-1.md:41 with it. |

Counts: 0 FIRM, 1 SOFT.

For the layer above: none

For the lower layers: none

Checked:

- The goal, codes and note of every row in the unit plan day list were compared by script with days.csv in the first read and all matched.
- Scope rows compared: day 121 changed in its marking words only (shown, shown with help, not yet seen). Day 122 lists S4.2.9, which fits its calm-step goal. The plan has the same codes. The third and fourth sets of fixes touched no day-list row, code or minute total.
- s11.md:84 and u11-1.md:126 agree on the six-minute watch, five bays and five added practice minutes.
- Fourth set: s11.md:84 read again. "Hear answers later" still agrees with u11-1.md:126, which says later in a private turn.
- Folded closure: 3 waves x 2 sides x 3 tasks x 20 seconds = 6 minutes. Short day 120: 1+2+7+2+8 = 20, or 1+2+9+2+6 = 20 folded.
- Short day 121: 1+2+2+12+2+1 = 20, visit 75+16+18+10 = 119 seconds. Short day 122: 2+2+10+2+4 = 20.
- Day 120: 2+3+12+2+10+1 = 30. Day 121: 2+4+18+6 = 30. The wall request matches item s11-E1.
- Read: the changes, the assessment, marking and day-list parts, the frame row and the scope part for this unit. The rest of the unit plan was not read end to end.

Fixed and re-checked: none.

unitplan.py check: PASS for s11.md.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:11": {"docs/courses/physical-education-grades-k-to-2/s11.md": "36cce1b84b596e80"}} -->
<!-- read-kind delta -->
