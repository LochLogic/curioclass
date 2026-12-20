STATUS: PASS
Line: delta unit:english-language-arts-grade-4:3
RIPPLE: none

What changed in s03.md:
- The overview now reserves chapter 4 paragraph 9 and chapter 5 paragraph 8 of g4-u3-01 in all copies until X110.
- X110 and X110-sources now use those two paragraphs. The new prompt is "two different reasons with a reading detail for each", with keys on collective rights and fair sharing.
- The D115-word item now reads "Explain why even 'a second Heracles' might need a clue...", with a new key. A note marks it as a separate question slip in the question writer's own phrase.
- D115h and G115(e) now ask for excavation instead of transportation.
- D119i and P119 now ask for measurement and replacement instead of substructure and transformation. The P119 word card still reads substructure and transformation.
- The model-answer rows changed to match.

What I checked:
- The two reserved paragraphs, counted by prose paragraph, carry exactly the content the keys cite. Chapter 4 paragraph 9 covers a Nation's collective rights and responsibilities. Chapter 5 paragraph 8 asks whether the people who did the work shared fairly.
- The reserve holds on every earlier page. texts/g4-u3-01.md reading notes, u03-2.md X87, d087 ("Omit paragraph 9 from school and home copies until day 110"), d088 and d089 ("Omit paragraph 8 from all copies until day 110") all keep it, no day from 81 to 109 hands out either paragraph, and d110 with history-110.md releases both for the first time at the exit. That agrees with section 3.2, days 87 to 89, and section 3.7, day 110, both just re-read.
- items.csv s03-X110, X110-sources, A115-word, A115-word-fruitless, A115e and A119i carry the same prompts and keys as the plan, and d115 and d119 embed those items. No leftover text on the 3.8 pages contradicts them: no "Explain Herculean", no transportation or bridge spelling lines.
- Swapping transportation for excavation is sound. Transportation is printed throughout the unit 3 history leaves, so it no longer tests spelling. Measurement and replacement keep the P119 spelling line apart from the word card.
- The cattle episode supports the new D115-word key.
- unitplan.py check: s03.md PASS.

The parent diff is the days.csv cleanup. Its unit 3 rows (81 to 114) agree with the plan's fields and items, as set out in the ss report. Verdict: correct, age-fit and consistent. No FIRM.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-4/s03.md:492-527 (Day list) | SOFT (mechanical) | The generated Day list now trails days.csv: notes differ on 32 rows and day 81 lacks RI.4.2. index.py checks only the kind column. | not fixed: generated table; regenerate with unit_skeleton.py --day-lists |

For the layer above: none

Data fixes for the lead: none for this node. The Day list regeneration is in the ss report.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-grade-4:3": {"docs/courses/english-language-arts-grade-4/s03.md": "5b0812de9cee6e9b"}} -->
