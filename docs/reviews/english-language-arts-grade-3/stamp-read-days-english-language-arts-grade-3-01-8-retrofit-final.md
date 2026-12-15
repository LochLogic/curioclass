STATUS: FAIL
Line: days english-language-arts-grade-3 35-39

Days 35 to 38 are checks, day 39 respond; each totals 90 and matches the plan budgets. Arithmetic: d035 recording turn 15 + 80 + 25 + 25 + 25 + 10 s = 3 minutes, 6 turns = 18; d036 group window 5 x 70 s + 70 s = 7 minutes, 6 groups = 42; d039 13 + 2 = 15 and 17 + 1 = 18. Days 35, 37, 38, 39 pass. Day 36 stays FAIL: the printed item s01-A43 asks what the presentation shows "about paper" and keys a paper-waste talk, but the script is about covers facing out.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/english-language-arts-grade-3/u01-8/d036.md:6 | FIRM | content | Materials "(paper waste ...)". | "(covers facing out ...)". (done) |
| courses/english-language-arts-grade-3/u01-8/d036.md:31 | FIRM | data | s01-A43 stem and key about paper; text and s01.md row are covers facing out. | Marking note from s01.md added; stem unfixable here; FAIL. |
| courses/english-language-arts-grade-3/u01-8/d039.md:18 | SOFT | consistency | "two groups of 15" vs turns of 13 and 17. | Turn lists 1 to 13 and 14 to 30. (done) |
| courses/english-language-arts-grade-3/u01-8/d035.md to d038.md | SOFT | load | At home 50 minutes, above 30 to 40. | Cut one 10-minute row. |
| courses/english-language-arts-grade-3/u01-8/d039.md | SOFT | exit | X39c reads the Bangladesh section, modeled day 18 and used day 20. | Layer above: an unread passage. |

Counts: FIRM 2 (1 fixed, 1 data), SOFT 3. Day 35: 0, 1. Day 36: 2, 1. Day 37: 0, 1 (shared). Day 38: 0, 1 (shared). Day 39: 0, 2.

Retrofit verdict per day:
- Day 35, check: same.
- Day 36, check: same; blocked by A43.
- Day 37, check: same.
- Day 38, check: same.
- Day 39, respond: better; repair by earliest need with a fresh card.

Items whose printed task or key changed: none printed changed.

Data fixes for the lead:
- s01-A43 stem: "Using the words, the picture and the graph, tell what the presentation shows about borrowing books." key: "Covers facing out help readers find and borrow books; the spoken detail and the pictured shelf support it, and the bars rise from four to eight books borrowed."
- s01-X39c: 42 words end mid-sentence ("keeps rain"); make it 44 words.

For the layer above: X39c is an unaided read on a worked passage (DEFAULTS want unread).

Checked / not checked: every part, minute, item, quote and Show against the texts, engine and plan. Not checked: Chrome sides.

The read found 2 FIRM. Fixed and re-checked:
1. d036 materials.
Not fixed: 2. s01-A43 (data).

Checks after fixes: `python3 -X utf8 scripts/dayshape.py report --course english-language-arts-grade-3 --verbose` and `--plans --verbose` name no unit 1 day or plan. `python3 -X utf8 scripts/lesson.py check` gives 0 failure(s) for every page under u01-8/; NOTEs only (respond groups not named for some end-item errors). Parts re-added to 90 minutes per day; Unit 60 and Skills 30 on teaching days.

<!-- read-hashes {"day:english-language-arts-grade-3:35": {"courses/english-language-arts-grade-3/u01-8/d035.md": "6bffc0edef1e7c01"}, "day:english-language-arts-grade-3:36": {"courses/english-language-arts-grade-3/u01-8/d036.md": "6024ce2b8d83ff62"}, "day:english-language-arts-grade-3:37": {"courses/english-language-arts-grade-3/u01-8/d037.md": "97fa42277cbcc7b2"}, "day:english-language-arts-grade-3:38": {"courses/english-language-arts-grade-3/u01-8/d038.md": "9119abc4d8616d5c"}, "day:english-language-arts-grade-3:39": {"courses/english-language-arts-grade-3/u01-8/d039.md": "50da5dafa3a0c2e9"}} -->
