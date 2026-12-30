STATUS: FAIL  
Line: section chemistry 2.4

I read the complete section plan, all 16 supporting pieces, unit 2, the relevant course rules and ledger entries, and the adjoining teaching and handoff records. The assessment has a sound instructional sequence, and its numerical evidence agrees with the unit plan. Two FIRM findings prevent readiness for the final read. A reserved response case has already appeared in this unit, and the supplied electrical-contact diagram omits information specified by the unit assessment.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u02-4.md:60-61`, `parallel-4.md:13-18` | FIRM | content | The plan explicitly reserves the resin case. Day 19 already asks students to judge whether reacting tree resin into a new plastic makes it synthetic (`items.csv:250`, `u02-2/key-support.md:38`, `d019.md:37`). The origin judgment and its answer recur in X31d. This breaks UNIT-PLAN rule 4 and the promised fresh parallel case. Adding a recovery question does not make the origin judgment fresh. | Replace the resin case with a new manufacturing record. For example, “A factory uses a chemical reaction to turn sugar from beets into a new long-chain foam. Its chains have many connections. A seller says the foam must be natural and must recover fully after squeezing. Evaluate both claims.” Change the drawing, reservation, item and case ledger together. Retain both F and E. |
| `docs/courses/chemistry/u02-4.md:47-48`, `two.md:19-26` | FIRM | lost | `s02.md:63` specifies diagrams labeling mobile electrons, the electrical attractions holding the material together and repulsion resisting close approach. Sheet two identifies mobile electrons but substitutes unexplained dots for the other two supplied interaction labels. The section has changed the supplied information for a scored transfer. | Supply a separate interaction legend identifying attractive and repulsive electrical interactions, with generic arrow symbols and the relevant particle and matrix regions identified. Keep the P and Q applications, path annotations and explanations for students to complete. Resolve the unit wording issue identified below before printing. |
| `docs/courses/chemistry/u02-4.md:72`, `opener.md:26-39` | SOFT | handoff | The retry master covers the ten lettered misconceptions well. A student who still misidentifies the capsule's final state without splitting molecules, for example, has no directly matching retry letter. The student does have correction time on day 31. | Add a short fallback direction for descriptive misses. Have the student correct the marked observation-to-claim link and check it against the relevant panel criterion during the existing minute. |
| `docs/courses/chemistry/u02-4.md:203-211`, `opener.md:9-22` | SOFT | other | The opener contains useful operating instructions but little of the adult science explanation or plain-language misconception guidance promised by LESSON-DAY.md:32-34. Several important distinctions remain on the plan alone. | Add a short teacher reference covering local charge mobility versus a continuous path, packing versus attraction, and visible edge loss versus equilibrium vapor pressure. Include the four repair groups and their principal error letters. |
| `docs/courses/chemistry/u02-4.md:207` | SOFT | ladder | The statement that the grade 6 cycle titles are planned only is confusing beside the written models and the `ledger.csv:441-454` entries. Both relevant grade 6 teaching sequences exist. | Identify the written grade 6 water and rock lessons directly and retain the direction to provide diagrams without assuming students remember them. |

Counts: **2 FIRM, 3 SOFT**

**Data fixes for the lead**

- `items.csv:162`, `s02-X31d`, replace `stem` with the new foam case above, prefixed by “Invented for practice.” Update the meeting sample to identify the chemically produced foam as synthetic despite its beet-sugar origin, explain that dense connections constrain movement and state that full recovery cannot be inferred. Retain the two existing criteria.
- `ledger.csv:468`, replace the tree-resin case entry with `beet sugar chemically transformed into a densely linked foam`. Keep day 31 and the independent-materials designation.
- `wrongs.csv:191-192`, retain F and E. The existing wrong examples remain applicable.

**For the layer above**

- `s02.md:55,63` should distinguish supplied interaction vocabulary from completed answer annotations. Specify a generic attraction and repulsion legend and unworked particle-contact diagrams. The current requirement for labels explaining cohesion and compression overlaps the fourth scored T2a relationship. Keep the eight points and require students to apply the interactions to both designs.

**For the layers below**

- Day 29 needs a defined route for missed portfolio revision.
- Day 30 needs consistent routing for binding errors.
- Day 31's outgoing retry needs an explicit receiving slot in section 3.1.
- The days report gives the findings and their severity.

**Checked / not checked**

- Read the recurring-fault kit first, the section and unit plans in full, all supporting pieces, selected course-wide rules, relevant ledger rows, earlier teaching and the receiving unit's readiness arrangements.
- Checked the two standard parts, original portfolio records, numerical comparisons, six assessment components, four response alternatives and two readiness prompts. The allocations total 40 points, including 32 transfer points.
- Verified the supplied science against [properties of liquids](https://openstax.org/books/chemistry-2e/pages/10-2-properties-of-liquids), [phase transitions](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions), [mixture composition and vapor pressure](https://openstax.org/books/chemistry-2e/pages/11-4-colligative-properties), [evaporation and airflow](https://van.physics.illinois.edu/ask/listing/1471), [solid structure](https://openstax.org/books/chemistry-2e/pages/10-5-the-solid-state-of-matter), [polymer structure](https://openstax.org/books/organic-chemistry/pages/31-7-polymer-structure-and-physical-properties), [electrical resistance](https://openstax.org/books/physics/pages/19-1-ohms-law) and [receptor binding](https://www.nigms.nih.gov/biobeat/2023/10/how-do-medicines-work).
- Checked readiness science against [the water cycle](https://www.usgs.gov/water-science-school/water-cycle) and [sedimentary rock formation](https://www.nps.gov/subjects/geology/sedimentary.htm).
- The invented measurements are internally checked practice data. They were not verified as experimental results. Anticipated misconceptions remain the authors' memory-based predictions. Classroom feasibility judgments are estimates, not classroom trials.
- Both verbose day-shape reports produced no findings for section 2.4. The 13 reported plan-order findings concern later sections.
- The full filtered lesson check stopped because the read-only sandbox had no usable temporary directory. `frame.py check chemistry` returned zero failures. The supplementary course-specific check with printing disabled returned zero failures for all four days and their pieces. Printed pagination and writing space remain unverified.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:2.4": {"courses/chemistry/u02-4/contrasts.md": "725c53c2f9cbc2ec", "courses/chemistry/u02-4/cues.md": "5fb2587a2e0b5852", "courses/chemistry/u02-4/key-notes.md": "6471be37595087fe", "courses/chemistry/u02-4/loop.md": "6b0a8e0e5d38b55b", "courses/chemistry/u02-4/model.md": "23fd61dae68a7ce3", "courses/chemistry/u02-4/one.md": "951e638847ad4267", "courses/chemistry/u02-4/opener.md": "a11fdf311168d9d7", "courses/chemistry/u02-4/packet.md": "8d69622c6e2ba3a8", "courses/chemistry/u02-4/panel-28.md": "5a52d8a93f398556", "courses/chemistry/u02-4/panel-29.md": "7856b154d36b2835", "courses/chemistry/u02-4/parallel-1.md": "faf74376f91d51b1", "courses/chemistry/u02-4/parallel-2.md": "2442a0ce7b4afac9", "courses/chemistry/u02-4/parallel-3.md": "87b9274ee1784ad7", "courses/chemistry/u02-4/parallel-4.md": "982baf5601daa96c", "courses/chemistry/u02-4/readiness.md": "b0c5b954cdc8bc87", "courses/chemistry/u02-4/reading.md": "77297f4b6376d975", "courses/chemistry/u02-4/two.md": "79d82ba0ffaf418f", "docs/courses/chemistry/u02-4.md": "608075f0703e886c"}} -->
