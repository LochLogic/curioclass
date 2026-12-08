STATUS: PASS
Line: section social-studies-grade-2 1.1 (trusted final read)

I read the section plan docs/courses/social-studies-grade-2/u01-1.md in full and all 17 of its pieces: the opener, the family note, the readiness page and its picture cards, the record sheet, the four-part card, the paper rose and wall signs, and the job, title-and-key, compass-rose, scale-strip, land-use and world-projection cards. I also read exit cards 1-2 and 3-5 and their built keys. I judged them against s01.md, the days.csv rows for days 1 to 5, the s01 rows of items.csv and wrongs.csv, and UNIT-PLAN.md. The section agrees with the unit plan's hook, retrieval, start-of-year check, exits and errors A, B, C, D and N. Every exit key is right, with no answer given away, and the day minutes sum to 33 or 35. Two FIRM faults were found. The family note told families that every practice map is made up, which is false, since the old maps are real. The plan header and the opener said every map in the section is invented, which contradicts the real Boulder map and the real-coastline world cards that day 1 uses. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-2/u01-1/family.md:12,18 | FIRM | wrong fact; contradicts itself | "Every map we practice on is made up" sits right after "a few old maps". The Boulder, Pickaway and Vermont maps are real. | Sentence now reads "No child is asked to draw or tell about their own home." (Spanish matched). Done. |
| docs/courses/social-studies-grade-2/u01-1.md:5; u01-1/opener.md:12 | FIRM | files contradict each other | "Every map and card in this section is ours and invented, the teacher says so aloud". The day 1 start-of-year page shows the real 1904 Boulder map, and the World Projection Cards use real coastlines (cards-readiness-pictures.md and cards-world-projection.md say so). | Limited the claim to days 2 to 5 and the exit cards, and named the two exceptions. Done. |
| docs/courses/social-studies-grade-2/u01-1.md:29 | SOFT | process note in plan | E3 carries a drafting note: "(the skeleton's "kiosk" is printed "snack stand"; it is the one-ask exit X3...)". | Delete the parenthesis. |
| docs/courses/social-studies-grade-2/u01-1.md:31 | SOFT | plan paraphrase differs from item | E5 says "use or change the land or water". The printed stem (s01-X5) says "built something to use the land or water". | Copy the item stem. |
| docs/courses/social-studies-grade-2/u01-1.md:63; cards-exits-1-2.md:16 | SOFT | time and asks | Day 1's group of six gets two asks (X1b and X1c) in 2 minutes, about 10 seconds an ask. The exit card names only X1b, and the plan promises one spoken ask. | Name X1c on the card, or give the group the 2 spare minutes of day 1 (the day sums to 33). |
| courses/social-studies-grade-2/u01-1/family.md:14 | SOFT | family note | The unit's family note asks the family to have the child draw a familiar place and say what the map shows and leaves out. family.md asks a different question instead. (The change is safer, but it departs from the unit plan.) Spanish "clave" would usually be "leyenda". | Keep the safer ask and list it for the unit plan (below); use "leyenda". |
| courses/social-studies-grade-2/u01-1/record.md:13 | SOFT | record groups | The component groups list items 1 to 20. Item 22 (the turned rose, map parts) and item 21 (the claim) are in no group. | Add 22 to map parts and 21 to projections. |
| courses/social-studies-grade-2/u01-1/cards-compass-rose.md:8 | SOFT | title | The title promises "day 5 repair cards", but only the day 4 cards are present. | Drop "and day 5". |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: s01.md field 9 family note: say "a familiar place such as a park or the school, not your home", to match the section's no-home rule.
For the layers below: none

Checked:
- Agreement with s01.md fields 2 to 6 and 9, and days.csv days 1 to 5: goals, codes, readiness, retrieval, exits, errors.
- Every exit card against its key: X1 to X5c. Direction logic on days 3 and 4 and on the Birch Camp and Quarry Hill maps checked. Scale arithmetic on Sunny Street, Cove Road, the pairs cards and the repair card checked.
- The start-of-year page: items R1 to R6, with no score.
- Natural Earth (public domain) and the Gall-Peters shape descriptions.
- Safety: no home or family disclosure, a flood map with no harm, Pip voices every wrong idea.
- Minutes: day 1 is 33; days 2 to 5 are 35 each.

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. family.md: the false "every map is made up" sentence is replaced in English and Spanish. The family note is under 150 words in each language.
2. u01-1.md header and opener.md: the "all invented" claim now covers only days 2 to 5 and the exit cards, and the Boulder map and the world cards are named as real. The plan is back under its 1,600-word cap.

Checks: unitplan.py passes for u01-1.md. plan.py: only the course-wide baselined "shape-note" FAIL lines name u01-1.md (days 1 to 5); they were present before this read. printday.py and keypages.py report no FAIL. gate.py shows no new failing line for this section and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:1.1": {"courses/social-studies-grade-2/u01-1/blank-four-part-card.md": "6df1303b4e836d12", "courses/social-studies-grade-2/u01-1/blank-paper-rose-and-signs.md": "54d8e54c876e6a18", "courses/social-studies-grade-2/u01-1/cards-compass-rose.md": "00502d06f8ae0fd3", "courses/social-studies-grade-2/u01-1/cards-exits-1-2.md": "8bfb9245a74ba535", "courses/social-studies-grade-2/u01-1/cards-exits-3-5.md": "e64710c38a18bb62", "courses/social-studies-grade-2/u01-1/cards-job-cards.md": "7503d5e0b2407adc", "courses/social-studies-grade-2/u01-1/cards-land-use.md": "a45679985c9bfaa5", "courses/social-studies-grade-2/u01-1/cards-readiness-pictures.md": "1843229e5cc581e0", "courses/social-studies-grade-2/u01-1/cards-scale-strips.md": "66e6f4d015b31028", "courses/social-studies-grade-2/u01-1/cards-title-and-key.md": "49689deb5f7f2b6d", "courses/social-studies-grade-2/u01-1/cards-world-projection.md": "d76fa6c229651561", "courses/social-studies-grade-2/u01-1/family.md": "db968521e6859481", "courses/social-studies-grade-2/u01-1/key-exits-1-2.md": "26813bf059e5e709", "courses/social-studies-grade-2/u01-1/key-exits-3-5.md": "d3594a4505b64f52", "courses/social-studies-grade-2/u01-1/opener.md": "82b52a5712503891", "courses/social-studies-grade-2/u01-1/readiness.md": "5f9af9381b317dde", "courses/social-studies-grade-2/u01-1/record.md": "f999f646e9d5c68c", "docs/courses/social-studies-grade-2/u01-1.md": "da2a98f1cecf8b2e"}} -->
