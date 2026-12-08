STATUS: PASS
RIPPLE: yes (day 89 now places Pip's H in its display teaching; d089.md has no H moment)
Line: section social-studies-grade-2 7.3 (trusted final read)

Read cold, in full: the section plan docs/courses/social-studies-grade-2/u07-3.md and all 11 pieces in courses/social-studies-grade-2/u07-3/ (opener, claim frame, display sheet, note card, report page, rotation sheet, exit cards 88 to 90, their key, Japan claim card, listener card, repair cards). I judged them against s07.md, the days.csv rows for days 86 to 92, and the items.csv, wrongs.csv and materials.csv rows for unit 7. Day files were opened only to confirm one finding. Days 88, 89 and 90 each add up to 35 minutes. The rotation fits: 7 x 2.5 = 17.5 of the 19 minutes on day 89, and 9 x 2.5 = 22.5 of the 24 minutes of pairs and finishing on day 90. The Japan facts (islands, seas, mountains; 82J1) are right and sourced, and the invented places are labeled. No child is asked about family or home. The read found 2 FIRM, both fixed in the plan. The first was a fault in how the owner's answer was applied: the opener and rotation sheet carried it (the day 91 first entries of the 14 children are practice, and their day 92 second turn is scored), but the plan, which owns item 4, did not. The second was the plan contradicting itself about Pip's error H on day 89.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/u07-3.md:13, 35 | FIRM (fixed) | The plan owns item 4. It said the other fourteen "direct their entry at their day 91 showing" and recorded that entry as their digital record. It did not say that this first entry is practice and that their day 92 second turn is the one scored. That contradicts s07.md item 4 and the days.csv day 92 note. This was a fault in how the owner's answer was applied. | Added to both lines that the day 91 first entry is practice and the second short turn on day 92, before scoring, is the entry scored. |
| docs/courses/social-studies-grade-2/u07-3.md:76 | FIRM (fixed) | Section 4 and the opener place Pip's H on day 89, and s07.md says "Show on 89". But day 89's only teaching part said "Pip says nothing new", so H was never shown on 89, the day its exit (X89, error H) is given. | Day 89 teaching now reads: Pip says H, "Where a fact came from does not matter, I just wrote it.", beside the Japan fact with its label in the label slot. |
| docs/courses/social-studies-grade-2/u07-3.md:34 | SOFT (fixed) | The quoted E90a stem ("tells what matters and why") did not match items.csv s07-X90 ("tells what matters, with a reason"). | Copied the data wording into the plan. The item is unchanged. |
| docs/courses/social-studies-grade-2/u07-3.md:92 | SOFT | The plan names "X90b, X90c, X90d" here but "E90b" elsewhere. Its E-labels (E88a and so on) can be mistaken for the s07-E end items. | Use the item ids (s07-X88 and so on) throughout. |
| docs/courses/social-studies-grade-2/u07-3.md:128 | SOFT | "Still to make" is stale. The Kestrel Bend cards are 7.1's (day 84). The report page, rotation sheet and note card now exist as blanks. | Trim the list to the offline display, plus the art of the cards. |
| cards-japan-claim-day-88.md:14 | SOFT | Both model facts answer one supporting question (land and water), while the children must pick facts that answer different ones. | Optional: one model fact from another question, or a line telling the teacher the difference. |
| key-exits-88-90.md:21 | SOFT | The X88b key prints one exact answer (vegetables means food). A link through the fishing fact is equally right. The steps in items.csv credit it, but the printed key does not show that. | For the layer above and the blind key reader: the items.csv s07-X88b answer should read "such as ...". |
| key-exits-88-90.md:28 | SOFT | The X89 wrong answer "The token is on the border." does not fit a writing task. It is left over in wrongs.csv from the circle version. | For the layer above: wrongs.csv s07-X89 shown should be "The label slot has a drawn border." |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: none.

For the layer above:
- materials.csv, "digital rotation sheet (unit 7)": the note "fifteen names a day, one minute each" contradicts the plan, s07.md and the rotation sheet (seven on 89 and nine on 90, about 2.5 minutes each). It should read "seven names on day 89 and nine on day 90, about 2.5 minutes each; the other fourteen at day 91 (practice) and day 92".
- s07.md field 5, daily evidence rows 89 and 90 ("circle the source-label picture... Explain why", "circle the panel... Explain") disagree with items.csv s07-X89 and s07-X90 (write the fact and page name; put a token on a panel), and with field 5's own rule that the reason is not heard on 89 and 90. Align them to items.csv.
- wrongs.csv s07-X89 and items.csv s07-X88b, as in the table.

For the layers below:
- d089.md has no Pip H moment. Add it in the display teaching, as the plan now says.

The read found 2 FIRM. Fixed and re-checked:
1. u07-3.md lines 13 and 35: the practice rule for the 14 children's day 91 first entries, with their day 92 second turn scored.
2. u07-3.md line 76: Pip's H placed in day 89 teaching.
3. (SOFT) u07-3.md line 34: the E90a quote now matches the data.

Checks:
- unitplan.py: PASS u07-3.md.
- plan.py: no lines name u07-3.
- gate.py --course social-studies-grade-2: 0 lines from section 7.3 files and no "changed upstream" line. It reports 19 FAIL-NEW lines in the lesson gate, all in unit 1, 2, 5 and 7.1 day files I did not touch. They appear only because the stored baseline (taken from a clean tree) has no lesson-gate file. The gate says not blocking.

Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:7.3": {"courses/social-studies-grade-2/u07-3/blank-claim-frame.md": "8736fb64f86cd903", "courses/social-studies-grade-2/u07-3/blank-display-sheet.md": "ddfe9907424ae0df", "courses/social-studies-grade-2/u07-3/blank-note-card-day-90.md": "c1de09cceeb0fc14", "courses/social-studies-grade-2/u07-3/blank-report-page.md": "0f45f0ed57a3c0bd", "courses/social-studies-grade-2/u07-3/blank-rotation-sheet.md": "b8d48cbec328d896", "courses/social-studies-grade-2/u07-3/cards-exits-88-90.md": "bde030abb2102698", "courses/social-studies-grade-2/u07-3/cards-japan-claim-day-88.md": "e20eaf17811e6b37", "courses/social-studies-grade-2/u07-3/cards-listener-japan-day-90.md": "d0b16db0df9c780e", "courses/social-studies-grade-2/u07-3/cards-repairs-89-91.md": "965a9a18edb893e9", "courses/social-studies-grade-2/u07-3/key-exits-88-90.md": "702482fd28a68e30", "courses/social-studies-grade-2/u07-3/opener.md": "ec2291f4ce0c4df5", "docs/courses/social-studies-grade-2/u07-3.md": "4176fc31b7bc458b"}} -->
