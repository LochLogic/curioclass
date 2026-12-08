STATUS: PASS
Line: unit social-studies-grade-3 06 (trusted final read)

Read cold: docs/courses/social-studies-grade-3/s06.md in full, against the frame (unit 6 row, seams, models, course-level check 3, sensitivity list), the scope and sequence (unit 6 section, course-level checks), days.csv days 123 to 138, progression rows ss3-founding-ideas and ss1-national-symbols, the lens, STANDARD.md section 3, DEFAULTS.md, the AGENTS.md read rules, the named standard codes, and the unit's rows of items.csv and wrongs.csv. Day span, sections, kinds, codes, assessed days, readiness (day 124), retrieval, seams, models, symbols and Barnette controls, sensitivity flags and day 135's minutes all agree with the layers above. As found, the daily exit table disagreed with items.csv and with the plan's own goal map on six days (125, 127, 128, 129, 131, 132), day 132 had no minutes for its exit, and section 10 said no defaults page exists. All are fixed in s06.md. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:80 | FIRM | plan copy vs items, self-contradiction | Day 125 exit is called the "New Worker Exit Case" with a different stem. items.csv s06-E125 and the goal map (line 101) use the Bus Driver Card. | Row rewritten to E125, the Bus Driver Card, with the stem, key and wrong answers (N, Q) from items/wrongs. |
| s06.md:82 | FIRM | plan copy vs items; breaks the plan's own one-question rule (line 76) | Day 127 runs two asks as one prompt. Items split them as E127 and E127b on the Town Leader Card. | Split into E127 and E127b with the item stems and keys (T, O). |
| s06.md:83 | FIRM | self-contradiction, plan copy vs items | The day 128 row says "not an exit" and lists only the origins record. Items E128 and E128b and the goal map (line 104) give an exit on the Kestrel Isle Card. | Added E128 and E128b (decides cases; the courts; K), and kept the origins record as practice scored via R2 and R2b. |
| s06.md:84 | FIRM | plan copy vs items | The day 129 row leaves out s06-E129b. | Added E129b ("lists a right"; E). |
| s06.md:86 | FIRM | self-contradiction, plan copy vs items | The day 131 row shows only the practice sort. Items E131 and E131b and the goal map (line 107) give an exit on the Reza Card. | Added E131 and E131b with keys (D). The sort is kept as practice, scored as R3. |
| s06.md:87 | FIRM | plan copy vs items; breaks the one-question rule | Day 132 runs two asks as one prompt. Items split them as E132 and E132b. | Split into E132 and E132b, with keys L and F. |
| s06.md:91 | FIRM | cannot run in its minutes | Day 132 is 5 + 20 + 8 + 7 = 40 minutes with no time for the E132 and E132b exit (a minute or two by line 76), so it comes to 41 to 42 minutes. | Record cut to five minutes and two minutes added for the exit: 5 + 20 + 8 + 5 + 2 = 40. The "seven independent minutes" became five. |
| s06.md:168 | FIRM | wrong fact | The plan says no defaults page exists, but docs/courses/social-studies-grade-3/DEFAULTS.md exists. | Changed to "No separate subject approach page or tool asks exist; course defaults are in DEFAULTS.md." |
| s06.md:52 | SOFT | time | Q5 to Q5e give five written answers (claim, two details, reasoning, comparison) seven minutes, about 1.4 minutes each for grade 3 writers. This is tight but possible. | Consider moving a minute from Q2 to Q5. |
| s06.md:174-175 | SOFT | missing check | The check-set table reads California and New York only. The frame and STANDARD.md section 3 also name Tennessee. | Read Tennessee's grade 3 standards and add a row. |
| s06.md:88 | SOFT | exit strength | E133 (X or Y), E130, E131 and E132b are two-choice or yes/no, so a guess passes half the time. Each is paired with a produce ask, which limits the risk. | None needed. |
| s06.md:36 | SOFT | wording | The RD1b key says "as the words on the coin say". Real coins carry "Liberty" but not "strength". This only works if the fresh card supplies the words. | Say "as the card's caption says". |
| s06.md:93 | SOFT | time (from days.csv) | Day 134's teacher written check of about 30 timelines in five minutes is about ten seconds each. That is workable only as a coded mark. | Name a three-mark code (order, spacing, overlap). |
| s06.md:49-50 | SOFT | data alignment | Day 135 scores D1.1 (R1) and D2.His.1 (R4, R4b) from records. days.csv "shows" links these, but its codes column for day 135 does not list either code. | See For the layer above. |

Counts: 8 FIRM, 6 SOFT.

For the layer above: days.csv day 135 `codes` could add D1.1.3-5 and D2.His.1.3-5, since the `shows` column scores s06-R1, s06-R4 and s06-R4b there. This is optional: the plan states plainly that these are scored from records.
For the layers below: items.csv s06-RD1b answer "as the words on the coin say": the drawn card must carry those words, or reword it as the caption. The new day 128, 131 and 132 exit rows in s06.md now mirror items.csv. Section plans u06-1 to u06-4 were not opened; they pass unitplan.py check.

Checked:
- Day span 125 to 136, sections 6.1 to 6.4 and their days, and kind counts (7 understanding, 1 fluency, 2 application, 1 check, 1 respond) match days.csv.
- Codes per day and the day 135 assessed codes match days.csv. MA.3.T6.3, MA.3.T6.4, D2.Civ.8, D2.Civ.5, D2.His.1, D1.1, D3.4 and D4.1 were checked against the standards files.
- Readiness on day 124's last ten minutes (ss1-national-symbols, the progression's `assumes`) and the reteach on 126 match the frame, scope and progression handoff kind. The hand-on to grade 4 and 5 is consistent.
- The day 135 minutes match check_min (1 + 35 + 2 + 2), and the item minutes sum to 35. Day 134 (40) and day 136 (40) fit. Day 132 now fits.
- Every exit, check and record item copy was compared with items.csv and wrongs.csv. Each is now one ask per item id, taught before it is assessed (civic virtue on 127 and 130, petition read from the crop, voting on 130).
- The inquiry arc: the compelling question is the frame's. Supporting questions are co-written. The closing hears another supported answer. Promise versus practice carries more than one account (Declaration, petition, New Jersey, Oneida).
- Facts: Declaration grievance and alter-or-abolish passage; Constitution 1787 and Bill of Rights 1791; New Jersey property and residence voting until 1807; Freeman 1781; the January 1777 petition by Prince Hall and seven others; 1777 flag resolution; anthem 1814; Barnette 1943; Massachusetts 1780 Articles V and IX; Colorado 1876. The Oneida page's 1777 message from Congress was confirmed on the page (block quote citing the Journals of the Continental Congress, Dec. 1777).
- Safety: no reenactments, exclusion games or required patriotic acts. No personal status questions. Cases about people are "invented for practice", never student roles. Native nations are in the present tense. The family note fits.
- Style: US spelling, no em dashes, "Curio Class" in full, no product names in the lines edited.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:
1. s06.md:80, day 125 exit row now matches s06-E125 (Bus Driver Card).
2. s06.md:82, day 127 split into E127 and E127b (Town Leader Card).
3. s06.md:83, day 128 row now gives E128 and E128b (Kestrel Isle Card) beside the origins practice record.
4. s06.md:84, day 129 row adds E129b.
5. s06.md:86, day 131 row adds E131 and E131b (Reza Card) beside the practice sort.
6. s06.md:87, day 132 split into E132 and E132b.
7. s06.md:91, day 132 minutes are now 5 + 20 + 8 + 5 + 2 = 40, with the record at five minutes.
8. s06.md:168, the defaults sentence is corrected.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-3:6": {"docs/courses/social-studies-grade-3/s06.md": "f3c8aaaaee0cbde3"}} -->
