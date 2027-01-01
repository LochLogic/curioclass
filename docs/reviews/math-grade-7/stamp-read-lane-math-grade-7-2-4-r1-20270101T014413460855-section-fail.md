STATUS: FAIL
Line: section math-grade-7 2.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, the opener, all nine student pieces, the unit plan, the applicable course rules and the relevant ledger rows. I traced the work for one teacher and 30 students. The ordinary day totals add to 50 minutes, but the repair schedule, the split repair on day 26, the shorter calendar and the marking allowance need correction before the section is ready for a final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-4.md:58,78,95,119,143,166 | FIRM | timing | The plan promises a five-minute common repair in the opening. The unit plan, s02.md:121, requires five to ten minutes for a widespread miss in the next teaching core, preserving retrieval. All four day openings allocate 60 seconds to returns, 60 to correction, 90 to retrieval and 90 to scanning. That is 300 seconds already. Replacing the 60-second correction with the promised 300 seconds gives 540 seconds. The independent group is already assigned to another need when two needs are widespread. | Keep the opening's one-minute cue and retrieval. Put the five-minute common repair in independent minutes 1 to 5. For two widespread needs, reserve minutes 6 to 10 for the second, replacing parallel practice and naming the practice retained for everyone. State the corresponding cuts on the short paths and preserve the exit. |
| u02-4.md:98; split.md:16-30 | FIRM | one-adult | The widespread split-card branch requires the teacher to scan both products. The cart panel alone requires the rate, rule and substitution. For 30 students, even three single-mark glances cost 30 × 3 × 3 = 270 seconds in its 120 seconds. The drawing panel's two dimensions and area likewise cost 270 seconds in 180. This excludes writing, coaching and revealing the checks. The same branch reaches d026.md:58. | Keep the three-minute and two-minute panels. Give students a revealed three-feature check after each attempt. On the whole-class branch have the teacher scan one large diagnostic mark per student across the five minutes, then inspect the other features on the flagged papers during the subsequent practice. Specify the teacher's sampling and self-check separately. |
| u02-4.md:104-149,189-191; opener.md:10-18 | FIRM | timing | The shorter-year route in scope-and-sequence.md:150,156 requires ten minutes of day 28 inside day 27, retaining the comparison of two travel graphs and the steepness connection. The section supplies no combined schedule. Day 27 already uses 5 + 7 + 8 + 20 + 5 + 5 = 50 minutes. Adding the required comparison gives 60. The ordinary day 29 opening also relies on a separate day 28 exit. | Add a 150-day route to the plan and opener. Use day 27's 40-minute route plus ten minutes with Robot paths after the point work and before the exit. Specify two minutes to read scales, three to place guides, three to compare both readings and two to connect speed with steepness. Name the work collected and the return and repair that day 29 receives. Supply Robot paths on the combined day. |
| u02-4.md:78,87-88,111-112,135-136,158-159; record.md:14 | FIRM | timing | The blanket 20 seconds per paper includes checking, recording, writing a cue and filing. Day 27's general meaning, example, start and rate alone require 4 × 5 × 30 = 600 seconds. Ten written cues add at least 50 seconds before recording and filing. Day 29's two axis labels, ray and marked point take at least 4 × 3 seconds, and its equation, labeled rate and interpretation take at least 3 × 5 seconds. That is 810 seconds for 30 before recording, cues or filing. The ten-minute allowance fails even without a full class of misses. | Replace the uniform estimate with item-specific budgets. Allow 30 seconds per slip on days 26 to 28 and 35 seconds on day 29, including the two recorded features, a short cue and filing. Print 15, 15, 15 and 18 minutes respectively. Name the daily exit as the work marked closely, keep practice self-checked, and complete marking before the next opening. Update each Tomorrow paragraph. |
| u02-4.md:72,78; opener.md:18 | SOFT | timing | The three-minute layout allowance gives six seconds per desk for placing returned work in the right folder, setting out the new sheet and slip, and checking the ruler. This can work with folders already in desk order, but the plan also calls filing part of marking. | Specify that marking ends with slips filed in numbered desk folders. Use the three minutes for setting out the two new papers and checking straight edges. Include separating the 15 two-up sheets in the six-minute copying allowance. |

Counts: 4 FIRM, 1 SOFT

Data fixes for the lead:

- In `handbacks.csv` rows 34-41, distinguish the opening return and cue from the five-minute widespread repair in the teaching core. Retain the split provision for X25a and X25b.
- In `materials.csv` row 32, include day 27 as a conditional use of Robot paths on the 150-day calendar. Record the combined-day return arrangement in the applicable handback notes.
- Keep ordinary `days.csv` totals unchanged. The revised marking estimates belong in the section and day headers.

For the layer above: none. The unit plan provides time for widespread repairs by replacing parallel practice. The shorter calendar identifies the work to retain.

For the layers below: Correct the day 28 scans, the independent-work gaps and the individual graph provision without printing, as detailed in the days report. Carry the section-level corrections into the affected days without counting them again.

Checked / not checked:

- Read the four day allocations, all section pieces, the shared private record, relevant earlier saved work and the handback and materials rows.
- Checked 50-, 45- and 40-minute routes, the 150-day calendar, home teaching, paper substitutes, preparation, marking and repair branches. The frame specifies five meetings a week and supplies no once-a-week route.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course math-grade-7`. The explicit engine reports a 13-minute independent-work floor for the standard day.
- No unsafe handling identified. The activities use paper and checked straight edges.
- Timing estimates use the brief's scanning and writing allowances and my estimates for classroom actions. No classroom trial or physical print test was performed. No outside source or remembered factual claim was needed for this assignment.
- Mechanical gates, answer validity and the separate full handoff review were left to the other readers as directed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all ten supporting pieces, the unit plan and the relevant course data. I solved the questions against the student materials and checked the SVG drawings against their scales and keys. Four FIRM findings remain. The four exit graphs support the intended answers, and their numerical labels do not supply the contextual explanations students must produce.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u02-4.md:183`, `items.csv:269` | FIRM | content | Both versions of the day 26 doubling question reuse a solved case. The plan's 23 cm edge was doubled in `s02-P21-1` (`items.csv:177`), returned on day 22. The replacement 29 cm edge was doubled in `s02-P14-6` (`items.csv:138`), with 58 cm explicitly checked in `d014.md:53` and recorded in notebooks. This breaks `lessons.txt:61`. | Use a 37 cm edge throughout. Its double is 74 cm. Update the plan, day, key, wrong answer and ledger together. |
| `courses/math-grade-7/u02-4/starts.md:14` | FIRM | content | “Plot whole panels” supplies the decision about whether half a completed panel counts before `s02-P26-4` asks it (`items.csv:271`). The same question appears in `d026.md:54,86`. A student can answer that part from the direction alone. This breaks `lessons.txt:54,58`. | Replace the first sentence with “Plot the panel rows on notebook axes.” Keep the decision about intermediate points for students. |
| `courses/math-grade-7/u02-4/robots.md:16` | FIRM | key | `s02-P28-2` requires exactly 36 m for R and 60 m for S, followed by exact speeds in `s02-P28-3`. Both vertical scales have lines only every 10 m. R crosses the four-minute guide between 30 and 40, with no smaller divisions to count as instructed in `d028.md:42`. The ray is mathematically correct, but the supplied reading scale does not establish the required exact value. This breaks `lessons.txt:73`. | Add matching minor ticks every 2 m on both vertical scales, retaining the numbered tens. The four-minute guide then gives 36 m at the third minor interval above 30 and 60 m on a labeled line. |
| `courses/math-grade-7/u02-4/axes.md:18`, `items.csv:299` | FIRM | key | `s02-P29-6` asks what one horizontal unit means in each view. “One centimeter in the first and one gram in the second” answers that question correctly. The key additionally expects both corresponding outputs, 12 grams and 1/12 centimeter. The second grid also uses 12 grams per interval (`d029.md:48`), so identifying a horizontal unit and finding its output are distinct demands. This breaks `lessons.txt:73`. | Replace the question on both pages with “What quantity goes across in each view? For an input of 1, give the output and its unit in each view.” Retain the five-centimeter comparison and reciprocal answers. Provide room for both rates or direct students to their notebooks. |
| `courses/math-grade-7/u02-4/split.md:16-22` | SOFT | other | The Drawing repair provides three ruled lines for a labeled rectangle. The general notebook direction in `d026.md:112` supplies an alternative drawing surface, but the named repair sheet itself suggests students should draw on the lines. | Replace the three lines with an open sketch box or explicitly direct students to make the labeled sketch in their notebooks. |

Counts: 4 FIRM, 1 SOFT.

**Data fixes for the lead**

- `items.csv`, `s02-P26-2` — change the edge to 37 cm, answer to `74 cm.`, compute to `37*2` and value to `74`.
- `wrongs.csv`, `s02-P26-2` — change shown to `39 cm`, compute to `37+2` and value to `39`. Retain error A.
- `ledger.csv:346,2061` — replace the day 26 doubling references with 37 cm and remove the superseded explanation about switching from 23 to 29.
- `items.csv`, `s02-P29-6` — retain the first sentence and replace the second with the two questions given above. Keep the existing computations and answers.
- Retain the item IDs and increment changed item and day versions.

**For the layer above:** none.

**For the layers below:** Change the day 26 confirmation at `d026.md:38` to 74 cm. Retain the day 28 guide instructions after adding the missing subdivisions. Address the separate day-level findings below.

**Checked / not checked**

- Checked the four planned exits, their keys and wrong answers, all supporting pieces, earlier cases, applicable ledger rows and drawing coordinates.
- Verified source rows 26A through 29A against the open preparation narratives for [Lesson 10](https://im.kendallhunt.com/MS/teachers/2/2/10/preparation.html), [Lesson 11](https://im.kendallhunt.com/MS/teachers/2/2/11/preparation.html), [Lesson 12](https://im.kendallhunt.com/MS/teachers/2/2/12/preparation.html) and [Lesson 13](https://im.kendallhunt.com/MS/teachers/2/2/13/preparation.html). They support the graph, point, comparison and reciprocal-rate concepts. The numerical situations are identified as invented practice.
- The section plan marks the curve and omitted-label error examples as coming from memory. Their mathematical claims check directly. No outside factual conclusion in this report rests on memory.
- Checked SVG source code. Printed rendering, mechanical checks, timing and handoffs were outside this reader's assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the complete section plan, all ten pieces, the unit plan, the applicable course rules and ledger rows, and the handoffs from section 2.3 into section 2.5. The four standard exits match their item rows and numbered graphs. The section needs another round before the final read. The principal faults concern the shortened calendar, repair commitments and work carried between days.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-4.md:58, 78, 95, 119, 143, 166 | FIRM | handoff | The section promises a five-minute common repair in the next warm-up. The unit plan, s02.md:121, requires five to ten minutes in the next teaching core while preserving retrieval. The receiving pages actually allocate one minute for return, one for correction and three for retrieval. Their independent repair periods have no corresponding handback rows for exits 26 through 29. | Reserve the opening for return, a private cue and retrieval. Put the five-minute common repair in independent minutes 1 to 5, replacing parallel practice. Otherwise use those minutes for the identified group. Align the opener, receiving pages and handback rows through day 30. |
| u02-4.md:58–66, 122, 145, 169 | FIRM | handoff | The plan provides another repair for a different need but gives no named, separately timed attempt to a student who still misses the repair itself. This breaks lessons.txt:40, rule 44. The flow, point and comparison groups revisit old work without a defined subsequent independent attempt. The reversed-axis handoff has the same omission on day 30. | Within each five-minute repair, reserve minutes 1 to 3 for the relevant correction, minute 4 for a fresh individual attempt and minute 5 for checking it. Supply distinct prompts for D/E/G, G/H, B/G and B/G respectively. Specify the follow-up for an unsuccessful attempt without assigning two different repairs to the same minutes. |
| u02-4.md:119–149, 191 | FIRM | lost | Scope-and-sequence.md:150–156 folds day 28 into day 27 on the 150-day calendar. It specifically retains ten minutes comparing two travel graphs on common axes and connecting steepness to the constant. Neither the plan nor the opener gives that route. Day 29 still expects a separate day 28 ticket. | Add the combined-calendar route to the plan and opener. Give day 27's shortened lesson its 40 minutes and insert ten minutes after point interpretation for the travel comparison, including independent comparison evidence. Name the graphs, both exit records, preparation, marking and the next meeting's combined return and repair priority. |
| u02-4.md:98–99 | FIRM | handoff | Section 2.3 promises a five-minute day 26 comparison using both saved notebook pairs, with three minutes plotting and two explaining (u02-3.md:17, u02-3/opener.md:34). The receiving plan omits the plots. D026.md:60 gives them only to students outside the repair group. | Restore both saved pairs to the day 26 comparison for everyone. Allocate three minutes to the separate plots and two to comparing intermediate lengths with whole counts. Identify where the comparison survives when Partners is dropped. Keep the signed-coordinate retrieval and panel plot. |
| materials.csv:36–39 | FIRM | handoff | Each numbered graph lists only its issue day in `used_days`. The following day's repair uses that same graph. D027.md:36,56 tests the returned flow graph, d028.md:36,54 traces the returned point graph, d029.md:36,56 marks the returned travel graphs, and d030.md:36,54 exchanges the returned headings and coordinates. | Add the receiving day to each graph's `used_days`. Name the returned graph alongside the new graph in each receiving materials line. Keep it attached to its original slip. |
| u02-4.md:183 | FIRM | content | The plan still directs students to double 23 cm to 46 cm. Items.csv:269, ledger.csv:346,2061 and d026.md:38 use 29 cm and 58 cm. The ledger explicitly records the replacement because day 21 already doubled 23 cm (items.csv:177). These give teachers different retrieval questions and answers. | Change the section's day 26 retrieval sentence to doubling 29 cm to 58 cm. Retain the signed points. Reconcile the obsolete opening sentence of the ledger note through the ledger script. |

**Counts:** 6 FIRM, 0 SOFT.

**Data fixes for the lead:**

- In `materials.csv`, change Graph 26 through Graph 29 `used_days` respectively to `26 27`, `27 28`, `28 29`, `29 30`. Preserve `made_day` and `scored=no`.
- In `handbacks.csv:38–41`, retain the five-minute openings, with notes specifying return and private cue during retrieval. Add `26,27,s02-X26,On your own,5`, `27,28,s02-X27,On your own,5`, `28,29,s02-X28,On your own,5` and `29,30,s02-X29,On your own,5`. Leave the single-letter field blank for alternative errors and identify their distinct routes and retry minutes in each note.
- In `ledger.csv:346`, replace the obsolete initial instruction to double 23 with the current 29 cm case. Preserve the explanation of the replacement.
- Record the combined-calendar graph use and alternate handback destination in the applicable materials and handback notes. Add item and wrong-answer rows for the distinct retry prompts when written.

**For the layer above:** none. The unit plan and scope and sequence already specify the required repair location and shortened-calendar work.

**For the layers below:** Carry the corrected repair and graph-return instructions through days 26–30. Restore the saved-pair comparison for returning students. Supply the shortened-calendar routes and the missing home repair directions identified in the days report.

**Checked / not checked:**

- Checked all section day blocks, exit stems and shapes, model changes, error contrasts, source-credit assignments, supports, paper pieces and incoming and outgoing commitments.
- Both requested day-shape reports returned zero engine mismatches. The frame check returned zero failures.
- The normal lesson check could not create a temporary print file. The rerun with browser printing disabled reported zero failures for all ten pieces and four days. The repository-wide command exited 1 without a failure in this section.
- The plan identifies the curve and omitted-label misconceptions as coming from memory. No outside-source verification was required for this assigned handoff read. No independent timing, blind key or rendered-print review was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.4": {"courses/math-grade-7/u02-4/axes.md": "560e0a4cd56c3dba", "courses/math-grade-7/u02-4/graph-26.md": "b293eb3018c0a670", "courses/math-grade-7/u02-4/graph-27.md": "c5da7a34ad483cff", "courses/math-grade-7/u02-4/graph-28.md": "37025b80b4db913f", "courses/math-grade-7/u02-4/graph-29.md": "9417f042c2928fe8", "courses/math-grade-7/u02-4/opener.md": "bebde97cda7f689e", "courses/math-grade-7/u02-4/robots.md": "3cb082730bd82a37", "courses/math-grade-7/u02-4/split.md": "5404227b8a40b1c2", "courses/math-grade-7/u02-4/starts.md": "92eb7ae10f43be33", "courses/math-grade-7/u02-4/wire.md": "da0efd5392e124c5", "docs/courses/math-grade-7/u02-4.md": "01841e9bcc104091"}} -->
