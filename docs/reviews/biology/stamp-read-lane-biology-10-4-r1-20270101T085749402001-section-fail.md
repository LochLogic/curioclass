STATUS: FAIL
Line: section biology 10.4

## Reader: clock (its own verdict: fail)

I read the section plan, all seven pieces, both day pages, the unit plan and the relevant course rules and ledger rows. I traced the 50-minute and 45-minute schedules for one adult, 30 students and ten devices, including the combined calendar and home versions. The short assessment loses the required clearing interval. Preparation and prediction handling also need more explicit timing.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u10-4.md:102-106`, `courses/biology/u10-4/d154.md:76` | FIRM | timing | The 45-minute path drops the entire self-check, including clearing tables. Unit field 8, `s10.md:170`, reserves two minutes to save and clear. The runs take 45 + 3 × 165 + 6 × 160 = 1,500 seconds. Explanations take 1,200 seconds. That leaves zero of 2,700 seconds for the required 120 seconds. Automatic saves and depositing papers on departure do not account for clearing the stations. | Keep all assessment minutes. On the short path, have students save, hide and relinquish devices at their last switches. Reserve the first 120 seconds of paper explanations for the teacher to secure and clear ten stations at 12 seconds each while all students write independently. Keep only the packet and response papers out. Specify the departure collection method in both files. |
| `docs/courses/biology/u10-4.md:92-104,114-125`, `courses/biology/u10-4/opener.md:25` | SOFT | timing | Both days allow 480 seconds for ten stations. Day 154 also requires a three-position rehearsal, recording usable seconds and staging private papers. The comparable setup in `u10-3/d150.md:26` allows 240 seconds for equipment, 300 for distributing files and 180 for opening them, already 720 seconds before rehearsal. The new pieces provide layouts without ready-to-open spreadsheet files. Faster preparation is conceivable but unverified. | Supply reusable private spreadsheet masters for both trials. Count master creation and the three-position rehearsal separately. Use the unit's existing 12-minute equipment and file allowance until a timed rehearsal supports a shorter figure. Update both preparation totals and explanations together. |
| `docs/courses/biology/u10-4.md:102-104`, `courses/biology/u10-4/opener.md:17,25` | SOFT | one-adult | The nine-minute block uses all 540 seconds. Collection and sealing can fit during paper work, but the instructions do not establish when the first editor must deposit G or when the teacher collects ten envelopes. Returning 30 predictions individually at even three seconds each would consume 90 seconds of the next transition. | Require first editors to deposit G during turn two and the other editors before turn three. Reserve the last 60 seconds of turn three for the teacher to secure ten envelopes. Return sealed station envelopes during the final mortality turn and open them together at the design signal, with numbered slips returned privately. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: In `data/plans/biology/materials.csv`, extend the Offline station row made on day 142 to specify three private Transfer grid copies per station on day 154 and three private Inlet trial copies on day 155. Extend the Ocean folder row made on day 141 to specify the separate numbered assessment papers, prediction slip and blank response half sheet. Add ten station envelopes for day 154. The existing `Component grid` row made on day 154 should specify a private record with 30 individual component entries using the supplied single-learner layout.

For the layer above: none. The unit's clearing requirement can be preserved within the short schedule by separating the teacher's station work from the students' written work.

For the layers below: Day 155 has an overfilled opening, insufficient work during device rotations and an untimed transition into the exit. See the days report. The day 154 short-path fault is counted here once.

Checked / not checked:

- Checked the assessment rotations, prediction custody, written periods, self-check, returns, repair groups, parallel device work, exits, preparation and marking against the relevant higher layers.
- Checked the seven section pieces and the earlier records used by these days. The official tool remains a specification. Actual device performance was not measured.
- The home schedules total 50 and 40 minutes. There is no separate once-a-week schedule. I included the shorter calendar folding day 153 into day 152.
- Ran the read-only biology day-shape lookup. Mechanical reports, question quality and independent handoff review were excluded by the assigned reader split.
- No outside factual claim was needed for this timing review. Timing estimates are arithmetic and stated planning assumptions. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all seven pieces, the unit plan, the relevant course rules and data rows, and the earlier teaching supporting the assessment. The simulated population calculations and the principal design comparisons agree with their keys. Two question faults need correction before the final read. The assessment supplies the technological dependence it scores, and the repair cards lack conditions needed to answer two assigned questions at home.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u10-4/reverse.md:17`, `docs/courses/biology/u10-4.md:35-37` | FIRM | key | **s10-E2 D.** The prompt asks students to explain transport dependence. The reverse says “Food requires refrigerated transport.” The section key says “Delivery depends on refrigeration.” The two-point criterion in `items.csv:1011` is reliance. Students can reproduce the scored relationship directly from the packet. This breaks `lessons.txt` rules 1 and 4. | Keep the refrigerated transport record. Ask “If cooling fails while catches stay unchanged, how could the food supply change? Explain why.” Require a consequence linked to the dependence, such as less usable food reaching residents despite unchanged harvest. Accept equivalent supported explanations. |
| `courses/biology/u10-4/repair.md:18,20`, `courses/biology/u10-4/d155.md:83-85` | FIRM | content | **s10-P155-2 C and E, home version.** The parent is directed to read the matching card row. C says to pause harvesting under both renewal rules without giving those rules. E says to trace removal to buyers without giving orders or supply. The key requires zero versus nine added and seven supplied against ten ordered. The Inlet trial containing those inputs opens afterward. The parent would have to obtain the missing conditions from the answer key. This breaks `lessons.txt` rules 5 and 41. | Put complete conditions on the repair cards. For C use “Stop harvest. One rule adds zero each step and another adds nine. Compare the changes.” For E use a different group example from the independent trial, such as “Buyers order 14. The fleet supplies nine. What remains unmet?” Update the group key and classroom display together. |
| `courses/biology/u10-4/repair.md:16` | SOFT | key | **s10-P155-2 F.** Asking which responds to contact after naming one edit a “contact link” makes the answer unusually easy to select by matching words. The key repeats that wording without demonstrating the effect of a changed input. | Give two explicit edits, one changing a color and one replacing a fixed loss of three with one loss per encounter. Ask students to compare both results when encounters rise from three to five. Key the unchanged three and the new five, with the reason. |
| `courses/biology/u10-4/reverse.md:11-15` | SOFT | content | The packet identifies the budget as two-year spending with upkeep but leaves the period covered by the individual option prices implicit. Unit plan `s10.md:66` explicitly makes every cost a two-year total. | Add “All prices cover both years, including upkeep.” |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead:

- `items.csv`, `s10-E2`, replace part D of `stem` with the cooling-failure question above. Replace the transport sentence in `answer` and the meeting `samples` with “If refrigeration fails, less of the same catch may reach residents in usable condition.” In `steps`, require an explained supply consequence of losing the technology for D's two points. Update the corresponding `wrongs.csv` notes for all four `s10-E2` rows.
- `items.csv`, `s10-P155-2`, replace the E comparison in `answer` and the meeting `samples` with “Nine supplied leaves five of fourteen orders unmet.” Keep `s10-P155-3` at ten ordered and seven supplied. If adopting the F refinement, update its example in both fields too.

For the layer above: none. Unit field 5 requires an explanation of technological reliance and supplies the refrigeration fact. A consequence question preserves both requirements.

For the layers below: Day 155 gives away the group explanation of a close fit, repeats an already demonstrated census on the many-miss path, and reveals the independent buyer shortfall during group correction. See the days report.

Checked / not checked:

- Checked the complete packet, Transfer grid, Component grid, Inlet trial, Repair cards and opener against the section and unit keys. Recomputed ordinary, reduced, gear, broad, control, targeted and low-start runs.
- Checked the original simulation records against `source-map.csv:38` and `ledger.csv:1553-1560,1856`. These are invented practice cases. Their numerical rules are assumptions supplied to students.
- Checked the earlier evidence used by `s10-E5`. The reported catches increased from 4,436 to 10,105 metric tons in [Northern Cod Stock Assessment to 2025, Table 2](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/41302710.pdf). The corresponding survey biomass indices rose from 447,581 to 481,298 metric tons in [Northern Cod Stock Update, page 4](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/40626271.pdf). The key stays within those records.
- The error hypotheses are marked from memory in `errors.csv:96-102` and `u10-4.md:150`. No finding depends on an unverified recollection.
- No drawings or figure instructions occur in the seven section pieces or relevant item rows. Checked table labels and supplied cells.
- Ran the read-only course shape command. Mechanical reports, timing and handoff review were excluded by the question-reader assignment. No unsafe question or activity found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven pieces, the unit plan, the applicable course rules and the relevant ledger rows. The assessment sequence, portfolio weights, transfer calculations and four repair routes largely agree. Three FIRM findings remain in the section itself. The receiving days also lose commitments from section 10.3.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u10-4.md:68,123-125` | FIRM | handoff | The plan allocates the assessment repair and E153 return but omits the separate repair turns promised in `u10-3.md:61,217`, `handbacks.csv:235-236` and `key-trials.md:39-43`. The combined calendar also loses the E152 return entirely. The previous section explicitly protects both turns from the assessment repair. | Add the two distinct assignments to the day 155 block. On the combined calendar, reserve predictor minutes five and six for the E152 cue, evidence contrast and conditional `s10-P153-4`. On both calendars reserve hand-check minutes five and six for `s10-P153-5` and, if needed, `s10-P153-6`. Preserve the separate assessment priority and first four minutes of each paper turn. Carry these instructions and Trial checks into the opener and receiving day, including the shorter version. |
| `docs/courses/biology/u10-4.md:68` | FIRM | content | “If more than ten miss” contradicts `UNIT-PLAN.md:114`, which defines many as more than a third everywhere, and `d155.md:52`, which uses the proportional threshold. In a class of 18 with seven misses the two instructions produce different teaching decisions. | Replace the fixed count with “If more than a third of the class miss the same relation, counting nearly and not yet together, demonstrate that contrast for everyone. Otherwise coach the largest group while the other groups use their assigned comparisons.” |
| `docs/courses/biology/u10-4.md:60-64,128-130` | FIRM | handoff | E155 can show error D (`wrongs.csv:1073`). The student corrects after seeing the answer, then receives a filed cue on day 160. Neither the plan nor `handbacks.csv:237` gives a student who still confuses focal abundance, total abundance and richness a second attempt. `lessons.txt:40,46` requires a named second opportunity and a new question with the cue. | Keep the private correction on day 155. Reserve the day 160 handoff minute for a fresh, short incomplete census for students whose correction still misses D. Give 40 seconds for the independent distinction and 20 seconds for checking and filing. Add the matching practice row and handback instruction. Keep days 156-158 free of simulation assessment. |
| `docs/courses/biology/u10-4.md:25,35,48` | SOFT | content | The three quoted transfer prompts follow the unit plan, but `items.csv:1010-1012` supplies abbreviated wording to the day and key. The underlying performances are still recognizable. The quotation marks imply an exact copy that the generated materials do not use. | Retain the item numbers and describe their purposes, referring to the authoritative stems in `items.csv`. Remove the duplicate quotations or reproduce the final stems exactly after resolving the wording against unit field 5. |
| `courses/biology/u10-4/transfer.md:11-31` | SOFT | other | The screen layout includes a dated G box, while `d154.md:36-38,46` uses a separate sealed paper prediction. The paper route is clear, but the layout leaves a second editable place for the prediction. | Remove the editable G entry from the screen layout. Label its location “Prediction recorded on separate slip.” Keep the paper slip as the sole dated record returned for item 3. |
| `courses/biology/u10-4/opener.md:25,29` | SOFT | other | The opener names the Transfer grid, but neither the material ledger nor the opener identifies it as the template for making the isolated local spreadsheets. The actual piece is a table layout. | Name the Transfer grid as the local spreadsheet master, specify which cells receive the packet inputs and which stay blank, and identify the private copies and their saved locations. Add the material row below. |

Counts: 3 FIRM, 3 SOFT

Data fixes for the lead:

- Retain `handbacks.csv:235-236`. Their ordinary and combined routes already match the sending section.
- In `handbacks.csv:237`, retain `155,160,s10-X155,handoff,1`, set `error` to `D`, and replace the note with “Return the original slip and cue privately. For a continuing D miss, allow 40 seconds for the fresh census and 20 seconds to check and file.”
- Add an `items.csv` practice row for day 160, `s10-P160-1`, linked to the continuing D repair. Suggested stem “One native species gains eight individuals. Native richness falls by one. Which total is still unknown?” Accept total abundance across the species, because the other population changes are unknown. Add the corresponding D wrong-answer row. Keep the item formative.
- Add `materials.csv` row `Transfer grid,154,154,offline station,student,"Private spreadsheet template with packet inputs, blank outputs and the supplied bird cell. Save each run separately.",no`.
- Add Trial checks to the receiving day's dependencies and material records, with use on day 155 for both protected paper turns.

For the layer above: none. The preceding section and handback records already specify the missing repairs. Day 160's existing handoff provides a place for the continuing D repair without adding a simulation assessment.

For the layers below: Restore the two protected earlier-exit routes on day 155 as specified above. The day report identifies the additional day-level omissions.

Checked / not checked:

- Read `lessons.txt` first, the entire section and unit plans, all seven pieces, both days, applicable engine and lesson rules, course defaults, relevant frame and scope lines, and the selected CSV records.
- Traced all three transfer items and three revised portfolio entries through the component grid, assessment record, first scoring and private return. The separate 20-point and 80-point totals agree.
- Traced A through G through the four groups, Repair cards and independent inlet work. The group and individual boxes provide distinct opportunities for the assessment priority.
- Both requested day-shape reports returned no finding naming this section or its days. `frame.py check biology` returned zero failures.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. The filtered `lesson_course.py biology 154 155` rerun with browser printing disabled returned zero failures across both days and all seven pieces. Printed sides were not checked.
- The section's cases are original simulations (`source-map.csv:38`). The error hypotheses are marked from memory in the plan and register. No outside-source investigation was required for the assigned handoff read. No finding relies on my recollection.
- Independent timing and blind question-solving were outside this reader's assignment. No separate safety fault was identified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.4": {"courses/biology/u10-4/front.md": "c18c3025331e6fff", "courses/biology/u10-4/grid.md": "3b1c9060112e3d36", "courses/biology/u10-4/inlet.md": "5098e68c4d24383a", "courses/biology/u10-4/opener.md": "5132c604efc5bd3c", "courses/biology/u10-4/repair.md": "99f95447de88d24c", "courses/biology/u10-4/reverse.md": "1652aa214487f0cf", "courses/biology/u10-4/transfer.md": "76f4bfad2b21108d", "docs/courses/biology/u10-4.md": "60335373b695ba08"}} -->
