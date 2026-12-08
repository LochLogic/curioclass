STATUS: PASS
RIPPLE: yes (section 3.1: exits 50 and 51 rewritten; section 3.2: exits 53 to 55 rewritten and Q3 of day 67 now owned here; section 3.3: exits 56 to 58 and packet D with Q6 rewritten; section 3.4: exit 62, packet C with Q7 (now also "more over time") and the day 63 to 64 Techiman description, which drops the assembly pages; section 3.5: exit 65 and packet B with Q8, now the held-back newspaper paragraphs, U3K; the day 54 Walker card now draws Jim Crow from U3T. Section plans, pieces and day pages that still carry the old cards or the assembly facilities record need a look)

Small-change read of s03.md against its own diff and the scope-and-sequence diff. The packet rewrite matches items.csv s03-Q1 to s03-Q11 (keys, the owners, Q3 now in section 3.2) and the exit rows s03-E50 to s03-E65. The new facts are supported: packet B by sources.csv U3K (1944 founding beside the chief's palace, women as main operators in commodity associations), the day 63 to 65 framing by U3J (label decision of 2026-12-08), and the Walker Jim Crow line by U3T (read 2026-12-08). The arithmetic is right: on day 54 the pears leave $4 and the stew $3, and in Q5 the bench leaves $7 and the box $4. Q6 now has one clear match for each D card. The parent's new shorter path folds 55 into 54 and no longer folds 66, which agrees with field 5 (day 55 compresses to two businesses; day 66's feedback and revision minutes are kept). The diff left three statements that contradicted others in the same file. All three are fixed in s03.md. No FIRM remains.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/s03.md:147 | FIRM (fixed) | The goal map said day 57's exit is a "three-item ranking", but the new Reading Corner Card ranks four items (cushions, shelf, plant, lamp; items.csv s03-E57). | Now reads "four-item ranking". |
| docs/courses/social-studies-grade-3/s03.md:146 | FIRM (fixed) | The goal map said "one gardener's afternoon", but the new day 56 exit is one hour with two one-hour jobs (s03-E56c). | Now reads "one gardener's hour". |
| docs/courses/social-studies-grade-3/s03.md:203 | FIRM (fixed) | It said "the newspaper is named only in sources.csv U3J", but the same paragraph and field 10 (lines 240, 242) name it. U3J's decision covers only cards students and families see. | Reworded: no card a student or family sees names the newspaper; its name stays in U3J and in this plan for the teacher and lead. |
| docs/courses/social-studies-grade-3/s03.md:87 | SOFT | Q7's key says the supplier needs "the town's tools", but packet C now says "tools Lee makes". Items.csv s03-Q7c also asks why they rely on each other more over time, which the plan's Q7 row does not ask. | Section writer: copy s03-Q7 to s03-Q7c, keying "tools Lee makes" and the over-time part. |
| docs/courses/social-studies-grade-3/s03.md:75 | SOFT | C's supplier is in Canada, while Q7 and the day 67 goal say "faraway". For a US school Canada is a neighbor. | A more distant country would fit "faraway" better. This is an item-level choice. |
| docs/courses/social-studies-grade-3/s03.md:74 | SOFT | "women are its main operators today" comes from a 2023 report. | Print "in 2023" on the card, as the next sentence already limits the claim to its period. |

## For the lower layers

- Section and day pages built before this pass may still use the old exits (loaf and bicycle, wrench, tailor, soup, shoe repair, gate, rug, library, coffee, bakery and bus depot), the old packet A barter (eggs), the old D cards (storm loss), the old C, and the old B (the assembly's Facilities Record). Those pages now disagree with items.csv and this plan.

## Fixed and re-checked

- s03.md:146, 147 and 203, as in the table. I re-read each line against items.csv s03-E56, s03-E56c, s03-E57 and sources.csv U3J. `python -X utf8 scripts/unitplan.py check social-studies-grade-3`: every file PASS.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-3:3": {"docs/courses/social-studies-grade-3/s03.md": "8d5552266503da0b"}} -->
