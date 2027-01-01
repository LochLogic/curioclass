STATUS: FAIL  
Line: section biology 10.4

I read the complete section plan, all seven pieces, the embedded packet and workbook files, unit 10, the relevant course rules and ledger rows, and the earlier teaching needed for transfer. The simulation calculations, assessment weights and revised portfolio sequence hold. One scoring fault remains. The response exit requires an inference that its question does not explicitly request. The section needs that correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| 1. `docs/courses/biology/u10-4.md:60-62`, `data/plans/biology/items.csv:1009` | FIRM | key | E155 asks for a supported claim about diversity and abundance. “Native species richness fell by two, while the abundance of the focal species rose by 15” correctly answers both parts as written. The `steps` cell nevertheless denies full credit without a third conclusion about total abundance. This breaks the key rule that a required look-for must be asked for. The unit plan at `s10.md:105` expressly intends to assess that third conclusion. | Keep all three look-fors. Replace the final question with “What changed in native species richness and in the abundance of that fish species? What can you conclude about the total number of individuals across all species? Explain.” Update the section quotation and the item stem together. |
| 2. `docs/courses/biology/u10-4.md:25,35,48` | SOFT | content | The three quoted transfer prompts differ from the actual stems in `items.csv:1010-1012`. The substantive demands survive, but the duplicated wording makes it harder to tell which prompt the student receives. `UNIT-PLAN.md:250-253` places the assessment items on the unit plan. | Retain the item numbers, component descriptions and look-fors in the section. Remove the duplicate quotations or reproduce the actual item stems exactly. |
| 3. `docs/courses/biology/u10-4.md:102-106`, `courses/biology/u10-4/opener.md:43-45` | SOFT | timing | The switch rehearsal measures file handling only. The first editor has 165 seconds minus the measured switch, nominally 150 seconds, to read unfamiliar inputs, construct linked formulas and preserve two resource runs. The second and third editors have 165 and 330 additional seconds respectively of paper preparation. There is no evidence here that the first position can complete the whole task. | Rehearse the first position on an unrelated two-row task with the same number of formulas, input changes and saves. Record usable editing time and retain the supervised replacement provision for any shortfall. |
| 4. `docs/courses/biology/u10-4.md:128`, `courses/biology/u10-4/opener.md:21-25` | SOFT | engine | The initial response groups follow assessment evidence, but the later coaching group is identified by editing order alone. The last editors need not be the students whose records still show difficulty. | Assign last editing positions deliberately to students needing a further coached comparison where possible. Name the remaining error that triggers coaching and the paper task the other last editors continue. |
| 5. `docs/courses/biology/u10-4.md:145,157` | SOFT | other | The plan describes earlier work as planned only and lists the packet, files and grid as still to make. The earlier day pages and these pieces now exist in the checkout. | Distinguish available draft materials from the still-unbuilt instrument and the unverified classroom timing. Retain the qualification that the work has not been tried with students. |

Counts: 1 FIRM, 4 SOFT.

Data fixes for the lead: In `data/plans/biology/items.csv`, row `s10-X155`, replace `stem` with “Invented for practice. A new trial ends with 15 more fish of one species and two fewer native species overall. What changed in native species richness and in the abundance of that fish species? What can you conclude about the total number of individuals across all species? Explain.” Keep `answer`, `steps`, `samples`, standard, identifier and error D unchanged.

For the layer above: `docs/courses/biology/s10.md:105` has the same underspecified question alongside the intended three-part answer. Make the same question clarification there. Preserve the full assessment demand and the existing answer.

For the layers below: Day 155 inherits finding 1 through `[[s10-X155]]`. Counted once here. The day-specific observations are in the days report.

Checked / not checked:

- Read `lessons.txt` first, followed by the assigned layers, relevant engine and lesson rules, defaults, ledger records, handbacks and materials.
- Decoded the three Transfer and three Inlet workbooks in memory. Copies within each set are identical. Transfer has blank resource outputs and the deliberately incomplete bird update. Inlet has the supplied starts, orders and renewal inputs. Both packet panels in the embedded print master match their source pieces.
- Recomputed ordinary and reduced stocks of 98 then 95.8, and 101 then 102.1. Gear alone gives 51 then 50 birds, broad protection 52 then 54, and the no-gear control 50 then 50. Targeted protection costs 11. Its low-start run gives 61 then 52 metric tons and 50 birds both years.
- Confirmed portfolio points of 7 + 7 + 6 = 20 and transfer points of 26 + 28 + 26 = 80. Prediction G is credited once.
- Checked the earlier portfolio's observed cod comparison against Fisheries and Oceans Canada's [2025 assessment, Table 2](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/41302710.pdf#page=6) and [2017 stock update, page 4](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/40626271.pdf#page=4). Both reported catch and the survey biomass index rose from 2015 to 2016. The transfer and response records are explicitly invented.
- The error hypotheses are marked from memory in `errors.csv` and the plan. I used no remembered outside facts as evidence for a finding.
- Both requested day-shape reports completed. Neither names this section or its days. The other 16 plan findings concern earlier units. `frame.py check biology` returned zero failures.
- The filtered lesson check stopped with `FileNotFoundError` because the sandbox had no usable temporary directory. The individual read-only piece checks returned no failures. Printed pagination, live workbook execution and actual classroom timing remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.4": {"courses/biology/u10-4/front.md": "c18c3025331e6fff", "courses/biology/u10-4/grid.md": "3b1c9060112e3d36", "courses/biology/u10-4/inlet.md": "e6bde0ed62b38913", "courses/biology/u10-4/opener.md": "3fd98c8259a424b9", "courses/biology/u10-4/repair.md": "302bed950d32c958", "courses/biology/u10-4/reverse.md": "1652aa214487f0cf", "courses/biology/u10-4/transfer.md": "11e5ad4902982420", "docs/courses/biology/u10-4.md": "c145796c0ab3a56f"}} -->
