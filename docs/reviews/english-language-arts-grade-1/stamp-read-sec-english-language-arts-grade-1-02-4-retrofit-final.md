STATUS: PASS
Line: section english-language-arts-grade-1 2.4

Read the section plan u02-4.md and every piece in u02-4/ (opener, cold passages for 47 and 48, card T, lesson cards, cards-exit-49, retry cards) against s02.md, days.csv and items.csv for days 47 to 49 (s02-A6v2 to s02-A14, s02-X49v2), and the texts g1-u2-04 and g1-u2-cr7. Day 49 runs the respond engine correctly (sort, at most four groups, a parallel case, exit). As found, both check days ran long serial parts with no work named for the waiting class: on day 47 the waiting children were told to "reread quietly" a cold story they cannot decode, and on day 48 two private rounds (15 and 20 minutes) named nothing. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-1/u02-4.md:65 | FIRM | one-adult | Day 47: six groups of five at one minute a child (30 min); the waiting children "reread quietly" the cold story, which grade 1 children cannot read alone | "Waiting children reread quietly." -> "Waiting children finish their drawing, then reread Dad's Plan quietly." |
| docs/courses/english-language-arts-grade-1/u02-4.md:79 | FIRM | one-adult | Day 48 feeling and touch: 30 private turns at 30 s (15 min), nothing named for the others | Added ", while the others draw the story." |
| docs/courses/english-language-arts-grade-1/u02-4.md:80 | FIRM | one-adult | Day 48 story and facts: 30 private turns at 40 s (20 min), nothing named for the others | Added ", while the others reread Dad's Plan quietly." |

Counts: 3 FIRM, 0 SOFT.

Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: d047 and d048 serial parts without named work; d048 has no per-child copy of On the Blanket for the face and hand stickers. All fixed in the days report.
Checked / not checked:
- Checked: the section plan in full, every piece in the section folder, the plan `## Day` blocks against the day files word for word, the unit plan s02.md (fields 5 to 8, the U3 exit table, U6 budgets, U8 words), days.csv and items.csv rows for these days, the cited texts, ENGINES.md and LESSON-DAY.md.
- Not checked: docs/reviews/, earlier read reports, git history, built PDFs (no Chrome), the tradition sensitivity reads the unit plan requires.

The read found 3 FIRM. Fixed and re-checked:
1. u02-4.md:65 (and d047:27): named work.
2. u02-4.md:79, 80 (and d048:27, 31): named work.

Checks after fixes: clean. dayshape report --verbose and --plans --verbose name no day 34 to 75; lesson.py check shows 0 FAIL for courses/english-language-arts-grade-1/u02-4/ (NOTEs only: d047 and d048 "respond part names no group", expected on check days; day 49 names the groups); my plan-versus-day comparison of every `## Day` block against the day headings matches for all days.

<!-- read-hashes {"section:english-language-arts-grade-1:2.4": {"courses/english-language-arts-grade-1/u02-4/card-t-cloud-lantern.md": "25847aa6ac17f789", "courses/english-language-arts-grade-1/u02-4/cards-exit-49.md": "a5667139f0371ddc", "courses/english-language-arts-grade-1/u02-4/cold-passage-day47.md": "42d511e5a9bba8db", "courses/english-language-arts-grade-1/u02-4/cold-passages-day48.md": "5e38932202f582f8", "courses/english-language-arts-grade-1/u02-4/opener.md": "4e89647c854d5bfc", "docs/courses/english-language-arts-grade-1/u02-4.md": "28fd036f3fafb3ec"}} -->
