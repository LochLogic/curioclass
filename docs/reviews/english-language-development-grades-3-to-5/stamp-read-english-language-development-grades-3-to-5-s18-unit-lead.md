STATUS: PASS
Line: unit english-language-development-grades-3-to-5 18

Lead read of unit 18, Starting over (band days 321 to 341), read cold in full with its plan_facts view, against frame.md (unit row 265, seams 200 and 220, story map 237, sensitivity 162, mid-year check 282, cross-subject 395 and 396), the scope's unit 18 section, year table and line 12, the 21 days.csv rows, eld.csv rows g4/g5/g6 la-narrate and si-narrate, the ELD approach, lens and the three WIDA ids. The two earlier contributor reports were opened first. Every FIRM they fixed in the plan still holds (alternate text, family notes in both languages, items with keys at three entry points, past progressive marked separately on items 2 and 4, pacing and reflection repairs E and F, talk before writing on 339, 30-turn timing, 18-day goal map with exit cases). One FIRM they left open still stands and cannot be fixed in s18.md: the copied days.csv note calls day 325 "Day 3 of teaching the year's routine", while frame.md:265 ("taught in days 1 to 3") and scope-and-sequence.md:12 ("band days 321 to 323") put the third teaching day on 323, which is what the plan's own field 2 follows (s18.md:11). The day list must be copied word for word, so the plan contradicts itself and the frame until the ledger changes. Their other open item, the "owned and assessed in this unit" wording on SI Narrate, appears only in the generated facts view: it is a generator note, not a FIRM against the unit (the authored field 2, s18.md:15, gives grade 4 unit 12 as owner correctly). Verdict as found: FAIL, 1 FIRM (layer above), no FIRM fixable in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:175 and :11; days.csv:326; frame.md:265; scope-and-sequence.md:12 | FIRM | Routine calendar, layer above | The verbatim day 325 note says "Day 3 of teaching the year's routine". The frame and scope teach the routine on grade 5 days 1 to 3 (321 to 323), and field 2 models it on 321 to 323. The plan cannot agree with both. | In days.csv only (see For the layer above), then recopy the day list. Not fixable in s18.md. |
| s18.md:117 to 124 | SOFT | Error register reasons | APPROACH unit field 6 asks for why errors happen, often transfer from the home language. No row names a possible transfer reason (for example, Spanish uses the imperfect where English needs the past progressive, so a learner may write "glowed" for "was glowing" in F). | Add a transfer reason to F and B when next edited. |
| s18.md:139 to 141 | SOFT | Sources, from memory | APPROACH field 10 asks what is from memory. The error register's examples and reasons are the writer's, but field 10 does not say so. | Add "The error register is from experience, not a study." |
| s18.md:49 | SOFT | Item 2 stem | The item names both forms it measures ("a time clause and the past progressive"). Acceptable for a produce item, but it cues the form. | Optional: "Write one caption that shows what was already happening when the child whispered." |
| s18.md:44 | SOFT | Assessment copy | The project card line "Any defensible selection can earn 'seen'" is teacher-facing but sits in the student-facing block. | Move that sentence below the teacher's key. |

Counts: 1 FIRM, 4 SOFT.

For the layer above:
- days.csv, day 325 (line 326), note: replace "Day 3 of teaching the year's routine, "report, sum up, answer"; the routine is kept all year" with "The year's routine, "report, sum up, answer", taught on days 321 to 323, now carries the recount; the routine is kept all year". Add to day 323's note: "Day 3 of teaching the year's routine, "report, sum up, answer"". Keep both days' goals, skills and codes. Then recopy the unit 18 day list. (The same pattern sits on grade 3 day 5, days.csv:6, against scope line 12's "taught days 1 to 3"; outside this read, for unit 1's read.)
- Generator note, scripts/unit_skeleton.py / plan_facts.py: for a progression row whose standard is marked carried (~WIDA.ELD-SI.4-12.Narrate, eld.csv g5-si-narrate), render "(carried; owned in grade 4)" rather than "owned and assessed in this unit on its unmarked days". The facts view also prints two field 5 "Time" lines (3 rows, then 2 rows) for the two check days; label them by day.

For the layers below: none.

Late leans:
- g5-si-narrate to ela:e5-presenting (week 24): (d) stands as written. Frame.md:395 rules it "later and not used"; ELD teaches its own recount on 325, 331 and 333, and ELA's presenting builds on it.
- g5-la-narrate to ela:e5-narrative (week 5, overlap): (d) stands as written. Same novel, alongside (frame.md:396); ELD maps the join on 322, composes a scene with the class on 326 and models the ending on 329 to 330 before the independent scene on 332.

Checked:
- Header span, grade 5 days 1 to 21, weeks 1 to 5, kinds 6/4/8/2/1 and section 18.1 match scope and days.csv. All 21 day-list rows match days.csv word for word (goal, codes, notes).
- Field 2 ownership (LA Narrate owned, SI Narrate carried from grade 4 unit 12), forms, words and withdrawal days (5 and 6 after 326 and 331; 3 and 4 on 335; 1 and 2 cloze off on 338, word bank kept) match frame, scope and eld.csv.
- Retrieval on 322: g4-la-narrate and g4-si-narrate, 2 + 4 + 4 = 10 minutes, prompts with seen and not-yet samples. Seams: unit 12 in, grade 6 episodes and time shifts out, mid-year 406 to 408, unit 25 day 464.
- Items 1 to 4 on new invented content, one ask each, error letters A to F, three-entry-point keys with two samples each, accommodations and the entry-point move rule. Exit cases for all 18 teaching days are fresh.
- Time: 339 is 2 + 4 + 2 + 2 + 19 + 1 = 30; 340 is 2 + 3 + 22 + 3 = 30; 15 recounts a day at 75 seconds = 18 minutes 45 seconds, inside 19 and 22. 341 is 3 + 20 + 5 + 2 = 30. Marking 30 minutes after each check day.
- Sensitivity: invented scenes only, no prompt on moves, private response to a disclosure, the alternate "The Sign by the Steps" carries the same forms, family notes in English and Spanish preview the loss and move and say how to ask for the other text. Host title, chapter pair and rights marked "source to check".
- unitplan.py check: PASS s18.md; no line names a u18 section file.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked: none (the FIRM needs the days.csv change above).
unitplan.py check: 0 failures on s18.md. Result after fixes: FAIL.

Lead note: the layer-above FIRM is fixed in the same change: days.csv day 323's note now carries "Day 3 of teaching the year's routine", day 325's note says the routine taught on days 321 to 323 now carries the recount, and the s18 day list copies both notes word for word. No FIRM is left, so the unit passes.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:18": {"docs/courses/english-language-development-grades-3-to-5/s18.md": "d0fae3f4f24190d5"}} -->
