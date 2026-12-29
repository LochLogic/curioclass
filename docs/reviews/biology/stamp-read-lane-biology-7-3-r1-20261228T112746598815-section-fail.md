STATUS: FAIL
Line: section biology 7.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all seven non-day pieces, the unit plan, the applicable course rules and the supporting ledger rows. I walked the full and shortened schedules for one teacher and 30 students. Two timing faults prevent a pass. The investigation schedule loses a required collection minute, and the day 102 schedule does not accommodate both outstanding retries.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u07-3.md:75,118,141,165 | FIRM | timing | Unit plan `s07.md:171` requires two minutes to collect records. The section allows one minute to file. Day 103 requires 60 + 3 × 180 + 60 + 120 = 780 seconds. Day 104 requires 60 + 2 × 300 + 120 = 780. Day 105 requires 60 + 4 × 120 + 120 + 120 = 780. Each has 720 seconds, on both paths. | Reserve the final 120 seconds for bundling three records per trio, collecting ten bundles and saving the class comparison. Keep the opening minute. Give day 103 three 160-second runs and 60 seconds of comparison, day 104 two 270-second trials, and day 105 four 105-second comparisons and 120 seconds of correction. Each totals 720 seconds. Update the corresponding day instructions. |
| docs/courses/biology/u07-3.md:93 | FIRM | timing | `handbacks.csv:186-187` and `d101.md:96` reserve independent D and C retries in minutes 6 to 7 and 8 to 9 on both paths. The plan already spends 300 + 360 + 360 = 1,020 seconds of its 1,020 seconds. A student owing both marks loses another 2 × 30 = 60 seconds of translation work. The teacher also needs two 90-second scans and 30 × 5 = 150 seconds for the axis pass during the first translation. The planned retry prompts are absent. | Keep 17 minutes. Reserve five for annotation or the relocated C repair, seven for the seed task including both retry windows, and five for the leaf task. In the seven-minute interval use 240 seconds for the two retry windows, then 150 for axes and 30 for finishing. In the leaf interval allow 120 seconds before the 150-second sentence pass and 30 to finish. Supply both fresh retry choices and skip only a resolved retry. |
| docs/courses/biology/u07-3.md:75,121,168,181 | SOFT | other | The private record exists in `u07-1/record.md`, but the applicable materials rows do not identify it or the criterion grid. The offered raised bars also lack a prepared piece or a preparation instruction. The ordinary paper lessons can run without fabricating another scored record. | Identify the existing class record as the private recording grid, add its materials row and describe how the teacher prepares the optional raised bars from the listed paper before class. Include that preparation in the setup allowance or name it as advance preparation. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead:
- `items.csv` and `wrongs.csv` need the two planned practice items `s07-P102-6` and `s07-P102-7`, respectively testing transmission under common care and variation before a changed condition. Keep the two existing `handbacks.csv:186-187` windows.
- Add a `materials.csv` row for the private class record, made day 95, used days 95 through 112, kept in the teacher folder, one per room, naming `courses/biology/u07-1/record.md` and its daily error or check columns.
- In `materials.csv:143`, change `made_day` from 105 to 104 and prepend 104 to `used_days`. The first wax response is made and retained on day 104.

For the layer above: none

For the layers below:
- Apply the revised investigation collection budgets on days 103 through 105 and the two retry windows on day 102.
- The additional day-level timing findings appear in the days report.

Checked / not checked:
- Checked the 50-minute schedule, 45-minute shortened schedule, parallel trios, repair branches, preparation, collection, marking, retained papers and individual home paths.
- Checked the unit's paper-only safety limits. No unsafe activity found.
- Ran the biology day-shape description. Mechanical gates, question quality, keys and general hand-off review were outside this reader's narrowed assignment.
- No once-a-week route is specified. Timing estimates are desk calculations, untested in a classroom. No outside source or memory-derived factual claim was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all seven supporting pieces, the unit plan, the relevant course rules and the corresponding data rows. I independently solved the questions and traced their evidence through the four days. The retained snail and beetle calculations are correct. The section needs corrections to an inaccurate graph scale, prediction order, independent practice and assessment directions before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u07-3/translations.md:20-24` | FIRM | content | The After bars start at character position 22, counting from zero, but their numbered scale starts at 21. The single block for width 3 aligns with 2, and the fifth block for width 9 extends beyond 5. This contradicts the one-block-per-leaf rule on line 17 and the counts required by `s07.md:115`. The drawing is preserved character for character by `scripts/lesson.py:3663-3673`. | Insert one space immediately before the second `12345` on line 24. Align both scales with their respective first blocks. Keep the counts and key unchanged. |
| `docs/courses/biology/u07-3.md:117` | FIRM | key | The Launch compares a higher-average group with its zero-offspring member **before** asking whether every member must reproduce. That member already supplies the answer to `s07-P103-4`. This breaks lessons.txt rules 29 and 50. The classroom sequence in `d103.md:44-48` already gets the order right. The home direction at `d103.md:83` protects only the last table row, leaving `plumes.md:19` exposed. | Give only the higher-average statement first. Collect every prediction, then disclose the individual zero. On the home path, keep the entire plume record away until the first prediction, then disclose the exception and runs A and B, withholding C until the next prediction. |
| `docs/courses/biology/u07-3.md:141-143`, `courses/biology/u07-3/flowering.md:11-22` | FIRM | key | The independent flowering explanation repeats the exact guided trial. `d104.md:53-59` has already supplied both 26% comparisons, 44%, 31%, the parent advantage and annotations identifying the reproductive evidence. `items.csv:679` requires those same comparisons and evidence. The limitation about association was also explained at `d104.md:43`. This breaks lessons.txt rule 46 and the brief's independent-case requirement. | Keep the existing flowering trials for guided work. Supply a separate invented flowering record for `s07-P104-4`, with a different inherited flowering feature, fresh supplied frequencies, one physical and one living contrast, flat references and the corresponding reproductive evidence. Have students assess a new sole-cause claim from that record. Update the section, piece, day, key and ledger together. |
| `docs/courses/biology/u07-3.md:23-25`, `data/plans/biology/items.csv:602` | FIRM | key | E102 requires the share, middle **and** peak for “has it,” while the question asks only to use the distribution and family records. A student can reasonably judge selection strongly supported because the inherited wide-claw share tripled and those parents left more young, yet fail the two unstated requirements. The unit goal at `s07.md:135` explicitly covers all three distribution features. | Replace the final direction with “Use the change in share, median and peak, together with the family records, to justify your judgment.” Preserve the existing evidence requirements. |
| `docs/courses/biology/u07-3.md:51-53`, `data/plans/biology/items.csv:605` | FIRM | key | E105 explicitly lists variant changes, repeated results and the mean as the evidence to use. The required key also demands a reproductive link. A student can correctly restrict the benefit to shade, cite all three increases and their 60% mean, and contrast both variant changes without explaining transmission through reproduction. The response satisfies the listed directions but misses a compulsory criterion. `s07.md:121` requires that link. | End the question with “Use the variant changes, repeated results and mean final trait share. Explain how the reproductive evidence supports your revision.” Retain the qualification about light and the existing key. |
| `docs/courses/biology/u07-3.md:163`, `data/plans/biology/items.csv:681` | FIRM | key | The day 105 repair asks students to match the same two increases to the same conditions they already annotated on day 104. The complete matching answers are available in `flowering.md:15-18` and their saved work from `d104.md:53-63`. The distinct limitation question does not make that matching component fresh. Lessons.txt rule 61 specifically covers reused repair and Warm-up numbers. | Give a fresh invented flowering comparison for the repair, retaining one living and one physical condition. Present two new increases with their settings identifiable from the records, then ask students to match them and bound the claim. Reserve the original flowering table for feedback after the response. |
| `courses/biology/u07-3/plumes.md:11-17` | SOFT | content | The complementary-share calculation assumes every individual belongs to exactly one of two plume categories. The table suggests this, but the introductory text never explicitly establishes it. | Add “Every bird is classified as either long-plumed or short-plumed.” |
| `courses/biology/u07-3/change.md:11-18` | SOFT | content | The column headings name parents although the numbers count surviving young. `d105.md:51` supplies the interpretation orally, and the sheet mentions offspring counts, but the headings remain ambiguous in independent reading. | Change the headings to “Surviving young of early parents” and “Surviving young of later parents.” |

Counts: 6 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv`, `s07-X102`, `stem`: replace the final direction with the wording above.
- `items.csv`, `s07-X105`, `stem`: explicitly request the reproductive explanation above.
- `items.csv`, `s07-P104-4`: replace `stem`, `answer`, `steps` and `samples` with the fresh independent case. For example, use inherited late flowering, a 33% start, 46% versus 33% under reduced versus unchanged rainfall, and 40% versus 33% with versus without a flower-eating insect. Supply greater surviving offspring from equal groups of late-flowering parents in the rising settings. Require both comparisons, transmission, differential reproduction and the limit on causal inference.
- `items.csv`, `s07-P105-2`: use a fresh repair record. For example, use a 24% start, 37% under a longer growing season and 29% with a pollinator present, with matched references remaining at 24%. Change the answer and samples to those settings and values. Keep the existing requirement to limit the claim.
- `ledger.csv`: add the two new invented cases under `biology,u07-3,104,case` and `biology,u07-3,105,case`, respectively, with `stage=written` and `student_word` blank. Retain the existing guided flowering case.
- Keep the corresponding `wrongs.csv` criteria and examples aligned with the revised cases. No changes to the retained assessment scores or standards.

For the layer above: none. The unit's required evidence and grade-level limits can be preserved.

For the layers below: Correct the day 103 home reveal order, replace the day 104 independent flowering record and day 105 repair as specified above, and address the separate day findings below. Count the shared faults only here.

Checked / not checked:

- Read the complete plan and all seven pieces, including the character positions of the leaf graph and snail grids. Recomputed the percentages, medians, ranges, repeated means and six beetle comparisons.
- Checked the original cases against `source-map.csv:25`, the relevant `ledger.csv` case rows and unit field 5. The numerical records are explicitly invented for practice.
- Verified `sources.csv:48`, B7-3, against [National Academies, Evolution Resources](https://www.nationalacademies.org/evolution-resources). Independently checked the gene-copy denominator against [National Library of Medicine, Gene Frequency](https://www.ncbi.nlm.nih.gov/mesh/68005787) and the environmental classifications against [National Geographic, Abiotic Factors](https://education.nationalgeographic.org/resource/abiotic-factors/) and [Earth's Systems](https://education.nationalgeographic.org/resource/earths-systems/?hl=en_US). The latter references are supplementary checks, not existing section source rows.
- The misconception descriptions for C, D, F, G and H are marked from memory in `errors.csv`. No verdict depends on an unverified remembered scientific claim.
- Mechanical gates, scheduling and general hand-offs were left to the other readers as instructed. No rendered builds or earlier reports were opened. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the full section plan, all seven pieces, the unit plan, the applicable course rules and ledger rows, and the receiving pages for the section's hand-offs. The retained graph and adaptation records carry through to scoring on day 111. The section loses two retries promised by section 7.2, puts day 103's parts out of order, and leaves gaps in the repair and short-day instructions. It needs a fix round before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-3.md:63-64,89-93` | FIRM | handoff | `u07-2.md:44`, `d101.md:96` and `handbacks.csv:186-187` promise separate independent retries for D in minutes 6 to 7 and C in minutes 8 to 9 of day 102's On your own, on both schedules. The plan supplies the first repairs only. `d102.md:59,85` gives the remaining work to translations. Neither planned retry has an item row. | Restore both independent choices in the plan and day. Use a fresh transmission comparison for D and a fresh before-and-after variation record for C. Reserve the two named intervals, with 30 seconds to mark and 90 seconds to scan each while translation work continues. Provide prepared blank axes to recover the two 30-second response intervals. Keep both translation directions and both retries on the short schedule. |
| `u07-3.md:116-121` | FIRM | mechanical | Both dayshape reports flag day 103. Investigation requires On your own before Share. The plan puts Share first, as does `d103.md:58-66`. The guided H contrast is also promised before independent work at line 66 and routed to Share in `handbacks.csv:145`. Simply reversing the headings loses that commitment. | Put the five-minute guided H contrast at the end of Groups when needed, after the twelve-minute plume investigation. On that path use 17 minutes of Groups and omit Share. When H is clear, use twelve minutes of Groups, thirteen of On your own, then five of optional Share. Update the hand-back route, day 102 Tomorrow and day 103 together. Retain a separate short-day H route. |
| `u07-3.md:59-67,116-120,163-168` | FIRM | handoff | `lessons.txt:26` requires another try with its own minutes for a student who misses a repair. The plan provides no distinct follow-up for a failed G strip comparison on day 103 or a failed H repair from E105 on day 106. The graph assignment is a reserved product. Day 106's second guided five minutes and outline check address F (`d106.md:59,63`). The later general review of the plume exception at `d108.md:54` gives no separate retry interval. | Reserve a fresh denominator choice during day 103's scale preparation, with a separate route if H also needs repair. Send unresolved E105 H to a named independent comparison on day 106 with its own two minutes, separate from F. Record the prompts, checks and receiving slots in both plans, the relevant days and handbacks. |
| `u07-3.md:84,92-93,109,119-120,134,142-143` | FIRM | lost | The three drop instructions protect the repair and say only the optional exchange goes. The corresponding short pages replace five minutes of annotation or scale work with that repair (`d102.md:85`, `d103.md:90`, `d104.md:87`). The plan still promises those minutes to everyone. Most importantly, day 103 promises prepared, labeled scales to everyone but the short repair group receives ruled paper instead. `lessons.txt:34` requires both versions to specify the relocated work. | Write the repair-needed short route in each day block. Identify the annotation that can be omitted, the five-minute replacement and the solo work left. On day 103 give the repair group the prepared percentage grids with both scales already drawn, preserving the eight-minute independent comparison. |
| `u07-3.md:92` | SOFT | other | The unit goal map at `s07.md:135` describes comparing center and shape in pairs. The optional partner exchange compares titles. Individual work still addresses center and shape. | Have partners justify a title using the change in median and peak, retaining the existing title exchange and its minutes. |

Counts: 4 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv` and `wrongs.csv`: add `s07-P102-6` for D and `s07-P102-7` for C, with independent choice prompts, keyed evidence and the corresponding wrong choice. Retain the routes at `handbacks.csv:186-187`.
- `handbacks.csv:143`: add the short-path C location in the note. At row 145 change `where` from `Share` to `Groups` for the revised full lesson and describe the short route.
- Add separate retry rows from 102 to 103 for G and from 105 to 106 for H, each with a named two-minute interval and new practice item. Coordinate the latter with section 7.4.

For the layer above: none.

For the layers below: Carry the four section findings into the relevant days. Additional day findings follow in the days report.

Checked / not checked:

- Read `s07.md` and `u07-3.md` in full, all seven section pieces, the applicable frame and scope lines, DEFAULTS, engine and lesson rules, both required portions of UNIT-PLAN, and the applicable AGENTS rules.
- Traced the data, questions, retained work, supplies, error letters and hand-offs through the relevant course CSV rows and adjacent sections.
- Both dayshape reports name day 103. The ordinary lesson check stopped because the sandbox had no usable temporary directory. The non-print rerun showed zero failures for all seven pieces and four days, although the repository-wide command exited 1. `frame.py check biology` reported zero failures. Printed page and ticket fit remain unchecked.
- This was the promises and mechanical read. Independent question solving, detailed classroom timing and visual quality belong to the other reads. No outside source was needed for the findings. The misconception examples identified as from memory in the plan remain so.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:7.3": {"courses/biology/u07-3/change.md": "a265e01370325ab1", "courses/biology/u07-3/flowering.md": "ccc92547aa55367a", "courses/biology/u07-3/opener.md": "e4c45d66d7b19cf4", "courses/biology/u07-3/plumes.md": "37f7641978f1478d", "courses/biology/u07-3/spots.md": "ee84524a3c6c870b", "courses/biology/u07-3/translations.md": "c3fe416da6acf61b", "courses/biology/u07-3/wax.md": "9f1af2d470e026c7", "docs/courses/biology/u07-3.md": "6f73d30e38a1151a"}} -->
