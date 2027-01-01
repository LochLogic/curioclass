STATUS: FAIL
Line: section math-grade-7 3.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all five supporting pieces, the unit plan, the relevant course rules and data rows, and the four day pages. For one adult with 30 students, the section needs two timing repairs before the final read. Day 44 requires more individual signal checks than its five minutes hold, and several repair routes leave students without enough work while the teacher serves another group.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-3.md:213`, `d044.md:39` | FIRM | one-adult | The section requires students to signal by item and the teacher to check every signal against the record. There are five short results and two material calculations. Even at three seconds per individual mark, 7 × 30 × 3 = 630 seconds. Add 120 seconds for students to compare and 30 seconds to confirm groups. That makes 780 seconds in a 300-second part. The day budgets just 150 seconds for the teacher. The 45-minute path drops this part and avoids the overrun. | Keep the seven student comparisons and simultaneous signals by item. Use the previously scored component record to assign groups. Have each student show one folded card identifying the assigned repair, and check that one signal against the record. Budget 120 seconds for comparison, 150 for 30 individual checks and 30 for confirmation. Change the section's instruction to check every signal accordingly. |
| `u03-3.md:214–224`, `repair.md:14–26,32–42`, `d044.md:43–54` | FIRM | one-adult | On both schedules, students outside the teacher's group have five minutes to follow one Compare row before reconstruction starts. Row A gives the diameter and both radii outright. Row I gives both coordinate meanings. Even allowing 60 seconds to read and 60 to trace or copy leaves 300 − 120 = 180 seconds without another task. The same problem returns during the ten-minute retry. For A, drawing a diameter, marking its midpoint, labeling 17 cm and explaining the halving can generously take 60 + 30 + 30 + 60 = 180 seconds. That leaves 420 seconds before the separate verification interval. Row H requires just substitution at zero, and I just two labels. The teacher is committed elsewhere for the first five minutes. The sheet supplies no next task for these students. | Give each short row an independent sequence on the same feature. During comparison, have students construct the example, draw the contrasting error, identify which mark disproves it and check against the printed row. During retry, add a second representation, an inverse check and a fresh erroneous example to diagnose for students who finish early. Print the checks separately under the fold. Keep one assigned feature per student, and specify what returning students omit. Retain the same work on the 45-minute path. |
| `u03-3.md:131,133,141,162,203` | SOFT | timing | The daily marking allocation uses all 600 seconds at 30 × 20 seconds. Each slip has two judged components, a written explanation or use, a cue, a record entry and filing. Two five-second reads and a five-second cue leave five seconds for classification, recording and filing. This can work with short coded cues and papers already in order, but the plan gives little margin for a response that needs interpretation. | Specify folder-order marking and a short cue code on the slip. Allow 25 seconds per slip, or 12 minutes 30 seconds per class, if the teacher must write an individual explanatory cue. Synchronize the marking fields if that allowance is adopted. |
| `u03-3.md:125–131`, `opener.md:10–16`, `materials.csv:63–68,76` | SOFT | other | The principal printed pieces exist. The materials ledger does not carry the folded straightedges past day 40, although days 41 and 44 use them. It also omits day 43 from circle-slip use even though the marked day 42 slip is returned then. The classroom paper supplies and numbered assessment scrap have no corresponding unit 3 supply row. These are recoverable with the ordinary paper already named. | Extend the existing straightedge and slip rows and add a unit 3 desk-supplies row covering the four days, including the numbered scrap and its return. Name the folded edge explicitly in day 44's materials. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv`, `folded paper straightedges` — change `used_days` from `40` to `40 41 44`. Retain two per pair and specify one available to each student for the later comparisons.
- `materials.csv`, `circle slips` — change `used_days` to `34 35 36 37 38 39 40 41 42 43 44`. Add that day 43 returns the day 42 slip and issues no new scored slip.
- Add `circle desk supplies,41,41 42 43 44,desk,student,"Pencil, notebook, numbered folder, scrap for showing work and optional calculator after estimation. Number the assessment scrap and return it with both sheets on day 44.",no`.
- Add any new practice questions and their checks used to fill the short repair routes to `items.csv` and `wrongs.csv`, retaining the existing assessed items and their IDs.

For the layer above: none. The unit's five-minute self-marking allocation and ten-minute repair allocation can both stand with the changes above.

For the layers below: Carry both day 44 repairs into the teacher page and One repair. The days report identifies additional timing findings for days 41 through 43.

Checked / not checked:

- Checked all section pieces, their availability, the recorded paper quantities, group routes A through I, the extension, preparation, marking and both classroom schedules.
- Checked the full unit plan and relevant course and ledger instructions, including the earlier section's reserved retry minutes.
- No unsafe action found. No once-a-week version is specified for this course.
- Mechanical checks, question quality and general handoff review were left to the other readers as directed. No outside source was needed for this timing read. Task-duration estimates are judgments, not classroom measurements.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read the complete section plan, all five pieces, the unit plan, the relevant course rules and records, and the earlier instruction supporting the questions. The assessment calculations and derivation are mathematically sound. One independently scored feature of E3a is already present on the optional student diagram. The section needs a correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u03-3.md:47,83-85`, `courses/math-grade-7/u03-3/disk.md:10`, `data/plans/math-grade-7/items.csv:368` | FIRM | key | E3a awards a separate point for showing equal sectors in a circle. The optional Drawing space SVG supplies a circle already divided into eight equal sectors. A student can reproduce that entire scored feature without identifying anything about the particular circle. The key does not require even a radius mark on that view. This breaks the rule against supplying the answer to a scored question and the requirement in `u03-2.md:26` for a student-made before-and-after drawing. | Retain the permitted unlabeled diagram. Ask students to identify and label a radius of 8.5 units on their first view. Require the correctly located and labeled radius together with equal sectors for the existing first point. Keep the other three E3a points unchanged. Update the section prompt, key, sample and day 43 marking directions together. |

**Counts:** 1 FIRM, 0 SOFT.

**Data fixes for the lead:** In `items.csv`, row `s03-E3a`, insert “Mark and label a radius of 8.5 units on the circle.” after the first sentence of `stem`. Replace the first feature in `steps` with “Show equal sectors in a circle and correctly mark a radius of 8.5 units from center to rim.” Add that mark to `answer` and the successful `samples` entry. Retain four features and the existing item ID. Increase the item and day versions.

**For the layer above:** none. The unit plan permits an unlabeled sector diagram and already illustrates the radius on the original circle at `s03.md:63-71`. The correction preserves both provisions.

**For the layers below:** Day 43 must carry the revised first-view requirement. Counted here once. Separate day-level findings follow for days 41, 42 and 44.

**Checked / not checked:**

- Read the three SVG drawings directly. The sector counts and geometry are correct. The design captions supply the intended measurements.
- Checked the assessment against `s03.md:55-73`, the exit questions against `s03.md:159-162`, and the scoring features against the private record.
- Verified the mathematical basis in source rows 40A, 41A and 42A against [Relating Area to Circumference](https://im.kendallhunt.com/MS/teachers/2/3/8/preparation.html), [Applying Area of Circles](https://im.kendallhunt.com/MS/teachers/2/3/9/preparation.html) and [Distinguishing Circumference and Area](https://im.kendallhunt.com/MS/teachers/2/3/10/preparation.html). The numerical cases are original practice cases.
- Error predictions A through D, G and I are identified as memory-based in `errors.csv:21-29`. No finding relies on those predictions being observed student behavior.
- Mechanical checks, timing and handoffs were excluded by the question-reader assignment. No rendered pages or earlier reviews were opened.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all five pieces, the unit plan, the relevant course rules and CSV records, and the incoming and outgoing promises. The assessment tasks and component record agree, but several promised repairs have no receiving slot, the retrieval cases disagree across records, and the shorter calendar loses an allocation. The section needs a fix round before Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-3.md:150-152,171-173` | FIRM | handoff | Section 3.2 explicitly reserves day 41 Together minutes 1–2 for persistent X39-C and day 42 Together minutes 14–15 for persistent X40-A, E or F, on both calendars (`u03-2.md:63-69`, `u03-2/opener.md:18-27`, `handbacks.csv:106,108`). Neither receiving block reserves them. Both days assign those minutes to ordinary practice. The four questions already exist in `items.csv:467-470`. | Restore the two reservations in both plan blocks and receiving pages. Keep the earlier opener with the circle record through day 42. Give 90 seconds alone and 30 seconds to check the selected row. Replace arc marking on day 41 and repeated factor explanations on day 42. Keep the separate five-minute repair intact and record continuing A, E or F during the day 41 scan. |
| `u03-3.md:173,175,219-223` | FIRM | handoff | X41-B and C receive a first repair on day 42, but there is no named second place for students who miss it again. `handbacks.csv:110` ends at that repair. Day 43 prohibits teaching, and day 44 names assessment evidence and earlier representations without explicitly carrying these persistent misses. This breaks `lessons.txt:40`. | During day 42’s repair, record persistent B and C separately. Use the fresh reading-space calculation in the next five independent minutes as their second check. Check selection of the area rule for B and transfer of the square unit to the result for C. Specify the check on both calendars and in the existing handback note. |
| `u03-3.md:175,214-224` | FIRM | handoff | X42 feedback is expressly saved for day 44 (`handbacks.csv:111`, `d042.md:88`, `d043.md:35`). Day 44 allows one route and puts the assessment first. A student with an unresolved boundary error D and a different assessment error E receives E alone. There is no destination for the deferred D. The same conflict applies to B and C. | Carry an unresolved X42 letter separately on the private record. Give the assessment repair priority on day 44. Reserve a distinct later retry for a displaced X42 letter, with its own day, minutes and prompt. Carry that reservation into the receiving plan and handback note. Do not treat a sector repair as a boundary repair. |
| `repair.md:25,40` | FIRM | lost | The H comparison promises zero **and** two positive ratios (`s03.md:100`, `errors.csv:28`, `u03-3.md:118`). The printed comparison gives only the two equations and a statement about zero. The retry and `d044.md:48,59` also use zero alone. A group working without the teacher never gets the promised ratio comparison. | Add directions to test both comparison rules at 0, 6 and 9 and compare the positive ratios. Supply the teacher check of 4 and 4 versus 26/6 and 38/9. Preserve the independent `y = 9x + 7` retry. |
| `u03-3.md:234-237` | FIRM | content | All four planned openings disagree with the day items. Day 41 changes `(6,78), (9,117)` to `(11,143), (14,182)`. Day 42 changes eight minutes and 152 m to nine minutes and 171 m. Day 43 changes 17 and 119 to 18 and 126. Day 44 changes `(9,207)` to `(8,236)`. The old cases also remain in `ledger.csv:466`. These are different prompts and, on three days, different answers. | Reconcile section field 8 and the planned ledger entry to the written cases in `items.csv:423,433,442,444`. Keep the existing item IDs and the matching day keys. |
| `u03-3.md:143,150-154,164,171-175` | FIRM | lost | The scope’s 45-minute teaching path requires 3 retrieval, 32 main, 5 synthesis and 5 exit (`scope-and-sequence.md:148`). Dropping Partners alone leaves 5 opening, 15 Together, 20 independent and 5 exit. Neither plan block identifies the three retrieval minutes or protects a five-minute synthesis. The day pages repeat that omission. | Give the explicit short allocation already used in section 3.1 (`u03-1.md:91`). Count three retrieval minutes, two opening transition/return minutes and 15 guided plus 15 independent minutes as the 32 main minutes, then five independent synthesis minutes and five exit minutes. Retain the named incoming retries and checks. |
| `materials.csv:67-68` | FIRM | handoff | `circle slips` omits day 43 from `used_days`, although `d043.md:17-18,35` requires the returned day 42 design slip. Both the slip and the circle record stop at day 44 although `d044.md:96`, `handbacks.csv:112` and `s03.md:112` explicitly send them into day 45. A materials list generated from these rows loses those returns. | Add day 43 and day 45 to the slip row and day 45 to the record row. Name the returned circle slip explicitly in day 43’s materials and carry both materials into day 45 when written. |
| `u03-3.md:107` | SOFT | other | The plan gives a threshold of more than ten of thirty. The opener and day pages correctly use more than a third of the class and count nearly and not yet together. The plan’s fixed count is less portable. | Use “more than a third of the class, counting nearly and not yet together” in field 4. |

Counts: 7 FIRM, 1 SOFT.

Data fixes for the lead:

- `ledger.csv:466`, `u03-3`, entry `Rate and scale openings for days 41 to 44`. Replace the note with “Test (11,143) and (14,182). Predict 171 m at 19 per minute for nine minutes. Scale 18 by 7. Interpret (8,236).” Use the ledger correction command.
- `handbacks.csv:110`, `41,42,s03-X41,On your own,5`. Append the persistent B/C check in the reading-space calculation during independent minutes 6–10.
- `handbacks.csv:111`, `42,43,s03-X42,Warm-up,1`. Retain the private return. Add the day 44 repair priority and the distinct destination for a displaced B, C or D once that slot is set.
- `materials.csv:67`, `circle record`. Set `used_days` to `34 35 36 37 38 39 40 41 42 43 44 45`.
- `materials.csv:68`, `circle slips`. Set `used_days` to `34 35 36 37 38 39 40 41 42 43 44 45`.
- Preserve `handbacks.csv:106,108` and `items.csv:467-470`. Their existing reservations and prompts need receiving instructions.

For the layer above: The lead should reserve a separate later repair for an X42 letter displaced by a different day 43 assessment need. `s03.md:112` gives each child one recorded repair on day 44, while `handbacks.csv:111` saves X42 for response. Day 46 is the next named response day, but its allotted course-level work must be preserved. Its receiving minutes and task need to be settled explicitly.

For the layers below: Restore the incoming retries on days 41 and 42, the persistent X41 check, the displaced X42 route, the H comparison and the shorter-calendar allocation. The additional day-only faults are in the days report.

Checked / not checked:

- Read `lessons.txt` first, followed by the section plan, `areas.md`, `choices.md`, `disk.md`, `opener.md`, `repair.md`, days 41–44, the unit plan, relevant course rules and targeted CSV rows.
- Traced the previous section’s promises, the private record, all nine assessment responses, exits, error letters, material uses and subsequent course-level reservations.
- Both verbose `dayshape.py` reports returned zero engine faults. `frame.py check math-grade-7` returned zero failures.
- The repository-wide filtered `lesson.py check` did not finish in the sandbox. The course-scoped equivalent completed with zero failures across all four days and five pieces, with print rendering disabled.
- Days 45 and 46 are unwritten. Their receiving instructions could not be verified.
- This was a promises read. Independent timing, blind solving, rendered appearance and external source verification were outside this reader’s assignment. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.3": {"courses/math-grade-7/u03-3/areas.md": "21b69d2cb960f3df", "courses/math-grade-7/u03-3/choices.md": "05b3a3ab97988d73", "courses/math-grade-7/u03-3/disk.md": "4fecbc96d87d9e58", "courses/math-grade-7/u03-3/opener.md": "48c650d163173186", "courses/math-grade-7/u03-3/repair.md": "a0d1d5e0067818c7", "docs/courses/math-grade-7/u03-3.md": "dd5bbbc6c776cf54"}} -->
