STATUS: FAIL
Line: section biology 8.3

## Reader: clock (its own verdict: fail)

I read the section plan, all six non-day pieces, the unit plan and the relevant course rules and data. I walked both schedules for one adult and 30 students, including the shorter versions. The section needs two timing repairs. Day 122 cannot save the required five minutes while retaining the private return, and several day 123 repair assignments leave substantial independent time without work.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u08-3.md:94,99–105 | FIRM | timing | Kit 21 `voice.txt:9` requires a droppable tenth of the day. The five-minute preview contains a protected one-minute return from `handbacks.csv:176`. Dropping the remaining four leaves 1 + 20 + 20 + 3 + 2 = 46 minutes. The short path runs one minute over 45. The full path also gives four minutes to preview against the five specified in `s08.md:65`. | Retain the private return and both 20-minute tasks. Refer the conflicting sitting allocation to the lead as specified below. Once settled, print the actual full and short allocations in the section and day 122. |
| docs/courses/biology/u08-3.md:123,130; courses/biology/u08-3/repair.md:17,20 | FIRM | timing | The ten independent minutes provide one short inference from one strip. For C the entire new evidence is five words. Even allowing 60 seconds to read, 120 to reconsider the claim, 120 to write and 60 to check gives 360 seconds, leaving 240 without named work. F requires one subtraction and a conclusion. `items.csv:766` requests no further work. Both paths retain this gap. This breaks `lessons.txt:40` on enough work throughout independent practice. | Give each letter a second unfamiliar comparison on its strip. Allocate four minutes to the first inference, four to testing it against the second comparison and two to revising or defending it with evidence. Supply both comparisons and their look-fors in the practice row. Keep the original five-minute supported revision. |
| docs/courses/biology/u08-3.md:90–92,105; courses/biology/u08-3/grid.md:14–30 | SOFT | timing | The marking allowance is unusually tight. Thirty students × 120 seconds gives 60 minutes. The nine island evidence cells alone would take 67.5 minutes at the approximate four-boxes-per-minute allowance in `lessons.txt:65`. Reading connected arguments together could save time, so that estimate alone does not establish an unavoidable overrun. | Specify the grouped scoring routine and time it against complete responses. Allow separately for the amended speech, totals and private cue. Raise the stated marking total if the complete routine exceeds two minutes per student. |
| courses/biology/u08-3/opener.md:29–31; docs/courses/biology/u08-3.md:82,105 | SOFT | timing | The room without copies must reproduce both complete assessment records. The records and questions alone contain 340 words and 1,822 nonspace characters. Replacing the seven copying minutes with board transcription requires about 49 words or 260 characters per minute, before drawing the grid or checking transcription. | Provide reusable, covered handwritten masters prepared in named advance preparation time. Retain the three minutes for staging and the full student reading intervals. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead: Expand `items.csv` row `s08-P123-3`, fields `stem`, `answer`, `steps` and `samples`, to cover the second comparison and resulting revision for each assigned pathway. Keep the existing item id. Reconcile `days.csv` day 122 `opens_min` and `check_min` with the sitting decision below.

For the layer above: `s08.md:65` allocates all 50 minutes to five minutes reading, 40 answering, three checking and two collecting. `handbacks.csv:176` requires another minute before packet distribution. The combined requirement is 51 minutes. Revise the regular sitting to one minute of private return and four of preview. For a 45-minute sitting, expressly authorize one minute of return, 20 per item, two of review and two of collection, or retain a 46-minute minimum with an explicit exception to Kit 21's five-minute saving. The section cannot resolve both requirements while preserving every existing interval.

For the layers below: Day 122 needs a feasible supply of individual scoring grids. Day 123 needs simultaneous access to different repair records. The days report gives the details. Carry the two section timing repairs into both affected day pages without counting them again.

Checked / not checked:
- Read the section plan, opener, packet, grid, repair sheet, both readiness panels, unit plan and relevant data rows.
- Checked the 50-minute classroom paths, shorter paths, home versions, preparation, marking, retained records and absence arrangements. Biology has no once-a-week version for these days.
- Checked paper-only activities against the unit's safety limits and [school science safety guidance](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction). No physical investigation occurs.
- Ran the course shape query. Mechanical reports, question judgments and other readers' assignments were excluded by the narrowed brief.
- Timing estimates are task walkthroughs, not classroom measurements. No finding rests on recalled outside facts.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read the complete section plan, all six pieces, the unit plan, the relevant course records and the earlier teaching behind the questions. The assessment covers the intended reasoning, but the packet supplies answers to separately scored causal questions. Two individual repair paths also repeat the reasoning and evidence already supplied in the group work. These faults need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/biology/u08-3/packet.md:15,23,27 | FIRM | key | **s08-E1 A.** The student can copy “Inherited sun tolerance leads to more surviving offspring in cleared plots” into the mechanism box. That is the mechanism awarded its own point at `u08-3.md:28-30`. The packet turns the observed reproductive difference in `s08.md:67` into the causal conclusion. This breaks `lessons.txt:37,49`. | Present the observation separately. “Sun tolerance is inherited. In cleared plots, sun-tolerant plants left more surviving offspring than other plants.” Require the student to connect that reproductive advantage to the population increase. |
| courses/biology/u08-3/packet.md:43-53 | FIRM | key | **s08-E2 C.** The three separately credited links at `u08-3.md:42` can be supplied by copying the sentences about deeply flooded trees dying, drainage exposing sediment and willow seedlings appearing on the deposits. The student need not construct the causal connections that `s08.md:79,85` says earn these points. This breaks `lessons.txt:37,52`. | Preserve the dates and observations but separate the physical and biological records. Give terrace water conditions, exposed surfaces and vegetation observations in separate columns. Ask students to connect the changes across columns and explain how each physical change could account for the biological outcome. Require those links in the key. |
| courses/biology/u08-3/repair.md:16,21 | FIRM | content | **s08-P123-3, paths B and G.** On B, divided groups producing fertile young together becomes separated colonies producing fertile young together. On G, later animal fossils becomes much later animal evidence. The same corrected inference and supporting observation work in both boxes. This breaks the new-case requirement in `ENGINES.md:108` and `lessons.txt:43`. | For B, give a new colony record with fertile offspring within colonies and repeated unsuccessful mixed crosses. Ask what that adds beyond separation. For G, give three unordered, dated observations from an invented rock sequence and require the student to establish the order and explain the gap. Update the parallel records and checking directions accordingly. |
| docs/courses/biology/u08-3.md:50-54 | FIRM | key | **s08-X123.** The question asks how reducing sediment could change habitat loss. The required criterion in `items.csv:723` specifically demands a change in the **rate** of loss. A student can correctly predict less total habitat lost, more surviving kelp and greater wave protection without comparing the speed of loss. That answers the printed question but can fail the key. This breaks `lessons.txt:56,60`. | Ask “How could reducing sediment input change how quickly clear habitat is lost? Use a two-way model to explain what could happen to kelp and wave disturbance.” Keep the rate criterion. |
| courses/biology/u08-3/packet.md:51-53 | SOFT | content | **s08-E2 G.** The section plan at line 12 identifies a test at a different scale. The packet identifies a channel test without saying how its scale differs from the river. Students can still explain the shared-law assumption. | Introduce the test as a small model channel, keeping the observed results unchanged. |
| docs/courses/biology/u08-3.md:50-52 | SOFT | content | The invented coast is recorded in `ledger.csv:1250`, but the general statement about kelp reducing wave disturbance lacks a matching biological reference in `sources.csv`. Wave attenuation varies with canopy cover, tide and wave characteristics, as shown by [Lindhart and colleagues](https://aslopubs.onlinelibrary.wiley.com/doi/10.1002/lol2.10401). | Make the premise specific to this invented coast. “At this coast, kelp beds reduce disturbance from short waves.” Add the background reference and retain the conditional forecast. |

Counts: 4 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s08-E1`, `steps`: specify that the mechanism point for A requires linking differential reproduction to the increase in P.
- `items.csv`, `s08-E2`, `stem`, part C: “Explain how the changing water and exposed sediment could account for the tree and seedling observations.” In `steps`, require the causal connections for the three corresponding points.
- `items.csv`, `s08-X123`, `stem`: replace the final sentence with the two questions in the finding above and qualify the opening wave premise.
- `ledger.csv:1246,1249`: replace the fertile-colony repair description with the new within-group and mixed-cross comparison, and record the dated oxygen and fossil sequence.
- `sources.csv`: add a day 123 background row for [Short wave attenuation by a kelp forest canopy](https://aslopubs.onlinelibrary.wiley.com/doi/10.1002/lol2.10401), with rights `paraphrase only`, and a day 123 background row for [Kelp Forests](https://www.nps.gov/subjects/oceans/kelp-forests.htm) covering clear water and light availability.

For the layer above:

- `s08.md:75-79`: preserve the valley evidence and twelve points, separating observations from causal conclusions and making the causal reasoning explicit in part C.
- `s08.md:93`: make the rate request explicit in the coast question. This preserves the intended outcome in `days.csv:124` and `scope-and-sequence.md:123`.

For the layers below:

- Carry the revised B and G evidence into `d123.md:48-56` and the home route at lines 80-84. The student packet and coast exit should receive the corresponding corrections above. These are counted once here.

Checked / not checked:

- Checked all assessment parts, retained speech criteria, seven group and individual repair paths, coast exit and both readiness panels against their item rows and teaching.
- Recomputed the island rates of 12 and 0.00004 square kilometers per year and the factor of 300,000. Recomputed the repair rates and oxygen balances.
- Checked the student record text, earlier diagrams, teacher models, private scoring grid and permitted assessment diagram. No additional picture fault found.
- Checked the transfer background against [Westbrook and colleagues](https://www.usgs.gov/publications/beaver-assisted-river-valley-formation), reproductive divergence against [Knowlton and Weigt](https://www.csun.edu/~dgray/Speciation/KnowltonWeigt1998.pdf), and the intended biological reasoning against [HS-LS4-5](https://www.nextgenscience.org/pe/hs-ls4-5-biological-evolution-unity-and-diversity) and [HS-ESS2-7](https://www.nextgenscience.org/pe/hs-ess2-7-earths-systems).
- The classroom measurements are explicitly invented. The anticipated misconceptions A, C and D are marked from memory in `errors.csv:84,86-87`. Their frequency in actual student work remains unverified.
- Mechanical checks, timing and handoff review were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, its six pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The assessment packet preserves the two written tasks and the retained spoken evidence. The section is not ready for final read. Its response plan leaves competing repair obligations unresolved, and several instructions disagree with the records or the receiving plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-3.md:68,120-123,144` | FIRM | handoff | `u08-2.md:200`, `d121.md:95` and `handbacks.csv:176` promise the corresponding day 123 repair for persistent D and E errors. The response plan assigns one priority and one contrast. A student carrying D from day 121 and B from the assessment has no guaranteed place for both. The second round is assigned by widespread need, which does not guarantee that student's other repair. | Assign the two five-minute rounds explicitly. Reserve one for the assessment priority and the other for a distinct outstanding woodland error when necessary. Specify separate written corrections and a checked second opportunity for any further outstanding letter. Preserve the individual assessment transfer, and update the reading allocation and handback notes to match. |
| `u08-3.md:52,132` | FIRM | handoff | The coast exit explicitly identifies errors A and E, confirmed by `wrongs.csv:782-783`. The return instructions offer only a loss-rate cue or a return-arrow cue. Neither corrects the claim that need creates inherited tolerance. `u09-1.md:80` includes a useful prior-variation probe, but the sending plan never identifies or routes those students to it. The later coast group at `u09-1.md:83` addresses reciprocal effects only. | Add a distinct A cue identifying inherited variation before the environmental change. Send A to day 124's prior-variation probe and specify a fresh inheritance comparison for anyone who misses it again. Keep E's arrow repair and its separate follow-up. Record the routes in `handbacks.csv`. |
| `u08-3.md:99` | FIRM | lost | `s08.md:65` promises five minutes reading both packets, and `days.csv:123` specifies `preview 5`. The section gives four minutes of preview after the required one-minute E121 return. Both promises cannot occupy that same minute. The full promises require 1 + 5 + 20 + 20 + 3 + 2 = 51 minutes. | Preserve the E121 return and both independent intervals. Refer the conflicting opening allocation to the lead as specified below. Once settled, make the section, day and calendar alternatives use the same allocation. |
| `u08-3.md:68,130,132,148` | FIRM | lost | The plan promises simultaneous paper access to other contrasts and exposure to only the assigned strip. `materials.csv:166` provides one room board. `repair.md:13-21` puts every group and individual record in one table. A single masked display cannot simultaneously show different assigned rows to different trios and later to different individuals. | Specify ten reusable trio copies or handwritten sets of the group column and one separately covered assigned individual strip per learner. State how these are staged without exceeding the printing allocation. Update the materials row, opener and day 123 preparation and alternative-room directions. |
| `repair.md:17` | FIRM | lost | `s08.md:117` and `u08-3.md:74` require mapping the full known range and shading the searched portion for C. The group record merely reports one empty roost and two occupied ones. It supplies neither a search boundary nor a distinction between searched and unsearched sites. | Supply a small labeled known-range diagram or equivalent numbered text record distinguishing the searched roost from the other known sites. Have students outline the range, shade the search and limit the inference. Preserve the separate colony case for the individual box. |
| `u08-3.md:120-128` | FIRM | lost | `s08.md:24` requires revisiting unresolved questions daily. Covering the board for the assessment is appropriate, as `materials.csv:168` directs. There is no restoration or revisit on the response day, and the board's `used_days` ends at 121. | Reopen one unresolved question during day 123's existing correction work. Have students connect their revised inference to it before closing their folders. List the board for day 123 and retain the revisit on the short path. |
| `u08-3.md:132` | SOFT | handoff | The phrase “alongside the readiness work” obscures two different return locations. `handbacks.csv:178-179`, `d123.md:96` and `u09-1.md:80-82` place the coast return before the hook and the readiness response after it. | Write “Return the coast slip for five minutes in Warm-up. After the hook, return the readiness findings for five minutes each in Together.” |
| `grid.md:10-30`, `materials.csv:164-169` | SOFT | other | The private scoring grid is a separate piece required per student and returned the following day. The materials ledger omits it. The clean diagram's note specifies a day 123 return but its `used_days` omits 123. The day pages do provide both returns. | Add the scoring grid and extend the clean diagram's use record as listed below. |

Counts: 6 FIRM, 2 SOFT.

**Data fixes for the lead**

- `materials.csv:164`, Clean diagram. Change `used_days` to `121 122 123`.
- `materials.csv:166`, Repair strips. Change `kept_in` to `trio folders and numbered individual folders`, `per` to `student`, and the note to `Ten shared group-column sets. One separately covered assigned individual row per learner. Reveal the individual row only after revision.` Keep `made_day` and `used_days` at `123`, and `scored` at `no`.
- `materials.csv:168`, Question board. Append `123` to `used_days` and add `Reopen one unresolved question during response.` to the note.
- Add `Private scoring grid,122,122 123,numbered folder,student,One grid per learner returned privately with the packet and amended speech.,no` to `materials.csv`.
- `handbacks.csv:176`. Retain the one-minute return. Add the separate day 123 routing for persistent D and E after the response allocation is settled.
- `handbacks.csv:178`. Retain the five-minute coast return. Replace the note with `Return the coast slip with a distinct cue for inherited variation, loss rate or the living return arrow. Route A to the prior-variation comparison and E to the feedback comparison. Check persistent misses separately.`
- `days.csv:123` requires the lead's opening-allocation decision below.

**For the layer above**

- `s08.md:65` and `days.csv:123` specify five minutes of packet preview. `d121.md:95` and `handbacks.csv:176` require a separate minute before preview. The 50-minute sitting cannot include both as written. Retain the protected assessment intervals and adopt an explicit opening of one minute for the prior cue and four minutes for packet preview in both higher records, subject to the lead's decision.
- The shortened-year dependency remains unresolved upstream. `scope-and-sequence.md:270` combines days 121 and 120, while `u08-2.md:203` and `d121.md:26` hold that consolidation for the lead pending feedback arrangements. Preserve the amended speech, clean diagram and separate woodland response before day 122 on any approved consolidated calendar.

**For the layers below**

Day 123 needs the promised reopening of earlier records, the planned talk questions, the sampling-interval extension and a complete home materials path. Carry the section fixes through both day pages and alternatives without counting the same fault again.

**Checked / not checked**

- Read all six pieces, both assessment components, the scoring grid, retained speech arrangements, repair records, readiness panels and relevant CSV rows.
- Checked the preceding day's promises and the receiving section's planned day 124 and subsequent support slots. Day 124 has no written lesson file yet.
- Both verbose day-shape reports had no finding naming section 8.3 or days 122-123.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The scoped checker with rendering disabled reported zero failures for all six pieces and both days. `frame.py check biology` reported zero failures.
- This was the assigned handoff read. Independent timing, blind solving, rendered print inspection and external scientific verification were outside its scope. No finding relies on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:8.3": {"courses/biology/u08-3/grid.md": "f33c74cf0f0860cf", "courses/biology/u08-3/opener.md": "32a77818b8d3d853", "courses/biology/u08-3/packet.md": "845a2a3a81f09e11", "courses/biology/u08-3/panel1.md": "d002d49949aa4da2", "courses/biology/u08-3/panel2.md": "26ed7724fb565188", "courses/biology/u08-3/repair.md": "72e56d4a4b901142", "docs/courses/biology/u08-3.md": "7fef3c280d27374f"}} -->
