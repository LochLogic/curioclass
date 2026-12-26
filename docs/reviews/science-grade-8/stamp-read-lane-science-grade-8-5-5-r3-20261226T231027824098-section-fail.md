STATUS: FAIL  
Line: section science-grade-8 5.5

I read the complete section plan, all eleven non-day pieces, the unit plan and the relevant course records. The investigation builds a defensible progression from competing growth explanations to controlled comparisons. The assessment sequence preserves the independent revisions and separates the two new assessment sheets. One missing teacher resource prevents a pass. The readiness questions have answers in the data, but the supplied teaching package does not deliver their key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `readiness-131.md:1-32`, `key-131.md:8-26` | FIRM | lost | The five readiness answers are missing from the teacher package. `LESSON-DAY.md:34-39` requires the readiness check with its key. `d131.md:25,66-70` explicitly refers to that key and requires five separate judgments. The supplied key contains only the four genetics rechecks. The readiness piece is a `blank`, which produces a student sheet only (`lesson.py:3672-3678`). None of the five readiness IDs occurs in the day file, so the generated day key cannot recover them either (`lesson.py:2632-2641`). | Add a separate teacher-only `key-readiness-131.md` containing the five answers from `s06-R1` through `s06-R5`, including separate marks for layer order and scale in R1. Add it to day 131's dependencies and identify it in preparation and marking. Keep it apart from the genetics key and covered until readiness is complete. |
| `u05-5.md:159-164` | SOFT | engine | The investigation puts Partners before On your own without explaining the exception required by `ENGINES.md:72` and `LESSON-DAY.md:185-186`. The purpose is inferable, and the private revisions remain protected. | Add a sentence explaining that partners compare competing cattle captions before each student independently revises the model and closes all practice records. |
| `u05-5.md:113,231` | SOFT | content | The source-status description has fallen behind `sources.csv:64`. The journal remains inaccessible, but the ledger records a checked teacher-edition account of pigment loss. The actual shade comparison is appropriately labeled invented. | State that the teacher edition supports the background observation, the matched screen comparison is invented, and the journal page remains for a browser check. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: none for the section finding. The five readiness answers already exist in `items.csv:806-810`.

For the layer above: none.

For the layers below:

- Day 128 has conflicting print quantities for the illustrated ticket.
- Day 129 needs a more explicit allocation for privately sorting the sealed survey.
- Day 131 has contradictory growth-repair feedback in the data. Its teacher page also needs to name the missing readiness key once supplied.

Checked / not checked:

- Read `lessons.txt` first, then the complete section plan and non-day pieces, `s05.md`, the applicable course rules, engine specifications, lesson and section requirements, and the corresponding data rows.
- Both verbose day-shape reports completed. Neither named this section or an assigned day. The reported engine faults belong to unit 4.
- The full filtered lesson check stopped at `lesson.py:4209` because the read-only sandbox provided no usable temporary directory. The fallback frame check reported zero failures. Direct, non-rendering lesson checks of all five files and eleven pieces returned no FAIL lines.
- Checked the section timing. The five planned totals are respectively `7+8+10+15+5+5`, `7+8+9+16+5+5`, `7+3+5+30+5`, `20+15+15` and `5+10+5+20+10`, each 50 minutes. The day 130 provisional inspections require `30 × 8 = 240` seconds in each five-minute round, leaving 60 seconds for opening and filing.
- Checked X127 against the earlier copying and growth work in `d125.md:43-45`, `d126.md:37,51` and the section's shade and field records. The new airflow comparison is reserved for the ticket.
- Checked P4 against `d117.md:44-54`, `d125.md:43-55` and `d126.md:37-51`. Checked P5 against `d127.md:48-58` and `d128.md:42-60`. Neither new assessment sheet supplies the other sheet's response before collection.
- The wheat and animal SVG coordinates agree with the numerical records, including the shared final center. The readiness drawing correctly places L below M below N and spaces the five time-axis ticks evenly. Visual polish and rendered print fit were not assessed.
- The [winter wheat study](https://pubmed.ncbi.nlm.nih.gov/25687129/) supports the multiple-factor inheritance note. The plotted measurements are expressly invented. The [base genetics unit](https://openscied.org/instructional-materials/8-5-genetics/) is identified in the source ledger. I did not independently inspect its local teacher edition or retry the previously blocked [planarian journal article](https://elifesciences.org/articles/14175).
- The anticipated misconceptions are identified as coming from memory. No observed error frequencies or classroom timing results are claimed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:5.5": {"courses/science-grade-8/u05-5/exit-128.md": "e8ee7e7942a2c906", "courses/science-grade-8/u05-5/key-131.md": "b4ffc4c3458e1112", "courses/science-grade-8/u05-5/links-130.md": "0be54ff0637f35e2", "courses/science-grade-8/u05-5/opener.md": "c297a4f5fb7445d1", "courses/science-grade-8/u05-5/readiness-131.md": "d78c08006fac0243", "courses/science-grade-8/u05-5/recheck-131.md": "8506ec4ad2acfc62", "courses/science-grade-8/u05-5/routes-131.md": "c5d1f35684b61567", "courses/science-grade-8/u05-5/shade-127.md": "e2eebd05a96448c6", "courses/science-grade-8/u05-5/sheet1-130.md": "92a23fda2a19147e", "courses/science-grade-8/u05-5/sheet2-130.md": "d69db1bc55f71b2e", "courses/science-grade-8/u05-5/wheat-128.md": "c27c74b874e281ab", "docs/courses/science-grade-8/u05-5.md": "f7581f75271a83af"}} -->
