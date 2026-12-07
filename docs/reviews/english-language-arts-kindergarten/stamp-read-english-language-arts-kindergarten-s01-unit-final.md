STATUS: PASS
Line: unit english-language-arts-kindergarten 01 (trusted final read)

Read docs/courses/english-language-arts-kindergarten/s01.md in full, cold, against the frame's unit 1 row, seams, checks, cross-subject and sensitivity lines, the scope's unit 1 section, the days.csv rows for days 1 to 34, the ek- progression rows, the text register rows and the manuscripts gk-u1-01 to 08 and the three folios. Day span, sections, kinds (14/3/9/5/3), goals, assessed days, check_min arithmetic, battery timing and the texts' events all agree with the layers above. As found, the read had 3 FIRM faults. On day 29 the revision time contradicted days.csv. The Folio A word count was wrong. A source measure was given with no source. All three are fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:143 | FIRM | contradicts layer above (minutes) | Says the day 29 portrait revision takes "10 minutes". The days.csv day 29 check_min gives "Revise and edit labels 20" (5+10+18+20+7 = 60). | "...with the written feedback in the day's 20-minute revise-and-edit-labels part, with no reteaching." (done) |
| s01.md:313 | FIRM | wrong fact | Folio A is listed as 28 words. Its text ("Sol has a puppet. ... Sol lifts the puppet high for Emi.") has 26 words: 4+6+5+4+7. | "Folio A (gk-u1-folio-a.md, 26 words)" (done) |
| s01.md:309 | FIRM | claim with no source | "The source measure is 870L." for The Magic Bow names no source. The register gives only 201 words. | "The source measure, 870L, is source to check." (done) |
| s01.md:205 | SOFT | codes per day | The C4 code cell names L.K.1a, L.K.2c and RF.K.3a. These are not on the days.csv day 32 row, but its note does schedule the cycle-4 check there. | None in the plan; see For the layer above. |
| s01.md:9-38 | SOFT | sensitivity stated | Field 2 does not restate the frame's controls: no child asked what they own, the interview is about a classroom toy only, no real child's conflict is replayed, and names stay in class. Every task already complies. | Add one Limits sentence with those four controls at the next edit. |
| s01.md:67 | SOFT | exit gives itself away | A2 quotes the exact target sentence beside the three pictures, so a child can pass by matching words to the picture. | Ask "Which picture shows what Sol does at the end?" |
| s01.md:201 | SOFT | kind vs standard | V4 uses hop, creep and stomp. Hop is not the same general action as creep and stomp, while L.K.5d asks for shades of one action. | Use creep, stomp and stroll (all walking). |
| s01.md:173 | SOFT | time | T1 asks for the topic plus two details in a 20-second hearing, which is tight for kindergarten. | Allow 30 seconds in the day 33/34 rotations. |
| s01.md:386 | SOFT | item text missing | The s01-X33 Mo recognition exit is named, but its card text appears only in the goal map. | Add the card wording to U3. |

Counts: 3 FIRM, 6 SOFT.

For the layer above:
- data/plans/english-language-arts-kindergarten/days.csv day 32 `codes`: add "L.K.1a; RF.K.3a; L.K.2c". Its note keeps the cycle-4 check on day 32. Or have the note say that the cycle-4 formation, sound and sound-writing records sit outside the day's codes.
- data/plans/ela-texts.csv row gk-u1-folio-a: change `length` "28 words" to "26 words" and `measure` "28 words; ..." to "26 words; ...". The manuscript courses/english-language-arts-kindergarten/texts/gk-u1-folio-a.md needs the same change in "word count: 28" and "Measure: 28 words".

For the layers below: none found. Section plans were not opened.

Checked:
- Day span 1 to 34, sections 1.1 to 1.7, kinds by count, goals and codes per assessed day against days.csv. Day 32 C4 is the one exception (SOFT).
- check_min arithmetic for days 5, 17, 18, 28 and 29. Battery 4.0 minutes per child; groups 8/8/7/7 = 32/32/28/28. Day 31 4-minute groups with two of four T responses (6 x 5 x 2 x 20 s fits). Day 32 V items 4.0 x 6 = 24 minutes; C4 30 + C5 15 + 15 = 60. Assignment table sums 312/397.
- Frame unit 1 row: the Folio B RI.K.2 check, modeled/shared/own opinion, interview, letters a t h p n c m r, mapped words, onset-rime from day 24 with the day 32 sample. Scope's assessment days, roster halves, cycle checks on days 12, 20, 26 and 32, retrieval days 35/80/119.
- Every exit and folio item against the manuscripts (01 pp. 2, 7; 02 pp. 3, 8, 9; 03 p. 6; 04 pp. 3, 7; 05 pp. 3-4, 7; 06 bear/bricks clues; 07 p. 8; the class book p. 3; Folios A, B, C). The taught-before-assessed ladder for letters, mapped words, onset-rime and book parts.
- EL adaptation credits and lessons for 05, 06 and 07 against the register. The vocabulary weeks. Toy and movement safety in field 8.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:143: the day 29 revision now uses the day's 20-minute revise-and-edit-labels part, matching days.csv check_min.
2. s01.md:313: Folio A changed from 28 words to 26 words.
3. s01.md:309: the 870L source measure is now marked "source to check".
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-kindergarten:1": {"docs/courses/english-language-arts-kindergarten/s01.md": "7b3f50b9b0fae88b"}} -->
