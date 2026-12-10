STATUS: PASS
Line: unit computer-science-grade-1 2

Lead read of Unit 2, Plans in parts (days 7 to 12), read with its rendered facts against the frame row and check table, the scope section and course-level checks, days.csv days 7 to 14 (and 16, 20, 23 for the handoffs), the four owned progression rows with one hop, and the computer science STANDARD, APPROACH, lens and UNIT-PLAN rules. The two contributor reports were opened first. Their unit-plan FIRMs (blank fields, the day 8 tower trace, the day 10 split, the 25-minute response schedule) were fixed in the file and still hold. Their one standing FIRM, the four CSTA statements quoted in rendered field 2, is not in s02.md: scripts/unit_skeleton.py lines 1796 and 1798 insert it into every computer science unit plan's facts view, so it is listed for the layer above. As found, s02.md had one FIRM: the end-of-unit machine item could be answered by matching the two pictures that show examples. Fixed. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:49 | FIRM | Check item gives the key away | Item 4 asked “Circle each machine that used examples” while only the book and fish sequences pictured examples. A child could pass by matching pictures without recognizing pattern use (E1-ALG-ML-02). | All four sequences show a row of earlier uses, then a new result. Ask “Circle each machine that found a pattern in its many examples.” Note that the earlier switch and keypad uses do not change the new result. Done. |
| s02.md:14 | SOFT | Day 11 message | The planted wrong guess is there, but the field 2 line does not say the line days.csv and the frame set: a pattern-finder can guess wrong too, so people check it. The day list carries it. | Add “Say: a pattern-finder can guess wrong too, so people check it.” after “try again (CT7).” |
| s02.md:51 | SOFT | Wording | The F example “because it feels shy too” is hard to read as a computer having feelings. | “Assigning the welcome to a computer because the computer feels kind is F.” |
| s02.md:52 | SOFT | Look-fors | Item 7's two sample answers cover only the ordering card. The teacher may point to the welcome or bell card. | Add one meets sample for the welcome card (“A person can see they feel shy and smile at them.”). |
| s02.md:13 | SOFT | Handoff | “Keep the rug route and a different tower design” does not say who makes the rug route on day 10 (field 8 says it is made at the table with a token). | “The teacher keeps one pair's rug route and one pair's tower for unit 3.” |

Counts: 1 FIRM, 4 SOFT.

For the layer above:
- scripts/unit_skeleton.py:1796 and 1798 (shared computer science facts renderer, not frame, scope, days.csv or a row): field 2 prints each owned id with its full CSTA statement and “Parts, by verb: whole standard.” This breaks UNIT-PLAN rule 15 (computer science), STANDARD.md “Quoting” and frame.md line 44 for every computer science unit plan. Exact change: for computer science, print `- **<id>**` alone (no statement text, no “Parts, by verb” clause); the authored field 2 gives each action in its own words. Check line 2054 (starter assessment rows) for the same insertion.
- The same renderer prints the field 5 line “Time: 30 minutes a day (data/plans/frames.csv); 2 rows below to sample.” twice in Unit 2's facts view. Print it once.

For the layers below: none. (unitplan.py printed no u02 section findings.)

Checked:
- Day span, section 2.1, kinds (understanding 4, fluency 1, application 1), skills and codes per day, observation days 11 and 12, retrieval rows per day (k-follow-steps, k-people-steps, g1-keep-safe, g1-responsible-use, k-sort-attributes, k-people-steps), no readiness check, day 13 as the end-of-unit assessment and day 14 as its respond day, all against frame, scope and days.csv. The day list renders from days.csv.
- Day 13 items against the frame check table and the days.csv minute plan: parts and order as two look-fors, four machines with the two pattern-finders, a new card guess, the activity sort, five spoken groups of six, Unit 1 samples for SE-12 and IM-13, HW-11 carried unscored.
- Traced the day 7 tower, both day 8 runs (brick, remove, cube ends tall and steady; cube, remove, brick ends low and rocks), the star and cloth, the two frog runs, the box packing orders, the flag and line guesses, and all six exits with their keys and error letters.
- Minutes: days 11 and 12, 3 + 7 + 14 + 4 + 2 = 30, with 15 answers at 20 seconds = 5 minutes inside 14 partner minutes; day 13, 3 + 5 + 18 + 4 = 30, five groups at 3 minutes = 15 of 18; day 14, 3 + 8 + 12 + 5 + 2 = 30; 25-minute paths 3 + 5 + 10 + 3 + 4, 3 + 5 + 13 + 4 and 3 + 5 + 9 + 4 + 4, each 25, the fifth group heard in day 14's opening as the scope sets.
- APPROACH fields: own-words actions, limits and out, practices by code, the anchor tower shown day 7, withdrawn and first built alone day 10, six unplugged days counted; build task with look-fors and two samples on paper; lettered errors A to J; no tools, zero devices, supplies and a technical staff line; base mapping and pending third-party check; two dated day 11 sources.
- Sensitivity: class jobs only, pretend paper login, feelings on story people, no computer that thinks or feels, drawn unbranded screens, no food. US spelling, no em dashes, Curio Class in full.
- No web fetches; both day 11 sources were opened by the contributor reads and the facts they support are plain.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Field 5, item 4: all four machine sequences now show earlier uses, the ask is whether the machine found a pattern in its many examples, and the key notes that the switch and keypad results do not depend on earlier uses.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:computer-science-grade-1:2": {"docs/courses/computer-science-grade-1/s02.md": "9187fb6651a13f72"}} -->
