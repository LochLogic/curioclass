STATUS: PASS
Line: delta ss:english-language-arts-grade-4
RIPPLE: yes

What changed: 99 rows of data/plans/english-language-arts-grade-4/days.csv (the day-plan columns), most from Codex lane jobs (grade cleanup 060 and earlier day jobs). The scope and sequence page is unchanged. The parent diff only rewraps one frame.md line, so its meaning is the same. By column: note 93 rows, retrieves 22, skills 12, assess 4 (observe added on days 31, 32, 33 and 37), codes 2 (day 75 adds SL.4.1a to d, L.4.2a, L.4.2b and RF.4.3a; day 81 adds RI.4.2). Most note edits remove text that is now kept elsewhere: the "Parts: N min." lists (check_min holds them), the old "15 minutes partner rereading ... rotating group" fluency routine sentences, and the exit and assessment boilerplate. In their place come short release and exit sentences ("Follow the section release order in both rooms", "Skills Exit box: ...", "Keep reserved readings off earlier home and class copies"). What I checked: I pulled every changed row's old and new text with a word diff. Every "Reads:" id in the course is in data/plans/ela-texts.csv, and every id added to a changed Reads list appears on that day's page; day 32's g4-u1-05 is on reading-032.md. On the day pages I checked these release, timing and assessment changes:
- Day 29: five private A29 first readings in Word work, and notes returned for day 30.
- Day 32: Hope with the reserved December 5 hallway reflection, with the remaining lines released after X32 is collected. This matches d032, reading-032.md and the exit key.
- Day 34: six minutes of folder feedback and nine of partner rereading, which make the Feedback 15.
- Day 35: Dust of Snow and The Lunch Table, with fifteen conferences in Reading conferences 30.
- Day 38: thirty one-minute presentations, at most six 45-second discussion turns, and children 26 to 30 heard on word retries.
- Days 44 to 72: the expanded unit 2 Reads lists.
- Day 47: the omitted-connection inspection. Day 51: the staged expert article. Days 74 and 75: the adjective phrase moved to day 74 and judged on day 75.
- Day 81: struct in constructing and port in transport.
- Day 89: dictation in the first minute of the Skills warm-up.
- Day 94: X94 on the slip and X94-phrase in the Exit box. Day 106: M2 alone with the slip, then First. Days 109, 110 and 113: separate Exit boxes.
- Day 128: paragraph 4 held and the reserved ending given at the exit. Day 129: the C1 parts focus, unique information, explicit claim, inference and support, which match s04 rows 179 to 181 and total 35 minutes.
- Days 134 and 135: written spelling lines, with the probe in On your own.
Every item the changed rows name exists in items.csv and on its page. These are s01-X32, s02-X73-detail, s03-X94-phrase, s04-X125-adverb, s04-X140-precision and s03-R81-gist (RI.4.2, which backs day 81's new code). Day 75's new codes match s02 rows 268 to 275. Every e4 skill in a changed retrieves cell was taught on an earlier day. Verdict: the new text is sound and agrees with the unit plans, items.csv and the day pages. Nothing in this delta is FIRM. RIPPLE is yes for one mechanical reason only: the generated "Day list (from days.csv, do not edit)" tables in the unit plans now trail days.csv. In s03 the note column differs on 32 of its 39 rows, and day 81 lacks RI.4.2. In s04, 21 of the unit 4 rows differ. index.py checks only the kind column, so the gate does not catch this. No day page needs a look.

| File:line | Severity | What | Fix |
|---|---|---|---|
| data/plans/english-language-arts-grade-4/days.csv day 4 note | SOFT | The new sentence says the last five fall-screen children are "heard in Word work". d004.md hears readers 26 to 30 in the 9-minute Partners: Partner rereading block plus the next minute. The same note still keeps the older "15 minutes partner rereading ... rotating group" sentences, which disagree with the new "adds no listening group" and with check_min's Partner rereading 9. | not fixed (data/) |
| data/plans/english-language-arts-grade-4/days.csv day 38 note | SOFT | "Hear the final five private word retries during independent work": d038 hears children 26 to 30 in the first five minutes of Word work while the others work alone. The wording is loose, not wrong. | not fixed (data/) |
| data/plans/english-language-arts-grade-4/days.csv day 32 note | SOFT | Reads now lists g4-u1-01 and g4-u1-05 and drops g4-u1-07, but d032's warm-up still rereads Williams profile paragraph 2 (g4-u1-07, taught). | not fixed (data/) |
| docs/courses/english-language-arts-grade-4/s01.md to s04.md, Day list tables | SOFT (mechanical) | The generated Day list copies of days.csv are stale: notes on most changed rows, s03 day 81 codes without RI.4.2, and the s01 and s02 rows whose codes or notes changed. | not fixed: generated table; the lead regenerates |

For the layer above: none (the frame change is a line rewrap).

Data fixes for the lead:
- days.csv day 4 note: change "heard in Word work" to "heard in Partner rereading". Remove the stale "15 minutes partner rereading ... reused." and "Partner practice is not a second individual screen." sentences, or change the 15 to 9.
- days.csv day 38 note: "Hear the final five private word retries in the first five Word work minutes."
- days.csv day 32 note: add g4-u1-07 to Reads, since the warm-up rereads Williams profile paragraph 2.
- Many unchanged rows (days 2, 3, 5 onward) still carry the "15 minutes partner rereading" sentence while check_min gives Partner rereading 9 or 12. This is from before this delta, but the same cleanup should cover it.
- Regenerate the unit plan Day lists: `python -X utf8 scripts/unit_skeleton.py --day-lists english-language-arts-grade-4`, then regreen s01 to s04. It is a generated table only.

<!-- read-kind delta -->
<!-- read-hashes {"ss:english-language-arts-grade-4": {"data/plans/english-language-arts-grade-4/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "613e7760c75e4549", "docs/courses/english-language-arts-grade-4/scope-and-sequence.md": "e2af89df0526a542"}} -->
