STATUS: PASS
Line: section science-grade-8 6.2

I read the complete section plan, opener, Ancient edges, West and East, Later searches, the unit plan and the relevant course rules and data rows. The section is ready for a final read. It preserves the individual reproduction argument, develops fossil-record reasoning through genuinely different observations and keeps the assessment evidence separate from instruction. Three small discrepancies warrant correction. The day-level finding below does not change the section verdict.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-2.md:22-25,31-37` | SOFT | content | The quoted M1, T1, X137 and X139 prompts differ from their authoritative stems in `items.csv:933,935,910,912`. The intended reasoning and evidence survive, but these are competing copies. | Replace the quoted prompts with the corresponding CSV stems verbatim. Retain the existing scoring instructions and reserved-case descriptions. |
| `u06-2.md:61,135` | SOFT | engine | The five-student groups follow this course's six-table arrangement, but the generic Groups description in `ENGINES.md:37` specifies three or four students. The five roles provide a workable local arrangement. | State explicitly that this section uses the course's six groups of five, with every student marking an individual record during the comparison. |
| `u06-2.md:161` | SOFT | other | The closing list still describes the three supplied pieces as outstanding. It also describes the discovery source as awaiting verification, although `sources.csv:66` records a check of the relevant evidence. | Identify `plate.md`, `range.md` and `search.md` as supplied. Retain the restriction against assigning the invented dates and features to real specimens. Identify Source 132A as supporting the actual discovery only. |

Counts: 0 FIRM, 3 SOFT

Data fixes for the lead: none

For the layer above: `s06.md:114` calls the feathery surfaces “pollen-catching” immediately before asking how they raise seed probability. Remove “pollen-catching” from that assessment wording. The current section and `items.csv:910` already withhold the mechanism. This is a potential giveaway in the unit-plan copy, not a fault in the administered ticket.

For the layers below: Day 138's At home route omits instruction needed for X138. See the days report. Day 140's receiving page is unwritten, although its section plan reserves both required repairs.

Checked / not checked:

- Checked the plan against `s06.md:22-24,63,70,75,79-83,93,108-114,128-130,152-172,215-217`, the relevant frame and scope lines, DEFAULTS, ENGINES, LESSON-DAY, UNIT-PLAN and the repository's read rules.
- Checked the three complete day rows, the 17 practice items, three exits, P3, M1 and T1, their wrong-answer rows, standard parts, errors, materials, handbacks, ledger, source map and source records.
- Both verbose `dayshape.py report` commands returned no finding for this section or its days. `frame.py check science-grade-8` reported 0 failures. The scoped lesson check reported 0 failures across all four pieces. The repository-wide filtered lesson check was still running at reporting time. Browser pagination was disabled to preserve the read-only boundary.
- Verified the invented chart independently. The counts at 55, 44 and 33 million years ago are 1, 2 and 1. The last observed dates are 44 and 33 respectively. The grid has equal 11-million-year intervals. The three drawings share attachment positions while their outer profiles differ. The later searches support a qualified extinction inference.
- **M1:** Ordering, diversity, sampling and changing structures are taught in `d138.md:42-58` and `d139.md:37-59`. Checked the practice records and `u06-3/shell.md:9-21`. The shell sequence, survey and full reconstruction remain reserved.
- **T1:** Different forms coexisting, incomplete sampling and uncertain branching are taught in `d138.md:44-58` and `d139.md:39-67`. Checked all three section sheets and the corresponding item rows. Practice does not provide the plant sequence or its combined disappearance and return answer.
- Verified the real penguin's age, location and preserved bones against [Clarke and colleagues, 2010, opening paragraph and Figure 1](https://static.squarespace.com/static/5440102fe4b06dfc38466967/t/54594d99e4b07304c9c7b87f/1415138713518/fossil-evidence-for-evolution-of-the-shape-and-color-of-penguin-feathers.pdf). Checked the anchor and broad sequence against [OpenSciEd Unit 8.6](https://openscied.org/instructional-materials/8-6-natural-selection-common-ancestry/). The local base-text archive and full teacher editions were not independently inspected.
- The error forecasts are explicitly from memory. Timing and copying allowances are untested estimates. No rendered-art quality judgment or classroom trial was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:6.2": {"courses/science-grade-8/u06-2/opener.md": "20968d3649ad9393", "courses/science-grade-8/u06-2/plate.md": "ea37e2597bcb7c71", "courses/science-grade-8/u06-2/range.md": "7ff216165acd4065", "courses/science-grade-8/u06-2/search.md": "aefb89266898aed7", "docs/courses/science-grade-8/u06-2.md": "cdb7b5b9f2f5049d"}} -->
