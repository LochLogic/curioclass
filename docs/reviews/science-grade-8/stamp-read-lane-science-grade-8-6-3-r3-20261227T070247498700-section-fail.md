STATUS: FAIL
Line: section science-grade-8 6.3

I read the complete section plan, all seven pieces, the unit plan, the relevant course rules and ledger rows, and the five resulting days. The section has a coherent progression from structural comparisons to fossil explanations and population change. The assessment drawings support their keys. Two hard faults remain. The section loses the promised comparative fossil evidence from the base lesson, and the saved class model supplies the answer to the day 144 prediction. The section needs a fix round before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/science-grade-8/u06-3.md:110-115,131-139,209` | FIRM | lost | `scope-and-sequence.md:7`, `s06.md:188` and `source-map.csv:98` require the base evidence to be retained. The source's lesson 5 compares actual ancient and living horses, whales and horseshoe crabs, including structural differences against time and place. Both allocated 45-minute portions here replace that evidence with invented plates and unnamed edge patterns. Neither piece supplies an actual second lineage's fossil and living records. The base's central test of whether the penguin pattern extends to other organisms disappears. | Retain the invented underside prediction, then use checked, independently redrawn ancient and living records from lesson 5 in the existing comparison periods. Give the three lineages identifiable structures, ages and locations. Have groups compare them and each student record a similarity, difference and evidence limit. Replace part of the existing invented comparison work without cutting the individual model, repair or exit. Carry those records into the day 142 organizer. |
| `docs/courses/science-grade-8/u06-3.md:136,179`; `items.csv:1010` | FIRM | engine | The saved class model must already say “direct descent unresolved” and show the proposed connection dotted. Day 144 reopens that very model and asks students to identify the descent claim needing more evidence. The keyed uncertainty is already marked. The planned correction of a solid direct-parent line also assumes a mark that day 142 explicitly removed. This breaks the same-question answer rule and defeats the diagnostic purpose of I2. | Preserve the corrected day 142 model. Start day 144 with an unmarked evidence view and two competing proposed histories at the same dates. Have everyone jot which claim exceeds the evidence and why. Inspect every response before reopening the saved model for comparison. Update P144-3 and its key accordingly. |
| `courses/science-grade-8/u06-3/shell.md:9-37`; `limbs.md:9-27` | SOFT | handoff | Neither separately collected assessment master provides an owner field. These are `piece: blank` masters, which do not receive the automatic name line of an ordinary student page. Matching 30 first sheets to 30 second sheets and returning private feedback relies on an unstated routine. | Add a student-number blank to both masters and require students to enter the same number before each collection. |
| `docs/courses/science-grade-8/u06-3.md:28,31-42` | SOFT | content | Several purportedly complete quotations differ from the actual item rows. X142 has a differently worded request for the diversity comparison, T2 asks about direct descent more explicitly in the plan, and the daily quotations omit the printed invented-record label. The substantive evidence requirements survive these differences. | Reproduce the current stems from `items.csv:913-916,936` exactly wherever quoting them. Keep the explanatory scoring guidance outside the quotations. |
| `docs/courses/science-grade-8/u06-3.md:83,129,176` | SOFT | other | The hard-to-see notes for days 140, 142 and 144 differ from `hard-to-see.csv:140,142,144`. The meaning is substantially the same. | Use the ledger wording verbatim in those three plan entries. |
| `docs/courses/science-grade-8/u06-3.md:182,187`; `courses/science-grade-8/u06-3/contrast.md:30-39` | SOFT | content | The plan and `ledger.csv:830` say the total is beside each count. The sheet states the common total once above the table. All four denominators are recoverable, but the promised visual support for comparing shares is absent. | Print the four observations as `12 of 34`, `17 of 34`, `17 of 34`, and `12 of 34`, leaving students to construct and compare the shares. |
| `docs/courses/science-grade-8/u06-3.md:65,87` | SOFT | engine | Day 140 puts Partners before On your own without stating the reason for the reversal required by `ENGINES.md:72`. The order itself is accepted by the investigation checker. | Explain that the paired tracing establishes the attachment landmarks that students subsequently transfer independently to the penguin model. |

Counts: 2 FIRM, 5 SOFT.

**Data fixes for the lead**

- `items.csv`, `s06-P144-3`, replace the stem with “Two histories fit these dates. One puts the fossil on a side branch. The other says it must be the living animal's direct ancestor. Which claim needs more evidence? Explain.” Require identification of the necessity claim and an explanation that shared structure and age also permit a related branch. Update `answer`, `steps`, `samples`, the corresponding `wrongs.csv` row and the version together.
- For the restored lesson 5 evidence, add checked `sources.csv` records for the actual handouts used, with their specific pages, rights, dates and uses. Update the `materials.csv` rows for Back plates and Three lines, the corresponding `ledger.csv` invented-case descriptions, and the affected practice rows. Retain the existing assessment IDs and the source-map allocation.
- Extend source `132A`'s `days` to `132 134 137 140 142 144 153 154 155` to record the continued use of the discovery drawing on these pages.

**For the layer above**

`docs/courses/science-grade-8/s06.md:172` says marking stays at 15 minutes a day, while explicitly deferring both sets of scored writing. The scheduled work after day 144 is 30 × 40 seconds plus 30 × 10 seconds, or 25 minutes. After day 145 it is 30 × 30 seconds plus 30 × 20 seconds, also 25 minutes. Amend the unit marking statement to name these two longer evenings. The section correctly discloses the workload, and the repository permits longer marking for scored writing.

**For the layers below**

- Day 140 needs an uncued retrieval task.
- Days 141 and 142 need the restored comparative evidence described in the first finding.
- Day 144 needs the revised prediction described in the second finding. Counted at the section only.

**Checked / not checked**

- Read all eleven plan fields, the five day blocks, `opener.md`, `supports.md`, `seams.md`, `edge.md`, `shell.md`, `limbs.md` and `contrast.md`. Checked the SVG content against the descriptions and keys.
- Checked the unit's full assessment specifications, error register, source allocations, carried models, supplies, safety, readiness and response schedule. T2 is reserved for day 157.
- Verified the lesson 5 evidence against the local storyline, pages 3 to 5, the [OpenSciEd unit overview](https://openscied.org/instructional-materials/8-6-natural-selection-common-ancestry/) and the [lesson 5 horseshoe crab handout](https://openscied-uploads-production.s3.amazonaws.com/G8_UNS/handouts/hires/8.6%20Lesson%205%20Handout%20Day%201%20Horseshoe.pdf).
- Verified the Peruvian penguin's age and recovered bones against [Clarke and colleagues, 2010, Figure 1](https://static.squarespace.com/static/5440102fe4b06dfc38466967/t/54594d99e4b07304c9c7b87f/1415138713518/fossil-evidence-for-evolution-of-the-shape-and-color-of-penguin-feathers.pdf). The age and bone identities are supported. The invented measurements remain separate.
- `frame.py check science-grade-8` returned zero failures. Both `dayshape.py` reports returned no finding for this section. Their reported exceptions concerned Unit 4.
- The full filtered `lesson.py check` stopped because the sandbox had no writable temporary directory. The read-only `lesson_course.py science-grade-8 140 144` fallback with printing disabled returned zero failures for all five days and seven pieces.
- Print pagination, physical classroom timing and the later specialist reads were not verified. The forecast errors are explicitly from memory in the submitted plan. No finding depends on remembered outside facts.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:6.3": {"courses/science-grade-8/u06-3/contrast.md": "79130ccdd92ae770", "courses/science-grade-8/u06-3/edge.md": "cdefb056b93004bd", "courses/science-grade-8/u06-3/limbs.md": "1a09e431f785520c", "courses/science-grade-8/u06-3/opener.md": "d3f877fa704384ba", "courses/science-grade-8/u06-3/seams.md": "846e8596190c74ce", "courses/science-grade-8/u06-3/shell.md": "49f50c73cb7c1e03", "courses/science-grade-8/u06-3/supports.md": "0bce00efcca94ce2", "docs/courses/science-grade-8/u06-3.md": "68fb2d6d6e89b908"}} -->
