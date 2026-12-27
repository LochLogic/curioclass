STATUS: FAIL  
Line: section science-grade-8 6.3

I read `u06-3.md` in full, all seven accompanying pieces, the complete unit plan, the relevant course rules and ledger rows, and the investigation and assessment requirements. The anatomy comparisons, fossil evidence and assessment drawings support the intended learning. Two repair instructions conflict with the available minutes, and the plan omits a required revision of the class model. These need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-3.md:47-52,85-88,131-134` | FIRM | timing | Field 4 assigns five-minute Warm-up repairs for both B and C on days 140 and 142. `DEFAULTS.md:12` permits one repair there. Each seven-minute opening already needs one minute for the returned ticket and one for retrieval. With both repairs it needs 1 + 1 + 5 + 5 = 12 minutes. The detailed day blocks actually put the second contrast in Launch. | Specify B in day 140 Warm-up and C in its Launch. Specify C in day 142 Warm-up and B in its Launch. Keep the day 140 A repair in On your own. Remove the conflicting Warm-up assignments from field 4. |
| `u06-3.md:59,134-136,179` | FIRM | handoff | `s06.md:24` carries both individual and class models and assigns the anatomical relationship revision to day 142. The plan revises individual models, then spends the synthesis minute naming the question. It never updates the class relationship model that day 144 reopens. The class drawing still has day 140's shoulder mark. | During the existing day 142 synthesis minute, add one observed attachment, one difference and a dotted relationship to the class model using a student's completed comparison. Mark direct descent unresolved, save the diagram and cover it before X142. Carry this instruction into `d142.md:64` on both paths. |
| `u06-3.md:28,37` | SOFT | content | The printed T2 and X142 stems differ from `items.csv:936,915`. T2 in particular asks explicitly about N as O's direct ancestor in the plan, while the ledger asks for any ancestry limit and awards the point specifically for unresolved direct ancestry. | Use the explicit direct-ancestry question from field 3 in T2's ledger stem. For X142, reproduce the ledger's question about diversity and relationships in field 3. Preserve both existing keys and the unit's evidence requirements. |
| `u06-3.md:65,88,111,133,180` | SOFT | engine | Five-person discussion groups depart from the three- or four-person Groups definition in `ENGINES.md:37`. The section does assign all five jobs, so participation remains possible. Day 140 also puts partners first without explaining the choice required by `ENGINES.md:72`. | Explain that day 140 uses paired tracing before independent annotation to check attachment positions. For the discussion days, use six groups of four and two groups of three, combining reader and reporter where needed. Keep the six five-person equipment groups specified for day 145. |
| `u06-3.md:187`; `contrast.md:32-37` | SOFT | content | The plan says to keep totals beside both counts. The sheet gives 34 once above all four counts. The information is sufficient, but the representation misses the intended support for denominator errors. | Print `12 of 34`, `17 of 34`, `17 of 34` and `12 of 34` in the four respective cells. Leave the share calculations to students. |
| `shell.md:9-13`; `limbs.md:9-15` | SOFT | handoff | The separately collected assessment masters have no owner field. `lesson.py:3672-3677` prints blank pieces as written. The generated name line on the day student page does not reach these masters, which `d143.md:13` requires the teacher to use alone. This makes private matching and separate returns vulnerable to a mix-up. | Add `Student number __________` to each assessment master and have students enter the same number before beginning each response. Check the numbers when collecting. |
| `u06-3.md:197` | SOFT | ladder | The plan calls the proportion comparison in 5.3 planned only. Day 118 now exists, and `items.csv:855` explicitly uses the count over all trials. The supplied local review remains useful. | Replace the planned-only statement with “Day 144 recalls the share calculation from day 118 and supplies both counts and totals again.” Update the corresponding ledger note. |

**Counts: 2 FIRM, 5 SOFT.**

**Data fixes for the lead**

- `items.csv:936`, `s06-T2`, `stem` → “Invented for practice. Use the jaw and backbone views. Which grouping has stronger support, N with O or N with Q? Explain using both regions, tooth use and inheritance. What can you conclude about whether N was O's direct ancestor?” Retain the existing point tests and raise the item version.
- `materials.csv:299`, `Crest snapshots`, `note` → “contrast.md. Use just the assigned contrast. Uncover both surveys after the caption at minute 35, or minute 30 when extra titles are dropped.”
- `ledger.csv:816`, retain the day 118 review and remove the stale statement that section 5.3 is planned only.
- `hard-to-see.csv:140,142,144` and the corresponding section-plan lines 83, 129 and 176 contain equivalent descriptions with different wording. Use the ledger wording in the plan for exact agreement.

**For the layer above**

- `s06.md:172` says marking stays at 15 minutes a day. The specified scoring and return schedule requires 30 × 40 seconds for M1 plus 30 × 10 seconds for tickets after day 144, totaling 25 minutes. After day 145 it requires 30 × 30 seconds for M2 plus 30 × 20 seconds for tickets, also totaling 25 minutes. The section and receiving pages disclose these loads accurately. Amend unit field 7 to name both 25-minute scored-writing evenings as exceptions under `AGENTS.md:142-143`. Preserve the complete assessment and returns.
- `scope-and-sequence.md:325,327` proposes folding day 142 into day 141 by replacing duplicate reporting. Both days together contain only ten minutes of optional Share. Removing both leaves 90 minutes of scheduled work for a 50-minute meeting. Supply a separate compressed sequence showing how both lineage comparisons and the evidence organizer fit, including the changed exit and return schedule, or select another fold. The ordinary 160-day route remains viable.

**For the layers below**

- Carry the class-model revision into day 142 as described above.
- Resolve day 144's opening allocation and shorten the printed-materials timing instruction as detailed in the days report and data fixes.

**Checked / not checked**

- Read `opener.md`, `supports.md`, `seams.md`, `edge.md`, `shell.md`, `limbs.md` and `contrast.md` in full, including the SVG source and student directions.
- Checked the shell sequence, later searches, limb arrangements, proportion differences, crest records and island counts against their keys. The drawings support the intended comparisons.
- Checked both verbose day-shape reports. Neither names section 6.3 or its days. Findings elsewhere concern unit 4.
- The full lesson check encountered an unavailable temporary directory. The scoped check with printing disabled reported zero failures across all five days and seven pieces. The full nonprinting retry had not finished at reporting. `frame.py check science-grade-8` reported zero failures.
- Checked the scientific scope against [OpenSciEd Unit 8.6](https://openscied.org/instructional-materials/8-6-natural-selection-common-ancestry/), [MS-LS4-1](https://www.nextgenscience.org/pe/ms-ls4-1-biological-evolution-unity-and-diversity) and [MS-LS4-2](https://www.nextgenscience.org/pe/ms-ls4-2-biological-evolution-unity-and-diversity). The [University of Texas discovery account](https://www.jsg.utexas.edu/news/2010/09/fossilized-giant-penguin-reveals-unusual-colors-sheds-light-on-bird-evolution/) supports the Peruvian fossil's age. The indexed [Clarke et al. figure 1 caption](https://museohn.unmsm.edu.pe/docs/pub_pv/Clarke_et_al.%2C2010_Inkayacu_paracasensis.pdf#page=3) identifies the relevant recovered bones. Full PDF access was not independently confirmed.
- Error forecasts are explicitly from memory in the section and unit records. Classroom pacing remains an estimate. No classroom trial, printed-page inspection or complete blind key read was performed.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**

<!-- read-hashes {"section:science-grade-8:6.3": {"courses/science-grade-8/u06-3/contrast.md": "79130ccdd92ae770", "courses/science-grade-8/u06-3/edge.md": "cdefb056b93004bd", "courses/science-grade-8/u06-3/limbs.md": "1a09e431f785520c", "courses/science-grade-8/u06-3/opener.md": "d3f877fa704384ba", "courses/science-grade-8/u06-3/seams.md": "846e8596190c74ce", "courses/science-grade-8/u06-3/shell.md": "49f50c73cb7c1e03", "courses/science-grade-8/u06-3/supports.md": "0bce00efcca94ce2", "docs/courses/science-grade-8/u06-3.md": "8ab23366059674e5"}} -->
