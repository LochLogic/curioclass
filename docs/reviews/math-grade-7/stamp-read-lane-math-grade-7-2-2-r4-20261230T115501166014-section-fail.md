STATUS: FAIL
Line: section math-grade-7 2.2

## Reader: clock (its own verdict: fail)

I read the complete section plan, all four pieces, the six day pages, the unit plan and the relevant course rules and data. I traced the work for one adult and 30 students, including shortened lessons, differing repair needs, paper handling and marking. Two gaps leave students without enough assigned work. Both can be repaired within the existing minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-2.md:124,144,191,291-293` | FIRM | timing | On days 17 and 19, students outside the retry group begin the same work that returners receive five minutes to complete afterward. Line 124 supplies continuing practice, but line 291 defers it on the 45-minute path. The available work for a student who finishes the first assignment on schedule is 5 minutes for that assignment, 3 for verification, 2 for scale and 1 for checking. That leaves 16 − 11 = **5 minutes** without a continuing assignment. Moving ahead to verification simply moves the gap. This breaks lessons 25 and 59. | Keep `s02-P17-9` and `s02-P19-6` available to students who finish their first assignment while classmates complete the retry and catch up. Drop only the separate whole-class extra-practice interval. State this distinction on both shortened paths and in the corresponding day pages. |
| `u02-2.md:80-82,239` | FIRM | timing | Day 21 reserves five minutes after collection for one private observation. `items.csv:178` expressly accepts “I did not pause.” Even allowing 30 seconds to retrieve the notebook, 60 seconds to consider and write that response and 30 seconds to put it away, 300 − 120 = **180 seconds** remain without a task. The papers are already collected and students cannot exchange results. | Keep the five-minute reflection. Give 30 seconds to open notebooks, 90 seconds to reconstruct the order of the work, two minutes to describe a pause or a step that went smoothly and the strategy used, and one minute to reread and file. Keep it private and unmarked. Carry the directions into day 21. |
| `u02-2.md:265,295` | SOFT | one-adult | Day 22's four simultaneous comparisons take 240 seconds. The 30 signals require 90 seconds. This fits if students can signal from the returned marks before completing all four comparisons. If everyone waits to establish that none was missed, even the entire fourth minute leaves 90 − 60 = **30 seconds** uncovered on the short path. The marked record makes an earlier signal possible. | Say to signal the first recorded miss, or a fist when all four marks are positive, at the start of comparison. Scan during the first two minutes. Have students flag disagreements separately while comparing and use the recorded group on short days. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: Revise `items.csv` row `s02-P21-2`, retaining its ID, to ask “Where did you pause? If you did not pause, choose a step that went smoothly. Describe what you did at that step.” Accept either account without scoring. Raise its version and update the reflection wording in the section plan and day page. No change to `days.csv` minutes.

For the layer above: none.

For the layers below: Apply the shortened-practice correction to `d017.md:56-60,89-91` and `d019.md:50-54,83-85`, the reflection correction to `d021.md:42-44,57`, and the signal clarification to `d022.md:41,91`. The day 22 repair activity also needs the correction in the days report.

Checked / not checked:

- Read `s02.md`, `u02-2.md`, `opener.md`, `components.md`, `directions.md` and `rule-retry.md`, including the existing private-record page.
- Checked the relevant course rules, day rows, materials, handbacks, practice prompts and repair assignments. Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-7`.
- Traced the 50-, 45- and 40-minute arrangements where specified, the one-child arrangements and the alternatives without copies. The course has five meetings per week and supplies no once-a-week path.
- The full assessment marking allocation adds correctly. Thirty papers at 90 + 40 + 30 + 20 seconds each require 90 minutes. Supervised makeup time is additional.
- Mechanical reports, independent question solving and broader hand-off review were outside this reader's assignment. No outside source or memory-derived fact was needed for this timing read. Student completion times used above are estimates, not classroom observations.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all four accompanying pieces, the unit plan, the relevant course rules and data, and the six day pages. The assessment calculations and the counter diagram agree with their keys. One independent design task has a complete usable example printed on the reverse of its sheet. The section needs a fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-7/u02-2/rule-retry.md:20`, `d022.md:19,133`, `items.csv:184,233` | FIRM | key | Challenge asks students to design a record that fools someone checking only the first two rows. The reverse of the same sheet supplies `(6,138), (8,184), (10,231)` in P22-10. This is a complete acceptable record. The first two quotients are 23 and the third is 23.1. A student can copy the entire construction and explain the supplied discrepancy. The day also just displayed the assessment's worked example of this trap. This breaks kit lessons 38 and 46 and the independent construction required by `s02.md:130`. | Give Challenge a fresh constraint. Write “Design a three-row record beginning with (3,75) that fools someone checking only the first two rows. Choose two new inputs. Explain the trap.” Use `(3,75), (7,175), (9,226)` as the teacher example. Accept any valid construction meeting the constraint. Update the section example and item row together. |
| `docs/courses/math-grade-7/u02-2.md:215`, `items.csv:174,234` | SOFT | content | The error A retry already asks for the multiplicative output at 8 from `(5,65)`. P20-5 immediately asks that student for the same output, 104, alongside the new output at 11. Both attempts precede the key, so this is repeated work rather than a demonstrated answer disclosure. | Change the retry comparison to 9 minutes. Adding 60 gives 69 and multiplying by 13 gives 117. Keep the subsequent inputs 8 and 11. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead:
- `items.csv`, `s02-P22-6` — replace the stem and example as above. Set `compute` to `3*25|7*25|9*25` and `value` to `75|175|225`. Explain that 226 conflicts with 225. Increment the item version.
- `items.csv`, `s02-P20-9` — optional. Replace 8 minutes with 9 minutes, update the answer, set `compute` to `65-5|9+60|65/5|9*13|F(5;65)` and `value` to `60|69|13|117|1/13`. Preserve the direction branch.

For the layer above: none

For the layers below: Day 19 has a key requirement missing from its prompt. Day 21 has two scoring clarifications. The day 22 Challenge defect is counted here once.

Checked / not checked:
- Checked every section question, answer, alternative form, cited case and student-facing piece against the relevant rows.
- Checked the original teaching narratives for [Lesson 4](https://im.kendallhunt.com/MS/teachers/2/2/4/preparation.html), [Lesson 5](https://im.kendallhunt.com/MS/teachers/2/2/5/preparation.html), [Lesson 6](https://im.kendallhunt.com/MS/teachers/2/2/6/preparation.html) and [Lesson 7](https://im.kendallhunt.com/MS/teachers/2/2/7/preparation.html). They support the mapped mathematical ideas. The numerical scenarios are identified as invented practice.
- Error C and error H are identified as originating from memory in the unit register. I treated them as anticipated errors, not established findings about students.
- Read the SVG code in both copies. Each contains three distinct bags with five counters apiece and no numerical answer label.
- Read the course shape. Mechanical checks, timing and handoffs were outside this reader's assigned scope. No rendered pages were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all four pieces, the unit plan, applicable course rules, and the supporting CSV rows. The assessment materials and repair choices agree with their source rows. Two promises on the 45-minute calendar need correction before the section is ready for final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-2.md:291 | FIRM | handoff | The 45-minute version gives 30 seconds for returned slips on days 17–20. Field 6 at line 122 promises 60 seconds. `handbacks.csv:24–27` reserves the first minute for the return and private cue. The shorter version removes half that opportunity on all four days. | Keep 60 seconds for the return, 60 for writing and 60 of the 90-second scan in retrieval. Finish the scan in the first 30 seconds of the main block, then check and group in the remaining 30 seconds. Carry that split into all four day pages. |
| u02-2.md:291 | FIRM | handoff | The section promises to defer extra products, spot groups, loom splits and branches to later openings. The scope and sequence at line 148 also requires the deferred practice to return. No subsequent opening in Unit 2 receives these four tasks. The day pages repeat the deferrals without naming a destination. | Assign `s02-P17-9`, `s02-P18-8` and `s02-P19-6` to early finishers during the second retrieval response on days 18, 19 and 20 respectively. Assign `s02-P20-8` to early finishers during day 23's rule retrieval. Name each receiving slot in the relevant plan and day, retaining the ordinary retrieval and handback. |

Counts: 2 FIRM, 0 SOFT.

Data fixes for the lead: none. Preserve the existing handback allocations.

For the layer above: none.

For the layers below: Carry both calendar corrections into `d017.md:89`, `d018.md:89`, `d019.md:83` and `d020.md:87`, and add the receiving directions to their warm-ups as applicable. Carry the final deferred task into section 2.3's day 23 opening. See the days report for separate page findings.

Checked / not checked:

- Read `lessons.txt` first, then the complete section and unit plans, opener, Two directions, Private feedback and Rule retry.
- Checked the section's assessment ownership, model handoffs, error letters, materials, routines, item wording, scoring components and alternate calendars against the applicable records.
- Both verbose day-shape reports found zero engine exceptions. The frame check reported zero failures.
- The original lesson check stopped because the sandbox provided no writable temporary directory. The rerun without browser rendering reported zero failures for all four pieces. Printed pagination and slip fit remain unverified.
- Outside-source research was outside this reader's assigned scope. The unit plan identifies errors C and H as originating from memory.
- No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.2": {"courses/math-grade-7/u02-2/components.md": "1d3c631f4662eef7", "courses/math-grade-7/u02-2/directions.md": "31f97da7bbaeaa6f", "courses/math-grade-7/u02-2/opener.md": "198d7c05cecf9c7b", "courses/math-grade-7/u02-2/rule-retry.md": "46eeb302e1661f8f", "docs/courses/math-grade-7/u02-2.md": "8183a4ca7dbff3b2"}} -->
