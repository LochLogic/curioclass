STATUS: PASS
Line: ss english-language-development-grades-k-to-2 (trusted final read)

Read cold: scope-and-sequence.md in full, and all 480 rows of days.csv in the scope columns (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). They were judged against the green frame (in full), the course's frames.csv and course-list.csv rows, the 33 owned progression rows (grade:K|1|2 in data/progressions/eld.csv), the ELD lens, STANDARD.md, APPROACH.md, eld-edges.md and the AGENTS.md read rules. Standard codes were checked in wida-2020.txt. The scope matches the frame on unit count, order, names, day spans and weeks, on all six course-level checks, and on the progression's placement and assumes order. The read found 8 FIRM faults: 4 places where scope-and-sequence.md and days.csv contradict each other, 3 mid-unit assessment days that could not run in their minutes the way the frame sets them, and 1 cell set (2 code tags plus 1 Fluency day that broke the frame's rule for tight units, plus 1 false host name). All 8 are fixed in the scope's home. The verdict after fixes is PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:40 | FIRM | scope vs days.csv | Says the hidden-object audience change is on day 20. In days.csv it is day 21; day 20 is the own all-about page. | "day 20" -> "day 21" |
| scope-and-sequence.md:42 | FIRM | scope vs days.csv | Says the bar item 12 oral self-check is on day 22. In days.csv it is day 23; day 22 is a card-building Fluency day. | "day 22" -> "day 23" |
| scope-and-sequence.md:54 | FIRM | scope vs days.csv | Says the bar item 10 family audience is on day 80. In days.csv it is day 79; day 80 is the self-check page. | "day 80" -> "day 79" |
| scope-and-sequence.md:161 | FIRM | scope vs days.csv | Says unit 19's bar item 10 is on day 123. In days.csv it is band day 442, which is year day 122; day 123 is the class vote. | "day 123" -> "day 122" |
| days.csv days 15, 46, 438 (note) | FIRM | cannot run in its minutes; contradicts frame | The note has all 30 one-minute talk tasks heard in one 30-minute period, with "anyone not heard" heard in the next day's first ten minutes. Those ten minutes are already the regrouping time. The frame says about half the class that day and the rest during partner rehearsal. Day 16 is built with the teacher, so it has no partner time for unit 1's second half. | Day 15: "about half the class today, the rest on day 18 while partners do the label-card rounds (day 16 is built with the teacher)". Day 46: "...the rest during the next day's partner retell". Day 438: "...the rest during the next day's partner work". |
| days.csv day 68 (codes) | FIRM | wrong code | The day is the "because" line, which the frame calls "SI Explain begun", but it is tagged ~WIDA.ELD-SI.K-3.Narrate. | ~WIDA.ELD-SI.K-3.Narrate -> ~WIDA.ELD-SI.K-3.Explain |
| days.csv day 320 (note) | FIRM | false fact | "math grade 2 units 15 and 18 build on it": units 15 and 18 are ELD units, not math units. | -> "ELD grade 2 units 15 and 18 build on it" |
| days.csv day 389 | FIRM | contradicts frame | Unit 17 is one of the frame's tight units, which "keep their Fluency days to the forms they own". Day 389 was a Fluency day on SI Argue review, a row unit 19 owns. | Goal -> "Answer rounds on data cards: agree or disagree with a partner's claim, giving "the data shows" as the reason."; skills g2-sc-argue; codes ~WIDA.ELD-SC.2-3.Argue.Expressive |
| days.csv end days of the SI-review units (83-85, 158-160, 270-272, 293-295, 318-320, 376-378) | SOFT | code vs item | The SI review code (~) is listed on end-of-unit days, and the notes say "each item asks about each part of each code listed", but no listed item asks for the SI use. The code is partial and not counted. | Accepted. The SI look-for can ride on the talk task; left to unit plans. |
| scope-and-sequence.md:28-29 | SOFT | share vs frame | Fluency is 29.6% of teaching days (118 of 399). The frame says "about a quarter". The scope already flags this (For the lead, item 5). | Accepted; it is the owner's call. |
| scope-and-sequence.md:3 | SOFT | stale status | The banner says "It has had no expert read or fix pass". That is out of date after this read. | Left for the lead, who owns banners and the C11 status. |
| days.csv days 66, 147, 258, 283, 307, 367, 388, 411 | SOFT | skills tag | SI review days carry the unit's content skill and an SI code. This is a consistent pattern. | Accepted. |

Counts: 8 FIRM, 4 SOFT.

For the layer above:
- frame.md course-level checks, kindergarten mid-year row: "Unit 3's end-of-unit record (days 82 and 83)". Unit 3 ends 83 and 84 with respond day 85. Scope For the lead item 1 already gives the fix.
- frame.md kindergarten year-end row: "match the picture" repeats unit 5's end task form. That breaks the frame's own rule that no task form from unit 5's last two weeks repeats. The scope uses a chart strip and flags it (its item 3).
- frame.md "Day kinds": "about a quarter" Fluency, against 30% in the scope (scope item 5).
- frame.md For the lead item 1, STANDARD section 6 and the lens first paragraph still say the scope and sequence waits for C11 (scope item 2).

For the layers below:
- Unit plans for units 3, 6, 11, 12, 13 and 16 should put the SI review look-for on the end-of-unit talk task, or drop the SI code from the end days.
- Unit 1 plan: the second half of the mid-unit talk tasks is heard on day 18, not day 16.

Checked:
- 480 rows, day 1..480 with no gaps. school_day = day (five a week). Kinds are all valid. assess is mid/end/course only on Check days.
- Unit spans and counts match the frame: 30, 31, 24, 25, 22, 22, 24, 22, 20, 19, 24, 23, 22, 19, 19, 20, 22, 22, 27, 25. 154 unit days a year plus 6 check days = 480. frames.csv: 20 units, 480 days, 30 minutes, 5 a week, 96 weeks.
- Weeks by (year day - 1)//5 + 1 hold for every unit and check: K and grade 1 checks in weeks 18 and 28; grade 2 checks in weeks 17 and 27.
- Mid-unit days are 15, 46 and 438 (units 1, 2 and 19 only). Every unit has two end-of-unit days and then a respond day.
- Help-withdrawn "after band day N" lines name each row's first Application day in all 20 units.
- All 33 progression rows are taught before they are assessed. Every grade 1 and 2 assumes is retrieved on unit day 2, or on the first day that needs it, and it names the right rows.
- The 26 owned ids appear without `~`, and the SI and 2-3 ids only with `~`. All 46 codes used exist in wida-2020.txt.
- Fluency is 118 of 399 teaching days. The shorter-path fold-in days are all Fluency days, 10 a year (300 minutes a year, 900 across the band).
- Every per-unit day the scope names (anchors, retrievals, candidates, SI reviews, bridges, host-opening days) matches days.csv, apart from the 4 fixed above.
- The "owned codes no course-level check samples" list is complete: K SC Inform Expressive, SS, MA; grade 1 SC Inform, MA.
- Sensitivity and safety:
  - Unit 19: family note, alternative pair, and no question about arrival.
  - No family work in units 5 and 16; no former school in unit 14; unit 12 has no "like your parents".
  - Own-story prompts allow invented characters.
  - Nothing heated or shone in eyes, and no ELD testing.
  - Home language is treated as a resource; family notes go out in English and Spanish.
- Townsend 1867 Aesop is public domain, and both "The Bear and the Two Travelers" and "The Fox and the Goat" are in that collection.

Not checked: unit plans, section plans, days, items.

The read found 8 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md:40, hidden-object audience change day 20 -> 21.
2. scope-and-sequence.md:42, bar item 12 self-check day 22 -> 23.
3. scope-and-sequence.md:54, bar item 10 family audience day 80 -> 79.
4. scope-and-sequence.md:161, unit 19 bar item 10 day 123 -> 122.
5. days.csv days 15, 46 and 438 notes: mid-unit talk tasks split about half that day and half in a later partner rehearsal (day 18 for unit 1).
6. days.csv day 68 codes: SI Narrate -> SI Explain.
7. days.csv day 320 note: "math grade 2 units" -> "ELD grade 2 units".
8. days.csv day 389: the Fluency day is recast on SC Argue (skills, codes, goal).
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; frame.py check: 0 failures for this course; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 8 FIRM found and fixed, 4 SOFT accepted. The FIRMs were 4 day numbers in the scope that disagreed with days.csv; 3 mid-unit days that could not run in 30 minutes (now split half that day and half in a later partner rehearsal); a wrong SI code on day 68; a false "math grade 2 units" on day 320; and a Fluency day in tight unit 17 that used a review form. Files changed: docs/courses/english-language-development-grades-k-to-2/scope-and-sequence.md and data/plans/english-language-development-grades-k-to-2/days.csv. sequence.py and frame.py: 0 failures. Gate: 0 new failing lines. For the layer above: the frame's "days 82 and 83" should read "days 83 and 84".

<!-- read-hashes {"ss:english-language-development-grades-k-to-2": {"docs/courses/english-language-development-grades-k-to-2/scope-and-sequence.md": "00427f4e43653254", "data/plans/english-language-development-grades-k-to-2/days.csv": "07f44f7575b2d97d"}} -->
