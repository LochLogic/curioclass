STATUS: PASS
Line: section english-language-arts-grade-1 2.7

Read the section plan u02-7.md and every piece in u02-7/ (opener, cards-exits-60-62, talk cards, the day 61 check cards and the rest) against s02.md, days.csv and items.csv for days 60 to 62, and the texts g1-u2-01 and -cr10. Day 60 runs the rehearsal engine, 61 the check and 62 the respond engine, each in order. As found, the day 60 exit and the day 62 oral round (30 x 20 s, ten minutes) left the class with no named work. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-1/u02-7.md:86 | FIRM | one-adult | Day 60 exit: 30 private turns at 12 s, others "prepare quietly" | Replaced "while others prepare quietly." with "while the others draw on the back of their student page what the exit card tells and label it with one word." |
| docs/courses/english-language-arts-grade-1/u02-7.md:120 | FIRM | one-adult | Day 62 exit: "Hear each finished source sentence ... 30 times 20 seconds ... ten minutes" with cards collected and nothing named for the others | Added ", while the others draw on the back of the day page what the source sentence tells and label it with one word." |
| docs/courses/english-language-arts-grade-1/u02-7.md:103 | SOFT | ladder | Day 61 foundations maps tall/small (a as /aw/) and bigger, biggest, slimmer, slimmest whole; U6 says doubling is not taught here, and s02-X62-F dictates biggest | none |
| courses/english-language-arts-grade-1/u02-7/cards-exits-60-62.md:54 | SOFT | key | s02-X62b key accepts "The moon is bright", which does not use the source line the stem asks for | none (data, see below) |

Counts: 2 FIRM, 2 SOFT.

Items whose printed task or key changed: none
Data fixes for the lead: items.csv s02-X62b answer: drop ' or "The moon is bright."' so it reads 'A finished sentence such as "The moon reflects sunlight."' (SOFT; the cards piece line 54 would then follow on the next build).
For the layer above: none
For the layers below: d060 and d062 exits without named work. Fixed in the days report.
Checked / not checked:
- Checked: the section plan in full, every piece in the section folder, the plan `## Day` blocks against the day files word for word, the unit plan s02.md (fields 5 to 8, the U3 exit table, U6 budgets, U8 words), days.csv and items.csv rows for these days, the cited texts, ENGINES.md and LESSON-DAY.md.
- Not checked: docs/reviews/, earlier read reports, git history, built PDFs (no Chrome), the tradition sensitivity reads the unit plan requires.

The read found 2 FIRM. Fixed and re-checked:
1. u02-7.md:86 (and d060:48): named work.
2. u02-7.md:120 (and d062:41): named work.

Checks after fixes: clean. dayshape report --verbose and --plans --verbose name no day 34 to 75; lesson.py check shows 0 FAIL for courses/english-language-arts-grade-1/u02-7/ (NOTE only: d061 "respond part names no group", expected on a check day); my plan-versus-day comparison of every `## Day` block against the day headings matches for all days.

<!-- read-hashes {"section:english-language-arts-grade-1:2.7": {"courses/english-language-arts-grade-1/u02-7/card-m-day61.md": "5247dfa44200d62d", "courses/english-language-arts-grade-1/u02-7/cards-exits-60-62.md": "25d77555e0106734", "courses/english-language-arts-grade-1/u02-7/opener.md": "1e231c6efbaf46cd", "courses/english-language-arts-grade-1/u02-7/score-grid-day61.md": "8a01ed3e44768949", "courses/english-language-arts-grade-1/u02-7/talk-cards-day60.md": "be5c190cd6077f4f", "courses/english-language-arts-grade-1/u02-7/topic-card-day62.md": "75293de60d9afb49", "docs/courses/english-language-arts-grade-1/u02-7.md": "10b9ab117e5821db"}} -->
