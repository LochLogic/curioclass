STATUS: FAIL
Line: section biology 9.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, all eight supporting pieces, the unit plan, the relevant course rules and the associated records. I traced the assessment and response schedules for one teacher and 30 students. The shortened assessment loses its collection time, and the marking budget cannot accommodate the required judgments at the kit's stated rates. Both require resolution before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u09-4.md:127–132 | FIRM | timing | Dropping the entire silent check leaves 30 + 15 = 45 minutes of protected responses and zero seconds for collection. The full plan reserves 120 seconds for collection by row. Stacking finished papers cannot guarantee collection when all 30 students use their final response interval. Even one second per paper makes 45:30. Unit field 8, `s09.md:176`, explicitly reserves two minutes for collection. | Drop only the three minutes of private checking. Retain two minutes for collection and state a 47-minute minimum for this shortened sitting. Where periods are strictly 45 minutes, arrange the protected assessment sitting before feedback and state that exception in the unit's shorter-period instructions. |
| docs/courses/biology/u09-4.md:119–120,132 and courses/biology/u09-4/grid.md:13–26 | FIRM | timing | The grid requires 16 transfer judgments, four short responses and four saved products with five criteria each. The 90-minute estimate allows 180 seconds per student. At the kit's approximate minute per four short boxes (`lessons.txt:75`), the 20 transfer and short boxes alone cost 300 seconds per student, or 150 minutes for 30. Even retaining the plan's aggressive 15 seconds per saved product adds 30 minutes. That already totals 180 minutes before totaling scores, assigning cues and recording separate literacy advice. | Rebudget the marking in unit field 7, the section and the grid together. Use an initial estimate of 240 minutes for 30 students, allowing 300 seconds for transfer and short responses, 100 for the 20 saved-product judgments, 20 for totals and the priority cue, and 60 for the separate literacy record per student. Mark all assessment components fully. Name the available marking periods before the day 140 return and verify the estimate against actual completed papers. |
| docs/courses/biology/u09-4.md:110,132,172 and courses/biology/u09-4/opener.md:25–29 | SOFT | timing | The copy-failure route calls for board panels in sequence while the one-projector directions retain individual paper source copies. The three staging minutes do not explain how the board-only route keeps earlier source values accessible during later comparisons. | Stage covered reusable source panels before the sitting. Keep the baseline and candidate values visible beside each newly released panel, and explicitly distinguish this arrangement from the individual-copy route. Include that staging in the preparation allowance. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: none. Preserve the assessment response intervals in `days.csv` and the existing handback allocations.

For the layer above:

- `docs/courses/biology/s09.md:162` sets 90 marking minutes. Replace that figure with an honest component-based budget, initially 240 minutes as calculated above, and identify when the work can be completed before private return.
- `docs/courses/biology/scope-and-sequence.md:257` and `s09.md:71,176` protect independent assessment work and collection. Specify the minimum shortened sitting or the protected assessment arrangement for a strict 45-minute timetable. The existing 45 response minutes plus two collection minutes require 47 minutes.

For the layers below: Day 140's opening scan and the simultaneous release of assigned mill prompts and comparison lines require changes. See the days report.

Checked / not checked:

- Checked the full section plan, opener, River packet front and reverse, Short panel, Component grid, Repair strips, Mill and Mill comparison.
- Checked the 50-minute assessment, shortened assessment, staged materials, response intervals, scoring workload, absence arrangements and the day 140 allocation against the relevant unit and course records.
- The shortened calendar folds day 138 into day 137. It does not remove either section 9.4 day. No once-a-week Biology path is specified.
- Timing estimates are a desk calculation using the supplied brief and kit rates. No classroom or printing trial was performed.
- Mechanical checks, question validity and independent handoff review were excluded by the assigned reader division. No outside scientific claim required verification for this timing and materials read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan in full, all eight non-day pieces, the unit plan, the relevant course rules and the assessment, practice and source records. I checked the questions assigned to day 140 against their keys and earlier teaching. One version of the independent mill correction supplies its own answer. The section needs a correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u09-4.md:86-90`, `courses/biology/u09-4/mill.md:16`, `key-mill.md:17` | FIRM | key | For `s09-X140` focus D, the student reads “Wheel vibration loosens its mounts and loose mounts increase vibration.” The complete key is “Increased vibration loosens mounts, which increases vibration further.” The student can copy both links without repairing an open chain. This breaks lessons.txt rules 1 and 55 and the section's own requirement for an independent correction. | Replace the D focus with “The designer stops at ‘Vibration loosens the mounts.’ In separate tests at the same speed, a wheel vibrates more on loose mounts than on tight ones. What is missing from the designer's explanation? Trace the return and say whether it strengthens or checks the original change.” Require the completed return and its reinforcing direction in the comparison and CSV key. Keep the comparison hidden until writing closes. |
| `courses/biology/u09-4/repair.md:17`, `data/plans/biology/items.csv:979` | SOFT | key | The B strip asks for two drawings with each kind circled. The model answer repeats the two species counts supplied in the question. It does not demonstrate the mixtures or the inference that equal abundance can conceal unequal richness. The student still has to construct the drawings, so the entire task is not given away. | Give an example with 6 and 6 fish of two species versus 4, 2, 2, 2 and 2 fish of five species. Show each kind grouped and explain that the same total can conceal different species richness. Accept any correct mixtures. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead:

- `data/plans/biology/items.csv`, `s09-X140`, `answer` and the corresponding correct `samples` entry, replace D with “More vibration loosens the mounts. Looser mounts increase vibration, reinforcing the original increase.” In `steps`, require the return and its direction for D only.
- `data/plans/biology/items.csv`, `s09-P140-2`, `answer` and correct `samples` entry, replace the B sentence with the two example mixtures and inference above. In `steps`, specify that both catches total twelve, show the assigned distinct kinds and explain what the total hides.

For the layer above: none. Unit 9 requires a feedback correction and a fresh independent case. It does not require printing the completed vibration loop.

For the layers below: Day 140 leaves the earlier corrected feeding diagram available during the corresponding group repair and omits the resident record from the home questions. Both are detailed in the days report.

Checked / not checked:

- Checked the question-bearing pieces, section assessment specifications, relevant CSV rows, returned records and earlier instructional examples. The day 139 assessment was considered as the source of returned work. Its day page was outside this assignment.
- Checked the invented records against `source-map.csv:34` and `ledger.csv:1412-1424`. The worldwide fragmentation claim is supported by B9-7, [Barbarossa and colleagues](https://www.pnas.org/doi/10.1073/pnas.1912776117). The possible feeding return is supported by B9-3, [NOAA Fisheries](https://www.fisheries.noaa.gov/west-coast/science-data/dam-removals-elwha-river).
- The misconception examples are identified as from memory in `errors.csv:91-95` and the section plan. I treated them as anticipated errors, without assuming measured prevalence.
- No supplied drawing or generated figure accompanies the day 140 question rows. The fish drawings are student work.
- Mechanical checks, timing and general hand-offs were assigned to the other readers. No safety fault found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the full section plan, all eight pieces, the unit plan and the relevant course rules, ledger rows and adjacent handoffs. The assessment components and the two readiness findings have identifiable destinations. Three promises remain unfulfilled, involving the written repair contrasts, a second opportunity after an unsuccessful mill correction and the daily question-board routine.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u09-4/repair.md:11-33` | FIRM | lost | `u09-4.md:98-106` promises five minutes examining a wrong example beside a right one, then five applying the contrast. The strips supply tasks, but omit the promised worked contrasts. For example, C gives two gains and asks for a conclusion, while E supplies costs and asks students to screen and rank. Neither supplies the wrong and corrected reasoning the independent groups are supposed to examine. The opener at lines 19-21 supplies neither. | Give each strip its own wrong and corrected example from field 4, followed by a separate application. Use a changed case for the application so students cannot copy the worked correction. Preserve the five-minute examination and five-minute application. Supply the matching application keys in `s09-P140-2`. |
| `docs/courses/biology/u09-4.md:88,151-156` | FIRM | handoff | `wrongs.csv:917-921` identifies A through E on `s09-X140`. The plan provides a matching comparison and a self-check cue, but no further attempt for a student whose assigned correction is still wrong. The explanation is optional and day 141 is reserved for readiness. This breaks `lessons.txt:31,37`, which requires a second try with its own minutes and distinguishes a cue from a repair. | Retain the unscored mill correction and plan an explicit retry in the five-minute solve block on both calendars. Give three minutes for the initial correction, one for comparing and identifying the missed link, and one for applying the same letter to a fresh, short case. Supply five alternative prompts and keys, one per letter. Keep the leaf with the student and preserve the readiness block. |
| `docs/courses/biology/u09-4.md:148-153` | FIRM | lost | `s09.md:25` requires unanswered questions to be revisited daily. The response day does not revisit the river question board. `materials.csv:180` ends its use on day 138. No part of the response substitutes a review of the open questions. | Restore the River board on day 140. During the first minute of the examination portion of Groups, have each group connect its assigned contrast to an unresolved question and mark what evidence would settle it. Keep assessment answers covered until private return. Carry the routine into the day and its materials rows. |
| `docs/courses/biology/u09-4.md:45,67` | SOFT | content | The quoted item 3 omits “For the revision,” which appears in `items.csv:864`. The first short prompt uses different wording from `items.csv:859` and `short.md:11`. The intended comparisons and scoring remain recognizable. | Copy the complete `s09-E3` and `s09-E5` stems from the ledger into the plan, retaining the revision qualifier and “Justify retesting one affected constraint.” |
| `courses/biology/u09-4/opener.md:19-25` | SOFT | other | The section supply list names the assessment packet and repair strips but omits Mill, Mill comparison and the separate resident response leaf. The day header supplies them, so the classroom route remains identifiable. | Add the two mill masters and one separate numbered readiness leaf per student to the opener. State that the comparison stays covered until the mill answers close. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead:

- `materials.csv:180`, River board, append `140` to `used_days`.
- `days.csv:141`, day 140, add `River board`, `Mill` and `Mill comparison` to `supplies`.
- `materials.csv`, add separate rows for Mill and Mill comparison, each made and used on day 140, one reusable room master, unscored. Specify that the comparison remains covered until answers close.
- `items.csv:979`, `s09-P140-2`, synchronize the application cases, answers and look-fors with the revised strips. Add the five letter-specific retry alternatives to the day 140 practice rows, with matching answers and wrong-answer records.

For the layer above: none.

For the layers below: Day 140 must carry the revised contrasts, retry and board routine. The additional day-specific findings appear in the days report. Day 139 has no lesson file in this checkout.

Checked / not checked:

- Checked all four transfer components, four short prompts, four earlier portfolio products, scoring allocations, error letters, packet sequence and both handback rows.
- Checked the day 138 handoff on both calendars. The plan preserves the clean diagram and the removal of both bid leaves before transfer.
- Checked day 141 against its receiving section plan and Unit 10 field 4. The receiving plan reserves five minutes per readiness finding after the hook.
- Both verbose day-shape reports produced no line naming this section or day 140. The biology frame check returned zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py biology 140 140` check with print rendering disabled returned zero failures across the day and eight pieces.
- No outside research was required for this handoff read. The error hypotheses are explicitly marked from memory in `s09.md:148-152` and `u09-4.md:176`. No finding relies on recalled outside facts.
- Assessment solving, independent timing review and rendered appearance were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:9.4": {"courses/biology/u09-4/front.md": "322abe1a4b8a9e8e", "courses/biology/u09-4/grid.md": "f9f65dfe20b25d2b", "courses/biology/u09-4/key-mill.md": "8f41e958dc09bd59", "courses/biology/u09-4/mill.md": "0c325f842283f52d", "courses/biology/u09-4/opener.md": "a1af3129708bb9f1", "courses/biology/u09-4/repair.md": "85813dd7728ad61f", "courses/biology/u09-4/reverse.md": "ed2ce8d5c1850979", "courses/biology/u09-4/short.md": "14471203869ea07e", "docs/courses/biology/u09-4.md": "732415fedf233493"}} -->
