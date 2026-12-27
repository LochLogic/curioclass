STATUS: FAIL  
Line: days biology 18-21

I read days 18 through 21 in full, in order, against the section plan, all eight supporting pieces, the unit plan, the relevant course rules and ledger rows, and the incoming and outgoing hand-offs. The four days form a coherent progression from cell counts through copying and specialization to tissue maintenance. All four exits require fresh work. Two FIRM findings remain before Claude’s final read. Day 18 narrows a required repair, and day 19 depends on an image missing from its preparation instructions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u02-2/d018.md:45` | FIRM | handoff | The section plan at `u02-2.md:67` requires rebuilding a complete copy **if anyone** divides the only set. The day does this only “if many split the only set.” Under `UNIT-PLAN.md:114`, many means more than a third. With 30 students, one through ten incorrect predictions therefore lose the specific correction the plan promises before Groups. The later repair on day 20 concerns a different ticket. | Replace the last sentence with “If anyone splits the only set, draw the second complete set before separating the copies. Have those students correct their predictions.” Keep the correction inside Launch. |
| `courses/biology/u02-2/d019.md:12-16,34` | FIRM | lost | The Warm-up requires yesterday’s framed root tip to repair double counting. The listed `fields.md` supplies the photograph routine, an eleven-cell backup and the M diagram. None contains the exit image with two clusters inside one cell. That image is in `framed.md:13`. Day 18 displays it and collects responses on blank slips, so the returned slips cannot supply it. This breaks the required-material rule and `LESSON-DAY.md:107-113`, which requires every dependent piece in `leans_on`. | Add `courses/biology/u02-2/framed.md` to `leans_on`. Add “Keep yesterday’s Framed root tip master ready for the Warm-up” to `print`. Reuse the existing master without new printing. |
| `courses/biology/u02-2/d018.md:59-65,75` | SOFT | timing | Filing appears both at the end of On your own and in Share. The two independent tasks already occupy 5 + 5 = 10 minutes. Share explicitly reserves two minutes for filing. The shortened route provides a workable fallback, but the ordinary route gives two competing instructions. | At line 61 retain the table check and save the class record. Move individual filing exclusively to the two minutes at line 65. Retain the shortened route at line 75. |
| `courses/biology/u02-2/d020.md:90,124-128` | SOFT | other | The teacher offers a useful comparison frame, but the student page omits it. `LESSON-DAY.md:207-213` calls for the same frame on both pages. Students can still complete the task using the displayed records. | Put “Both groups have ___. Only this group shows ___.” under the On your own prompt on the student page. |
| `courses/biology/u02-2/d021.md:33-45,79-81` | SOFT | timing | The shorter route protects supervised completion but leaves its exact placement unclear. The ordinary route is 3 + 1 + 1 + 20 + 20 + 5 = 50 minutes. Removing the hollow-organ example saves at most two minutes while retaining the one-minute ticket return. A 45-minute meeting still needs at least three minutes elsewhere. The existing supervised provision makes this recoverable. | Give a concrete 45-minute route. Keep the three-minute retrieval using the returned evidence and profiles, one-minute Launch, one-minute Together, first 20-minute draft, 15 minutes of the second draft and five-minute exit. Provide the missing five independent draft minutes under supervision before feedback. Keep the exit record away during completion. |

**Counts: 2 FIRM, 3 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 18 | 1 | 1 |
| 19 | 1 | 0 |
| 20 | 0 | 1 |
| 21 | 0 | 1 |

**Data fixes for the lead:** In `data/plans/biology/sources.csv:20`, row `B2-7`, replace the generic `author` value with `Berkshire Community College Bioscience Image Library`, the author identified on the [original micrograph record](https://commons.wikimedia.org/wiki/File:Mitotic_Stages_in_Apical_Meristem_of_Allium_Root_Tip_(37385546586).jpg). Make the same attribution in `citation`. Change `use` from `background` to `teach` because students count directly from this image. Retain CC0 1.0. No item, error, goal or handback row changes are needed for the two FIRMs.

**For the layer above:** None. Both FIRMs can be corrected on the day pages without changing the goals, evidence, section minutes or unit allocation.

**Checked / not checked:**

- Both required `dayshape.py report` commands ran. Neither named section 2.2 or days 18 through 21. The course report found zero written days off engine and 26 plan findings elsewhere. `frame.py check biology` returned zero failures.
- The full `lesson.py check` encountered the sandbox’s unavailable temporary directory during print checking. The retry with printing disabled reported zero failures for all four day files but had not completed globally. The scoped `lesson_course.py biology 18 21` check with printing disabled completed with zero failures for all four days and all eight pieces. Printed page lengths remain unverified.
- Checked the appropriate rows in `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `materials.csv`, `errors.csv`, `handbacks.csv`, `hard-to-see.csv`, `ledger.csv`, `sources.csv` and `source-map.csv`. All 21 section item rows have corresponding questions on the days or their supplied pieces. The two stem prompts match their ledger wording.
- Checked the day 17 return, the four daily exits, day 22 feedback and repair, and day 23 revision. Day 22 explicitly returns both dated notes and the ticket, then provides two successive five-minute repair meetings in `d022.md:25,35,41,55`.
- Checked safety and privacy. Observation uses images only. No live material, sharp tool, chemical handling, personal health question or family disclosure is required on these four days.
- Checked the SVG content against the records and keys. The backup has five dividing cells among eleven. The framed exit has three qualifying cells, including one cell containing two clusters. The stem drawings contain 12, 17 and 23 cells. The tracking diagram preserves both complete Z records. Artistic quality and rendered layout were outside this read.
- Checked independent reading with `lesson.words()` across the student pages, prompts and applicable pieces, accounting for teacher-read passages and the portions of earlier records students actually revisit. No demonstrated breach of the 450-word course cap. The section’s tighter 300-word target warrants preserving the specified read-aloud instructions.

**Engines and one-adult timing**

| Day | Engine and evidence | Minutes and feasibility |
|---|---|---|
| 18 | Investigation, explore. Retrieval at lines 33-35. Individual predictions and teacher scan at 43-45. Independent translation and previous-exit repairs at 57-61. Individual exit and hand-off at 67-71, 97-99. | 5 + 10 + 15 + 10 + 5 + 5 = 50. Ten trios work concurrently for three five-minute rounds. The Lake and T demonstrations take the final minute of rounds two and three. B and F have separate five-minute slots. Dropping Share yields 45 minutes. See findings above. |
| 19 | Explicit, explain. Retrieval at 32-34. The class table opens Teach at 38. Boards, correction and repeated audit at 42-44. Solo branches and the E group at 46-50. Exit and hand-off at 56-60, 86-88. | 5 + 5 + 10 + 20 + 5 + 5 = 50. Teach and Together total 15. Three audits allow 200 seconds each, including simultaneous displays. The 20-minute block leaves 18 working minutes after filing, including a five-minute E meeting. Even excluding the meeting, 13 independent minutes remain. Partners use 1 + 1 + 3 minutes concurrently. Dropping Partners yields 45. |
| 20 | Investigation, explore. Retrieval at 32-34. Every prediction checked before revealing profiles at 40-42. Independent work and C repair at 52-56. Exit and hand-off at 62-66, 92-94. | 5 + 10 + 10 + 15 + 5 + 5 = 50. Ten seated trios work concurrently. Two drawings × three one-minute turns + four recording minutes = 10. The independent stage allocates 5 + 5 + 3 working minutes and two filing minutes. Other students have named work throughout the C meeting. Dropping Share yields 45. |
| 21 | Investigation, apply. Retrieval at 33-35. Simultaneous paper boards with teacher scan and retry at 41-45. Individual drafts and D support at 47-55. Exit and hand-off at 57-63, 87-89. | 3 + 1 + 1 + 20 + 20 + 5 = 50. The board response is a single large word, allowing a simultaneous scan. The D annotation is part of the first draft. Other students continue independently. Thirty draft pairs × three minutes = 90 minutes. Thirty tickets × 20 seconds = ten minutes. The header correctly budgets 100 marking minutes. See the shorter-route finding. |

The first three days each budget 30 × 20 seconds = ten minutes for ticket sorting. The four home routes total 35, 35, 35 and 40 minutes respectively. The investigation run has sufficient independent work even after excluding filing and teacher-led repair minutes. Classroom execution and actual writing speed remain untested.

**Exit-by-exit teaching and answer exposure**

| Item | Where the required work is taught | Where the answer was sought and result |
|---|---|---|
| `s02-X18` | `d014.md:53` models turning observations into questions. `d018.md:39-45,49-55` teaches the growth distinction, cell boundaries, counting convention and separation of uncertain figures. | Checked the teacher wording, student page, group sentences, Lake example, `fields.md` and `framed.md`. The fresh picture requires counting three qualifying cells and asking a gain question. The backup and Lake counts differ. The rule does not identify the particular cells. No copyable complete answer. |
| `s02-X19` | `d018.md:45,53,59` establishes copying before separation. `d019.md:38,44,48-50` models, audits and extends complete information paths. | Checked the returned image, class count table, T and M models, `copies.md`, its feedback and the student page. The four-mark bud record and missing frame are fresh. The teacher covers the runs. Students must reconstruct both complete paths. |
| `s02-X20` | `d020.md:38-46,50,54-56` distinguishes full DNA records from protein profiles and traces specialized contributions. | Checked the Pine labels, both profile rows, drawings, notebook instructions, teacher explanations and exit stem. The Birch case supplies observations but leaves the filing judgment and supporting comparison to the student. Only the first cell has evidence of coat making. The key correctly limits its claim. |
| `s02-X21` | `d018.md:45` establishes replacement from existing cells. `d019.md:38,48-50` establishes complete copies and replacement branches. `d020.md:42-46,54-56` establishes differentiation and tissue contributions. `d021.md:49-55` applies these links to a new model. | Checked the stem packet, feedback grid, copies, profiles, student instructions, teacher speech and both panels of `tracking.md`. The panels supply the observations. Students must connect 15 local gains to 15 losses and distinguish replacement from differentiation. The steady total and contraction-barrier combination are reserved. No earlier explanation gives that combined answer. |

The day 21 drafts are unscored practice. Their sequence interpretation is supported by `d016.md:39-51` and `d017.md:44-50`. Their development and specialization model is supported by days 18 through 20. The stem packet preserves the equal-retention evidence and keeps the later leaf assessment separate.

**Outside sources checked**

- The [onion-root micrograph record](https://commons.wikimedia.org/wiki/File:Mitotic_Stages_in_Apical_Meristem_of_Allium_Root_Tip_(37385546586).jpg) confirms the specimen, 400× magnification and CC0 dedication. The [University of Arizona onion-root activity](https://biology.arizona.edu/cell_bio/activities/cell_cycle/activity_description.html) supports chromosome condensation, separation and DNA duplication before mitosis. Counting once per complete cell is the curriculum’s stated convention.
- The [NHGRI mitosis entry](https://www.genome.gov/genetics-glossary/Mitosis) supports matching nuclei and daughter genomes under accurate copying. The [NHGRI DNA fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Deoxyribonucleic-Acid-Fact-Sheet) supports the information-to-amino-acid link.
- [NIH Stem Cell Basics](https://stemcells.nih.gov/info/basics/stc-basics) supports self-renewal and differentiation. [Microbiology 7.4, Proteins](https://openstax.org/books/microbiology/pages/7-4-proteins) supports the relationship among sequence, shape and function.
- [Tank, Carlson and Connelly’s axolotl study](https://ambystoma.uky.edu/genetic-stock-center/documents/Tank%20et%20al%201976.pdf) supports limb regeneration and outgrowth. The classroom protein profiles, cell counts and sequence comparisons remain invented practice records.

The anticipated misconceptions are marked from memory in the unit register. Their frequencies have not been measured. Timing judgments are desk estimates. No outside factual finding relies solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:biology:18": {"courses/biology/u02-2/d018.md": "4274a7cccd60e9c1"}, "day:biology:19": {"courses/biology/u02-2/d019.md": "1985d3b6e2ed694c"}, "day:biology:20": {"courses/biology/u02-2/d020.md": "79b82043ddec4a16"}, "day:biology:21": {"courses/biology/u02-2/d021.md": "c8bf316fa5f8deea"}} -->
