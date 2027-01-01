STATUS: FAIL
Line: section math-grade-7 3.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all five pieces, the four day pages, the unit plan and the relevant course and data records. I walked the schedules for one teacher and 30 students, including the shortened lessons and the repair branches. The teaching days have workable repair schedules. Day 44 needs two changes before the final read. Its shortened opening compresses a comparison that still requires two records, and its shortest retry rows leave students without sufficient work during verification.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u03-3.md:216-217` | FIRM | timing | The full schedule allows 150 seconds to check 30 folded assignment cards against the scored record. The short schedule allows 90 seconds for the identical comparison. Three seconds covers a glance at one mark. Here the teacher must match the student's copied row and feature to the private record. Using the plan's own five seconds per comparison gives 60 + 60 + 90 + 150 = 360 seconds in a 300-second opening. Correcting mismatches as the next part starts does not recover those 60 seconds. | On the short schedule combine opening the prepared packet and interpreting the point into 60 seconds, allowing 20 seconds to locate the cue and 40 seconds to interpret the point. Keep 90 seconds for the unit scan while students copy and fold their cards. Give 150 seconds to compare cards against the record while students draw and label the axes and verify the point. Make the same change in `d044.md:37`. |
| `docs/courses/math-grade-7/u03-3.md:219,225-228`, `courses/math-grade-7/u03-3/repair.md:42-61` | FIRM | one-adult | The teacher's verification takes 30 × 10 = 300 seconds. An uncoached student on A has already drawn the diameter, marked 17, doubled it on a number line, recovered 34 and corrected the 47 cm claim in the preceding ten minutes. The additional instruction is to reconcile the methods. Even allowing 30 seconds to compare each representation and 60 to explain their agreement gives 120 seconds, leaving 180 seconds without another task. A correct student then has no correction to make during the following 240 seconds. I has the same problem after rebuilding its ordered pair. Both schedules retain these intervals. | Add a continuing task to the Retry side for students who finish their comparison. Have them construct two new cases for their assigned feature, solve each forward and backward, and write a plausible wrong answer for one. During revision have students whose work already agrees test their invented mistake against their drawings and explain the contradiction. Supply a self-check for each route in the opener and mirror the directions on day 44. |
| `docs/courses/math-grade-7/u03-3.md:131,135`, `data/plans/math-grade-7/materials.csv:63-68,76` | SOFT | other | The four main student pieces exist, but the materials ledger does not carry forward the everyday student supplies for these days. Its folded paper straightedges end on day 40 although day 41 calls for a folded edge. The day headers supply the missing information, so the printed lessons can run. | Add the student supply row specified below and explicitly retain the folded paper straightedges for day 41. Include the retained edge by that name in day 41's materials line. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead:

- In `materials.csv`, change `folded paper straightedges` from `used_days=40` to `used_days=40 41`. Amend the note to retain one per student for day 41.
- Add `circle supplies,41,41 42 43 44,desk,student,"Pencil, notebook, numbered folder, blank scrap for shows and diagrams, optional calculator after estimating. Number assessment scrap and retain it with the packet.",no`. Name these supplies as `circle supplies` in the four materials headers.
- If the additional retry tasks use fixed questions, add their practice rows to `items.csv` and their checks to the opener.

For the layer above: none.

For the layers below: Mirror both day 44 timing fixes in the day page. The separate preparation fault on the day 44 no-printer path is reported below.

Checked / not checked:

- Checked the section's 50-minute and 45-minute allocations, simultaneous partner turns, repair and retry placements, packet handling, display sequence, individual supplies and teacher marking allocations.
- Checked the teaching-day repair arithmetic of 45 + 90 + 15 + 120 + 30 = 300 seconds. The continuing work during those scans is identified.
- Checked the shorter-year calendar. None of days 41 through 44 is folded into another lesson. No once-a-week path is specified for this course.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-7`. The mechanical reports and lesson check belong to the other readers under the narrowed assignment.
- Timing estimates are desk calculations, not classroom observations. No outside source was needed for the assigned timing and materials review. I did not independently review mathematical keys, instructional coverage or assessment disclosure.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all five supporting pieces, the unit plan, the relevant course rules and data rows, and the earlier questions needed to check for repeated answers. Two practice cases reproduce answers students have already worked out in this unit. The assessment itself uses fresh cases, and its mathematics agrees with the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u03-3.md:154,238` | FIRM | content | The day 41 warm-up asks for `(8,4)`, `(10,5)` and the multiplier ½. Day 40 already established four of eight in `items.csv:419` and five of ten in `items.csv:357`. The latter is on the very slip returned for this warm-up. Students can reproduce both rows and the multiplier from yesterday’s work. This breaks `lessons.txt:59,61`. | Use alternating strips of 14 and 20 sectors. Ask for the same table and multiplier. Expect `(14,7)`, `(20,10)` and ½. Keep yesterday’s slip for the correction, then put it away before the new table. Update day 41’s confirmation and home direction. |
| `docs/courses/math-grade-7/u03-3.md:118,228` and `courses/math-grade-7/u03-3/repair.md:32` | FIRM | content | The H comparison repeats `s03-P34-3` exactly. Both ask students to test `y = 4x` and `y = 4x + 2` at 0, 6 and 9 and compare the same four positive ratios. Day 34 gave the results at `d034.md:43`, and its practice stays in student folders. Day 44 does not hide earlier notes until after Compare. This breaks the fresh repair rule in `lessons.txt:61`. The later independent H retry is fresh. | Keep both rules and use inputs 0, 5 and 11 for the day 44 comparison. Expect outputs 0, 20, 44 versus 2, 22, 46 and ratios 4, 4 versus 22/5, 46/11. Update the comparison row, `opener.md:33` and `d044.md:50`. Keep the independent retry unchanged. |
| `courses/math-grade-7/u03-3/repair.md:48` | SOFT | key | Both proposed mistakes appear together for the same radius. The B student can take the correct coefficient from the C mistake, and the C student can take the correct unit from the B mistake. The requirement to supply evidence still distinguishes a full answer from a copied correction. | Give the mistakes different radii. Keep B at radius 11 cm with proposed area 22π cm². Give C radius 8 cm with proposed area 64π cm. The corrections are 121π cm² and 64π cm² respectively. Update `opener.md:26` and the matching item and wrong-answer rows. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv:488`, `s03-P41-13`: replace 8 and 10 with 14 and 20 in the stem. Change the answer to `(14,7)` and `(20,10)`, multiplier ½. Set `compute` to `14/2|20/2|F(7;14)|F(10;20)` and `value` to `7|10|1/2|1/2`. Update `wrongs.csv:478` to compute `14/7` and `ledger.csv:2110` to match.
- `items.csv:475`, `s03-P44-13`: substitute 5 and 11 for 6 and 9 in the stem, answer and computations. Set `value` to `0|20|44|2|22|46|4|4|22/5|46/11`.
- For the optional B/C change, update `items.csv:478`, `s03-P44-16`, with the two separate radii, computations `11**2|8**2` and values `121|64`. Change `wrongs.csv:466` to `64π cm` for C.

For the layer above: none. The unit plan’s H example can remain on day 34. Its repair requires a zero test and two positive ratios, which the replacement preserves.

For the layers below: The day-specific key findings are in the days report. Carry both fresh-case corrections into the corresponding day pages without counting them again.

Checked / not checked:

- Checked the assessment and exit cases against `s03.md:55-61,159-162`, the relevant item and wrong-answer rows, and earlier unit practice.
- Read the SVG code in `areas.md:14,18`, `choices.md:14` and `disk.md:10`. The eight-sector drawing, three design captions, blank disk and separate wedge support the intended questions without printing their results.
- Verified the instructional claims against the preparation narratives for [Relating Area to Circumference](https://im.kendallhunt.com/MS/teachers/2/3/8/preparation.html), [Applying Area of Circles](https://im.kendallhunt.com/MS/teachers/2/3/9/preparation.html) and [Distinguishing Circumference and Area](https://im.kendallhunt.com/MS/teachers/2/3/10/preparation.html). The numerical cases are original practice data and were calculated independently.
- The predictions for errors A, B, C, D, G and I are marked as coming from memory in `errors.csv:21-24,27,29`. I did not independently establish their frequency among students.
- Mechanical checks, timing and handoff review were excluded by the assigned question-reader scope. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all five pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The section preserves the assessment tasks and most incoming repairs. Two FIRM findings remain in the routing of unresolved errors. Both affect which repair a student actually receives.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-3.md:221-223`, `handbacks.csv:111-112` | FIRM | handoff | The plan gives each student one route, prioritizing assessment errors over X42. The ledger promises a **distinct retry** for displaced B, C or D. Neither names its subsequent day or minutes. A student with assessment E and X42 D receives E on day 44 and has no reserved D retry. X44 B or E is also saved for response without a separate retry allocation. `lessons.txt:18,40` requires distinct slots and a named second opportunity. | Reserve separate timed response slots for displaced X42 and X44 needs in the day 46 allocation, with a fresh case for each letter and a named follow-up for persistent misses. Record the assignments separately. Preserve the course-check response and the day 45 assessment. Carry the allocation into the receiving pages and ledger. |
| `u03-3.md:227`, `opener.md:14,29-31`, `repair.md:30,51-53` | FIRM | handoff | The plan and pieces group curvature, height and preservation under F. The unit register at `s03.md:93,98` defines A as confusing radius and diameter and F as treating the finite strip as an exact rectangle. `wrongs.csv:352` specifically codes a height of 17 on E3a as A. A teacher following that letter can assign the ordinary diameter task instead of the promised strip-height reconstruction. The preservation mistakes are coded `x` at `wrongs.csv:475,477,487`. | Keep F for curvature. Label the strip-height route **A, strip height** and the preservation route **Preservation**, assigned from its missed component. Distinguish ordinary A from strip-height A on the cue, comparison sheet, retry sheet, display and day 44 instructions. Preserve the existing numerical tasks and error codes. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead: In `handbacks.csv:111`, specify the receiving day, part and minutes for each displaced X42 repair and its persistent retry. In row 112, specify the separate X44 B/E response and recheck. Add the corresponding timed response rows when the receiving allocation is settled. Keep the current one-minute paper returns. No change to `wrongs.csv` error letters.

For the layer above: `days.csv:47` names day 46's course-level response goal but reserves no distinct circle-repair intervals. Coordinate the response allocation with that goal before promising these additional slots. `scope-and-sequence.md:123,127` protects the preceding course check and single use of saved scores.

For the layers below: Day 42 loses part of the specified rounding example. Day 43's generated key omits the promised assessment conditions. The day 44 routing changes follow the two section findings above.

Checked / not checked:
- Checked section ownership, all planned parts, questions, contrasts, routines, frames, sheets, exits, short schedules, home versions, repair routes and paper returns.
- Verified the incoming X39-C and X40-A/E/F retries against section 3.2 and its opener. Verified the existing bilingual family note and component record in section 3.1.
- Checked the source mappings and credits for [lesson 9](https://im.kendallhunt.com/MS/teachers/2/3/9/preparation.html) and [lesson 10](https://im.kendallhunt.com/MS/teachers/2/3/10/preparation.html). No independent outside-source investigation was required for this handoff read. The register identifies A, B, C, D, G and I as predictions from memory.
- Both verbose day-shape reports found zero engine deviations. The frame check found zero failures.
- The full lesson check stopped because the sandbox had no writable temporary directory. The scoped check with printing disabled found zero failures across all four days and five pieces. Printed fit remains unchecked.
- Days 45 and 46 have no written pages in this checkout. Their future receipt cannot yet be verified. Their absence alone is not counted as a failure.
- Independent timing and blind question-solving reads were outside this assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.3": {"courses/math-grade-7/u03-3/areas.md": "21b69d2cb960f3df", "courses/math-grade-7/u03-3/choices.md": "05b3a3ab97988d73", "courses/math-grade-7/u03-3/disk.md": "08f78222e2ccaed6", "courses/math-grade-7/u03-3/opener.md": "de476900b93d87cc", "courses/math-grade-7/u03-3/repair.md": "2e3bb30e4781196d", "docs/courses/math-grade-7/u03-3.md": "f30e8ab763d62b10"}} -->
