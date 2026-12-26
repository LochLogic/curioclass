STATUS: FAIL
Line: section science-grade-8 5.2

I read the complete section plan, all eleven supporting pieces, the unit plan, the relevant course rules and ledger rows, and days 111 to 116. The sequence from pedigrees through whole cells to protein function is coherent, and the cattle evidence checks out. Two hard faults remain. The absence route cannot supply the models needed for day 113, and the day 114 plan loses a distinction that its ledger explicitly promises. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-2.md:23,72,137–140`; `opener.md:23–25` | FIRM | handoff | An absent student is to read the missed example with its answer during the first five minutes of solo work. No such replacement material is supplied for the new section. In particular, a student absent on day 112 has neither cell sketch to revise during day 113's Groups, which ends before that catch-up slot begins. The blank mats and eight loose labels supply no completed example. | Supply a reusable absence example for day 112 with both initial cell layouts, the inherited pair and food paths. Issue it before day 113's Warm-up and have the returning student revise their own copy during Groups. Name the accessible examples for the other missed days, keeping current exits and teacher keys covered. Record the replacements in materials.csv. |
| `u05-2.md:157–162`; `ledger.csv:649` | FIRM | lost | The day 114 ledger promises a protein model with distinct arrows for instructions and matter. The plan places evidence beside the chromosome, gene, protein and muscle links and separately counts atoms. It never carries the food-matter arrow into that model. Counting conserved labels does not show where the matter for the protein comes from. | In the existing ten-minute cattle comparison, retrieve day 113's two-arrow model. Have each student draw the instruction arrow from the gene and a differently marked matter arrow from food to the protein, then connect protein function to growth. Keep the five-minute atom tally intact. Carry this requirement into P114-3 and its key. |
| `u05-2.md:12,186–189`; `effects-115.md:17–23` | SOFT | content | The promised distinction between association and cause is implicit. The record establishes differences across cattle groups, while the mechanism strip supplies a proposed explanation. The planned questions focus on who gains and what was measured. | In the existing day 115 evidence annotation, ask students to mark which link the study measured and which link the mechanism explains. Accept an explicit statement that the group comparison alone cannot demonstrate how the protein works. |
| `u05-2.md:58,186–188`; `effects-115.md:21` | SOFT | ladder | The neutral practice record begins with a changed protein. The unit's error B repair specifically calls for showing how a changed gene can still yield a working protein. The opener states that principle, but the flower record leaves its genetic starting point implicit. | Begin the flower record with “A change in a flower's gene gives a changed protein. In the test room it holds the same amount of water as before.” Trace that path before asking about unmeasured conditions. Preserve the new hunter case for X115. |
| `u05-2.md:92–93` | SOFT | engine | Day 111 puts Partners before On your own without stating the reason for the exception required by `ENGINES.md:72` and `LESSON-DAY.md:185–186`. The investigation shape itself permits this order. | Add “Partners first because each reader checks the other’s tracing of the two parental lines before either builds an individual model.” |
| `opener.md:8–19,37–41` | SOFT | other | The opener gives scheduling and repair directions but lacks the section supply list and much of the adult explanation of the model required by `LESSON-DAY.md:32–35`. The explanation is scattered across the plan and days. | Add a short supply inventory with quantities and storage, followed by the distinction among parental origin, gene version, protein instructions and food matter. Include why one representative chromosome pair is sufficient here. |

Counts: 2 FIRM, 4 SOFT.

Data fixes for the lead:

- Add a materials.csv row named `Cell model catch-up example`, made day `112`, used days `113 114 116`, kept in `teacher folder`, per `returning student`, scored `no`. The note should specify two complete starter sketches with a nuclear pair and food paths, available before day 113's Warm-up. Add the corresponding absence materials for the other days as they are supplied.
- In `items.csv`, retain `s05-P114-3`. Append “Use separate arrows to show where the protein's instructions and matter come from.” Add the gene-to-protein instruction arrow and food-to-protein matter arrow to `answer`, `steps` and the meeting sample. Raise the item version. Retain `ledger.csv:649`.
- If adopting the association clarification, extend `s05-P115-4` and its look-fors to distinguish a measured group difference from the proposed protein mechanism. Retain the requirement to cite both benefit and harm.

For the layer above: none. The unit plan and scope provide enough time and content to make these repairs. The 930-impression figure is a planning estimate under `scope-and-sequence.md:291`, so I did not treat it as a binding ceiling.

For the layers below:

- Day 113 needs the replacement sketches before Groups.
- Day 114 needs the two distinct inputs to the protein model.
- Day 116 needs an exit-selected repair tied to what X115 actually asks.
- The receiving day 117 is unwritten. Its plan already reserves the return and repair.

Checked / not checked:

- Read `lessons.txt` first, then the full specified section, pieces, unit plan and days. Checked the relevant frame, scope, defaults, engine, lesson-day, section-plan and repository rules.
- Checked the section's days, items, wrong answers, parts, error register, handbacks, materials, sources, source map, hard-to-see entries and ledger records by day or identifier.
- Both verbose day-shape reports found no fault in section 5.2. Their findings concern unit 4. `frame.py check science-grade-8` returned zero failures.
- The ordinary `lesson.py check` stopped because the sandbox has no writable temporary directory. The print-disabled scoped check returned zero failures for all six days and eleven pieces. The full print-disabled retry reported zero failures for these six days but had not finished repository-wide. Printed page fit was not checked.
- Verified the three copy groups, the earlier live measurements, the later loin areas of 74.3, 86.4 and 109 square centimeters, and the heifer difficult-birth percentages of 12.9, 43.1 and 49.6 in [Short and colleagues, 2002, Table 2](https://www.ars.usda.gov/ARSUserFiles/30300500/Publications/JAS%202002%2080%201-11.pdf#page=5). The rounded areas and the directional comparison in the pieces agree.
- Verified chromosome copying in [How do cells divide?](https://medlineplus.gov/genetics/understanding/howgeneswork/cellsdivide/), the limiting function of myostatin in [MSTN gene](https://medlineplus.gov/genetics/gene/mstn/), and retained protein function after a gene change in [Do all gene variants affect health and development?](https://medlineplus.gov/genetics/understanding/mutationsanddisorders/neutralmutations/).
- Checked cell-part relationships against [Eukaryotic Cells](https://openstax.org/books/concepts-biology/pages/3-3-eukaryotic-cells) and the chromosome model against the [Chromosomes Fact Sheet](https://www.genome.gov/about-genomics/fact-sheets/Chromosomes-Fact-Sheet).
- Inspected the supplied SVG content and labels for factual consistency. No art-quality judgment. No classroom trial or independent licensing audit. The anticipated errors are identified as from memory in the plan and register. Classroom pace estimates remain untested.
- No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:5.2": {"courses/science-grade-8/u05-2/atoms-114.md": "3af5e0b9e598d601", "courses/science-grade-8/u05-2/effects-115.md": "0b0b951f6b6a5864", "courses/science-grade-8/u05-2/exchange-113.md": "843d880ce1f7c42a", "courses/science-grade-8/u05-2/exit-111.md": "b80e8deef3296b55", "courses/science-grade-8/u05-2/exit-112.md": "f2863b55187b0371", "courses/science-grade-8/u05-2/exit-113.md": "5dc15bc270cce076", "courses/science-grade-8/u05-2/families-111.md": "caf2a28763f0f46f", "courses/science-grade-8/u05-2/mats-112.md": "416c1889d3c563ae", "courses/science-grade-8/u05-2/mechanism-114.md": "549b1e1ac4dcc676", "courses/science-grade-8/u05-2/opener.md": "3afe7365f8efd2ec", "courses/science-grade-8/u05-2/parts-112.md": "6507c6b83c93f2e8", "docs/courses/science-grade-8/u05-2.md": "a1d6dae7ea74d4b7"}} -->
