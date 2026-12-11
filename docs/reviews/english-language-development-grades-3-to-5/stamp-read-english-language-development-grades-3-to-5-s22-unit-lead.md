STATUS: PASS
Line: unit english-language-development-grades-3-to-5 22

Lead read of Unit 22, *Decimals at work* (days 409 to 425). I read s22.md in full with its generated facts (plan_facts.py) and checked it against the frame's Unit 22 row and the lines that name it, the scope's Unit 22 section, course-level checks and retrieval table, the 17 days.csv rows, the six progression rows (g4, g5 and g6 ma-explain and si-explain), the three WIDA codes, APPROACH.md, UNIT-PLAN.md, the ELD lens and the AGENTS.md read rules. Before reading I went through both earlier contributor reports. Four of the FIRMs they found had already been fixed in s22.md and stay fixed: the sign-tie strips now carry worked quantities, the day 420 and 421 exits revise the student's own sentence, and day 413 now has the SI result and choice-and-effect model. The two FIRMs those reports kept open are both in the generated facts view, not the plan. (1) Field 2 says SI Explain is "owned and assessed in this unit on its unmarked days". (2) The field 4 table lists only g4-ma-explain. I traced both to scripts/unit_skeleton.py. tilde_note() at lines 1705 to 1718 treats a code as owned here whenever this unit's days.csv rows list it, and ignores the ~ carried mark. The written plan gives the right owner (s22.md:19) and both retrievals (s22.md:37 to 42). Under the brief these are generator notes, not FIRMs. With them set aside I found no hard fault in s22.md. Verdict as found: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s22.md:107 | SOFT | Exit passable by pattern | On day 410 a student can earn the mark by putting the slash before "because" without seeing why the step fits. | Use a fresh sentence with the reason first, such as "Because only half was needed, we halved the chalk line." Ask which words give the reason. |
| s22.md:110 | SOFT | Exit purpose implicit | The day 413 key assumes the group wants the stick's original length, but the prompt never says so. | Add "The group wants to know how long the stick was before it broke." before the question. |
| s22.md:17 | SOFT | Wording | The model sentence "We added each track's runs so that both trips count" speaks of a track and trips. The cart record it models names only felt runs and cork runs. | "We added each material's runs so that every run counts in its total." |
| s22.md:109 | SOFT | Exit fit | The day 412 meets sample ("The product counts four equal lengths.") skips the rehearsed "which means" link. | Make the meets sample "Multiply because the four ties are equal, which means the product is the tie for all four bells." |
| s22.md:125-127 | SOFT | Error register sources | All three errors are sourced only as "devised". None names a research or transfer basis (APPROACH field 6 points to California map 5.27). | Add "source to check: California criteria map 5.27" to rows B and C. |
| s22.md:143 | SOFT | Supplies | The day 409 supplies in days.csv put the word cards, frames and cause chain sheet on card stock, reused across the year. Field 8 says "print" and does not mention card stock or reuse. | Add "on card stock, reused across the year" after "word and frame cards". |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none in the frame, scope, days.csv or progression; they agree. Generator note for scripts/unit_skeleton.py: tilde_note() returns "owned and assessed in this unit on its unmarked days" whenever a ~ code appears in the unit's days.csv rows. For a code carried with ~ (owned in another grade), it should give the frame's owner instead: "carried; owned in grade 4 unit 13, practiced on days 413 and 419". The field 4 readiness table should also list every id in the retrieval day's retrieves cell: g4-si-explain, retrieval, day 410 is missing.

For the layers below: none.

Late leans:
- g5-ma-explain -> math:m5-decimal-operations (overlap): (d) stands as written. Days 409 and 410 work fraction problems from math unit 4, taught earlier. Decimal work starts on day 411 (grade 5 day 91), when math unit 7 opens, and s22.md:11 and 30 say so.

Checked:
- The day list matches all 17 days.csv rows cell for cell, by script. Kinds 5/3/6/2/1, the day span, grade 5 days 89 to 105 and weeks 18 to 21 agree with the frame and scope. Section 22.1 owns all three items.
- Codes per day; the two MA ids owned and SI carried (s22.md:19); day 410 retrieval of both g4 ids (scope line 378 and 379); no readiness check; end days 423 and 424, respond day 425; year-end check on days 458 and 459 with respond day 460; grade 6 handoffs.
- Withdrawals agree with days.csv, the scope and the progression: levels 5 and 6 MA frame off after day 414 and SI frame off after day 352; levels 3 and 4 off on day 420; the cloze off for levels 1 and 2 on day 422, with the bank kept. The shorter-year fold of day 416 matches the scope.
- Arithmetic in every case: 315 - 39 = 276, /6 = 46 cm = 0.46 m (key H M K T); 3 x 0.48 - 0.29 = 1.15; (1.85 - 0.35)/5 = 0.30; 0.86, 0.64, 0.22; 4 x 23 = 92; 1/5 of 5/6 = 1/6; 7.2/9 = 0.8; 2.8/7 = 0.4; 12 x 0.14 = 1.68.
- Time: lesson 3+6+10+8+3 = 30. Day 410: 3+10+7+7+3 = 30. Day 423: 4+6+18+2 = 30, with 15 turns x 72 s = 18 min. Day 424: 3+25+2 = 30; the 15 remaining turns (18 min) run inside the 25-minute writing block. Day 425: 3+18+6+3 = 30. Marking: 7.5 + 22.5 min.
- APPROACH unit fields 2 to 10 and the header are all present. The items have look-fors and two samples per level. The accommodations line and the rule for moving to the next entry point are present. Home languages and both decimal separators are welcomed. No personal stories are required. The family note is in English and Spanish. The contexts are school-only, and there is no migration, war or loss text.
- The three WIDA codes exist in wida-2020-words.txt. The course has no DEFAULTS.md, and the plan makes no false claim that defaults are missing.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s22.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:22": {"docs/courses/english-language-development-grades-3-to-5/s22.md": "09f363fda1e4c6a8"}} -->
