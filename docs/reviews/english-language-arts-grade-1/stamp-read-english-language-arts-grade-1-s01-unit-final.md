STATUS: PASS
Line: unit english-language-arts-grade-1 01 (trusted final read)

Read cold: s01.md in full (days 1 to 33, sections 1.1 to 1.7), against the frame's unit 1 row, seams, checks, safety and cross-subject lines, the scope and sequence unit 1 section and text record, days.csv rows 1 to 33, the e1 progression rows the unit places, DEFAULTS.md, the ELA lens and rubric, the CCSS lines for the codes named, and the unit's texts in ela-texts.csv and their manuscripts (g1-u1-01 to 04, kr, cr1 to cr4, md). The day span, sections, kinds, codes, assessed days (8, 19 mid; 27 to 33 observe), respond days (9, 20), the placement screen on day 1 and the safety and family-employment controls all match the layers above. Every passage the plan names (Kofi pages 1 to 12, the rolling pin, ladle, hoe, watering can and tractor paragraphs, the sign model) exists as described. As found the read failed on three FIRM faults. First, the plan stated that the texts were unwritten and their measures and rights pending, while ela-texts.csv and the manuscripts show them written, measured and rights-checked on 2026-11-19. Second, seven goal-map exit shapes promised a "new card" or "new story" where U3 and items.csv reread the unit's own text. Third, the five-minute foundations conference arithmetic was misstated: the plan said 290 seconds, but the items total 275. All three are fixed. Time fits about 30 children on every assessment day: 6 x 5 = 30 conference minutes on 27 to 31, 3 groups x 6 minutes on 29 and 30, and 6 x 5 = 30 of the first 40 topic minutes on 33.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:19, 20, 332, 334, 347, 427, 484, 508 | FIRM | claim the source does not support | The plan says the manuscripts and rights checks are pending and that measures, anchor keys and vocabulary await manuscripts. ela-texts.csv and the text files show g1-u1-01 to 04, kr and cr1 to cr4 written, rights checked 2026-11-19, with word counts (433, 428, 56, 26, 7). | Stated the written status and lengths. The U8 list is now marked as checked against the manuscripts: every word occurs in its source except ask and answer (teaching words), and sieve, scoop and lumps come from cards A and V. The decodables are now described as written Curio Class texts following the credited held models. "Manuscripts, measures, matched decodables" was removed from Still to make. |
| s01.md:246, 253, 254, 256, 258, 259, 267 | FIRM | plan contradicts itself | The goal map exit shapes for days 2, 11, 12, 14, 16, 17 and 27 say "new card", "new story" or "new paper chute". U3, items.csv and DEFAULTS (exits reread an unworked part of the unit's texts) have each exit reread an anchor passage. | Rewrote each exit shape to the passage actually reread: the wheelbarrow paragraph; Kofi pages 10, 8 to 10, 6, 4 to 6, and 3 with 7; the hoe paragraph. |
| s01.md:61 | FIRM | wrong arithmetic | "Item seconds below total 290 ... leaving 10 seconds", but the day 27 item seconds sum to 275 (10+10+10+10+15+15+15+10+5+20+15+25+90+25). | "total 275 ... leaving 25 seconds". |
| s01.md:29 | SOFT | forward claim | "Unit 2 retrieves discussion on 34": day 34's retrieval names kindergarten rows, not e1-discussion. | Say "uses discussion from 34". |
| s01.md:245, 247 | SOFT | wording | The day 1 and day 3 goal-map shapes say "new words" and "new picture" where the exits reread the level and watering-can paragraphs. | Name the paragraphs. |
| s01.md:220 | SOFT | item freshness | The day 32 end items reread Kofi pages 8 to 10, which were the day 11 and 12 exit passages. The day 19 check rereads page 12, which was the day 10 exit. | Prefer pages not used as exits, or accept as a reread. |
| s01.md:349 (day list, day 27) | SOFT | data | The day 27 table carries an RF.1.3f row (s01-A24), but days.csv day 27 codes do not list RF.1.3f. | See For the layer above. |
| s01.md:345 | SOFT | source | The CPSC safety guide page cite was not verified this read. | Safety agent confirms. |

Counts: 3 FIRM, 5 SOFT.

For the layer above:
- days.csv days 27 to 31: add RF.1.3f to `codes`. Its item s01-A24 is already in `shows` for day 31 and in items.csv for day 27.
- scope-and-sequence.md, Course text record: the "Source, actual length and rights state" cells for g1-u1-01 to 04 still read "unwritten ... pending". Change them to the written state from ela-texts.csv (lengths 433, 428, 56, 26 words; rights checked 2026-11-19).
- days.csv notes say "adapted cycle N reader", while ela-texts.csv calls g1-u1-cr1 to cr4 Curio Class originals (cr1 "not a copy of the base poem"). Settle one wording.

For the layers below:
- items: s01-A40v2 to A50v2 (day 32) and A7v2 to A15bv2 (day 19) reread passages already used as exits on days 10 to 12. Consider unworked pages.
- unitplan.py check: no lines on u01-*.md files (all PASS).

Checked:
- Day span 1 to 33, sections and kinds against days.csv; assessed, respond and retrieval days; check_min budgets on 8, 19 and 32.
- Frame unit 1 row: owned codes, Check set adds (L.1.2e plausible spelling kept separate from L.1.2d), sensitivity (no family employment, teacher-only real tools, names stay in the room).
- Texts: titles, pages and paragraphs the items name, against the manuscripts; word counts; U8 word occurrences counted in the manuscripts.
- Item minutes and seconds arithmetic on 8, 19, 27 to 33.
- Error register letters against item misses.
- Progression rows e1-informative, e1-inflections, e1-fluency (model and handoff claims).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Fields 2, 10, U3, U8 and U11 (lines 19, 20, 332, 334, 347, 427, 484, 508): the text status now matches ela-texts.csv and the manuscripts; the U8 occurrence claim is verified.
2. Goal map rows 2, 11, 12, 14, 16, 17 and 27 now name the reread passages.
3. Field 5 Timing (line 61): 290/10 seconds changed to 275/25.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-1:1": {"docs/courses/english-language-arts-grade-1/s01.md": "6687885bf3f57d78"}} -->
