STATUS: PASS
Line: unit english-language-arts-kindergarten 04 (trusted final read)

Read docs/courses/english-language-arts-kindergarten/s04.md in full against the frame's unit 4 row, check 2, Maathai sensitivity lines and cross-subject lines, the scope and sequence unit 4 section, the distributed completion records and the text record, the days.csv rows for days 119 to 157, the ela-texts.csv rows and the five written topic manuscripts, and the CCSS codes named. The comparison arc, the author-reason box, the planting opinion, the card process task, the W.K.6 audio closure, the cycle 19 to 25 foundations (mapped words, F1 to F7 decodability, no long-vowel decoding) and the sensitivity controls (no yard, class pot or school grounds, no tree count, Kenya with agency) fit the layers above. The Maathai facts are right: 1977 founding, the 2004 Nobel Peace Prize as the first African woman, her death in 2011, Kenya beside the Indian Ocean. As found it failed on eight FIRMs: a Day list table stale against days.csv, three exits with missing or false stimuli, a clarification key and a T3 task resting on text the named pages do not hold, two cycle checks that cannot fit their minutes, and text-status lines saying the written manuscripts did not exist. All eight are fixed in s04.md only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:296-337 | FIRM | mechanical field against data | The Day list table was stale against days.csv: codes differed on days 123, 124, 129, 131, 134, 135, 137, 147 and 150, and almost every note differed (for example the current "unit 4 manuscripts and measures are on file"). | Rows rebuilt from days.csv with scripts/unit_skeleton.py swap_day_list/build, called for unit 4 only. |
| s04.md:346; 192 | FIRM | exit has no stimulus; key unsupported | E119 asked "What is Nell's opinion?" but no Nell card was given. Goal map 119 said "why a tree was moved", which nothing in A Tree Beside Our Door says. | E119 now gives the invented card "Nell says, I like watering our class plant." with the answer "Nell likes watering the class plant". Goal map 119 now reads "Says why Lina stops by her tree and states a character's opinion from a new card". |
| s04.md:351 | FIRM | exit has no stimulus | The second ask in E124 (a Both ... but ... about how Lina and Ben feel) had no named page and no answer. | Named page 8 of each story and added the answer: "both feel good after a plan changes, but Lina feels warm all over and Ben feels calm". |
| s04.md:356 | FIRM | plan contradicts itself | E131 called page 5 of Wangari and the Tree Planters "read aloud again". The class first hears 03 on day 134, and day 132 says "the class has not heard this book yet". | Now reads "read aloud twice before the class's first whole reading on day 134". |
| s04.md:112 | FIRM | key not supported by the text read | The day 143 clarification task, "Show where it rests", had the key "It rests in the fork", about a nest. Neither discussed page (01b page 1, 03 page 1) has a nest. | Now uses the page 1 map of 03: "Show where it is on the map"; the child clarifies "Kenya?"; the key is "on the east side of Africa, beside the Indian Ocean" (page 1). |
| s04.md:144 | FIRM | task has no stimulus; key unsupported | T3 on day 152 said to "reread the path card" about clearing branches for carts. No such card or text exists in the plan or the unit's texts. | T3 now rereads page 10 of 03 with the purpose "find what many women did", using that page's topic, two details, the working-together connection, and a many-people against a one-woman picture choice, with error letters AC, AD, AE, U and AF. |
| s04.md:172, 177, 181 | FIRM | cannot run in its minutes | F2 (day 129) asks 51 oral responses per child: 26 letter names, 21 consonant sounds, qu and 3 words. At about 1.2 s each plus about 10 s of handoff that is about 70 s per child, 30 x 70 s = 35 min, more than 30. F6 (day 150) needs about 30 s to decode the 16-word reader, plus about 10 s for purpose and pointing, 10 s for pig/pit, 10 s for vowels and words and 10 s of handoff: about 70 s per child, 35 min, more than 30. | Days 129 and 150 join days 123 and 134 at 45 teacher-observation minutes with 15 shared minutes. F2 and F6 now read "45 minutes", which is 90 s per child. |
| s04.md:17, 18, 290, 292, 294, 387, 437 | FIRM | contradicts the scope text record and ela-texts.csv | The plan said the five topic texts, readers and verses were "intended" or "proposed", "not reports of existing books", "Measures await manuscripts", "Text records still to add to ela-texts.csv", "before 03 is written", and "Still to make: manuscripts". All of them are written and catalogued. | Rewrote these lines to say the texts are written (courses/english-language-arts-kindergarten/texts) and recorded (gk-u4-01 to 03, cr1 to cr7, tcw, cs), and that art, printed exit cards and text reads remain. Maathai's 2011 death now cites the movement page used in 03. |
| s04.md:111, 112, 127, 144 | SOFT | codes against days.csv | Day 143 scores RL.K.1, RI.K.1, SL.K.2 and SL.K.3. Day 150 scores RL.K.3, RL.K.7 and RL.K.10. Day 152 scores RI.K.2, RI.K.3, RI.K.7 and RI.K.10. The days.csv codes for those days do not list them, although days.csv's shows column (day 143) and day 157's respond targets (T150 and T152) do. | See "For the layer above". |
| s04.md:143 | SOFT | weak point-reason fit | C5 takes "Wangari Maathai was a leader" as the point and the women's organizing as its reasons, a loose fit for RI.K.8. | Accept "trees can help people" as the point, or strengthen page 10 at its text read. |
| s04.md:355 | SOFT | model confusion | E130 uses page 6's sub-reasons (watch and hear the birds), while the box model on days 129 and 130 holds 02a's stated reasons (shade, bird shelter). | Use page 7 for E130. |
| s04.md:109-112 | SOFT | time | D1 and T1 read two pages twice and hear five children's discussion, asking, answering and clarification in five minutes. | Read both pages to the whole class before the groups. |
| s04.md:32 | SOFT | process order | The watercolor (day 146) comes before revision (days 147 to 149), so children revise a painted card. | Revise before the wash. |
| s04.md:387 | SOFT | commission against text | The U6 commission says 400 to 600 words for 03; the written text is 375. | Update the target. |
| s04.md:350, 371 | SOFT | exit reuse | E123 and E157 both use page 10 of both stories. | Use another page for E157. |
| s04.md:23 | SOFT | word list | "sapling" is listed for 01a but is not in its read-aloud text. | Drop it or use "young tree". |

Counts: 8 FIRM, 8 SOFT.

For the layer above: in data/plans/english-language-arts-kindergarten/days.csv, add "RL.K.1; RI.K.1; SL.K.2; SL.K.3" to day 143 codes, "RL.K.3; RL.K.7; RL.K.10" to day 150 codes, and "RI.K.2; RI.K.3; RI.K.7; RI.K.10" to day 152 codes. The day 143 shows column and the day 157 respond targets already name those items. If the owner prefers not to sample them, drop the T1, T2 and T3 rows from the plan and the items instead.
For the layers below: items.csv s04-T152 items already use page 10 of 03, now matching the plan. Check that items s04-F129 and s04-F150 carry the 45-minute window. Section plans u04-*.md were not opened.

Checked:
- The day span, sections, kinds, goals, codes and notes against days.csv; the Day list was regenerated from it.
- Frame unit 4 row: texts, compare-two, author reasons, the opinion and card task, W.K.6 tool kinds, foundations cycles 19 to 25, and the Maathai sensitivity and no-yard and no-count controls.
- Scope unit 4: windows 126/127, 132, 138, 142/143, 148, 150 to 154, 156; responses 128, 139, 157; cycle-check dates; long-e on 151.
- All five unit 4 manuscripts against every exit, check and key. Maathai facts against the 03 source list.
- F1 to F7 decodability and mapped-word dates. Minutes for every observation window for 30 children; the paint safety line.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:
1. Day list rebuilt from days.csv (unit 4 rows only).
2. E119 Nell card and goal map 119.
3. E124 second stimulus and answer.
4. E131 relabeled as a first hearing of 03.
5. Day 143 clarification moved to the Kenya map.
6. Day 152 T3 rewritten on page 10 of 03.
7. F2 and F6 given 45 minutes.
8. Text-status lines in fields 2, 10 and U6 now record the written manuscripts.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-kindergarten:4": {"docs/courses/english-language-arts-kindergarten/s04.md": "5b839e61c293753f"}} -->
