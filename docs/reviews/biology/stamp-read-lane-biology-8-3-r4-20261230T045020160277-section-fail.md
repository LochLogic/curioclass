STATUS: FAIL
Line: section biology 8.3

## Reader: clock (its own verdict: fail)

I read the section plan, all six supporting pieces, the unit plan, the relevant course rules and data rows, and both day pages. I traced the classroom, board-only, shorter and home routes for one adult and 30 students. Two timing faults prevent a pass. The assessment opening requires a decision at the unit level, and the marking allowance does not cover the individual judgments required by the scoring grid.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u08-3.md:99-105 | FIRM | timing | Unit plan `s08.md:65` and `days.csv:123` reserve five minutes for preview. `handbacks.csv:176` requires another minute for the private woodland return before distributing packets. The required sitting is 1 + 5 + 20 + 20 + 3 + 2 = 51 minutes. The section acknowledges that it provisionally takes one minute from preview. The protected 50-minute alternative has the same conflict. | Resolve the opening allocation above the section. Retain the private return and approve four minutes of preview in the unit plan and day data. Then remove the provisional wording and retain the two 20-minute tasks, three-minute review and two-minute collection. |
| docs/courses/biology/u08-3.md:91-92,105 and courses/biology/u08-3/grid.md:14-32 | FIRM | timing | The 120 seconds per learner must cover full marking. Even allowing only five seconds per independently judged written feature, the nine island evidence cells take 45 seconds, the two rates and factor take three glances of three seconds, and the adaptation explanation takes five. The twelve valley judgments take 60 seconds and the two spoken judgments another ten. That is 129 seconds per learner, or 64.5 minutes for 30, before entering subtotals, total, priority and private cue. The one-hour allowance in `s08.md:131` is already exceeded. | Budget 90 minutes, with 180 seconds per learner. Allow 60 seconds for the island, 60 for the valley, 20 for the retained contribution and amendment, and 40 for totals, recording, feedback and filing. Score all components before day 123. Change the unit allowance and both marking headers together. |
| courses/biology/u08-3/opener.md:35-74 | SOFT | timing | The board route leaves little preparation or reading margin. The two board blocks contain approximately 154 entries counted as words. At 26 words per minute that takes 355 of 360 copying seconds. The valley script has approximately 210 words before repeating column names across the six years. Repeating the full headings adds about 40 words, making two passes approximately 250 seconds at 120 words per minute against 240 available. Short column names can make it fit. | Specify the repeated spoken labels as “year, water, surface, vegetation.” Give the full headings once. Keep the board layout and both complete readings. |
| docs/courses/biology/u08-3.md:123,130,138 and courses/biology/u08-3/repair.md:17,20 | SOFT | timing | The four minutes per comparison leave substantially different workloads across letters. A student on C or F can finish a short inference well before the next column opens. On F the first comparison supplies just two quantities and requires one subtraction. There is no further named task for an early finisher while the second comparison remains covered. | Within each four-minute interval, have early finishers identify the observation supporting their inference, write what the record cannot establish and name an observation that could change their conclusion. Keep the second column covered until its scheduled reveal. |
| docs/courses/biology/u08-3.md:132 and courses/biology/u08-3/opener.md:78-96 | SOFT | timing | Day 123's board text takes approximately 353 of the 360 copying seconds at the stated pace. The two-minute seating allowance gives four seconds per student for all returns and stationery, with ten shared oxygen strips also to place. This is possible with completed sets, but leaves little room to fold leaves, separate listening rows or assemble returns. | Assemble private sets as part of day 122's counted filing time. Have numbered loose leaves already folded and place each oxygen strip in its existing trio folder. Reserve the two preparation minutes for distributing completed sets. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead:

- `data/plans/biology/days.csv:123`, day 122, subject to the unit decision, change `opens` to `Read private cue and preview records silently`, retain `opens_min` = `5`, and change `check_min` to `return 1; preview 4; island 20; valley 20; review 3; collection 2`. Preserve the existing one-minute handback in `handbacks.csv:176`.
- The marking change belongs in the unit plan, section plan and day header. No assessment item or scoring-row change is needed.

For the layer above:

- `docs/courses/biology/s08.md:65` should allocate one minute to the private handback and four to silent preview. The current five-minute preview plus the separately required handback exceeds the course period by one minute. This needs the lead's decision.
- `docs/courses/biology/s08.md:131` should provide 90 teacher minutes for full scoring, recording and private feedback before day 123. The existing 60 minutes cannot cover the separately required scoring judgments at the brief's reading allowances.

For the layers below:

- Carry the resolved day 122 opening and marking allowances into `d122.md:8-9,36,64,79-81`.
- Day 123 needs explicit simultaneous work during the trio rounds and a clearer allocation for the woodland recheck. See the days report.

Checked / not checked:

- Checked all section pieces, the upper-layer timing requirements, assessment and repair materials, board copying and oral readings, private returns, collection, marking and the 30-student allocation.
- Checked the standard, board-only and shorter routes. Biology has no once-a-week route for these days.
- Confirmed that these lessons use paper records without physical mineral oxidation, microbial culture or chemical handling. Consulted [Safety and School Science Instruction](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction).
- Ran `python -B -X utf8 scripts/dayshape.py shape --course biology`. It reports a 50-minute block and a 13-minute individual-work floor for Respond.
- Mechanical reports, question solving and the general handoff audit were assigned to the other readers. No classroom trial or rendered-page inspection was performed. Timing estimates use the brief's allowances and the printed scripts. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all six pieces, the unit plan, the relevant course rules and ledger rows, and the earlier teaching and assessment materials. The island and valley assessments have defensible answers and adequate teaching behind them. Two faults remain in the repair strips. Some group corrections can be copied directly, and the independent oxygen question does not identify the interval its key requires.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u08-3/repair.md:15,19,21`, `opener.md:84,88,90` | FIRM | key | `s08-P123-2` asks for a corrected inference and its comparison. For A, the strip already states that coat differences preceded cold. For E, it supplies the complete reciprocal explanation about tunnels, loose sand and digging effort. For G, it supplies the corrected chronological sequence. These are the corrections specified in `u08-3.md:72,76,78`. Students can reproduce them without making the inference. This breaks lessons 1, 4 and 38. | Replace the three group cells with observations that require interpretation. For A use “Autumn counts: 12 thick coats, 18 thin. First frost in winter.” For E use “Equal digging effort opens 6 cm in previously tunneled sand and 2 cm in untouched sand. The tunneled sand is looser.” For G give three scrambled dated observations distinct from the individual records. Ask students to correct the assigned error using the observations. Change both the strip and board layout. Give the completed correction after students attempt it. |
| `courses/biology/u08-3/repair.md:21`, `data/plans/biology/items.csv:766` | FIRM | key | The first G comparison asks students to “explain the gap” after giving three dates. The production-to-buildup gap is 350 million years, the buildup-to-fossil gap is 1,700 million years, and the production-to-fossil gap is 2,050 million years. The key specifically requires comparing 1,700 with 1,620 million years. Neither the strip nor the general individual prompt requests those two calculations. A scientifically correct explanation of delayed accumulation can miss the required comparison. This breaks lessons 41 and 57. | End the first G cell with “Order the events. Calculate the interval from atmospheric buildup to the animal fossils. What does it tell you?” End the second with “Calculate the same interval here. Compare the two intervals and reconsider your inference.” Include these directions in the board reading. Keep the existing numerical key. |
| `docs/courses/biology/u08-3.md:138`, `data/plans/biology/items.csv:767` | SOFT | key | `s08-P123-4` asks which observation changed the conclusion, while the key asks students to explain how it changed the conclusion. The surrounding revision directions and sentence frame support that explanation, but the question itself can be answered by naming the observation. | Change the first question to “Which observation changed or sharpened your conclusion, and how?” Retain the question about intervals. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: Change `items.csv`, row `s08-P123-4`, `stem`, to “Which observation changed or sharpened your conclusion, and how? If you used time evidence, what interval did you use for each change?” Update the corresponding group case descriptions in `ledger.csv` rows 1243 and 1245 and add the new group timeline observations to row 1249 when revising the strips. Keep the existing individual G dates and key.

For the layer above: none.

For the layers below: Day 123 uses the affected group and individual questions. The findings above are counted once at their origin.

Checked / not checked:

- Solved both written assessment items, checked the retained speech criteria against all five earlier cases, and checked every repair pathway, exit and readiness question.
- Checked the packet, scoring grid, board alternatives, oxygen strip, earlier arguments and clean diagram, including the figure labels and the hidden or released evidence.
- Verified the invented records against `sources.csv` rows B8-packet, B8-repair, B8-panel1 and B8-panel2, `source-map.csv:30` and `ledger.csv:1239-1252`.
- Checked the scientific background against [Westbrook and colleagues on beaver flooding and plant establishment](https://www.usgs.gov/publications/beaver-assisted-river-valley-formation), [Knowlton and Weigt on divergence](https://www.csun.edu/~dgray/Speciation/KnowltonWeigt1998.pdf), [Catling and Zahnle on atmospheric oxygen](https://faculty.washington.edu/dcatling/Catling2020_and_Zahnle_Archean_Atmosphere_Review.pdf), [HS-ESS2-7](https://www.nextgenscience.org/pe/hs-ess2-7-earths-systems) and [HS-LS4-5](https://www.nextgenscience.org/pe/hs-ls4-5-biological-evolution-unity-and-diversity). The assessment measurements are invented, as labeled.
- The unit identifies the prevalence of misconceptions A, C and D as from memory. I did not independently establish their prevalence.
- Mechanical checks, timing and handoffs were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all six accompanying pieces, the Unit 8 plan, the relevant course rules and ledger rows, and the incoming and outgoing handoffs. Two FIRM findings remain. The assessment opening conflicts with its governing allocation, and the supplied repair record loses part of the promised inheritance contrast. The assessment components, retained speech, separate readiness checks and principal repair routes otherwise carry through.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u08-3.md:99,150 | FIRM | handoff | `s08.md:65` requires five minutes reading both packets and no response on day 122. `days.csv:123` specifies five minutes of silent preview. The section instead gives one minute to the woodland cue and four to preview, explicitly awaiting a decision. The cue is itself promised by `u08-2.md:207`, `d121.md:95` and `handbacks.csv:176`. Keeping both allocations takes 1 + 5 + 20 + 20 + 3 + 2 = 51 minutes. The home version inherits the conflict. | Resolve the allocation with the lead. Preserve the five-minute assessment preview unless the governing allocation changes. If the lead retains the one-minute return inside the opening, authorize the corresponding unit and CSV changes below, then remove the provisional wording. |
| courses/biology/u08-3/repair.md:15 and opener.md:84 | FIRM | lost | `u08-3.md:72` promises that the five-minute A contrast will place coat differences before the cold **and trace descendants**. Both group records stop at the existence of coat differences. `d123.md:50` likewise stops at putting the differences first. The later claw case belongs to independent work on a different record. | Add to the group evidence that after the cold, thicker-coated adults left more surviving young and that coat thickness was inherited. Include that evidence in the board version. Have the tracer connect earlier variation to the descendants in the existing evidence minute. |
| docs/courses/biology/u08-3.md:40 | SOFT | content | Item 2C expands the wording of `s08.md:77`. The section, packet and `items.csv:725` agree with one another and explicitly request the three links scored at `s08.md:79`. The unit prompt still gives the shorter instruction to trace effects back on trees and seedlings. | Refer the wording difference to the lead. Retain the explicit request for all three scored links and synchronize the authoritative prompt after the unit decision. |
| data/plans/biology/wrongs.csv:784-788 | SOFT | key | The repeated scoring notes predate the more precise requirements in `items.csv:724-725` and `grid.md:20,26`. The island notes omit the explicit reproductive link to population growth. The valley note omits the warning that chronology alone earns none of the three causal-link points. Both versions appear in the generated key. | Synchronize each note with the corresponding current `steps` text, excluding its introductory label. Preserve the existing wrong answers and error letters. |
| data/plans/biology/materials.csv:164 | SOFT | handoff | The clean diagram's note specifies return on day 123, and `d123.md:26,36` explicitly stages and returns it. Its `used_days` ends at 122. The prose still gives the teacher the correct return instruction. | Add 123 to the clean diagram's `used_days`. Retain its restriction to assessment item 2. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead:

- `materials.csv:164`, `Clean diagram`, change `used_days` from `121 122` to `121 122 123`.
- `wrongs.csv:784-787`, `s08-E1`, replace each `note` with the text following `Needed for has it:` in `items.csv:724` `steps`.
- `wrongs.csv:788`, `s08-E2`, make the corresponding replacement from `items.csv:725`.
- If the lead authorizes the proposed assessment split, change `days.csv:123` `opens` to `Return the private woodland cue for one minute, then preview both records silently for four minutes`, retain `opens_min=5`, and change `check_min` to `return 1; preview 4; island 20; valley 20; review 3; collection 2`. Retain `handbacks.csv:176` on that route.

For the layer above:

- `s08.md:65` and `days.csv:123` require the full preview, while the incoming section and `handbacks.csv:176` require the private return before preview. If the lead accepts the section's proposed split, change the sitting instruction to allow one minute for the private woodland cue followed by four minutes of silent preview, with no assessment coaching. Otherwise relocate the woodland handback consistently across the sending plan, sending day, receiving plan, receiving day and handback row. The existing 50-minute sitting has no unallocated minute.
- `s08.md:77`, item 2C, should explicitly request the effects of water changes on tree deaths and exposed deposits, and the effect of those deposits on seedlings, matching the three scored links at line 79. This retains the full assessment demand.
- The shorter-year handoff remains unresolved upstream. `scope-and-sequence.md:270` and `days.csv:122` fold day 121 into day 120, while `u08-2.md:203` and `courses/biology/u08-2/opener.md:19` hold that proposal because the amendment requires prior written feedback. The lead must provide a workable consolidation or replace that fold-in in the shorter calendar. Preserve the amended spoken evidence, clean diagram and woodland check. This is an existing upstream issue, excluded from the section count.

For the layers below: Carry the revised inheritance contrast onto day 123. Resolve the assessment opening consistently on day 122 and its home route. The additional day-specific findings follow in the days report.

Checked / not checked:

- Checked all six pieces, both assessment prompts and their component grids, the retained contribution and amendment, repair rows A through G, the coast exit, both readiness panels, relevant material counts, return routes and alternate-room instructions.
- Both verbose day-shape reports completed with no finding naming section 8.3 or days 122-123. The Biology frame check reported zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The read-only course check with printing disabled reported zero failures across both days and all six pieces. Printed sides were not verified.
- Day 124 has a section plan but no written day page. Its planned receiving slots were checked against `u09-1.md:80-83` and `handbacks.csv:178-179`.
- This was the promises and mechanical read. Independent timing and question-solving reviews were outside the assigned scope. No outside factual research was needed. The assessment and repair records are original invented cases. The section identifies need, local absence and equal-rate misconceptions as from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:8.3": {"courses/biology/u08-3/grid.md": "5eb4778714013d6e", "courses/biology/u08-3/opener.md": "adc2e79102661439", "courses/biology/u08-3/packet.md": "1673804e79d0fb4a", "courses/biology/u08-3/panel1.md": "d002d49949aa4da2", "courses/biology/u08-3/panel2.md": "26ed7724fb565188", "courses/biology/u08-3/repair.md": "2487c88dc8f86fee", "docs/courses/biology/u08-3.md": "0c58d9abf83e78a6"}} -->
