STATUS: PASS
RIPPLE: none

Line read: delta unit:social-studies-grade-4:4

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/social-studies-grade-4/s04.md:94 | SOFT | "Record community identification separately from s04-P71-6 as practice" can be read as "separate from P71-6", when the meaning (as in u04-4/opener.md) is that P71-6 is where the identification is recorded, separately and as practice. | Proposed: "Record the community identification from s04-P71-6 separately, as practice." |
| docs/courses/social-studies-grade-4/s04.md:94 | SOFT | "E3d checks aim and effect" is a bare pointer and does not say that E3d is a day 78 item (Q3). | Proposed: "Day 78's E3d (Q3) checks aim and effect." |

The change is accurate. items.csv has s04-P71-6, a practice item that asks for the historical communities and is keyed "St. Lawrence Iroquoian communities". s04-E3d is the Q3 part that contrasts aim with effect (Cartier's seizure of captives), as s04.md:57 and :72 say. The exit parts, answer, codes and register are unchanged. They still fit the days.csv row 71 goal ("Trace Cartier's voyages and the peoples he met", MA.4.T3.3) and do not contradict the day 71 teacher note (s04.md:157).

## Fixed and re-checked
none (no FIRM)

## For the layer above
none

## For the layers below
- The days.csv `shows` column for day 71 maps "the peoples he met" to s04-E3d, which tests aim against effect, not naming the peoples Cartier met. Identifying the peoples happens only in practice (P71-6). The day layer should confirm that this mapping is what it intends.

## Checked / not checked
Checked: the diff hunk at s04.md:94 and its context (lines 94, 102, 119, 157, 214); the days.csv row 71 scope columns; s04-P71-6 and s04-E3a to E3d in items.csv; Q3 at s04.md:57 and :72. Parent diff: empty. Not checked: pieces below the plan, except to confirm what the ids mean.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-4:4": {"docs/courses/social-studies-grade-4/s04.md": "34d136bcfe5ac53d"}} -->
