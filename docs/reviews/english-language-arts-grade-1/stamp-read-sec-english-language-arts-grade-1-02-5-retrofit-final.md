STATUS: PASS
Line: section english-language-arts-grade-1 2.5

Read the section plan u02-5.md and every piece in u02-5/ (opener, cards-exits-50-55, picture log day 50, sequence cards day 51, because and so cards, notes sheet and the rest) against s02.md, days.csv and items.csv for days 50 to 55, and the texts g1-u2-01, -cr8 and -cr9. The text and writing engines and day 55's rehearsal engine run in order with real Show moves. As found, five exits used "prepare quietly" for 30 serial turns, day 53's exit could not scribe two sentences a child in 18 seconds, and the picture log piece had the class draw the sun from a window, which contradicts the supplied records the unit plan requires. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-1/u02-5.md:76 | FIRM | one-adult | Day 50 exit: 30 private turns, others "prepare quietly" | Replaced "while others prepare quietly." with "while the others draw on the back of their student page what the exit card tells and label it with one word." |
| docs/courses/english-language-arts-grade-1/u02-5.md:92 | FIRM | one-adult | Day 51 exit: same pattern | Replaced "while others prepare quietly." with "while the others draw on the back of their student page what the exit card tells and label it with one word." |
| docs/courses/english-language-arts-grade-1/u02-5.md:108 | FIRM | one-adult | Day 52 exit: same pattern | Replaced "while others prepare quietly." with "while the others draw on the back of their student page what the exit card tells and label it with one word." |
| docs/courses/english-language-arts-grade-1/u02-5.md:124 | FIRM | one-adult | Day 53 exit: same pattern | Replaced "while others prepare quietly." with "while the others draw on the back of their student page what the exit card tells and label it with one word." |
| docs/courses/english-language-arts-grade-1/u02-5.md:124 | FIRM | timing | Day 53 exit scribes two sentences a child verbatim in 18 s; about 28 s is realistic, so 30 x 28 s = 14 min + 1 min reading = 15, more than 12 | Exit 12 -> 15 min at 28 s (14 minutes); Partners 8 -> 5 min (plan:123, d053); opener.md:27 and cards-exits-50-55.md:44 changed to 15 min and 28 s |
| docs/courses/english-language-arts-grade-1/u02-5.md:161 | FIRM | one-adult | Day 55 exit: same pattern | Replaced "while others prepare quietly." with "while the others draw on the back of their student page what the exit card tells and label it with one word." |
| courses/english-language-arts-grade-1/u02-5/picture-log-day50.md:10 | FIRM | safety | "The class draws what they see from a window, never looking at the sun": finding the sun's place invites looking, and days.csv and s02 say class picture records replace observation | -> "Each box holds a supplied dated picture; the class copies the sun's place from the picture, never looking at the sun, and writes a one-word label." |

Counts: 7 FIRM, 0 SOFT.

Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: Exits on d050 to d053 and d055 without named work; d053 timing; d051 sequence cards only per class; d054 because and so cards per pair against per-child use. All fixed in the days report.
Checked / not checked:
- Checked: the section plan in full, every piece in the section folder, the plan `## Day` blocks against the day files word for word, the unit plan s02.md (fields 5 to 8, the U3 exit table, U6 budgets, U8 words), days.csv and items.csv rows for these days, the cited texts, ENGINES.md and LESSON-DAY.md.
- Not checked: docs/reviews/, earlier read reports, git history, built PDFs (no Chrome), the tradition sensitivity reads the unit plan requires.

The read found 7 FIRM. Fixed and re-checked:
1. u02-5.md:76, 92, 108, 124, 161 (and the five days): named work.
2. u02-5.md:123-124, d053, opener.md:27, cards-exits-50-55.md:44: exit 15 min at 28 s, Partners 5. Days.csv goal for 53, "Build a two-source answer about the sun's pattern in complete sentences, then record the cycle sample for wh words.", and s02-X53 are unchanged.
3. picture-log-day50.md:10: supplied dated pictures.

Checks after fixes: clean. dayshape report --verbose and --plans --verbose name no day 34 to 75; lesson.py check shows 0 FAIL for courses/english-language-arts-grade-1/u02-5/ (no NOTE lines); my plan-versus-day comparison of every `## Day` block against the day headings matches for all days.

<!-- read-hashes {"section:english-language-arts-grade-1:2.5": {"courses/english-language-arts-grade-1/u02-5/because-so-cards-day54.md": "ed0987f339a9304a", "courses/english-language-arts-grade-1/u02-5/cards-exits-50-55.md": "bf0cec241a56ef0f", "courses/english-language-arts-grade-1/u02-5/notebook-page-day50.md": "c2945e9240fd9743", "courses/english-language-arts-grade-1/u02-5/opener.md": "69adcdf5a52c37ce", "courses/english-language-arts-grade-1/u02-5/picture-log-day50.md": "2bb2dee10c1acadf", "courses/english-language-arts-grade-1/u02-5/sequence-cards-day51.md": "62dd4edc37c45ee4", "courses/english-language-arts-grade-1/u02-5/topic-card-day53.md": "203ae1f0a9939aeb", "courses/english-language-arts-grade-1/u02-5/topic-card-day54.md": "a7e2d2193cbfdb8a", "courses/english-language-arts-grade-1/u02-5/two-columns-notes-day52.md": "8b51ac7ababd4e75", "docs/courses/english-language-arts-grade-1/u02-5.md": "1c8707a592c09224"}} -->
