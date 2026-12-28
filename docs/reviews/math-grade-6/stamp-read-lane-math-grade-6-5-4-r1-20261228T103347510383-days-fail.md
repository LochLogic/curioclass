STATUS: FAIL
Line: days math-grade-6 93-95

## Reader: clock (its own verdict: fail)

I read days 93, 94 and 95 in order, including preparation, teacher directions, student pages, alternative rooms, home versions, shorter periods, missed assessments and after-class work. The repeated two-second scan allowance makes the scheduled classroom work overrun even at the brief's minimum glance rate. Two materials arrangements also need clarification. The three faults originating in the section plan are counted above only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d093.md:37`; `d094.md:33–35`; `d095.md:34,46,61` | FIRM | timing | Every named scan here allows 30 × 2 = 60 seconds. The brief requires at least 30 × 3 = 90 seconds for a single mark, or 30 × 5 = 150 seconds for written answers. Even using 90 seconds throughout, day 93's opening takes 60 + 120 + 90 + 60 = 330 seconds. Day 94 takes 120 + 90 + 120 = 330. Day 95 takes 120 + 90 + 60 + 60 = 330. Each exceeds 300 seconds. Day 95's two repair rounds require 2 × (60 + 60 + 120 + 90) = 660 seconds against 600. Its individual block requires 480 + 300 + 60 + 90 = 930 seconds against 900. Day 95 therefore runs at least 120 seconds over on the full path and 90 seconds over even when the unrelated opening is omitted. | For the openings, use 60 seconds to answer and 150 seconds to inspect written responses. Reserve the other 90 seconds for filing and distribution on day 93, clearing and distribution on day 94, and correction and group confirmation on day 95. Preposition papers. In each repair round retain both 60-second partner turns, allow 90 seconds to redraw, then inspect one specified large mark per student for 90 seconds while students check their drawings. For the last independent step, reserve 60 seconds to write and 150 seconds to inspect written responses. Begin it 90 seconds earlier within the seven-minute portion and have students continue private verification after writing. Update the section's matching group directions. |
| `d093.md:18,74`; `d094.md:16,74`; `d095.md:17,101`; `materials.csv:197` | SOFT | other | All three days offer raised blank grids. The materials row ends on day 92, the three headers omit them, and the existing scaled grid sheet contains printed quantities. The ordinary blank-paper path can run. The promised tactile alternative lacks a complete supply instruction. | Extend the Raised blank grid row through day 95. List one clean, unmarked raised grid per student needing it in each header and identify the accessible stock or blank master used. Set it out before class. |
| `d095.md:28,69–81` | SOFT | timing | The no-copy route requires a private assigned prompt on blank paper for each student. The six-minute copying allowance becomes 360 ÷ 30 = 12 seconds per handwritten slip before preparing the board contrasts. The shortest complete retry has 27 words. The exit's distribution minute allows just two seconds per student. The page does not explain how the teacher prepares the private versions within these limits. | Put the shared directions on the board before class. Prepare numbered, face-down blank-paper slips containing only the assigned calculation, with the complete sharing context for Retry 6. Give an explicit preparation allowance for the handwritten versions and board contrasts. Preserve the eight independent minutes and final collection minute. |

**Counts:** 1 FIRM, 2 SOFT. Repeated patterns are charged to their first affected day.

- Day 93: 1 FIRM, 1 SOFT.
- Day 94: 0 additional FIRM, 0 additional SOFT.
- Day 95: 0 additional FIRM, 1 additional SOFT.

**Data fixes for the lead:** In `data/plans/math-grade-6/materials.csv`, change the `Raised blank grid` row's `used_days` from `88 89 90 91 92` to `88 89 90 91 92 93 94 95`. Retain the existing per-student quantity and prohibition on supplied numbers, place labels and steps.

**For the layer above:** The short-period, outstanding-paper and final scoring findings are reported once in the section report. No additional change to the higher layers is required.

**Checked / not checked:**

- Walked every classroom block on the 50-minute and 45-minute paths for 30 students, including distributing and collecting papers, turns, transitions and teacher observations.
- Checked all four repair routes, second needs, persistent misses, correct-work verification and the six privately assigned retries. The exit attempt scan can fit inside the eight independent minutes at 90 seconds.
- Checked the 1 + 2 + 2 minute feedback return, deferred assessment completion, private late response, home schedules and no-copy alternatives. No once-a-week path is specified.
- Checked the named paper supplies, existing student pages, route sheet, short key, retry masters, day 92 slip and private record. No physical safety fault found.
- Ran the read-only course shape query. Mechanical gates and the other readers' assigned checks were excluded by the narrowed brief.
- No files changed. No outside research or memory-derived evidence was needed. Timing estimates have not been classroom-tested.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: pass)

I read all three days in order, including the home versions, and solved all 25 item rows. I checked the returned work, guided repair tasks, independent practice and exit alternatives against earlier teaching and everything students could see. All 24 fixed numerical answers are correct. The remaining question appropriately depends on the student's own measurement plan. I found no demonstrable answer giveaway, untaught requirement or incorrect numerical key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/math-grade-6/items.csv:816` (`s05-S1`), `d094.md:92` | SOFT | key | The meeting sample gives the horizontally written sum with a terminal zero. It does not show the regrouping required by the standard algorithm. The scoring criteria correctly require independent steps, so the sample is less complete than the criteria. | Expand the answer and meeting sample to “Align 47.306 and 8.570 by place. Add the fractional columns to get 876 thousandths. Exchange 15 ones for one ten and five ones. Four tens and the new ten give five tens. The sum is 55.876.” |
| `data/plans/math-grade-6/items.csv:935`, `wrongs.csv:953` (`s05-P95-3`), `d095.md:133` | SOFT | key | The key gives only 2090 and lists 209 as wrong. A student writing the digits 209 one column to the left in a vertical algorithm has represented 2090 correctly. The wrong-answer note identifies a lost shift, but the scoring line could distinguish the two representations explicitly. | Set `steps` to “Needed for has it: 2090, or 209 correctly shifted one place left with the 9 in the tens column.” Change the wrong-answer description to “209 written without the tens shift.” |

Counts: 0 FIRM, 2 SOFT

- Day 93: 0 FIRM, 0 SOFT
- Day 94: 0 FIRM, 1 SOFT
- Day 95: 0 FIRM, 1 SOFT

Data fixes for the lead: The optional `s05-S1` and `s05-P95-3` key clarifications above. No numerical corrections.

For the layer above: The E90b and E95f story reuse is recorded once in the section report.

Checked / not checked:

- **Day 93.** Verified the benchmark opening against `d053.md:37-41` and `d084.md:36`. Traced P1a and P1b to `d082.md:38-54` and `d083.md:40-42`, P1c to `d085.md:40-42`, `d086.md:41-47` and `d087.md:40-42`, P1d to `d068.md:50` and `d092.md:40-48`, and P2 to `d089.md:41-47` and `d090.md:40-54`. Both sides supply the necessary measurements without supplying the calculated results.
- **Day 94.** Verified ratio doubling against `d030.md:39`. Checked S1 through S4 against the decimal instruction above and S5 through S6 against `d089.md:41-47` and `d090.md:40-54`. The numerical key agrees with the calculations and is withheld until attempts are complete.
- **Day 95.** Verified the missing-factor opening against `d068.md:38-50`. Checked the personalized revision question, all nine worked repair contrasts, all four fresh partial steps and all six retry alternatives against days 82 through 92. The original papers support revision. The assigned retries require new calculations after the supports are cleared.
- Checked both home and classroom answer exposure, including the teacher-only answers, displayed headings, reverse sides and separate retry masters. No supplied figure carries an answer. The measurement sketch is student-generated.
- Verified the relevant `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `materials.csv`, `errors.csv`, `ledger.csv`, `source-map.csv` and assessment-record entries. Days 94 and 95 are identified as original in `source-map.csv:163-164`.
- Mechanical checks, timing, staffing and handoffs were outside this reader's assignment. No unsafe question or activity was identified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 93, 94 and 95 in order, including their teacher, student, home, alternate-room and shorter-period instructions. I traced the incoming day 92 exit and earlier repair commitments, both assessment papers, all marked components, the six assigned retries and the receiving day 96 plan. The ordinary classroom returns on day 95 agree with the handback ledger. The planned shorter calendar and the home return of E92 do not preserve their stated commitments.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d093.md:70`, `d094.md:70`, `d095.md:97` | FIRM | lost | `scope-and-sequence.md:139,143` explicitly omits unrelated opening practice on scheduled 45-minute assessment days and retains a 45-minute response core. All three pages instead drop Share. Day 93 gives 34 + 6 = 40 assessment minutes instead of the promised 45, cutting five of P2's eleven minutes. Day 94 gives 10 + 13 + 17 = 40 minutes and loses the five-minute marking routine. Day 95 gives 5 + 10 + 15 + 10 = 40 core minutes, losing five of the twenty revision minutes promised in `s05.md:99-100`. Reserving completion time after class does not restore the scheduled core. This is one repeated fault. | Rewrite all three 45-minute directions to omit the unrelated retrieval question. Prepare the private returns and papers before class, preserve essential filing and distribution, and retain day 93's 34 + 6 + 5 assessment minutes, day 94's 10 + 13 + 17 + 5 assessment and marking minutes, and day 95's 5 + 10 + 15 + 5 + 10 response minutes. Keep `drop_first: Share` for unexpected delays only. |
| `d095.md:85-91` | FIRM | handoff | `d092.md:81` and `u05-3.md:209` expressly tell the parent to hold E92 through both assessments and use the first minute of day 95's Return and repair to check both shifts. The home version brings out only the two assessment papers and comments. It gives no instruction to retrieve E92 or act on its cue. The classroom version at `d095.md:38-40` and `handbacks.csv:105-107` preserve the promised 1 + 2 + 2 minutes. | Add the held day 92 slip to Swap. In the existing five-minute Return and repair, spend one minute checking the two shifts on E92, two on the measurement-plan comment and two on the short-paper comment. Include a remaining scaling error when choosing the division-units contrast and retry. |
| `d093.md:18,74`, `d094.md:16,74`, `d095.md:17,101` | FIRM | handoff | The section promises raised blank grids as an access option through the assessments and exits (`u05-4.md:161`). All three days offer them, but their materials lists omit them and `materials.csv:197` ends their use on day 92. A teacher preparing from those lists has no instruction to retain the accessible material for these days. | Extend the existing Raised blank grid row through days 93, 94 and 95. Name that material as needed in each day's materials header, retaining the rule against supplied numbers, place labels and algorithm steps. |
| `d093.md:63-66` | SOFT | other | The home directions reserve five additional minutes, but the timed parts total only 34 + 6 = 40. The generated home heading consequently says 40 minutes. The parent can recover the intended full time from the Skip paragraph, but the two instructions are easy to read differently. | Make the five finishing minutes an explicit timed part and preserve the 45-minute assessment allowance for this Application day using the check engine. Coordinate the home-minute validation with the lead if necessary. |
| `d093.md:65,94-114` | SOFT | other | The four layout references have no distinct student-page labels for the home generator. The generated directions identify the first two as the same side and the last two under the same sketch instruction. The item stems still contain their letters. | Give the four references distinct bold labels on their own question lines, such as Decision A through Decision D, without naming the operations. |
| `d094.md:65-66` | SOFT | handoff | The home review calls for a separate list after the parent collects all work, but the home assessment never asks the child to make that list. The classroom version supplies the routine at lines 39 and 43. | During the forty minutes, have the child copy only the six final results in order onto separate scrap paper. Collect the worked paper and leave that list for the short-key comparison. |
| `d095.md:85-93` | SOFT | handoff | The home version names a route sheet and a matching slip but gives the parent no explicit correspondence between the four routes, the six numbered masters and the error being repaired. The classroom assignment instructions are at lines 71-75. The generated home print line also names only the student page and one exit ticket. | Name Four repair routes in Swap and give the parent the six-way assignment rule from lines 71-75. Have the adult prepare only the matching Retry master and keep the other versions away. |
| `d095.md:105-107` | SOFT | handoff | The next-day grouping instruction explicitly uses the retry sort. The revised record can still contain a different unresolved operation even when the assigned retry passes. `u06-1.md:82` preserves a five-minute place for unresolved day 95 errors, so a receiving slot exists. | Flag outstanding needs from both the revised record and the retry sort. Identify the priority calculation for the three-minute practice and the remaining matching contrast for the five-minute group. |

Counts: 3 FIRM, 5 SOFT, counting repeated patterns once.

| Day | FIRM affecting the day | SOFT affecting the day |
|---|---:|---:|
| 93 | 2 | 2 |
| 94 | 2 | 1 |
| 95 | 3 | 2 |

The shorter-calendar and grid findings each affect all three days. The earlier unresolved-needs finding is counted only in the section report.

Data fixes for the lead: In `data/plans/math-grade-6/materials.csv:197`, change `Raised blank grid.used_days` from `88 89 90 91 92` to `88 89 90 91 92 93 94 95`. Preserve the other cells. No handback-row changes are needed.

For the layer above: `scripts/lesson.py:354,362-372,2555-2557` treats the day 93 Application as a teaching day for home timing despite its explicit check engine and end-of-unit evidence. Allow the assessment home range and assessment label for this case so the full 45 minutes can be stated as timed parts. Preserve the existing classroom kind and assessment evidence.

Checked / not checked:
- Checked every scheduled part and its corresponding plan and `days.csv` entry, including the three openings, promised contrasts, written frames, named sheets, assessment evidence, omission instructions and home exits.
- Checked E92's classroom return, P1 and P2, S1 through S6, the separate revised record and the assigned retry against `handbacks.csv:105-108`. The day 95 classroom returns use 1 + 2 + 2 = 5 minutes as recorded.
- Traced errors A through I to separate contrast rows, the appropriate retry versions and the receiving plan's three-minute calculation and five-minute follow-up.
- Day 96 has a section plan at `u06-1.md:79-82,155-157` but no written day page. Its planned receipt is present. Actual day-page receipt remains unverified.
- Both verbose engine reports returned zero mismatches. The full `lesson.py check` stopped for lack of a writable temporary directory. The read-only scoped `lesson_course.py math-grade-6 93 95` check with printing disabled returned zero failures across the three days and nine pieces. `frame.py check math-grade-6` returned zero failures.
- Verified the generated home instructions in memory without creating files. Printed page fit, independent timing feasibility and blind question solving were outside this read. No external or memory-derived factual claim supports a finding.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:93": {"courses/math-grade-6/u05-4/d093.md": "611a6bfcd1c6fb79"}, "day:math-grade-6:94": {"courses/math-grade-6/u05-4/d094.md": "354a03c89cb09605"}, "day:math-grade-6:95": {"courses/math-grade-6/u05-4/d095.md": "1882d12f0bde2237"}} -->
