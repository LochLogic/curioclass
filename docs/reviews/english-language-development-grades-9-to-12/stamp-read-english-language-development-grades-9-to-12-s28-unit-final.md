STATUS: FAIL
Line: unit english-language-development-grades-9-to-12 28

Read s28.md in full with plan_facts.py, against the frame's unit 28 row and every frame line naming it (models carried, seams, Grade 12 calendar and hosts, sensitivity list, grade 12 mid-year check, cross-subject rows e12-narrative, e12-seminar, e12-lit-structure, e12-presentation), the scope's unit 28 section, the course-level checks and the rule 2 table, days.csv days 481 to 496, the progression rows g12-la-narrate and g12-si-narrate with one hop to g11-la-narrate, g11-si-narrate and g11-ma-argue (the 487 return), and the ELD approach, lens, rubric, UNIT-PLAN and DEFAULTS. The day list matches days.csv word for word (16 rows, scripted compare); kinds 4/2/7/2/1, sections, codes, retrieval (482, 487), assessed days (494, 495), respond day (496), withdrawal days (levels 5 and 6 after 486, levels 1 and 2 cloze on 490), the draft, feedback and revision days (491 to 493) and the host-teacher note (490) all agree with the layers above. The end-of-unit test samples every interpretive part (I1 to I4) and every expressive stage (W1 to W6) plus the interview talk task, each with look-fors and samples at three entry points, and fits its minutes (494: 9 + 5 x 6 + 6 = 45; 495: 5 + 5 x 6 + 10 = 45; 10 trios for 30 students). Safety and sensitivity controls (invented applicant or story always allowed, no migration, loss or hardship prompt, drafts read privately, disclosure steps, home language never marked wrong) are present. Found one FIRM: day 483's U6 row was overfull. Fixed; verdict PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-development-grades-9-to-12/s28.md:190 | FIRM | time | Day 483's row already sums to 45 (7 + 13 + 15 + 5 + exit 5) and then adds unminuted work: "Label the turn, resolution and backward glance on the rehearsal story, revise one line and show both word pairs from 484." That is at least 5 more minutes, so 50 or more in a 45-minute day | Deleted the trailing sentence; the row now ends "5 model the word sort for 484 \| 5 \|" (turn and resolution are labeled on 482 and 486) |
| s28.md:21 | SOFT | wording | "The upper groups' word cards" does not name the levels | Say "Levels 3 to 6: word cards withdrawn after day 484" |
| s28.md:40 | SOFT | item | The g11-si-narrate retrieval prompt asks how "its captain helped" (third person), but the meets sample is first person ("I moved practice") | "Tell an interviewer how you, as captain, helped" |
| s28.md:55 | SOFT | sources | The Block Island passage is still marked "pending the unused-text check". A grep on 2026-12-12 finds it only in s28.md. ELA grade 12 unit 1 day 12 reads a different Franklin Autobiography selection ("It was about this time") two days before 494 | Record the check as done, and note that the author is familiar from ELA but the page is new |
| s28.md:64 | SOFT | wording | The T prompt "a time an applicant made a display easier to use" reads oddly for a first-person interview answer | "Tell me about a time you made a display easier to use (you may answer as an invented applicant)" |
| s28.md:77 | SOFT | wording | It says the misses "keep that close, correcting only a spelling elsewhere (H)", but the sample misses are filed under C, E and F | Drop "(H)" there, or say that each miss also shows H |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: none (no section plan uNN files for unit 28; unitplan.py names none).

Late leans:
- g12-la-narrate leans on ela:e12-lit-structure (ELA grade 12 unit 3, week 9): (d) it stands as written. The frame's cross-subject row marks it "later in the year: not used". Unit 28 teaches structure and tone itself on Twain (482, 483), and the host-teacher note says so.
- g12-si-narrate leans on ela:e12-presentation (ELA grade 12 unit 8, week 18): (d) it stands as written. The frame says "ELD teaches its own interview answer". The SI move is taught on 485 and changes audience on 489.

Checked:
- Day list against days.csv, word for word (scripted); header kinds, days, weeks and section.
- Field 2 against the row's entry points and the owner-year rule (levels 3 and 4 from the map alone), withdrawal days, forms and words.
- Field 3: builds on (unit 19, strong), the 487 return (g11-ma-argue words "although", concession), mid-year 558 and 559, unit 34 day 585 (SI narrate email, confirmed in days.csv), the host-teacher note on 490.
- Field 4: Retrieval only. The 482 retrieval is 10 minutes (two rounds of 5), matching days.csv.
- Field 5: every part sampled, one ask per item, look-fors and two samples at each entry point, the accommodations line, the move-up rule, scored writing revised after written feedback on an earlier day, minutes.
- Fields 6 to 10, and U3 to U11: error letters used match the register; the respond day fits (5 + 4 x 8 + 8 = 45); marking times; tools none, with a paper path; family note in English and Spanish; Spanish false friend actual and actual is right.
- Every U6 row sums to 45 (after the fix).
- Twain: the ELA grade 12 unit 1 anchor (ela-texts.csv g12-u1-01, chapter 9, 1883). The cut points and wording I could check from memory agree.
- Franklin Block Island episode, from memory: becalmed off Block Island, the vegetarian rule, the smaller fish in the cod, the closing "reasonable creature" line. Items I1 to I4 and their samples fit it.
- Standards: the three codes, grepped in wida-2020-words.txt.
- unitplan.py check: PASS on s28.md before and after the fix.

Not checked: section plans, days, items. The Gutenberg pages could not be opened (host blocked), so the exact Twain and Franklin cut-point strings are from memory only.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s28.md:190 (U6, day 483): removed the unminuted extra sentence, so the row is 45 minutes.
unitplan.py check: 0 failures on s28.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:28": {"docs/courses/english-language-development-grades-9-to-12/s28.md": "bab48218d840eeef"}} -->
