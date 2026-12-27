STATUS: PASS
Line: section biology 2.1

I read the complete section plan, all 15 supporting pieces, the unit plan, the relevant course rules and ledger rows, and the four receiving day pages. The section is ready for Claude's final read. The investigation moves coherently from regrowth through extraction and sequence evidence to a qualified explanation of cellular function. The independent comparison supports the intended correspondence, and the paper route preserves the distinction between observation and practical execution. Four wording and documentation issues remain, none of which requires changing the section's teaching or assessment goals.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u02-1.md:26` | SOFT | key | “Allow either label twice” appears among the marking instructions. The student may choose either label twice, but `items.csv:61` requires coding evidence for Violet and visible material for Amber. The distinction between permitted responses and correct responses could be clearer. | Replace that sentence with “Students may choose either label twice. Credit Violet for coding evidence and Amber for visible material, each with its supporting detail.” |
| `docs/courses/biology/u02-1.md:87`, `courses/biology/u02-1/log.md:17-18` | SOFT | content | The comparison calls for the “final view.” Frame 4 shows cleanup. Frame 3 shows the material students should compare with the separate reading. Both frames appear together, so the intended comparison remains available. | Specify “the upper layer in frame 3” in the plan and in `d015.md:56,70`. |
| `docs/courses/biology/u02-1.md:42`, `courses/biology/u02-1/opener.md:27` | SOFT | handoff | The wording about successive slots on days 17 and 18 can suggest splitting simultaneous B and F repairs across two days. The actual day instructions provide two successive slots on each day when needed. | State “On day 17 use the first five minutes for B and the next five for F if needed. On day 18 repeat the appropriate repairs for misses on E17.” |
| `courses/biology/u02-1/record.md:15` | SOFT | other | “Record only the assigned final strip” is unclear here. Section 2.1 assigns one observation strip to everyone, with separate R and P entries when a frame fails. | Replace with “Record each student's extraction tracking as observation only. Retain both the failed recording entry and its paper replacement.” |

Counts: 0 FIRM, 4 SOFT.

Data fixes for the lead: none.

For the layer above: none.

For the layers below: The days report identifies minor issues with retrieval, reading instructions, comparison-card dependencies and the returned-ticket cue. The frame 3 clarification above also applies to day 15 and is counted here only.

Checked / not checked:

- Read `lessons.txt` first, then the section, pieces, unit plan, applicable frame and scope lines, `DEFAULTS.md`, engine and lesson rules, section-plan rules and relevant AGENTS.md bullets.
- Checked the four `days.csv` rows in full, all 25 associated item rows, their anticipated errors, and the relevant parts, materials, error, handback, ledger, source, source-map and hard-to-see rows.
- Checked the investigation run, explicit explain day, role order, declared minutes, independent-work floors, instrument alternatives, printing allowance and section assessment ownership. The four 50-minute days occupy 200 minutes. The independent activities provide approximately 59 minutes before deducting teacher assistance, above the 40-minute run floor.
- Checked the regrowth drawing against [Tank, Carlson and Connelly's axolotl staging study](https://ambystoma.uky.edu/genetic-stock-center/documents/Tank%20et%20al%201976.pdf). The published stages support the original outline sequence.
- Checked the DNA and extraction claims against the [DNA fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Deoxyribonucleic-Acid-Fact-Sheet) and [strawberry extraction reference](https://www.genome.gov/about-genomics/teaching-tools/strawberry-dna-extraction). The section appropriately limits what appearance establishes.
- Checked the relationship between amino-acid arrangement, folding and function against [Microbiology, section 7.4](https://openstax.org/books/microbiology/pages/7-4-proteins).
- Verified both comparison cards against [Heredity at the Molecular Level, page 19](https://www.math.rutgers.edu/images/academics/course_materials/338/16chapter1.pdf#page=19). The coding triplets, amino acids and mature-chain position agree.
- Both verbose engine reports ran. Neither identified section 2.1 or days 14-17. Other Biology sections have reported departures.
- The ordinary lesson check stopped because the sandbox offered no writable temporary directory. The nonprinting course-specific check found zero failures across all 15 pieces and four days. `frame.py check biology` reported zero failures. The broader nonprinting retry had not finished.
- Checked SVG content and labels from source. Rendered appearance, print fit, an actual local recording and classroom execution were not tested.
- Anticipated misconceptions are explicitly from memory in the curriculum. Timing judgments are estimates, not classroom measurements.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:2.1": {"courses/biology/u02-1/backward.md": "ecab47ae4705cd58", "courses/biology/u02-1/comparison1.md": "765ba57a5dbc962e", "courses/biology/u02-1/comparison2.md": "ee58333aaacc6809", "courses/biology/u02-1/family.md": "729f66ba7b1f044e", "courses/biology/u02-1/feeler.md": "5603e65ea98d6cbe", "courses/biology/u02-1/limb.md": "a120ff05cc68bf1e", "courses/biology/u02-1/log.md": "a05979bf912e0c98", "courses/biology/u02-1/notes.md": "dddfd9b8f7cb1d63", "courses/biology/u02-1/opener.md": "1ba5d01c0a36a528", "courses/biology/u02-1/pond.md": "7c6ed79f7b5c0aa9", "courses/biology/u02-1/probes.md": "3b785166763df762", "courses/biology/u02-1/record.md": "536e0768a1329816", "courses/biology/u02-1/runs.md": "65c7273c410212d2", "courses/biology/u02-1/strip.md": "6c09dd0134c065d7", "courses/biology/u02-1/views.md": "3b6fe9a6efc2857d", "docs/courses/biology/u02-1.md": "a71ac329b6bfceb7"}} -->
