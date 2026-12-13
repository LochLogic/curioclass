STATUS: FAIL
RIPPLE: yes: the day 79 page (item 1 prompt and timing), the short-period day 79 page and the day 80 page (make-up replies)

Line read: delta unit:physical-education-grades-k-to-2:7

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s07.md:41 | FIRM | The changed item 1 prompt, "What feeling dance could your puppet do?", supplies the activity (a dance) itself. A reply like "a happy dance" then needs only a feeling. The item would test less than the days.csv day 79 goal ("one activity and one feeling") and SHAPE.S4.2.1, and the error A key (activity or feeling alone) could no longer catch an activity-only miss. | Made: "What move could your puppet do, and what feeling would it show?" It is still short, and the child must give both the activity and the feeling. |
| s07.md:82 | FIRM | In the short period, "Observe five spaced parallel jumps in 15 seconds" asks the teacher to judge two-foot touchdown and knee give for five children landing at the same moment. That cannot be observed reliably, so this part cannot run as written. The full-length plan uses successive jumps (line 78). | Made: "Observe five spaced jumps one after another in 15 seconds" (about 3 s per single jump in place). |
| s07.md:37 vs :78 | SOFT | Line 37 says "Collect each child's three responses individually during one visit", but the knowledge answers are now taken from five children at once at screened spots. | Proposed: "independently" instead of "individually". |
| s07.md:78 | SOFT | The make-up replies use "the first 90 seconds of each practice round", but day 80 (line 80) runs review stations, not rounds. | Proposed: "of each station turn". |
| s07.md:57 | SOFT | The day 75 exit shape needs a comma before "then". | Style. |

## Fixed and re-checked
- s07.md:41, the item 1 prompt again asks for both a move and a feeling. The Meets and Partly (A) samples and "accept any feeling" now fit it. The code and owner are unchanged.
- s07.md:82, the jumps are now successive. Re-added the minutes: 15 + 50 + 50 + 20 = 135 s per visit, 6 × 135 = 810 s. The 20-minute day is 1 + 2 + 13.5 + 0.5 + 2 + 1 = 20 min.
- The full-length day 79 is unchanged and re-checked: 50 + 50 + 50 + 30 = 180 s per group, the spare block of 3 min holds four 45-second replies (180 s), and the session is 3+3+18+3+3 = 30.

## For the layer above
none

## For the layers below
- Day 79 page: use the restored item 1 prompt. Use 50-second windows per knowledge item, five successive jumps in 50 s, and features recorded separately before the item mark.
- Days 73 and 75 pages: the goal-map exits now separate the dance or move from the benefit question. Record the tempo change apart from the two benefits.
- Day 80 page: make-up replies at the opening and before related help.

## Checked / not checked
Checked: every changed hunk (lines 41, 45, 55, 57, 62, 78, 82) against the days.csv rows 71 to 80 (goals, codes, check day 79, two to three minutes a group, respond day 80). Re-added the minutes for both the full and the short period. Parent diff empty.
Not checked: unchanged sections.


(Filed as FAIL on the text it read: the FIRMs above were found there; the fixed text is filed next as a fix pass.)

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:7": {"docs/courses/physical-education-grades-k-to-2/s07.md": "bac4aeaa2469cecf"}} -->
