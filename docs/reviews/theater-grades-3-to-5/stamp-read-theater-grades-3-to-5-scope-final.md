STATUS: FAIL
Line: scope theater-grades-3-to-5 (trusted final read, align up)

The trusted final read of the text the contributor passed (docs/reviews/theater-grades-3-to-5/stamp-read-fix456-theater-grades-3-to-5.md) found 2 FIRM. The fixes were made in the scope's home in the same change and are re-checked in theater-grades-3-to-5-scope-final-recheck.md. The full read follows.


Read in full: docs/courses/theater-grades-3-to-5/scope-and-sequence.md and every row of data/plans/theater-grades-3-to-5/days.csv (192 rows; goal and note text read row by row, structure tabulated with Python). Judged against the frame (in full), the course's frames.csv and course-list.csv rows, the 24 theater rows of grades 3 to 5 in data/progressions/arts.csv, and the arts lens, STANDARD.md, the named APPROACH sections and AGENTS.md "Reads and stamps". Units, spans, day counts, owned ids, evidence lines, course-level checks, the once-a-week path, retrieval, baselines and safety all agree with the frame and the progression. The read found two FIRM faults. Both are one-phrase fixes, both are now fixed in the scope's home, and the scripts show 0 failures. Verdict: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| days.csv day 185 | FIRM | fact | The goal lists the First Folio Tempest's stage directions as "Enter", "Exit", "Exeunt" "and an aside". The Bodleian First Folio transcription of The Tempest has Exit and Exeunt directions but no "Aside" direction; "aside" appears only once, as an ordinary word in a speech. The frame names only "Enter", "Exit", "Exeunt" and "the others the unit plan checks in the open copy". | "and an aside" changed to "and the others the unit plan checks in the open copy" (the frame's words) |
| scope-and-sequence.md:376 | FIRM | arithmetic claim | "the nearest sampled item was last given at least ten weeks earlier" is wrong. TH:Cr2.1.3b (day 15, week 8) and TH:Cr1.1.4a and TH:Cr2.1.4b (day 79, week 8 of year 4) are sampled in week 17, which is nine weeks later. | "ten weeks" changed to "nine weeks" |
| days.csv day 99 note | SOFT | style | "Safe use:" appears twice in one note (flashlight rules, then the floor rules) | none (not in an edited line) |
| days.csv day 179 note | SOFT | consistency | TH:Cn10.1.5a's invented-participant option is stated on day 169 but not repeated where the two-ties card is collected | none; the unit plan may repeat it |
| scope-and-sequence.md "Course-level checks" | SOFT | precision | Unit 4 and unit 12 kept cards are "completed" on days 58 and 186 and finished on days 60 and 188. The frame calls these cards "from the last rehearsal day", which still holds because they are revised and finished there. | none |

Counts: 2 FIRM, 3 SOFT.

For the layer above: Frame unit 12 row ("What students learn", TH:Cn11.2.5b) gives "an aside spoken to the audience" as an example convention "explained from its source (the First Folio's directions)". The First Folio Tempest has no Aside directions, so this example cannot be explained from that source. The unit plan should pick a convention the open copy does show, such as an entrance or exit direction. A frame owner may want to change the example.

For the layers below: unit 12 plan: check the stage terms in the open copy and do not teach "aside" as a First Folio direction. Unit plans: record living-or-not status for Irwin, FastHorse, Mhlophe and Valdez as dated. Test unit 8's five-day merge (once-a-week session 2) and the day 60 and day 188 critique minutes.

Checked:
- Arithmetic: 12 units; spans and counts match the frame (16, 16, 18, 10; 16, 16, 16, 12; 16, 18, 16, 10). Each year has 60 days in units plus 2 check days and 2 respond days, 64 a year and 192 in all. Days 1 to 192 have no gaps. Stretch and unit values match the units. Kinds are valid. Every school_day equals ceil(2.5 n), and every week claim for the units and checks (17, 27; 17, 26; 18, 27) is right.
- Course-level checks: days 33/34, 53/54, 97/98, 115/116, 163/164 and 181/182 sample exactly the frame's ids. The counts 7, 7 and 9 (23 of 72) and the list of 49 unsampled codes with reasons are correct.
- Once-a-week path: sessions are 8, 8, 9, 5 / 8, 8, 9, 5 / 8, 9, 8, 5, and each unit's session list covers every one of its days. The design unit starts in week 17 (week 18 in year 5). The year-end check falls in week 26 with its respond session in week 27, and the mid-year check is dropped, as the frame says.
- Shorter-year fold-ins: the table matches every day's note (named or spare, and the receiving day). The minute totals 135/130/130 and 285/280/285 are right. No fold-in day is a baseline, critique, revision or check day, and no receiving day carries the retrieval.
- Placements: all 72 grade 3 to 5 ids are claimed, each in its own year and unit as the frame and progression set. No id from another band or strand is claimed. Every assessed id is taught on an earlier day of its unit, and the evidence lines match the frame and progression id by id. Retrieval is on day 2 of every unit with the right rows, and each baseline falls on the first practice day.
- Cn10 options: TH:Cn10.1.3a has the invented town (days 42, 50). TH:Cn10.1.4a has no own-life task. TH:Cn10.1.5a has the invented participant (day 169). Re8.1.xa follows the frame's own-class exception, and TH:Re8.1.5b has its invented viewer.
- Safety matches the frame's hazards and APPROACH: clear floor, no lifts, falls or contact fights, blunt scissors and tape, loose costume pieces, LED flashlights with screw-closed battery doors and no flashing, signs on a loose loop, voice rest, balancing near a wall, a paper fish bone, and recording that shows hands, props and sound only where the family has said no to faces.
- Facts verified: the First Folio Tempest stage directions, at source in the Bodleian First Folio transcription. All other dates, places and makers agree with the frame and with what I know, so I made no other web checks.
- Scripts: sequence.py check theater-grades-3-to-5: 0 failures. frame.py check: theater-grades-3-to-5 0 failures. gate.py --course: 0 failing lines, 0 new against the baseline, not blocking. The gate runners index-reports and plan-links exit non-zero, but neither names this course.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. data/plans/theater-grades-3-to-5/days.csv day 185 goal: "and an aside" changed to "and the others the unit plan checks in the open copy". Edited with the csv module; the round trip was byte-identical before the edit, and only that row changed.
2. docs/courses/theater-grades-3-to-5/scope-and-sequence.md line 376: "at least ten weeks earlier" changed to "at least nine weeks earlier".
Result after fixes: PASS.

Final message to the lead: STATUS PASS. Theater 3 to 5 scope: 2 FIRM, both fixed. Day 185 no longer says the First Folio Tempest's directions include an aside (the Folio has no Aside direction). The scope's "ten weeks" between a check and the nearest sampled item is now "nine". 3 SOFT. Files changed: data/plans/theater-grades-3-to-5/days.csv and docs/courses/theater-grades-3-to-5/scope-and-sequence.md. sequence.py and frame.py: 0 failures; gate.py: 0 failing, 0 new. One item for the frame: its unit 12 "aside" example for TH:Cn11.2.5b.

<!-- read-hashes {"ss:theater-grades-3-to-5": {"data/plans/theater-grades-3-to-5/days.csv": "33b5b06a207ab3d6", "docs/courses/theater-grades-3-to-5/scope-and-sequence.md": "b0dcdab7c040ba7a"}} -->
