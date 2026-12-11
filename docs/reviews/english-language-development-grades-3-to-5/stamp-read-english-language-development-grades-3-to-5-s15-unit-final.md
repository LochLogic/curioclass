STATUS: PASS
Line: unit english-language-development-grades-3-to-5 15

Read cold docs/courses/english-language-development-grades-3-to-5/s15.md in full with its facts from plan_facts.py, against frame.md row 15 and every line naming the unit, the scope-and-sequence unit 15 section, year map and course-level checks, days.csv rows 270 to 286 (and 92, 134, 269, 303, 304, 307, 410 for the seams), the eld.csv rows g3-ma-explain, g4-ma-explain, g4-si-inform and g5-ma-explain, APPROACH.md, AGENTS.md read rules, and the named WIDA codes in wida-2020-words.txt. The day list matches days.csv word for word (checked by script); kinds count 4, 3, 7, 2, 1; the retrieval days 271 and 274 match the scope; withdrawal days match the frame, scope, days.csv notes and the progression; every number in the models, exits, readiness tasks and end-of-unit items checks out (189, 68, 168, 160, 13, 21, 27, 108, 161, 258, 181, 296, 291); all day budgets sum to 30 and the end test fits (15 talk turns of about a minute inside 17 and 20 minute blocks). Every APPROACH unit field is present. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s15.md:19 | SOFT | wording | "withdraw it for the day 275 retell": day 275 co-writes the multiplication method; there is no retell | "withdraw it for the day 275 co-written method" |
| s15.md:121 | SOFT | exit | Day 276 stem says the drawing "shows 12 tens", which gives away half of the expected answer | Drop "shows 12 tens" from the stem; keep the labeled drawing |
| s15.md:61 | SOFT | item | Item 1 holds four asks (method, step match, which step, why) in one item | Number them 1a to 1d on the sheet so each is judged as its own look-for |
| s15.md:126 | SOFT | wording | Day 281 look-for column carries a teacher instruction ("Discuss how the plural...") | Move the discussion line to the practice shape for day 281 |
| s15.md:31 | SOFT | wording | "The Tomorrow lines are unavailable." means nothing to a teacher | Delete the sentence |
| s15.md:111 | SOFT | time | Day 282 accounts for only 8 of 30 minutes | Add the open, model and collect minutes so the day sums to 30 |

Counts: 0 FIRM, 6 SOFT.

For the layer above: scope-and-sequence.md, grade 4 year map, row "15 Big numbers in parts": change "SI.4-12.Inform (owned)" to "SI.4-12.Inform (review; owned in unit 11)" to agree with frame.md row 15 (Owned standards: None) and the scope's own unit 15 section. Also in scope-and-sequence.md unit 15 "Host." bullet, "M.ath" should read "Math" (same stray period in unit 16's "S.cience").
For the layers below: none. Generator note (scripts/plan_facts.py / unit_skeleton.py): the facts line "Owned codes on no assessment day of this unit (days.csv codes; frame Owned standards): WIDA.ELD-SI.4-12.Inform" names SI Inform as frame-owned, but frame row 15 lists Owned standards None; the code is review here (owned in unit 11), so the line should not list it.

Late leans:
- g4-ma-explain leans on math:m4-divide-multidigit (overlap): (d) it stands as written. Division is first used on day 276 (grade 4 school day 116), after math unit 8 opens on day 113, and the host record read that day is math day 116's own lesson; days 270 to 275 use only multiplication from math unit 7, already taught.

Checked:
- Day list copied word for word from days.csv; day span, single section 15.1, kinds, codes, assessed days 284 and 285, retrieval days 271 and 274.
- Seams: builds on g3-ma-explain (days 92, 134), leads to day 304 (MA Explain both modes), 307 (cause chain), 410 (g5-ma-explain retrieval).
- Withdrawal plan by entry point against scope, days.csv notes on 279, 281, 285 and the g4-ma-explain row.
- All arithmetic in models, exits, readiness, end-of-unit items, keys and sample answers; error letters used where met.
- Time arithmetic on days 271, 274, 278, 284, 285, 286.
- Safety and sensitivity: home languages welcome, no ranking prices, invented settings, voluntary sharing, no interpreting, disclosure steps, family note in English and Spanish, division layouts named.
- Host units and source days against math-grade-4 frame and days.csv (days 101 and 116, IM unit 6 lessons 5 and 16).
- APPROACH unit fields 2 to 10 present; unitplan.py check.

Not checked: section plans, days, items. The WIDA framework page 38 citation and the IM lesson pages were not fetched.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s15.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:15": {"docs/courses/english-language-development-grades-3-to-5/s15.md": "89d3b57ceb16b7fa"}} -->
