STATUS: PASS
Line: unit biology 02 (trusted final read)

Read docs/courses/biology/s02.md in full, cold, against the frame's unit 2 row and lines naming unit 2, the scope and sequence's unit 2 section and earlier-learning register, days.csv days 14 to 25 (including day 15's supplies and safety, and day 25's readiness), the progression rows bio-dna-to-protein and bio-mitosis-differentiation (one hop to the s8 rows, and the unit 3 readiness rows), the PE dimensions for HS-LS1-1 and HS-LS1-4, and the course context. Span, sections, kinds, codes, retrieval days 14 and 18, assessment day 24, day 25 response and unit 3 readiness (4 + 2 + 4 minutes, atom inventory correct), extraction safety and daily minutes agree with the layers above. As found, the read failed on two FIRMs. The day 17 exit paired a three-base DNA segment with a three-amino-acid chain segment, which teaches a wrong one-base-to-one-amino-acid ratio. And the frame's kept check-set element (checking the explanation against a comparison of two coding sequences from an identified, reliable source) had no source in the plan, since every record was invented. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/s02.md:82 | FIRM | wrong content | "DNA segment GAA with chain segment P-Q-R, or GCA with P-S-R": three bases code one amino acid, not three. | Changed to GAT GAA CTG with P-Q-R, or GAT GCA CTG with P-S-R, adding that each group of three bases matches one amino acid. This is also consistent with the real code (Asp-Glu-Leu and Asp-Ala-Leu). Done. |
| docs/courses/biology/s02.md:17 | FIRM | disagrees with the layer above / unsourced | The frame's settled check-set element for HS-LS1-1 (days 16, 17 and 21) asks for a separate comparison from an identified, reliable source of two coding sequences and their amino-acid chains. The plan's records are all invented. | Day 16 now checks the initial explanation against the usual and sickle-cell hemoglobin gene stretches (GAG to GTG, valine for glutamic acid at position 6; MedlinePlus Genetics, HBB gene page, source to check), not assessed, with no student health questions. Done. |
| docs/courses/biology/s02.md:64,68 | SOFT | transfer | The day 24 packet is the day 21 to 23 practice case in new numbers: a seedling, transport and protection profiles, a sequence difference leading to shape and then transport. That makes it a weaker transfer than the scope's "unseen repair phenomenon". | Make the practice packet a different organism (for example a sea star arm tip), keeping the seedling for day 24. |
| docs/courses/biology/s02.md:78 | SOFT | literacy | The frame's RST.9-10.7 asks for a table built from a written account, then words for a separate image. Day 18 turns counts into a table and back into prose. | On day 18, add one sentence that explains a separate division image in words. |
| docs/courses/biology/s02.md:162 | SOFT | data note | The day 23 "Fold-in ... Save 50 minutes" note conflicts with keeping a 50-minute day 23. | See For the layer above. |
| docs/courses/biology/s02.md:8,16,62,72,76 | SOFT | spelling | Uses UK spellings: specialise, specialised, fertilised, colour, Labelled. | Change to specialize, specialized, fertilized, color, Labeled. |
| docs/courses/biology/s02.md:123 | SOFT | marking time | 90 minutes for 30 packets of two 10-point items is about 3 minutes a packet. | Allow 120 to 150 minutes, provisional. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: data/plans/biology/days.csv day 23 note: suggest "Consolidation day: reconcile coding and regrowth explanations; no new mechanism or assessed product; a shorter path may fold it into day 22." (the same pattern as days 11 and 40).
For the layers below: none checked. unitplan.py lists no lines naming u02-*.md files.

Checked:
- Day span 14 to 25, sections 2.1 to 2.3, kind counts (4, 2, 4, 1, 1), goals and codes against days.csv.
- Retrieval rows on days 14 and 18. No readiness before the unit, as the scope says.
- Unit 3 readiness on day 25: codes, minutes and keys (2H2 + O2 gives 2H2O; the melting-point evidence).
- Day 15 extraction recipe, teacher-only alcohol, ice-bath chilling, eyes, allergies and waste, against the days.csv safety column and the frame.
- Items 1 and 2: keys, 10 look-fors each, boundaries (no phase names, no gene control, no biochemistry), and the sitting arithmetic (5 + 20 + 20 + 5).
- Returns on days 79, 82 and 96, against days.csv.
- Minutes for every listed day, all 50.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:82: corrected the base-to-amino-acid ratio in the day 17 exit record.
2. s02.md:17: added the identified-source sequence comparison the frame requires for day 16.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:biology:2": {"docs/courses/biology/s02.md": "f03d7f437df4e937"}} -->
