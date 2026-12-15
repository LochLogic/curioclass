STATUS: PASS
Line: section english-language-arts-grade-1 2.2

Read the section plan u02-2.md and every piece in u02-2/ (opener, cards-exits-39-42, feeling and sense chart, tale 2 map cards and the rest) against s02.md, days.csv and items.csv for days 39 to 42, and the texts g1-u2-02, g1-u2-03, g1-u2-04 and g1-u2-cr6. Engine order, Show lines and reteach moves are present. As found the plan failed: three exits used "while others prepare quietly" for 30 serial private turns (no named work), the day 40 exit asked a whole-poem retell and a reason in 26 seconds a child, and the feeling and sense chart claimed a word, "splash", that the tale does not contain. All are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-1/u02-2.md:74 | FIRM | one-adult | Day 39 exit: 30 private turns at 14 s, others "prepare quietly" | Replaced "while others prepare quietly." with "while the others draw on the back of their student page what the exit card tells and label it with one word." |
| docs/courses/english-language-arts-grade-1/u02-2.md:89 | FIRM | one-adult | Day 40 exit: 30 private turns, others "prepare quietly" | Replaced "while others prepare quietly." with "while the others draw on the back of their student page what the exit card tells and label it with one word." |
| docs/courses/english-language-arts-grade-1/u02-2.md:89 | FIRM | timing | Day 40 exit: retell four stanzas of Sun's Day and say why it is a story in 26 s with the tick; about 38 s is realistic, so 30 x 38 s = 19 min + 2 min to read the poem twice = 21 min, more than 16 | Exit 16 -> 21 min, "30 turns of 38 seconds ... (19 minutes)"; the 5-minute Partners part removed (On your own stays 19, I3 floor 18 met); opener.md:25 and cards-exits-39-42.md:24 changed to 21 min and 38 s |
| docs/courses/english-language-arts-grade-1/u02-2.md:121 | FIRM | one-adult | Day 42 exit: 30 private turns, others "prepare quietly" | Replaced "while others prepare quietly." with "while the others draw on the back of their student page what the exit card tells and label it with one word." |
| courses/english-language-arts-grade-1/u02-2/feeling-sense-chart-day39.md:10 | FIRM | content | Word card "splash" (sense, ear) is said to come from the tale; g1-u2-03 has no "splash" | "splash" -> "called" (page 4: "he called"), still sense, ear |
| courses/english-language-arts-grade-1/u02-2/opener.md:12 | SOFT | other | Calls day 42's text a "short tale"; day 42 rereads the whole Chinese tale | none |
| docs/courses/english-language-arts-grade-1/u02-2.md:117 | SOFT | content | Day 42 Teach rereads pages 4 to 9, which include the exit's page 4 line; the plan says to leave the loom passage, which softens it | none |

Counts: 5 FIRM, 2 SOFT.

Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: d039, d040, d042 exits without named work; d040 exit timing; d040 materials per pair against per-child use. All fixed in the days report.
Checked / not checked:
- Checked: the section plan in full, every piece in the section folder, the plan `## Day` blocks against the day files word for word, the unit plan s02.md (fields 5 to 8, the U3 exit table, U6 budgets, U8 words), days.csv and items.csv rows for these days, the cited texts, ENGINES.md and LESSON-DAY.md.
- Not checked: docs/reviews/, earlier read reports, git history, built PDFs (no Chrome), the tradition sensitivity reads the unit plan requires.

The read found 5 FIRM. Fixed and re-checked:
1. u02-2.md:74, 89, 121 (and d039, d040, d042): named work for waiting children.
2. u02-2.md day 40, d040, opener.md:25, cards-exits-39-42.md:24: exit 21 min at 38 s; Partners removed. Days.csv goal for 40, "Give a complete retelling and explain why this text tells a story.", and the plan line "Say: Retell the whole poem ... Tell why Sun's Day tells a story" are unchanged; the items test the same.
3. feeling-sense-chart-day39.md:10: splash -> called.

Checks after fixes: clean. dayshape report --verbose and --plans --verbose name no day 34 to 75; lesson.py check shows 0 FAIL for courses/english-language-arts-grade-1/u02-2/ (no NOTE lines); my plan-versus-day comparison of every `## Day` block against the day headings matches for all days.

<!-- read-hashes {"section:english-language-arts-grade-1:2.2": {"courses/english-language-arts-grade-1/u02-2/cards-exits-39-42.md": "1c9c386ee5e47667", "courses/english-language-arts-grade-1/u02-2/feeling-sense-chart-day39.md": "7fcc1eb7399e56a0", "courses/english-language-arts-grade-1/u02-2/opener.md": "96eb62fb68c86262", "courses/english-language-arts-grade-1/u02-2/tale2-map-cards-day41.md": "f2b5e66fc3e81a19", "docs/courses/english-language-arts-grade-1/u02-2.md": "355e6c5fc4e51176"}} -->
