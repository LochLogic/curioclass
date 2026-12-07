STATUS: PASS
Line: unit english-language-arts-grade-6 05 (trusted final read)

Read cold: s05.md in full against the frame's unit 5 row and check 3 lines, the scope's unit 5 section, word plan and writing allocation, days.csv days 113 to 136, the CCSS text of RL.6.4 to 7 and 9 and L.6.5a to c, and ela-texts.csv g6-u5-01 to 07. Day span, kinds, goals, codes, retrieval days, the discussion days (116, 124, 131, 136), the day 132 performance evidence and the day 134 cold task with both forms all match the layers above. Every U6 allocation adds up to 50 (for example 125: 15+2+3+13+12+5; 127: 5+5+25+3+7+5; 133: 3+5+3+34+5). The day 134 sitting is 4 + 44 + 2 = 50, and the day 132 P1 is 40 + 10. Facts check out: "Windy Nights" (A Child's Garden of Verses, 1885) has 12 lines and includes "crying aloud", and Rossetti's "Who Has Seen the Wind?" (Sing-Song, 1872) has 8 lines and includes "trembling" and "bow down their heads". As found, the plan had three FIRMs: a stale "recorded section remains 5.1" line; the day 134 Owner column filled as "section 5.1" when days.csv puts day 134 in 5.4; and field 5 labeled the N3 scene and a block of carried codes (W.6.3, W.6.5, L.6.1, L.6.3, SL.6.1, RL.6.1, RI.6.1, W.6.6 and others) as "components of this unit's end-of-unit assessment". That contradicts the scope ("The single scene revision is practice, not ... another end assessment") and days.csv, whose assessed days 132 and 134 carry none of those codes. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:7 | FIRM | contradiction with data | "The recorded section remains 5.1" contradicts line 5 and days.csv. | "Section names: ... These match the sections recorded in days.csv." (done) |
| s05.md:159-168 | FIRM | mechanical field wrong against data | Owner reads "section 5.1"; day 134 is section 5.4. | "section 5.4" on all 10 rows (done) |
| s05.md:140, 144 | FIRM | contradicts scope and days.csv | N3 is called a "retained assessment" and the coverage table "components of this unit's end-of-unit assessment" for codes that days 132 and 134 do not carry. | Line 140 now reads "N3 formative record ... practice, not end-of-unit evidence". Line 144 now reads "Records carried beside the sitting ... not components of this unit's end-of-unit assessment, which holds only the codes days.csv lists for 132 and 134" (done) |
| s05.md:31, 152 | SOFT | data reference | Says RI.6.1 reuses the unit 4 day 106 record, but day 106 does not carry RI.6.1. | Name the unit 3 or unit 6 record instead. |
| s05.md:59-70 | SOFT | redundant | Eight extra grade 5 retrievals (e5-quote-accurately, e5-fluency and others) that the scope and days.csv do not place here. They fit inside existing blocks. | Drop the table or label it optional practice. |
| s05.md:77 | SOFT | time | Four minutes covers directions, first reading of about 350 words and collection, which is tight. | Read directions aloud before the timed start. |
| s05.md:293 | SOFT | two asks | E116 asks for a written explanation and a heard reply. | Split off the partner reply. |
| s05.md:304 | SOFT | load | E127 asks for a whole developed scene in a five-minute exit. | Ask for one developed moment. |
| s05.md:162, 206 | SOFT | spelling | British forms (criticises, favours, Literalises, summariser, towards). | Use US spelling at the next edit. |

Counts: 3 FIRM, 6 SOFT.

For the layer above:
- days.csv: remove W.6.9b from the literary-only days 114, 115, 120, 126 and 133, the same logic as Codex 1's removal from day 132. Remove RI.6.1 from day 119 (monologue) and RI.6.10 from days 113, 121, 125 and 129 (literary texts only), or name the nonfiction text each one reads.
- data/plans/ela-texts.csv g6-u5-06: length "16 lines" -> "12 lines" (checked against the 1885 first edition). g6-u5-04 demands: "Neighbours" -> "Neighbors".
For the layers below: none (no u05 section plans exist yet)

Checked:
- Day span 113 to 136, 24 days, sections 5.1 to 5.4, kinds 9/1/12/1/1
- Retrieval days 113, 116, 119, 122, 124 and the sentence-block days against days.csv
- Day 134 items A1 to A8 in both forms against codes and lettered parts; the arithmetic for the item minutes and P1
- The P1 scene, its safety conditions (no touching, no storm effects, observer route) and the frame's sensitivity notes
- Older poem texts, dates, line counts and quoted words; rights by publication date
- Exit codes are subsets of each day's codes; the 64 of 79 count

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s05.md:7, section line now matches days.csv.
2. s05.md:159-168, Owner column now reads section 5.4.
3. s05.md:140 and 144, N3 and carried codes are now relabeled as formative or carried records, outside the end-of-unit assessment.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-6:5": {"docs/courses/english-language-arts-grade-6/s05.md": "2db46bcfd21b97f1"}} -->
