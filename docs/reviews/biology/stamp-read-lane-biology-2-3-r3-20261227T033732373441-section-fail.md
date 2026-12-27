STATUS: FAIL
Line: section biology 2.3

I read the complete section plan, all seven supporting pieces, the unit plan, the applicable course rules and ledger rows, and the four receiving day pages. The sequence builds toward a genuinely new assessment and preserves the distinction between observations and predictions. One repair-routing fault remains. The section is not ready for Claude's final read until that route works on both schedules.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u02-3.md:60-66,137-141 | FIRM | handoff | Line 66 promises to flag **any** outstanding B or E on E23. Both are legitimate errors on the same response (`wrongs.csv:77-78`). A student whose assessment priority is C or D and whose margin shows both B and E needs the copies repair and both outside comparisons. The regular schedule supplies only one outside slot, selecting B **or** E. Two outside repairs require 2 × (3 + 2) = 10 minutes against five available. The shortened schedule has two five-minute rounds for three priorities, 15 minutes against ten available. The ring instruction checks both ideas but does not supply the omitted comparison and independent ticket correction. This breaks the promised repair in field 4 and `handbacks.csv:34`. | Add an explicit double-miss route. On the regular schedule use the first round for the assessment contrast, the second for B and the layout slot for E. On the shortened schedule provide the third five-minute repair in a named supervised slot before the response lesson, after the assessment has been completed and scored. Preserve the independent ring, matched assessment strip and ten readiness minutes. Mirror the route in the day, opener and handback note. |
| docs/courses/biology/u02-3.md:40-41 and courses/biology/u02-3/strips.md:13 | SOFT | key | The information strip asks for an annotated match. Its key also expects limits on establishing direction and interpreting clarity. A student can supply the directed arrow and both measured correspondences without addressing either limit. The key does not explicitly reject that answer, so this is a scoring ambiguity. | Add a second sentence asking what the match and the extract's appearance cannot establish. Keep both existing correspondences and the directed arrow. Update the matching item row and strip together. |
| docs/courses/biology/u02-3.md:157 | SOFT | other | The section predicts at most 300 independently read practice words. Day 25's full repair card has 273 words. Even excluding one unused 28-word comparison row, the remaining 245 plus 35 student-page words outside the read-aloud readiness prompts, 59 matter-sheet words and a 37-word strip reach 376 before individual feedback. The course ceiling is 450. | Replace the 300-word estimate with a measured allowance for each day's assigned material. Specify which repair rows are read aloud and which returned-record excerpts students reread independently. |
| courses/biology/u02-3/strips.md:21-25,29-33 | SOFT | other | The copies strip asks for a labeled sketch but supplies two writing lines. The function strip asks for evidence for a test and supplies two lines where `LESSON-DAY.md:222-226` specifies three from grade 6. Notebook paper is available, so the tasks remain possible. | Give the copies strip an unruled sketch box and the function strip three response lines. Preserve the three separate cutting masters. |
| docs/courses/biology/u02-3.md:5-7 | SOFT | other | The header links the unit but omits the day range, counts by kind and the plan designation specified in `UNIT-PLAN.md:237-238`. The facts link and daily blocks make the sequence recoverable. | Add the plan designation and use the generated facts presentation for Biology, days 22 to 25, one Application, one Fluency, one Check and one Respond day. |

Counts: 1 FIRM, 4 SOFT.

Data fixes for the lead:

- `data/plans/biology/handbacks.csv:34`, `23 → 25`, `s02-X23`. Extend `note` with the double-miss route specified above. Keep the one-minute return distinct from the repair minutes.
- `data/plans/biology/items.csv:72`, `s02-X25a`. If adopting the clarification, append to `stem` the sentence “What can you tell from the match alone, and what can you tell from the extract's appearance?” Preserve the existing scientific limits in the key.
- `data/plans/biology/sources.csv:20`, `B2-7`. Replace `author` with `Berkshire Community College Bioscience Image Library` and use that attribution in `citation`. The [original image record](https://commons.wikimedia.org/wiki/File:Mitotic_Stages_in_Apical_Meristem_of_Allium_Root_Tip_(37385546586).jpg) identifies that creator and confirms CC0 and 400×. This is a background metadata correction.

For the layer above:

- `docs/courses/biology/s02.md:123` allocates 20 minutes to grouped revision. The Respond engine in `ENGINES.md:108` also requires a parallel independent case for at least 13 minutes. Clarify the unit allocation as five minutes returning work, ten modeling repairs, five additional grouped revision, fifteen independent application, five individual recheck and ten readiness. This totals 50 minutes and describes the intended regular schedule without treating independent work as group work.
- `docs/courses/biology/s02.md:66` permits omission of day 23 without added revision time. `scope-and-sequence.md:259-264,274` requires a brief reconciliation or evidence edit on the receiving day. Clarify that the existing day 22 consensus and closing account must explicitly reconcile the DNA explanation with the division and differentiation model when day 23 is omitted.

For the layers below:

- Carry the double-miss route into `d025.md:25,43-57,78,85`. Counted once above.
- The remaining day-specific observations are in the days report.

Checked / not checked:

- Read the complete section and `opener.md`, `closing.md`, `leaf.md`, `matter.md`, `readiness.md`, `repairs.md` and `strips.md`, including the factual content of the SVGs. The three leaf views contain 9, 18 and 36 cells. The fold drawings show three proposed contacts and one respectively.
- Compared both assessment components with `parts.csv:5-6`, `items.csv:70-71` and `s02.md:61-78`. The two ten-component judgments preserve copying, differentiation, cooperation, evidential limits, time assumptions and the blocked-division prediction.
- Checked the assigned exit strips against the CSV stems. All three match. The stem and leaf cases have different sequences, counts, functional outcomes and interaction predictions.
- Verified the background claims against the [DNA fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Deoxyribonucleic-Acid-Fact-Sheet), [mitosis definition](https://www.genome.gov/genetics-glossary/Mitosis), [extraction demonstration](https://www.genome.gov/about-genomics/teaching-tools/strawberry-dna-extraction), [stem cell introduction](https://stemcells.nih.gov/info/basics/stc-basics), [protein structure reference](https://openstax.org/books/microbiology/pages/7-4-proteins) and [axolotl regeneration study](https://ambystoma.uky.edu/genetic-stock-center/documents/Tank%20et%20al%201976.pdf). The records labeled invented are classroom stipulations. The anticipated misconceptions remain predictions from memory, as the unit identifies them.
- Checked the [middle-school matter expectations](https://www.nextgenscience.org/dci-arrangement/ms-ps1-matter-and-its-interactions). The three readiness samples appropriately limit their claims.
- Both requested day-shape reports ran. Neither named section 2.3 or days 22-25 as faulty. The reports identified 26 other section-plan days outside this read. `frame.py check biology` returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox offered no usable temporary directory. Direct read-only `check_piece` and `check_day` calls returned zero failures here. Printed pagination and ticket fit remain unverified.
- No files changed. No earlier reviews, history or built output consulted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:2.3": {"courses/biology/u02-3/closing.md": "add5aa31fd1fc8ad", "courses/biology/u02-3/leaf.md": "70344b5cb4db7bea", "courses/biology/u02-3/matter.md": "06dce8e4a5a9ee05", "courses/biology/u02-3/opener.md": "fcde367fc9fec244", "courses/biology/u02-3/readiness.md": "404dfee4ad535bdd", "courses/biology/u02-3/repairs.md": "8fb2942b126f9599", "courses/biology/u02-3/strips.md": "e22a3288bd27f3a2", "docs/courses/biology/u02-3.md": "140ccce8d3db35d9"}} -->
