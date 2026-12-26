STATUS: FAIL  
Line: section science-grade-7 1.3

I read the complete section plan, all eight accompanying pieces, the unit plan, the relevant course rules and ledger rows, and the five days for alignment. The sequence from property comparisons through competing particle accounts is coherent. The paper investigations preserve the intended safety limits. One FIRM remains in the section's own assessment specification. The day 16 exit does not establish the conditions needed for its conclusion. The actual item row already supplies the missing information.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u01-3.md:24 | FIRM | key | E16 concludes that heating produced a different substance without stating that M and the residue are pure, that the solubility readings are saturation readings, or that test conditions match. A mixture losing a volatile component could leave a solid with different measured properties without a reaction. The section itself needs a defensible item and key. | Replace the quoted E16 case with the complete `s01-X16` stem from `items.csv:51`, retaining its purity, saturation and matched-condition clauses. Use its qualified conclusion, “Reaction fits better.” |
| u01-3.md:7 | SOFT | content | The two phrases in quotation marks are paraphrases of the local standard parts. They omit the actual performance verb required by UNIT-PLAN rule 15. | Quote “Analyze and interpret data” from [MS-PS1-2](https://www.nextgenscience.org/sites/ngss/files/MS%20PS%20topics%20combined%206.12.13.pdf#page=5), then describe the section's comparison and decision work in the plan's own words. |
| u01-3.md:23 | SOFT | key | The Model 2 prediction is categorical. Regrouping does not establish which specific property must differ or guarantee a particular condensation result. The item row appropriately uses “could.” | Say that Model 2 could yield a different boiling behavior or a different recovered property profile. Accept another testable contrast consistent with the student's proposed grouping. |
| u01-3.md:45-47 | SOFT | other | The instrument descriptions give the ideals and paper substitutes without consistently stating the requested fit verdicts and reasons. | Label the comparison table “fits,” the movable cards “partly fits” because students must enforce conservation themselves, and the supplied records “partly fits” because students cannot gather or repeat the measurements. State that no digital tool is required. |
| u01-3.md:152 | SOFT | other | The remaining-work list still calls the checkpoint, water records, comparison table and E14 model card unfinished. The pieces and exit row now exist. | Remove the completed entries. Identify E14 as the model printed directly on the generated ticket. Retain the day 20 simulation's separate spec-only status. |
| opener.md:10-18 | SOFT | other | The opener gives useful instructions but leaves out the section supply summary and most of the error register expected by LESSON-DAY.md:32-34. | Add a short list of the printed sets and individual records, plus the A, B, C, D, E, H and I contrasts and their repair days. |

Counts: 1 FIRM, 5 SOFT.

Data fixes for the lead:

- `sources.csv:28`, `N20` — change `title` from `Claim and evidence for day 12` to `Claim and evidence for day 17` and `days` from `12` to `17`. Keep its existing section 1.3 path. `N19` already identifies the separate day 12 sheet.
- `materials.csv:33`, `What we saw in open cups` — add `14` to `used_days`. `materials.csv:40`, `Which records conflict?` — add `14` to `used_days`. `materials.csv:42`, `Claim and evidence for day 12` — add `14` to `used_days`. These are the records day 14 explicitly retrieves.
- `sources.csv:18,25,27`, `N10`, `N17`, `N19` — add `14` to their respective `days` cells for the corresponding reuse. If the replacement comparison supplies the day 14 evidence, also add `14` to `N12` and the corresponding `materials.csv:35` row.

For the layer above:

- `s01.md:129` describes the day 17 exit as deciding whether two new gases are the same substance. Its actual exit at `s01.md:97` compares a condensate and a persistent gas with the original liquid. Change the goal-map exit shape to “Judges whether a condensate and a persistent gas are unchanged starting material, using property evidence.” Keep the actual exit.
- The `N20` source-row correction above belongs to the ledger. The day 17 claim sheet is correctly titled and should remain where it is.

For the layers below:

- Day 14 loses the location of solid S in its printed exit.
- Day 15 allocates all group minutes before accounting for the initial construction and sketch.
- The days report gives the remaining SOFT findings and exact repairs.

Checked / not checked:

- Read `u01-3.md`, `opener.md`, `checkpoint.md`, `pieces.md`, `mat.md`, `water.md`, `sort.md`, `treatments.md` and `claim.md` in full. Compared the unit plan, specified frame and scope lines, defaults, engine rules, lesson-day rules, section-plan rules and relevant CSV records.
- Verified the six U/V property values and their conditions against `s01.md:91`. Recomputed the three mass-per-volume comparisons. Water gives 1.0 and 1.0 g/mL, Juniper 1.2 and 1.5, and Linen 0.90 and 0.94 with an unmatched temperature.
- Verified condensation, approximate density and room-temperature gas observations against the [teacher edition, printed page 297](https://d16dnhlej6sizh.cloudfront.net/assets/portal/1670347273-7.1%20Teacher%20Edition.pdf#page=305) and [printed page 309](https://d16dnhlej6sizh.cloudfront.net/assets/portal/1670347273-7.1%20Teacher%20Edition.pdf#page=317). The flame supplement is separately identified as invented.
- Both prescribed `dayshape.py report` commands returned no finding for this section. The six reported plan exceptions are earlier days.
- `lesson.py check` could not finish because the read-only sandbox had no usable temporary directory. `frame.py check science-grade-7` returned zero failures. Direct nonprinting lesson checks returned no failures for the eight pieces or five days.
- Checked paper handling, teacher-cut cards, absence of live heating and electrical treatments, and the separation of invented observations from reported records. Printed pagination and classroom performance were not tested.
- From memory: the unit's misconception examples are designated as such in its own register. No outside factual finding here relies solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-7:1.3": {"courses/science-grade-7/u01-3/checkpoint.md": "d8a05262e2d67592", "courses/science-grade-7/u01-3/claim.md": "b94e69e86b61046a", "courses/science-grade-7/u01-3/mat.md": "6456799867a33072", "courses/science-grade-7/u01-3/opener.md": "56d21d6fa82dd5b6", "courses/science-grade-7/u01-3/pieces.md": "bbdab40f75b2bc60", "courses/science-grade-7/u01-3/sort.md": "091b03fd33a1bcf9", "courses/science-grade-7/u01-3/treatments.md": "014ec2debba3f8b8", "courses/science-grade-7/u01-3/water.md": "f912c6f085b05f5b", "docs/courses/science-grade-7/u01-3.md": "4ff1aa29977c16d3"}} -->
