STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-grade-6:87, day:english-language-arts-grade-6:88, day:english-language-arts-grade-6:89, day:english-language-arts-grade-6:90, day:english-language-arts-grade-6:91, day:english-language-arts-grade-6:92, section:english-language-arts-grade-6:4.1

The section holds. Every day adds to 50 minutes, the keys fit the texts, and nothing copyable from the page earns a ticket under its key. All 45 earlier edits are in, each once, with no old wording left. Four small points remain. None blocks. Eight edits for them are in u4-4.1-r2-fixes.jsonl; each old text occurs once.

| Where | Severity | What is wrong | Old | New |
|---|---|---|---|---|
| d091.md and d092.md Tomorrow; handbacks.csv rows for 91 and 92 | SOFT 1 | X91a and X92b ask for the student's own words and the key steps require them. Their dot rules never mention copying, as those for 88, 90 and 92 box 1 now do. "A small set of sound signs can therefore write many words," copied, fails the key and passes the dot rule. | "...no problem is named (error B)."; "...with nothing it adds (error B)." | add "or that its sentences are copied" |
| d089.md Warm-up; d090.md Warm-up | SOFT 2 | The day 88 ticket has three sentences and box 2 needs the third; the page says "both sentences." Away on 89: they read only the opening (197 of 779 words) and are told to fill map row 1, but nobody tells them to finish the chapter. | "Both sentences they need are printed on it."; "Row 1 of the map can wait for reading time." | "The three sentences..."; "In reading time they finish chapter 1, about four minutes, and fill in row 1 of the map." |
| d092.md Before class | SOFT 3 | Dictionaries are put away at the end of day 91. Day 92 lists them, but nobody sets them out, and the new step has no spare time for passing out 15. | "Put the marked day 91 ticket and today's page on each desk." | "..., and a dictionary with each pair." |
| d089.md Side 2, chapter map | SOFT 4 | Printed, the row-number column is about 2 inches wide and "What it asks" and "Its best example" about 1 inch each. That is tight for a sentence on a map used on five days. | table with an empty first column | the same four boxes, with the row number inside the first. Test print: still two sides, all four boxes wider. |

Counts: FIRM 0, SOFT 4.

**The five things asked**
1. The lion. Text, board line ("fourth in one name, second in the other"), Q88b key and Watch for agree. The two new sentences make sense where they stand: the paragraph warns that the signs won't match the English spelling, and the *y* and *s* ending shows it. The *s* is used again for Ramesses. The Watch-for question ("What sound does the page say *Ptolemy* ends with there?") has its answer in the text, *s*. No other unit 4 plan, text or item still says third.
2. Tickets.
   - 88 box 2: stem, key, dot rule and Kim pair agree. The handback row is only shorter.
   - 90 box 2: stem, key, dot rule, *preheat* pair and handback agree.
   - 92 box 1: stem, key, dot rule and handback agree. Its repair pair belongs to day 93, not yet written. 92 box 2: SOFT 1.
   - Room: each ticket with its passage prints on one letter page, not half a page (91 on two sides). The longer stems wrap to two lines on 88, 90 and 92. Boxes stay full width and about 1.4 inches deep. Ticket 90 is the fullest, at about nine tenths of the page.
3. Students away.
   - Away on 88. Day 89: ticket, minutes 0 to 5, then the page. Day 90 reading time, 15: 1,047 words at 150 is 7, three places 4, so 11, with 4 spare. Day 91 reading time, 15: writing 12, whisper and mend 2, so 14. Read that evening, 5 + 1 minutes. Back on 92 with the rest. It runs. They miss two choice-book times, and the terms introduce, illustrate and elaborate, which the box of words offers but does not require by name.
   - Away on 89. Day 90: opening 197 words, 1½, ticket 5, so 6½. That runs 1½ minutes into Teach, as the page says, and they miss some of the read-aloud. Then both pages. Reading time: 582 words, 4, and row 1, 5. It runs once SOFT 2 is in.
4. Day 92 Teach, last 3 minutes: paragraph of 55 words 25 seconds, find *syllable* 50, copy and check 35, two definitions 20, four words 20, answer and fingers 25. That is 175 of 180 seconds. It fits only with dictionaries already open to hand (SOFT 3).
5. Printed. I built the pages and tickets with the site's own page functions, printed them with Chrome outside the repo, and looked at them. (printday.py only checks item placement; it reports nothing for these days.) All six student pages are two sides, nothing is cut off, and every written question has lines. Questions with no lines (Q88a, Q89c, Q92b) are answered by a show. Teacher pages are 4 or 5 sides.

**For the lead, not a fault of these pages**
- The build also makes an automatic half-page slip for each day (d087-exit to d092-exit) because the header says `exit: half`. Those slips carry no passage and print raw asterisks (\*postscript\*). A teacher needs exit-87 to exit-92. I did not check whether other units do the same.
- items.csv codes X90b L.6.6 and the ticket prints L.6.4b. The plan and s04 list both.

**Minutes.** 87: 5+9+8+18+5+5. 88: 5+5+12+5+18+5. 89: 5+6+12+17+5+5. 90: 5+12+5+8+15+5. 91: 5+12+5+8+15+5. 92: 5+7+10+18+5+5. Each 50. Words recounted: 874, 1,047 (I get 1,048), 779, 808, 821, 863 to 869 by how headings count. Marking: 5, 15, 15, 15, 5, 5.

| Question | Taught | Where I looked for its answer |
|---|---|---|
| X87a, X87b | 87, Young model, Q87e | board, model, Side 2, day 88 Warm-up: clear |
| X88a, X88b | 88, cat sentences, three places | Dee and Kim pairs, word box: clear |
| X89a, X89b | 89, glove lines, Q89e; Q89d | Kim and bicycle pairs, map: clear |
| X90a, X90b | 89 and 90 map rows; Q90b | bicycle and kite pairs, board parts: clear |
| X91a, X91b | map rows; Q91a, Q91b | kite and bread pairs, first screen entry: clear |
| X92a, X92b | 88 illustrate; Q92e, Q92f | bread pair: clear. Chapter 4 reuses letters in new words, a new case and read earlier: small point, no edit |

Checked: every file in u04-1, the section plan, the s04.md ticket rows and lines on 4.1, day 93 in u04-2.md, both texts whole, every quotation used in the keys, rows in days, items, wrongs, handbacks, materials (no rows for these days), hard-to-see, ledger and errors, the earlier report and fixes, kit21 check (0 failures).
Not checked: the lion's place against the engraving itself (it agrees with what I know of the name; the earlier reader enlarged the plate); web sources; large-print versions; frame.md in full; the day 86 page beyond its ticket.

<!-- read-hashes {"day:english-language-arts-grade-6:87": {"courses/english-language-arts-grade-6/u04-1/d087.md": "312db9f3f4f944f1"}, "day:english-language-arts-grade-6:88": {"courses/english-language-arts-grade-6/u04-1/d088.md": "6747865a49cd5477"}, "day:english-language-arts-grade-6:89": {"courses/english-language-arts-grade-6/u04-1/d089.md": "f112ef731684adcb"}, "day:english-language-arts-grade-6:90": {"courses/english-language-arts-grade-6/u04-1/d090.md": "21f7b22a99ba47a5"}, "day:english-language-arts-grade-6:91": {"courses/english-language-arts-grade-6/u04-1/d091.md": "c7b721ed5cae391d"}, "day:english-language-arts-grade-6:92": {"courses/english-language-arts-grade-6/u04-1/d092.md": "efb0e8ce8c5d1f1a"}, "section:english-language-arts-grade-6:4.1": {"courses/english-language-arts-grade-6/u04-1/exit-87.md": "6ebd38ccb0e2798a", "courses/english-language-arts-grade-6/u04-1/exit-88.md": "611d1a368eb9b413", "courses/english-language-arts-grade-6/u04-1/exit-89.md": "2af7e4d559a2fbfd", "courses/english-language-arts-grade-6/u04-1/exit-90.md": "c2e14abcd8ac7aef", "courses/english-language-arts-grade-6/u04-1/exit-91.md": "5190a5de484d0416", "courses/english-language-arts-grade-6/u04-1/exit-92.md": "a31a4e08ec9873ba", "courses/english-language-arts-grade-6/u04-1/opener.md": "8eba07e6b0a97e42", "courses/english-language-arts-grade-6/u04-1/screen-91-class.md": "9159b4e979a58460", "courses/english-language-arts-grade-6/u04-1/screen-91-exit.md": "3d0af3abf510001c", "docs/courses/english-language-arts-grade-6/u04-1.md": "00fc133cd77136fd"}} -->
