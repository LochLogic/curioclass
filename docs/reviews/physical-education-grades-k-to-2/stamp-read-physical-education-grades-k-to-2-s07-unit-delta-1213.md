STATUS: PASS
RIPPLE: yes (the day 73, 75, 79 and 80 pages need a look: new exits, the item 1 prompt, marking windows and late replies on day 80)

Line read: delta unit:physical-education-grades-k-to-2:7

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s07.md:45 | FIRM | The new marking line ("Record each feature separately as shown, shown with help or not yet seen") replaced the item marks. The days.csv day 79 note says "met, partly or not yet against the child's own baseline". The file's own guides use Meets and Partly. The plan no longer said how to turn the records into those marks, and "shown with help" brought help into an end check. | Made. The line now reads: "Record each feature separately as shown or not yet seen, and note any missing part or help given. Then mark each item met for both parts, partly for one, not yet for neither." |
| docs/courses/physical-education-grades-k-to-2/s07.md:81 | SOFT | The 20-minute version says "Observe five spaced parallel jumps in 15 seconds". Watching foot timing and knee give for five simultaneous landings is hard to do reliably. | Proposed: "five jumps in quick succession, about three seconds each". |
| docs/courses/physical-education-grades-k-to-2/s07.md:36 | SOFT | "Collect each child's three responses individually" now sits beside simultaneous screened answers in section 7. | Proposed: "Collect each child's own three responses". |
| docs/courses/physical-education-grades-k-to-2/s07.md:57 | SOFT | The day 75 exit needs a comma before "then". | Proposed: add the comma. |

The minutes add up. On day 79 each group gets 50 + 50 + 50 + 30 = 180 s, six groups make 18 min, and the 3-minute spare block holds four 45-second replies. The day total is 3+3+18+3+3 = 30. In 20 minutes it is 3 + 6 x 135 s + 30 s + 2 + 1 = 20 min, with each visit 15+100+20 = 135 s. The day 73 and 75 exits still match the days.csv goals.

## Fixed and re-checked
- Marking line (s07.md:45). Re-checked against the days.csv day 79 note ("met, partly or not yet"), the Meets and Partly guides at lines 41 to 43, and conduct mark E. They agree. What each item tests is unchanged, and no minutes are touched.

## For the layer above
none

## For the layers below
- Day 79 page: the new item 1 prompt, the screened 50-second windows, and per-feature records rolled up to met, partly or not yet.
- Day 80 page: late replies at the opening and in the first 90 seconds of practice rounds, before help.
- Day 73 and 75 pages: the exits now separate the movement from the spoken benefit.

## Checked / not checked
Checked: every changed hunk in context, and the days.csv rows for days 71 to 80. Not checked: unchanged lines and the day files.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:7": {"docs/courses/physical-education-grades-k-to-2/s07.md": "bac4aeaa2469cecf"}} -->
