STATUS: FAIL
RIPPLE: yes: the day 229 page's retrieval task (it teaches all three water rules, and health supplies only the watcher rule)

Line read: delta unit:physical-education-grades-k-to-2:22

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s22.md:32 | FIRM | The changed readiness row sits under the column "The row and task (days.csv)", but it now gives a task days.csv does not have ("Lee at the pool (watcher only, planned only)"). The days.csv 229 note names a retrieval on health unit 13's water rules: stay with a grown-up, never go near water alone, a life jacket on a boat. The change is honest about the source: health s13 teaches only the watcher rule (day 64 and item 7, Lee at the pool). But the row no longer copies days.csv. | Made: the row now reads "Health unit 13 water rules from the day note. Health's plan gives only the watcher rule (Lee at the pool, planned only)." The prompt still teaches all three rules. |
| docs/courses/physical-education-grades-k-to-2/s22.md:96 | SOFT | On 238 and 239, knowledge is taken in groups of 7 and 8 for 6 minutes each, not the days.csv default of "six groups of five, two to three minutes a group". The total time and the items are unchanged. | Optional: note it as a deviation from the default. |
| docs/courses/physical-education-grades-k-to-2/s22.md:96 | SOFT | Two 45-second clarifications fill most of the 2-minute closure and put-away. | Move one clarification to the 240 opening, before coaching. |
| docs/courses/physical-education-grades-k-to-2/s22.md:96 | SOFT | Items 3 and 4 move from private spoken answers to covered drawings or signs. The accommodations line (field 5) still lists spoken answers first. | Allow a whispered private answer as an option. |

## Fixed and re-checked
The day 229 readiness row now states what days.csv's note asks and the source gap. The prompt teaches all three rules, so nothing tests less. Other re-checks:
- Day 236: 3 + 2 + 23 + 2 = 30. Visits take 6 x 230 s = 23 min, and each bay takes 5 x 45 + 5 = 230 s. The warm-up scan takes 6 x 20 s = 2 min. The look-back covers the action, the difficulty, what helped and why it matters, which matches days.csv 236. Others stay out of earshot, which meets the sensitivity note.
- Days 238 and 239: 3 + 2 + 21 + 2 + 2 = 30. Skill takes 3 x (60 + 100 + 20) s = 9 min. Knowledge takes 2 x 6 min = 12 min, where 6 questions x 50 s = 5 min plus 1 min of floor waves. Items 1a, 1b, 2a, 2b, 3 and 4 and their codes match days.csv 238.
- Day 240: 3 + 4 + 18 + 2 + 3 = 30. The records are handed on, which matches days.csv 240.
- Field 8: 236 is excepted from the standard day split. 3 + 4 + 18 + 2 + 3 = 30.
- The new item 3 sample (rolling to a pin) uses a band skill (kindergarten unit 3, day 28).

## For the layer above
- days.csv day 229 note: it says the instant activity retrieves "health K to 2 unit 13's water rules (... stay with a grown-up, never go near water alone, a life jacket on a boat)". Health K to 2 s13 and its days.csv (day 64, item 7) teach only waiting for a watching adult at a pool. Health has no life-jacket rule and no "never go near water alone" rule. The note's source claim needs an owner call: reword the note, or add the rules to health unit 13.

## For the layers below
- The day 229 page must teach all three rules in the instant activity, not just retrieve them.
- The day 236, 238/239 and 240 pages need the new timings and the drawing or sign response mode.

## Checked / not checked
Checked: every hunk in context (fields 2, 3, 4, 5, 7 and 8), days.csv rows 229 and 236 to 240, health K to 2 s13 and its days.csv day 64. Parent diff is empty. Not checked: unchanged fields, and the health unit beyond its water lines.


(Filed as FAIL on the text it read: the FIRMs above were found there; the fixed text is filed next as a fix pass.)

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:22": {"docs/courses/physical-education-grades-k-to-2/s22.md": "20d78b0437088b39"}} -->
