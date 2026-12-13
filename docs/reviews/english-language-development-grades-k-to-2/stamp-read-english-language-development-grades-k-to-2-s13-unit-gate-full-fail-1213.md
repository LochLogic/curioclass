STATUS: FAIL
Line: unit english-language-development-grades-k-to-2 13

Filed against the text before the fix below (one FIRM: item 1 clue word "beside" untaught). The fix is filed as a separate fix pass and re-checked.

Cold full read of docs/courses/english-language-development-grades-k-to-2/s13.md (Unit 13, Shapes and charts, days 299 to 320, one section 13.1) with its plan_facts output. I judged it against the frame's unit 13 row and the lines that name the unit, including the new end-of-unit check-time rule (frame "How a check runs in 30 minutes", Lemay 2026-12-13). I also checked the scope-and-sequence unit 13 section and the "How every unit runs" line, the days.csv rows 296 to 322, progression rows g1-ma-inform, k-ma-inform, g1-si-argue, g2-ma-explain and g2-ma-argue, DEFAULTS.md, the APPROACH unit-field list and the three WIDA glosses. As found, the plan agrees with the layers above. The day list matches days.csv word for word (all 22 rows checked by script). Kinds count 5/6/8/2/1. The talk schedule follows the new rule: about ten students on 317 while the others rehearse, about ten on 318 and about ten on 319, each visit up to 1:50. The plan correctly says no small-group heard part is needed, because the talk task is an unseen chart and not the heard clue. Every day's minutes add to 30. Withdrawal days match days.csv and the progression for each entry point. All item keys and sample answers are arithmetically right. The one hard fault: the key of item 1 depended on "beside", a positional word this unit never teaches and no grade 1 row names. g1-si-inform (unit 7) teaches "next to". I fixed it. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:61 (item 1), s13.md:119 (error A) | FIRM | item assessed before taught | Item 1 can only be told apart by "My big shape is beside a triangle" (the pentagons in pairs 1 and 3 differ only by their neighbor). "beside" is not taught in unit 13 and is not a word of any grade 1 row. A level 1 and 2 child who misses it fails on an untaught word, not on the attribute language the item measures. | Clue changed to "My big shape is next to a triangle." ("next to" is a g1-si-inform word, taught in unit 7 this year). Error A's reason changed to what "next to" describes. Done. |
| s13.md:62 | SOFT | stem gives part of the answer | The item 2 prompt names both groups and the direction ("how many more votes kites got than drums"), so the 3 and 4 look-for "name both groups in the label" can be met by copying the prompt. | Optional: "Add a label that tells how many more votes the top row got than the middle row." |
| s13.md:63 | SOFT | one ask | Item 3 has a second sentence ("Describe those designs by their sides") on top of the report of the two extremes. It reads as one telling, but DEFAULTS asks for one ask a stem. | Optional: fold it into one sentence ("Tell ... which design, by its sides, got the most and the least"). |
| s13.md:54-55 | SOFT | codes per day | The day-317 talk card assesses ~WIDA.ELD-SI.K-3.Argue (item 4), but the codes of day 317 in days.csv are only the MA Inform pair. This follows from the frame rule (the next day's talk task heard on 317), so it is not a contradiction. | None in the plan; see "For the layer above" (optional). |
| s13.md:104 (308), s13.md:85 (319, levels 5 and 6) | SOFT | weak evidence model | Model answers pick the least-voted option "because two chose it". The chart fact is accurate, so they meet the plan's own look-for, but these are thin as chart-backed choices. | Optional: sample answers that use the chart fact as a reason (for example "Blue got five, so more children would like it"). |
| s13.md:109 (313) | SOFT | ambiguous exit | "Use the kept self-check on a fresh description" does not say who makes the description that the child then judges ("your use of 'least'"). | Optional: "Describe a fresh tower chart (9, 5 and 2 blocks), then use the kept self-check: tell what your 'least' did or what to fix." |
| s13.md:95-113 | SOFT | goal-verb column | Some goal verbs are odd: "has" (305), "answering" (308), "asks" (316). | Optional: "report", "answer", "ask". |
| s13.md:3 vs day list | SOFT | wording | The header says "school days 139 to 160" (year days), but the day list's School day column shows 299 to 320 (band days, per the scope rule school_day = band day). Both are true, but a reader may stumble. | Optional: "year days 139 to 160". |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none required. Optional: the codes of days.csv day 317 (and the same pattern course-wide) could add the check's talk-task codes (here ~WIDA.ELD-SI.K-3.Argue), since the frame now has the next check's talk task heard on that day.
For the layers below: item 1's clue in items.csv and the 13.1 section material, wherever written, should read "next to a triangle", not "beside". unitplan.py reports no u13-1.md failures.

Late leans: none fall in this unit (g1-ma-inform has no late or overlap lean listed).

Checked:
- Day list against days.csv for all 22 rows (day, school day, kind, goal, codes, note), by script: exact.
- Kind counts, day span, weeks, the one section and its days, assessed days 318 and 319, respond day 320, retrieval 300 (k-ma-inform, last used day 160) and 307 (g1-si-argue). No readiness check, which agrees with the scope.
- The new check-time rule: 10 on 317 / 10 on 318 / 10 on 319, each up to about two minutes. No small-group heard part is needed (the talk task is not about the heard text). Each student is heard once.
- Minutes: typical day 5+10+10+5; day 300 10+5+10+5; day 317 3+20+5+2; day 318 5+2+20+3; day 319 2+20+6+2; day 320 3+20+5+2, all 30. Visit 10+30+30+30+10 = 110 s, and 10 visits = 18:20, inside 20 min. Marking 30 × 30 s = 15 min.
- Withdrawal: levels 5 and 6 drop the Inform frame from 304 (first MA Inform Application 303) and the choice frame after 311. Levels 3 and 4 are last framed on 314. Levels 1 and 2 lose the cloze before the check and keep the bank. This matches days.csv 309 and 314, the scope and the progression.
- Items 1 to 4 on every card: keys, counts within 20, distractor logic, error letters A to D with reasons. Look-fors and a shown/not-yet sample per entry point for items 2 to 4 on all three days.
- All 19 goal-map exits (299 to 317): keys right, new cases.
- Handoffs: 341 (unit 15) and 405 (unit 18) retrieve g1-ma-inform. Hands_on g2-ma-explain and g2-ma-argue. Year-end check 296 to 298 before the unit.
- Host math units 7, 8 and 1 with their days, matching the frame. Curio Class host pages (frame, Base text). The Language Dive credit.
- Safety: home languages welcomed, personal stories not required, fictional votes, language versus learning need, accommodations.
- APPROACH fields 2 to 10 are all present. Family note in English and Spanish. C16 line. No em dashes, no UK spellings, no product names.
- unitplan.py check: PASS on s13.md before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s13.md:61, item 1 clue: "beside a triangle" changed to "next to a triangle". s13.md:119, error A reason: "beside" changed to "next to".
unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.


<!-- read-hashes {"unit:english-language-development-grades-k-to-2:13": {"docs/courses/english-language-development-grades-k-to-2/s13.md": "1772cf5b17816811"}} -->
