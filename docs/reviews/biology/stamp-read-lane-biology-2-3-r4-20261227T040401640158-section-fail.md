STATUS: FAIL
Line: section biology 2.3

I read the complete section plan, all seven non-day pieces, the unit plan, the relevant course rules and data, and the teaching and receiving passages needed to trace the checks. The leaf assessment preserves the two intended performances, and the repair materials distinguish the six anticipated errors. One readiness question supplies the answer it is supposed to elicit. That needs correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u02-3.md:52-53`, `data/plans/biology/items.csv:77` | FIRM | key | R3B tells students to trace atoms from plant food through an animal and air or soil back to plant material. The key accepts precisely that ordered path. The four boxes in `matter.md:29` already bear those names. A student can copy the spoken or printed sequence directly into arrows without deciding where matter goes. This breaks `AGENTS.md:110-115` and lessons.txt point 1. The loop is a separately interpreted readiness result for day 26. | Keep the four unconnected boxes and R3A. Change B to “Draw a loop showing how atoms from that unit could leave plant food and become part of a plant again. Include the animal and one nonliving store. Show which way the atoms move.” Keep the existing route as the teacher's criterion. Reconcile the unit wording as listed below. |
| `docs/courses/biology/u02-3.md:40`, `courses/biology/u02-3/strips.md:13` | SOFT | key | The information strip asks for an annotated match. Its key also discusses why neither appearance nor the match establishes direction. A correct arrow with both matches answers the printed request without stating those two limits. The key does not explicitly say whether the limits are required. | Add “What can you learn from the paired reading, and what can you learn from the extract's appearance?” Distinguish the model's direction from the observed correspondence in the look-fors. Alternatively, explicitly accept a correct directed arrow with both matches and treat unsolicited false claims as diagnostic errors. |
| `courses/biology/u02-3/strips.md:21-33` | SOFT | other | The copies strip asks for a labeled sketch but offers two ruled lines. The function strip asks for evidence and also offers two lines. `LESSON-DAY.md:208-227` specifies sketch space and three lines for an evidence response at this grade. | Give the copies strip an open sketch box and the function strip three writing lines. Retain one individually assigned strip per student. |
| `docs/courses/biology/u02-3.md:148`, `courses/biology/u02-3/readiness.md:15` | SOFT | timing | The marking estimate counts three readiness marks per student, although R3A and R3B must inform different repairs. Three marks work if the third can encode both outcomes. No such convention is given. Four separate ten-second marks would take 30 × 4 × 10 seconds = 20 minutes, plus ten minutes for strips. | Specify four possible R3 codes for both secure, cluster only secure, loop only secure, or neither secure. Keep the 25-minute estimate if one ten-second R3 entry records both results. Otherwise allow 30 minutes. |
| `docs/courses/biology/u02-3.md:66,139-145` | SOFT | handoff | The strip is selected before class, but the fallback for a student secure on both returned papers is unclear. The student's least certain pad arrow is identified after strips have been placed. There is still a repair slot. | Before class select an extension row for students with two secure papers, using their least well-supported assessment component. Mark the row privately in the folder. Let those students defend the corresponding link on the pad and take the matching strip. |

Counts: 1 FIRM, 4 SOFT

Data fixes for the lead:

- `data/plans/biology/items.csv`, `s02-R3`, `stem` should read “A. Circle one repeated unit. B. Draw a loop showing how atoms from that unit could leave plant food and become part of a plant again. Include the animal and one nonliving store. Show which way the atoms move.” Retain the existing answer, route and separate interpretation of the two parts.
- If retaining the information strip's current stem, change `s02-X25a`, `steps` to “Accept a DNA-to-chain information arrow with ACC matched to disk and CGA to loop. The paired reading supports the matches. Record an appearance-as-code claim as A or a DNA-as-material claim as B. Do not require an unsolicited explanation of both limits.” Keep the fuller model answer.

For the layer above:

- `docs/courses/biology/s02.md:53` also gives the entire R3B route in its prompt column. Place the ordered route in the answer column only and use the revised student request above. This preserves the required animal, environmental reservoir, return to plant matter and day 26 repair. The section currently promises the unit's exact samples at `u02-3.md:47`, so reconcile both layers together.

For the layers below:

- Day 25's home route compresses two required five-minute repairs into five minutes. See the days report. The R3B finding starts in the section materials and is counted here only.

Checked / not checked:

- Read `lessons.txt` first, followed by the complete assigned section plan and pieces, `s02.md`, selected frame and scope lines, defaults, lesson and engine rules, and relevant rows of the course records.
- E22 is taught by `d020.md:42-50` and `d022.md:39-51`. The closing graph and limb drawing do not supply the steering-fringe explanation.
- E23 is taught by `d016.md:39-47`, `d020.md:42-44` and `d023.md:39-51`. The earlier draft and overlay do not contain the Glow correction.
- Item 1A is taught by `d016.md:39-51`, `d017.md:40-50` and `d020.md:42-50`. Item 1B is taught by `d016.md:41` and `d017.md:40`. Item 1C is taught by `d015.md:56` and `d016.md:39,51`. `leaf.md:11-43` supplies the underlying evidence and identified prediction. It leaves the causal justification, time assumption and extraction limit for the student.
- Item 2A is taught by `d019.md:38-50`, `d020.md:42-56` and `d021.md:55`. Item 2B is supported by `d020.md:46` and the replacement work in `d019.md:48`. The leaf counts, copy records and blank development branches agree with the prompt. The blocked-division prediction is withheld. Earlier materials are removed under `d024.md:24-34`.
- The four section schedules total 50 minutes each. The day 24 sitting is 5 + 20 + 20 + 5. Marking is 30 × 3 = 90 minutes. The single-item makeup is 5 + 20 + 5 = 30 minutes.
- Checked the underlying biology against the [DNA fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Deoxyribonucleic-Acid-Fact-Sheet), [mitosis definition](https://www.genome.gov/genetics-glossary/Mitosis), [stem cell background](https://stemcells.nih.gov/info/basics/stc-basics) and [protein structure reference](https://openstax.org/books/microbiology/pages/7-4-proteins). Checked the [regeneration study](https://ambystoma.uky.edu/genetic-stock-center/documents/Tank%20et%20al%201976.pdf), [extraction reference](https://www.genome.gov/about-genomics/teaching-tools/strawberry-dna-extraction) and [onion-root image record](https://commons.wikimedia.org/wiki/File:Mitotic_Stages_in_Apical_Meristem_of_Allium_Root_Tip_(37385546586).jpg). The invented cases are identified as such. The anticipated error frequencies remain predictions from memory.
- Both requested `dayshape.py` reports named no fault in this section. The plan report identified 26 faults elsewhere. `frame.py check biology` returned zero failures. Direct read-only application of the lesson piece checks returned zero failures for all seven pieces.
- The repository-wide filtered lesson check produced zero failures for all four section days but had not completed its full run at reporting time. Browser print checks were disabled to prevent temporary file creation. No rendered-page or classroom trial was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:2.3": {"courses/biology/u02-3/closing.md": "add5aa31fd1fc8ad", "courses/biology/u02-3/leaf.md": "70344b5cb4db7bea", "courses/biology/u02-3/matter.md": "06dce8e4a5a9ee05", "courses/biology/u02-3/opener.md": "92b7158c1e1e3794", "courses/biology/u02-3/readiness.md": "404dfee4ad535bdd", "courses/biology/u02-3/repairs.md": "8fb2942b126f9599", "courses/biology/u02-3/strips.md": "e22a3288bd27f3a2", "docs/courses/biology/u02-3.md": "3dd205947cb5eedf"}} -->
