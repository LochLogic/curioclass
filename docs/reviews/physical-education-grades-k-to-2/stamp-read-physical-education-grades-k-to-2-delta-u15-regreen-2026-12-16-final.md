STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:15
RIPPLE: none

The change switches the day 161 baseline, the day 169 marking and the day 170 grouping to the shown / shown with help / not yet seen scale. It rewrites the day 169 timing: the Sam prompt is read in warm-up, and each turn is 15 s of performing plus 15 s of private answering. It rewrites the 20-minute-period variant (staggered performances on separate short lanes, 45 s of parallel private reasons by sign, drawing or aid, a fallback when only one lane fits). The arithmetic holds and the scale matches DEFAULTS.md and days.csv. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s15.md:87 | SOFT | "launching every ten seconds with a clear view of all three cues" depends on a short-lane sequence lasting under about 10 s. If one runs longer, the teacher watches two children's cues at once. | State the lane length, or say "launch the next child when the previous one holds". |
| s15.md:83 | SOFT | Line 83 reads the prompt aloud in warm-up, while field 5 (line 54) says "Ask the knowledge question privately in the same visit". These are compatible (the answer is private), but the wording could be read as two different procedures. | "Read Sam's prompt to all during warm-up; take each answer privately in the visit." |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 169: 2+5+18+3+1+1 = 30 minutes. Each group: 5 x (15 + 15) + 30 = 180 s, and 6 groups = 18 min.
- 20-minute period: 2+2+12+2+1+1 = 20. Six visits x (60 + 45 + 15 s) = 12 min.
- Day 170: 2+5+18+3+1+1 = 30.
- The scale on lines 8, 83, 85 and 121 matches DEFAULTS.md. Line 121 matches the days.csv day 169 note. The baseline (day 161) and the check use the same scale for landing and hold.
- The knowledge item (stretch reason) was taught on days 164 and 165, before day 169.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:15": {"docs/courses/physical-education-grades-k-to-2/s15.md": "7228ad8ae99da2a7"}} -->
<!-- read-kind delta -->
