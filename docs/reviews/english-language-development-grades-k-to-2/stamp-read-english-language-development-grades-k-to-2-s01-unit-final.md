STATUS: PASS
Line: unit english-language-development-grades-k-to-2 1

Read cold: docs/courses/english-language-development-grades-k-to-2/s01.md in full (as written and as rendered by plan_facts.py), against the frame (course in brief, seams, models carried, Units row 1, Kindergarten mid-year check, ELA kindergarten cross-subject leans), the scope and sequence (unit 1 section, How every unit runs, course-level checks), days.csv days 1 to 30, progression rows k-si-inform and k-la-inform (one hop to g1-si-inform and g1-la-inform through the seam table), the ELD approach, lens, UNIT-PLAN fields and the WIDA words lines for the three codes. Host texts checked in courses/english-language-arts-kindergarten/texts (gk-u1-03 *Push, Pull, Roll*, gk-u1-04 *A Toy Can Turn*). The day list matches days.csv word for word; kinds (9 Understanding, 9 Fluency, 8 Application, 3 Check, 1 Respond), codes, the mid-unit split (days 15 and 18), end days 28 and 29, respond day 30, the withdrawal days (levels 5 and 6 after days 11 and 16; levels 3 and 4 after day 24 rehearsal; levels 1 and 2 keep the bank, lose the cloze) and the "no readiness check" rule all agree with the layers above. Host sentences are real (page 4 "A cart has wheels" for day 6; *A Toy Can Turn* page 2 for day 19). Every timed day adds to 30 minutes. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:62, s01.md:128 | SOFT | time (tight) | I2 asks each of 30 children to say a feature question to the teacher in a 4-minute block that also holds the whole-class picture choice: 240 s / 30 = 8 s a child, teacher's tick included. A whip-around can do it, but with no slack (3 + 6 + 4 + 15 + 2 = 30) and level 1 and 2 speakers it is tight, and later children can echo earlier questions. | In field 7, "6 for listening and picture choices, 4 for feature questions" becomes "5 for listening and picture choices, 5 for feature questions" (10 s a child; the one-page read and three panel sets fit 5). |
| s01.md:63, s01.md:65, s01.md:44 | SOFT | item measures an untaught word | I3 rests on "round" and the T direction on "beside"; neither is taught (day 12 uses "on" and "next to"; the word work is color and size). The mid-unit key word "scoop" is also untaught. The items partly test prior vocabulary. | Use "next to" in the T direction (error D reads "next to"); for I3 use a taught size word from the page, or teach "round" with the shape cards on day 10; accept "a thing for counters" for the scoop's name. |
| s01.md:11 | SOFT | host order | "Read and revisit *Push, Pull, Roll*, page 4, on day 4": ELA first reads that book on its day 9 (gk-u1-03, days that read it: 9, 15, ...), so ELD day 4 is a first hearing, not a reread. | "On day 4, hear page 4 of *Push, Pull, Roll* (ELA reads the whole book from its day 9)." See "For the layer above". |
| s01.md:11 | SOFT | sequence wording | Day 6 explains that "can" introduces an action, but "It can" is introduced on day 8 (days.csv). | Move "and 'can' introduces an action" to a day 8 sentence. |
| s01.md:24 | SOFT | frame ahead of its form | Levels 3 and 4 use "It can ___" in their frame from day 5, three days before day 8 teaches it. | "on days 5 to 7, adding 'It can ___' on day 8". |
| s01.md:134 | SOFT | field 8 | "Tools: None." The frame's unit 1 row names a picture word deck and an optional model-sentence replay tool for "It has ___" (days.csv day 6: optional, paper path). Choosing the paper path is allowed, but the field gives no verdict or TOOL-ASKS.md link (UNIT-PLAN field 8), and does not name the setting (mixed group in one room or pull-out, APPROACH field 8). | "Tools: the model-sentence replay tool for 'It has ___', day 6, optional (paper path: the teacher reads it); verdict and asks in TOOL-ASKS.md. Setting: a mixed group in one room or a pull-out group." |
| s01.md:146 | SOFT | field 10 | No "no claim of effect" line and no line pointing to the course logic model (APPROACH field 10). | Add "No claim of effect is made. Course logic model (C16), source to check." |
| s01.md:3 | SOFT | header | The header does not carry "A plan, not a lesson: nothing here is built or tried with children" (UNIT-PLAN blank copy). | Add the sentence at the end of the header paragraph. |

Counts: 0 FIRM, 8 SOFT.

For the layer above:
- days.csv day 4 (goal "Hear one page of the ELA toy book again ..."; note "ek-main-topic alongside"): ELA kindergarten unit 1 reads no information book before its day 9 (*Push, Pull, Roll*, gk-u1-03), so on ELD day 4 no ELA toy page has been heard. Suggested change: goal "Hear one page of the ELA toy book (ELA reads it whole from its day 9) and point to the picture of its topic; ..." and note "ek-main-topic: ELA teaches it from week 2; ELD names 'topic' itself today." Non-blocking; the day runs as a first hearing.

For the layers below: none (no section files exist for this course; unitplan.py reports no lines below unit 1).

Checked:
- Day list against days.csv, all 30 rows, every column (script compare: no difference).
- Header kinds and day span; codes per day; mid-unit days 15 and 18 and the day 16 and 19 response minutes; end days 28 and 29; respond day 30; no readiness ("Start-of-year check: None", as the frame and scope say).
- Withdrawal days per entry point against the scope (band days 11 and 16) and days.csv days 20 and 24.
- Seams: leads to g1-si-inform and g1-la-inform (unit 7, retrieval on band day 162, checked in days.csv); unit 3 retrieval day 63; text map introduced (frame, models carried).
- Host texts and the day 6 and day 19 pages; ELA leans and their "later" notes (frame cross-subject table).
- Items M, I1 to I3, T, W: one ask each, new content (*The Paint Tray*, the bookend, the scoop), keys, error letters A to H, look-fors and two samples per entry point; W drafted day 28, written feedback, revised day 29 (scored work made on an earlier day).
- Time: day 15 and 18 (3 + 15 + 9 + 3), day 28 (3 + 6 + 4 + 15 + 2), day 29 (3 + 15 + 9 + 3), day 30 (3 + 20 + 5 + 2), all 30; 15 one-minute talk tasks a day for 30 children.
- APPROACH fields 2 to 10 and "Across the unit" (change of audience days 11 and 21, talk about language day 23, both modes, host-teacher note); safety and sensitivity (classroom objects only, personal stories never required, home language welcomed and not marked wrong, language need versus disability line).
- WIDA words lines for the three codes; links carry no tracking parameters; relative links resolve.
- unitplan.py check: PASS on s01.md.

Not checked: section plans, days, items.

Late leans:
- k-la-inform leans on ela:ek-sentences (warn, ELA K unit 2, week 8): (c), already in place. days.csv day 6 note says the unit teaches its own "It has ___" pattern orally and on the page with no lesson on capitals or end marks; nothing on the day needs the host lesson. If the lead wants the row to say it too, add "Just in time: the unit teaches its own sentence pattern orally" to the k-la-inform notes. Not FIRM.
- k-si-inform leans on ela:ek-describe-aloud (warn, ELA K unit 2, week 8): (c), already in place. days.csv day 2 note has the teacher model describing aloud with the object in hand. The row stands. Not FIRM.
- k-la-inform leans on ela:ek-inform (note, week 2, unit first uses it in week 1): (a). The demand already stands without it: the all-about page is built with the teacher on day 16, well after ELA's week 2.
- k-la-inform leans on ela:ek-main-topic (note, week 2): (a). Day 4 names "topic" itself. The day's "again" is the layer-above item above.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:1": {"docs/courses/english-language-development-grades-k-to-2/s01.md": "20d50b76e8c7c2ae"}} -->
