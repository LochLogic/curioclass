STATUS: FAIL
Line: scope media-arts-grades-6-to-8 (trusted final read, align up)

The trusted final read of the text the contributor passed (docs/reviews/media-arts-grades-6-to-8/stamp-read-fix456-media-arts-grades-6-to-8.md) found 4 FIRM. The fixes were made in the scope's home in the same change and are re-checked in media-arts-grades-6-to-8-scope-final-recheck.md. The full read follows.


Read cold, in full: docs/courses/media-arts-grades-6-to-8/scope-and-sequence.md and every row of data/plans/media-arts-grades-6-to-8/days.csv (goal, codes, assess, school_day, note, retrieves), against the frame (frame.md in full), its rows in frames.csv and course-list.csv, the 24 progression rows matching grade:6|7|8&strand:ma, the arts lens, APPROACH ("Sensitive ground", "Pacing", "Tools, supplies and safe use", "High school levels and music"), AGENTS.md "Reads and stamps", and the CALENDAR.md stagger rule. The scope agrees with the frame on units, order, names, day spans, sessions, minutes, checks, the once-a-week path, retrieval, the band-year rule and the works. days.csv is internally sound. The read found 4 FIRM, all in days.csv: day 13's goal promised one written item where the note and the scope give two, and the frame's per-unit "screen breaks" control was missing from every day of units 7, 9 and 11. All four are fixed, and the scripts show no new failures. Verdict after the fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| days.csv day 13 (goal) | FIRM | scope/days contradiction | The goal says "a written item on an unseen public domain clip", but the day's note says "Re7.1.6a and 6b are the two written items", and the scope (line 119) and frame give two written items | "then a written item" changed to "then two written items" |
| days.csv days 99 to 112 (unit 7) | FIRM | safety control not carried | The frame's unit 7 hazards cell lists "screen breaks", but no day of unit 7 carries it (the other two controls are on day 106) | Day 99 note: appended "; screen breaks, no student at a screen more than about fifteen minutes at a stretch" |
| days.csv days 129 to 142 (unit 9) | FIRM | safety control not carried | The frame's unit 9 hazards cell is "screen breaks, recording only with the family's yes", but no day carries screen breaks | Day 129 note: the same clause appended |
| days.csv days 163 to 176 (unit 11) | FIRM | safety control not carried | The frame's unit 11 hazards cell is "screen breaks, no strobe, recording only with the family's yes", but no day carries screen breaks | Day 163 note: the same clause appended |
| scope-and-sequence.md:36 vs days 27, 91, 155 | SOFT | wording | "The second making day holds the unit's one critique", but units 2, 6 and 10 hold it in production session 3, as each unit's own paragraph says (the frame says "roughly") | none (leave to the next pass) |
| days.csv day 147 (and 83) | SOFT | baseline look | Day 147's baseline look (the workflow and prototype critiqued) sits on a sound-level drill with no plan artifact in front of the students. Day 83 is similar, but it has a storyboard sprint | The unit plan adds a two-minute plan prompt for the baseline, or moves it to day 150 |
| scope-and-sequence.md:54 | SOFT | claim drift | "Each making day's note names its equipment, its free path and its safe use", but some making days (11, 26 to 28, 43, 45) name none in their own note | none |
| scope-and-sequence.md Shorter path, unit 1/5/9 row | SOFT | wording | The session descriptions fit year 6's days. By position, unit 5's session 2 gets day 69 (the written comparison), not a second work. Every day is still kept and every session the frame requires is present | none |
| days.csv day 131 | SOFT | kind | A Fluency day also brings in a new work (the Earthrise contrast) | none |

Counts: 4 FIRM, 5 SOFT.

For the layer above: none.

For the layers below:
- Unit 10 (and 6) plan: give the baseline look on day 147 (83) something the students make that shows the main look-for.
- Unit plans 7, 9, 11: carry the screen-break control on each screen day, not only the hook day.
- Unit plans: the work-date and rights confirmations in frame For the lead item 6.

Checked:
- Arithmetic: days 1 to 192 with no gaps. 64 a year; units of 14, 18, 14 and 14 days; checks on days 33/34, 63/64, 97/98, 127/128, 161/162 and 191/192. Every school_day equals ceil(2.5 x year day) + 160 x (year - 6), and every unit sits in the frame's weeks (1-7, 8-16, 17, 18-24, 25-31, 32). frames.csv (12 units, 192 days, 40 minutes, 2 a week, 96 weeks) and course-list.csv agree.
- Once-a-week path: 7 + 9 + 6 + 6 sessions, plus 4 check and respond sessions, make 32. Every day from 1 to 64 is in a session, and the critique, revision, check and respond sessions are all kept. Checks fall in weeks 17/18 and 31/32. The screening units follow the frame's six-session order.
- 10-days-short year: all 12 fold-in days are Fluency days with nothing assessed. Owned parts (days 41, 72 and 136) and baseline looks move to named days.
- Placements: all 54 ids appear, each only in its own grade's year and only in units that own its row. Every code matches its day's skill row. Each id is taught on an Understanding, Fluency or Application day before its first assess day, and every id has an `end` day. No Respond day assesses anything. The production look-fors (days 26-28, 90-92, 154-156) come after the constraint and tool teaching. Retrieval is on day 2 of every unit, with the rows the frame names. No readiness check anywhere.
- Course-level checks: codes, task forms, carried-unscored records and calendar match the frame's table. frame.py calendar shows arts in weeks 17 and 32 for grades 6 to 8, and the core mid-year weeks the scope cites match.
- Cn10 options (and the other own-life ties): day 54 (unit 4), day 118 (unit 8) and day 182 (unit 12) each offer a public, class or science option beside the student's own, marked the same. So do the Cn11 identity tie (day 8) and the values tie (day 137).
- Safety: the frame's hazards cell was checked unit by unit against days.csv notes (screen breaks, flash/strobe, recording only with the family's yes, devices wiped, lamps, cords, blades, no climbing, volume, headphones). Units 7, 9 and 11 were missing screen breaks (fixed). Content notes to families are on day 51 (Birmingham) and day 79 (La Jetée ending), per APPROACH. The leave-out swaps are in the notes of days 51, 71 and 178.
- Facts verified (from the frame and known record; nothing doubted enough to search): dates and makers of all 27 works, and the count of 3 works after 2010 out of 27. 15 September 1963, with four girls and two boys killed. Earthrise by William Anders, 1968. Havoc in Heaven, 1961 and 1964. Two (1964) and its setting. The 3 to 5 return days cited on days 2, 18 and 36 were confirmed in that course's days.csv.
- Scripts: `sequence.py check media-arts-grades-6-to-8`: 0 failures (before and after). `frame.py check`: media-arts-grades-6-to-8 0 failures. `gate.py --course media-arts-grades-6-to-8`: 0 failing lines for the course. Against its baseline: 0 failing findings, 0 new note lines, 0 new orphans. The gates index-reports and plan-links exit non-zero, but name no line of this course (pre-existing).

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. days.csv day 13 goal: "a written item" changed to "two written items".
2. days.csv day 99 note: the screen-break control appended (unit 7).
3. days.csv day 129 note: the screen-break control appended (unit 9).
4. days.csv day 163 note: the screen-break control appended (unit 11).
Edited with Python's csv module. The round-trip was byte-identical before the edit, and only those 4 rows changed. scope-and-sequence.md is unchanged.
Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 4 FIRM (all fixed), 5 SOFT. The FIRMs were all in days.csv: day 13's goal said one written item where the note and scope say two, and the frame's "screen breaks" control was missing from every day of units 7, 9 and 11. I added it to the notes of days 99, 129 and 163. File changed: data/plans/media-arts-grades-6-to-8/days.csv (scope-and-sequence.md unchanged). sequence.py check: 0 failures. frame.py check: 0 for this course. gate.py --course: 0 failing lines and 0 new findings against baseline.

<!-- read-hashes {"ss:media-arts-grades-6-to-8": {"data/plans/media-arts-grades-6-to-8/days.csv": "8f5308ce6ddb3f7f", "docs/courses/media-arts-grades-6-to-8/scope-and-sequence.md": "d9f9533b86071819"}} -->
