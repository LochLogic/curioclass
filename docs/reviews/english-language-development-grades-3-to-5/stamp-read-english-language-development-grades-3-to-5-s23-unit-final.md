STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 23

Read cold: s23.md in full with its plan_facts view, the frame row (unit 23) and every frame line naming it (models carried, handoff tables, cross-subject rows 394 and 399, year-end check), the scope and sequence unit 23 section, year map and retrieval rows, the 17 days.csv rows (426 to 442), progression rows g5-la-argue and g5-si-argue with one hop to g4-la-argue, g4-si-argue, g6-la-argue and g6-si-argue, the WIDA words for the three codes, and the host texts g5-u3-01 ("Entering a hearing") and g5-u3-02. The unit plan agrees with the layers above on span, kinds (5/3/6/2/1), codes, retrieval day 427, withdrawal days, change of audience, the gym-naming check and the sensitivity controls; the day list matches days.csv word for word. One FIRM was found: the levels 1 and 2 talk cloze drifted from the progression row's named cloze. It was fixed. Verdict after fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s23.md:21 | FIRM | contradicts layer above | The levels 1 and 2 talk cloze reads "Our plan works because ___. For example, ___", but g5-si-argue (data/progressions/eld.csv) names "Our plan is better because ___. For example, ___." ("better" carries the comparison with the other plan). | Changed "Our plan works because" to "Our plan is better because". Done. |
| s23.md:52 | SOFT | item gives a clue | 1b names the leadership detail's rival (the sign color), and the passage itself says "This shows how one athlete can help other people learn to lead", so the weighing part is close to given. | Optional: drop "This shows how..." from the passage, or ask which of two details does more work without naming them. |
| s23.md:67-70 | SOFT | code row | The day 441 talk turns also carry LA.4-5.Argue.Expressive (2a), but the day 441 talk row lists only SI.4-12.Argue. | Optional: add "and 2a" to the day 441 LA.Expressive row. |
| s23.md:29 | SOFT | candidate not placed | Scope's candidate "Bar item 13, argue returns harder: day 427 names what is harder than unit 14" is not tied to day 427 in the plan; Builds on says what is harder but names no day. | Optional: "On day 427 name what is harder than unit 14: ..." |
| s23.md:98 | SOFT | wording | The goal map verb for day 432 is "teach the forms" (a teacher act), not a student goal verb. | Optional: "label and judge". |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none (no section plan files exist for unit 23 yet)

Checked:
- The day list matches the 17 days.csv rows exactly; the counts by kind match the header; codes, retrieval (427, g4-la-argue and g4-si-argue) and end days 440 and 441 match.
- Withdrawal days match days.csv notes 435 and 437 and the scope's "Help withdrawn" (L5-6 writing after 431, talk after 434; L3-4 from 437; L1-2 cloze off before 440).
- Host text quotations ("Our explanation draws two connected points", "These examples show", train-ticket and count paragraphs, "Entering a hearing") are present in g5-u3-01 and g5-u3-02. The 1949 testimony and the count of seven Black players among about 400 were checked against the ECU page (WebFetch, 1 use), which also confirms its CC BY 4.0 license line.
- Items: 1a/1b, 2a/2b and 3a-3d are keyed correctly, with look-fors plus a meets and a not-yet sample at each entry point and error letters tied to the register. Each item is taught before it is assessed (430, 431, 432, 435).
- Time: 427 (3+10+12+5), the usual day (3+5+10+8+4), 436 and 438, check 440 (4+7+17+2; 15 x 67 s = 16:45), 441 (3+25+2) and respond 442 (3+16+8+3) all fit in 30 minutes; marking time is 52 minutes.
- APPROACH fields: host and ELA rows, host-teacher note, error register with reason and remedy, response allocation, tools and setting, bilingual family note with a topic preview and a text swap, sources with the C16 line, and the sensitive-ground steps are all present.
- Late leans: none listed fall in unit 23.
- unitplan.py check: PASS on s23.md.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s23.md field 2, the levels 1 and 2 row: the talk cloze now reads "Our plan is better because ___. For example, ___", matching g5-si-argue.
unitplan.py check: 0 failures on s23.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:23": {"docs/courses/english-language-development-grades-3-to-5/s23.md": "7d428893c5c81ec8"}} -->
