STATUS: FAIL
Line: section math-grade-7 2.5

## Reader: clock (its own verdict: fail)

I read the complete section plan, its nine supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. I checked the schedules against one adult and 30 students, including the shorter routes. Two timing faults originate in the section plan. The shared repair schedule exceeds the available opening, and the shortest assigned retries leave substantial independent time without work. The section needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-5.md:124,137,149,166,190 | FIRM | timing | The plan puts a five-minute common repair in a five-minute opening that also requires returning work and retrieval. On days 30 and 31, 60 seconds for the return + 300 for repair + 180 for retrieval = 540 seconds in 300. Even counting the return inside the repair leaves 480 seconds. The unit plan, s02.md:121, places the five-to-ten-minute widespread repair in the teaching core and preserves retrieval. Day 33 also receives only four minutes for the deferred cleaning repair in handbacks.csv:44. | Keep the opening for return, a brief cue and retrieval. Put the five-minute common repair in the first independent slot on days 30 and 31, replacing parallel practice. On day 33 give the cleaning flag four minutes in repair and one minute of independent rechecking at the start of the retry when widespread. State the split in the plan and handback ledger. |
| u02-5.md:254,258; evidence-retry.md:14-42 | FIRM | one-adult | The plan assigns ten minutes to one retry and ten to verification. The Point route asks for the meaning of one already supplied ordered pair. Even allowing 60 seconds to open and read, 120 to sketch labeled axes, 60 to locate the point and 60 to write its meaning gives 300 seconds of work in the first 600. The Units route is similarly short. A student who has completed the work has at least five unassigned minutes before verification. The 40-minute route still gives the same ten-minute first attempt. | Give Point and Units a sequence of independent actions on the back of Evidence retry. For Point, construct the plot, exchange the axes, reconstruct the ordered pair and check both readings against the original quantities. For Units, draw the equal groups, calculate both rates, test a different number of strips and reverse the calculation. Give each route a fresh, keyed case to verify after the first attempt. Keep the student on the assigned feature and reserve the final change record. |
| u02-5.md:23,143; materials.csv:20-22,40-44 | SOFT | other | The materials ledger does not fully track the papers in use. Graph 30 is needed again on day 31, Graph 31 on days 32 and 33, and day 32 uses a returned unit slip. The private component sheet exists in components.md and is mentioned in the class-record note, but its issue and return are not explicit. The no-print directions on days 30, 31 and 33 also substitute a displayed question and blank paper for the complete paper exit specified here. | Extend the use dates below. Identify the private component sheet by printed title in the record row. Specify whether the paper exit is a reusable handwritten prompt inside the folded response paper, and budget its preparation before the day if that route is used. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead:

- `materials.csv`, `Graph 30`, change `used_days` from `30` to `30 31`.
- `materials.csv`, `Graph 31`, change `used_days` from `31` to `31 32 33`.
- `materials.csv`, `Graph 33`, change `used_days` from `33` to `33 34`.
- `materials.csv`, `unit slips`, add `32 34` to `used_days` for the returns.
- `materials.csv`, `proportions private record`, append to `note` the sentence “Prepare one Day 32 | Private feedback sheet per student for marking on day 32 and return it with the assessment on day 33.”
- `handbacks.csv`, retain `31,33,s02-X31,repair,4` and add `31,33,s02-X31,On your own,1,,For a widespread cleaning miss independently recheck the flagged feature in minute one before continuing the assigned retry.`
- Add practice rows and keys for the new Point and Units verification cases when those cases are written.

For the layer above: none. The unit plan already permits the necessary repair time in the teaching core.

For the layers below: Days 30 through 33 have additional timing findings listed in the days report.

Checked / not checked:

- Checked all section pieces, including the two-sheet assessment, feedback form, retry sheet, graph panels and opener, against the day materials, return schedules and relevant CSV rows.
- Checked the full, shortened, single-screen, no-copy and one-child arrangements. The course meets five times weekly. No once-a-week route is specified. The shorter-year calendar does not combine these four days.
- Checked the paper-only cleaning activity and ruler precautions. No unsafe action found.
- Used the course shape command for the planned minutes. Mechanical gates, independent question solving and the broader handoff review were left to the other readers as assigned.
- Timing estimates are desk calculations from the supplied brief and pages. No classroom trial, rendered print test, outside source or memory-based claim was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the unit plan, the relevant course rules and data rows, and the earlier teaching and practice needed to check the questions. I verified the mathematical content of the drawings from their SVG code. The section needs revision before the final read. Three practice or retry cases reuse answers already available to students, and one exit supplies a separately judged interpretation in its own wording.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u02-5.md:26-28` | FIRM | content | `s02-X30` gives “9.5 meters per minute” in the story and then asks students to explain the unit point. `items.csv:101` awards a separate tick for explaining both coordinates. The supplied rate already expresses the keyed meaning, 9.5 meters in one minute. The equation correction still requires work, but the interpretation can be copied. This breaks lessons 1 and 55. | Express the same steady rate in the story as “feeds 19 meters every 2 minutes.” Keep the two table rows, graph, proposed equation, correction and unit-point explanation. |
| `docs/courses/math-grade-7/u02-5.md:270` | FIRM | content | The day 31 retrieval `s02-P31-1` asks for exactly the product already printed in `s02-P17-9`, `items.csv:225`. Day 17's student page at `d017.md:144` gives `(7,161)` under the rule `p = 23n`. Day 31 changes the variable names and asks for 161. Students who did the earlier extra practice have the answer. This breaks lesson 61. | Keep the multiplier 23 and change the input to 12. Expect 276 and use 35 as the additive error. Update the day 31 confirmation and both ledger entries. |
| `docs/courses/math-grade-7/u02-5.md:258,270` and `courses/math-grade-7/u02-5/evidence-retry.md:18` | FIRM | content | The Units retry uses 95 marks shared among five strips. Day 32's retrieval already produces 95 from 19 and 5. Day 33 explicitly restores `19 × 5 = 95` immediately before the repair sequence. The earlier `s02-P27-1` also asks for 95 divided by 5. The forward calculation is already solved for students assigned this independent retry. Lessons 46 and 61 require a fresh case. | Use 145 marks shared equally among five strips. Expect 29 marks per strip or 1/29 strip per mark, according to the assigned direction. Retain the multiplication check. |
| `docs/courses/math-grade-7/u02-5.md:253-258` and `courses/math-grade-7/u02-5/evidence-retry.md:26` | FIRM | content | Secure students construct a deceptive example during repair and can submit it unchanged for the independent Challenge. `s02-P33-2` already asks for three matching rows at 21 per input and a fourth that breaks the pattern. `s02-P33-8` accepts any such example. The first answer satisfies the entire second prompt. This breaks the parallel-case requirement in `ENGINES.md:108` and lesson 46. | Keep the repair at 21. Change Challenge to “Make three matching rows at 23 per input. Add a fourth row that breaks the pattern.” Keep the existing example using outputs 23, 46, 69 and 93. Require a break from the multiplier 23. |

Counts: 4 FIRM, 0 SOFT.

Data fixes for the lead:

- `items.csv:101`, `s02-X30` — replace the story's rate with “19 meters every 2 minutes.” Keep the answer, both required features and the existing graph.
- `items.csv:309`, `s02-P31-1` — change input 7 to 12, answer to `The output is 276.`, `compute` to `23*12` and `value` to `276`. In `wrongs.csv:279` change `shown` and `value` to `35`, `compute` to `23+12`. In `ledger.csv:363,2071` replace the corresponding product and prediction.
- `items.csv:322`, `s02-P33-4` — change 95 to 145, answer to `29 marks per strip or 1/29 strip per mark, as assigned.`, `compute` to `145/5|F(5;145)` and `value` to `29|1/29`. In `wrongs.csv:292` use `1/29 mark per strip`, `F(5;145)` and `1/29`. In `ledger.csv:361` change 19 marks per strip to 29.
- `items.csv:326`, `s02-P33-8` — use the revised Challenge stem above and qualify the answer's acceptance sentence with the required multiplier 23. The existing numerical example and computation remain valid.
- Retain item IDs and advance changed item and day versions under `LESSON-DAY.md:320-321`.

For the layer above: `docs/courses/math-grade-7/s02.md:199` supplies the same unit rate that exit 30 asks students to interpret. Express the rate as 19 meters every two minutes there as well. The goal in `days.csv:31` is “Reconcile a story with a table and graph and reject an inconsistent equation.” Both the goal and the mathematical relationship remain intact.

For the layers below: Carry the revised cases into days 30, 31 and 33. Day 31 also gives away the outcome-test answer during practice. Day 33 leaves a completed graph available for its Start retry. See the days report.

Checked / not checked:

- Checked the section's questions against unit field 5, the exit questions, the relevant item and error rows, the case ledger, earlier practice and the student pieces.
- Verified the table values, graph scales, marked coordinates, rays, curve and four packets of six seeds. The drawings supply the required mathematical evidence.
- Verified source rows `30A` and `31A` against [Four Representations](https://im.kendallhunt.com/MS/teachers/2/2/14/preparation.html) and [Using Water Efficiently](https://im.kendallhunt.com/MS/teachers/2/2/15/preparation.html). They support the respective representation and water-modeling purposes. The particular numerical cases are identified as invented. Days 32 and 33 are recorded as original work.
- The section identifies missing labels, skipped rows and the curve misconception as drawn from memory. I treated those as anticipated errors, not established frequencies. No finding relies on an unverified outside fact.
- Mechanical gates, timing, general engine compliance and handoffs were excluded by the assigned question-only read. No rendered output or earlier review was opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine pieces, the unit plan, the applicable course rules and ledger rows, and the adjoining handoffs. The assessment preserves the four required parts and the 17-point record. The section is not ready for final read. Its repair allocations conflict with the unit plan and handback ledger, and several promises have no corresponding instruction or material record.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-5.md:124,190-192 | FIRM | handoff | `s02.md:121` requires a five-to-ten-minute repair in the next teaching core when many miss. The section assigns the first five-minute repair to the warm-up, which also owes retrieval. Day 31 actually gives ribbon errors one minute there and two minutes in independent work (`d031.md:37,55`). The latter only checks products and a unit label. A persistent reversed-coordinate error G has no specified second attempt. `handbacks.csv:42` records only the opening. | Keep the opening return, cue and retrieval. Reserve independent minutes 1 to 5 on day 31 for the largest ribbon need. Distinguish testing the additive rule, checking every row and tracing both coordinates. Give each student a fresh attempt for the assigned error, check it, and name a later covered recheck for persistent misses. Record the independent slot in handbacks.csv. Preserve the ten-minute predictions and both plots on shorter routes. |
| u02-5.md:137,200,253-254 | FIRM | handoff | The plan promises five minutes for comparison and five for correction after deferring exit 31. `handbacks.csv:44,64-69` instead allocates four minutes to cleaning and six to the pump and distance questions. `d031.md:97` and `d033.md:50-52` follow that allocation. Four minutes also falls below the unit's five-minute repair minimum when many miss. A student who still misses cleaning error C, G or H and has a different assessment assignment gets no separate second attempt. Day 34's group is already committed to the tank correction (`u03-1.md:101-103`). | Reserve five minutes for the cleaning comparison and five for its correction on day 33. Move the six individual pump and graph checks into named verification minutes, preserving the assessment retry and written change. Give persistent cleaning misses a separate fresh check before filing. Reallocate the shorter versions explicitly and synchronize the handback rows and both sending and receiving pages. Reserve day 34 for exit 33. |
| u02-5.md:246,251-253 | FIRM | engine | The first part dropped on day 33 contains the only `Show: cards` check. Consulting the record directly does not elicit a current response from every student. `ENGINES.md:53,108` places I2 in the response sort. The shortened classroom routes at `d033.md:99` omit it entirely. | Put the private card signal and teacher check in the retained opening or repair part on short days. Have everyone show the assigned feature, check it against the record, and redirect mismatches before independent work. Keep the five rate comparisons in their relocated verification minutes. |
| materials.csv:40-42 | FIRM | handoff | The three graph panels list only their issue days. Graph 30 is needed again to check the ribbon slip on day 31, Graph 31 returns on day 32 and is reopened on day 33, and Graph 33 returns for day 34's correction. The earlier graph rows explicitly retain their panels through return. The current rows do not tell a teacher preparing the receiving folders to retain these panels. | Extend `used_days` as listed below. State that each panel stays attached to its numbered slip through its final repair. Name the returned panels on the receiving materials lines, including the day 34 handoff. |
| handbacks.csv:54-69 | FIRM | handoff | `u02-5.md:214,251` collects the retrieval and restores it the next day. `d032.md:37,86` collects numbered retrieval scrap and promises all scrap back. `d033.md:36-38` returns it and restores both products in opening minute two. The ledger routes the assessment items but has no row for `s02-P32-1`, so the separate collected paper disappears from the handback instructions. | Add a zero-additional-minute handback for the numbered retrieval scrap. Specify return with the packet and use during the existing 40 seconds of opening minute two. Name retrieval and assessment scrap separately on the receiving materials line. |
| opener.md:10-18 | FIRM | lost | `u02-5.md:13` requires an explanation of why a straight ray from zero and a fixed multiplier describe the same continuous relationship. The opener mentions matching units. Day 30 explains discrete bands and compares two distances, but neither page supplies that promised connection. `LESSON-DAY.md:32-33` assigns the adult mathematical explanation to the opener. | Add the connection using the travel ray. At one second the distance is 2 meters. Scaling both coordinates by any nonnegative factor gives `(t,2t)` on the same ray. Conversely, every point on that ray has that multiplier for positive time, with zero distance at zero time. Contrast the permitted whole-band inputs. |
| u02-5.md:143 | SOFT | other | The general preparation split is seven minutes for copies and checks and two for layout. Days 30, 31 and 33 use six and three. The nine-minute totals agree. | State the six-plus-three split for those three days and retain the separate seven-plus-one-plus-two assessment preparation. |
| u02-5.md:282 | SOFT | other | The outstanding-work list still calls for graphs, school records, assessment, response choices and a Spanish family note. The pieces now exist, including the Spanish note in `u02-1/family.md:14-16`. | Replace the completed entries with references to the existing pieces and retain only genuinely outstanding work and the memory qualifications. |

Counts: 6 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv:40` Graph 30, set `used_days` to `30 31`.
- `materials.csv:41` Graph 31, set `used_days` to `31 32 33`.
- `materials.csv:42` Graph 33, set `used_days` to `33 34`.
- For those three rows, add the corresponding return and repair days to `note`. Keep the graph attached to its slip.
- Add `30,31,s02-X30,On your own,5` with blank `error` and a note specifying the A, C and G alternatives, individual retry, check and persistent-miss recheck.
- Add `32,33,s02-P32-1,Warm-up,0` with blank `error` and a note specifying return with the assessment and use in the existing 40 seconds of opening minute two.
- Under the proposed day 33 repair allocation, change `handbacks.csv:44` to ten minutes in repair, split into comparison and correction. Move rows 64-69 to `On your own`, one minute each, with the six verification minutes identified in their notes. Reconcile the short routes before adopting that allocation.

For the layer above: none. The unit requires targeted repair, the complete assessment and one response day. The conflicts arise in the section's allocation and implementation.

For the layers below: Restore the incoming Graph 29 repair, the complete ribbon and cleaning repairs, the shortened response signal, the correct pump assignment, the promised response spaces and the missing paper-path instructions detailed in the days report. Carry the attached Graph 33 panel into day 34.

Checked / not checked:

- Checked section and unit promises against days 30-33, the nine pieces, day 29's outgoing instructions, the day 34 plan, and relevant course CSV rows.
- Checked the two day-shape reports. Both reported zero plans off their engine. No finding named this section.
- The full lesson check stopped because the sandbox had no usable temporary directory. The scoped read-only check without browser printing reported zero failures in the nine pieces and two day 30 materials failures. The structural frame check passed with zero failures.
- Checked source assignments and credits against the ledger, including [Four Representations](https://im.kendallhunt.com/MS/teachers/2/2/14/preparation.html) and [Using Water Efficiently](https://im.kendallhunt.com/MS/teachers/2/2/15/preparation.html). No external source verification was requested for this narrowed read. The plan identifies missing labels, skipped rows and the curve example as memory-based.
- Did not independently evaluate instructional pacing, blind-solve the questions or inspect rendered print output. The working promise table is omitted as requested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.5": {"courses/math-grade-7/u02-5/bands.md": "93fee506907c1ff3", "courses/math-grade-7/u02-5/cleaning.md": "383f5a81fe3de78f", "courses/math-grade-7/u02-5/components.md": "f2a7ac3992b4a562", "courses/math-grade-7/u02-5/evidence-retry.md": "e634166e7fb4649b", "courses/math-grade-7/u02-5/graph-30.md": "aff1bc1c867f176d", "courses/math-grade-7/u02-5/graph-31.md": "30abd5e1030f866c", "courses/math-grade-7/u02-5/graph-33.md": "bf013b4b152ba50e", "courses/math-grade-7/u02-5/linked.md": "6ff20de4e4ce3e3c", "courses/math-grade-7/u02-5/opener.md": "53b8a0035c528c72", "docs/courses/math-grade-7/u02-5.md": "c353daf6fb2fab31"}} -->
