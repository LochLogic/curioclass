STATUS: PASS
Line: frame library-and-research-skills-grades-9-to-12 (trusted final read)

Read in full: docs/courses/library-and-research-skills-grades-9-to-12/frame.md, against its frames.csv row (8 units, 72 days, 45 minutes, 0.5 a week, 128 weeks, year) and course-list row (`grade:9|10|11|12`), all 24 owned rows of data/progressions/library.csv for grades 9 to 12, library-excluded.csv, the seven grade 8 rows the Seams table names (one hop), the AASL codes in aasl-words.txt and aasl-2018.txt, CALENDAR.md rule 4 and data/plans/calendar.csv. As found, the frame was sound in its arithmetic, row placement, ownership, handoffs, model threads and safety controls, but it had two hard faults where it contradicted itself. First, the readiness rule says each grade 8 retrieval opens "never a unit's first day", yet g8-multiple-views-gather was placed on day 10, which is unit 2's first day (in three places). Second, check 5 claimed to sample grade 10's unit 3, but both of its sample items are unit 4 content. The read as found was FAIL. Both faults are now fixed in frame.md, so the read is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:143-144, 209, 265 | FIRM | self-contradiction | The Readiness bullet says grade 8 retrievals are "never a unit's first day", but it puts g8-multiple-views-gather on day 10, which is unit 2's day 1. The Seams table and the unit 2 cell do the same | Move that retrieval to day 12 (the practice day whose one-sided paragraph rewrite builds on it). Day 10 keeps the in-band lateral routine retrieval |
| frame.md:281 | FIRM | self-contradiction | Check 5 says "It samples grade 10's units 3 and 4", but both items (a synthesis map and a product label) are unit 4 | "It samples grade 10's unit 4 on new cases: ..." |
| frame.md:317 | SOFT | precision | The g9-lateral-method lean says WH1 unit 1 (weeks 1 to 3) is "the same weeks", but unit 1's lateral days fall in weeks 6 to 13 | "weeks 1 to 3: before this unit's lateral days" |
| frame.md:266, 307 | SOFT | precision | Unit 3 "runs beside ELA's seminar in weeks 1 to 6" and the lean says "the same weeks", but library's seminar (day 24) falls in week 11, after ELA unit 1 | Say the unit opens beside ELA's seminar unit and holds its own seminar in week 11 |
| frame.md:268 | SOFT | precision | Unit 5 "runs while US History I opens its research inquiry in weeks 1 to 4", but unit 5 runs in weeks 2 to 9 | "opens while ..." |
| frame.md:153 | SOFT | arithmetic | "about $22 a year": grades 11 and 12 come to $20 each (the $84 total is right) | "about $20 to $22 a year" |
| frame.md:38-39, 271 | SOFT | consistency | The rule says pairs hold the card on the first practice day, but unit 8 withdraws it on day 64, before its practice day 66 (unit 6 similarly uses the card on day 49 after withdrawing it on day 47) | Say the card is withdrawn on the first inquiry day after the practice day, or name unit 8's withdrawal as day 67 |
| frame.md:83-86 | SOFT | consistency | Evidence says product checks are scored after a draft day, written feedback and a revision, but the grade 10 seminar record is a live record with no revision (only the day 22 rehearsal) | Name the day 22 rehearsal with feedback as the seminar's draft |
| frame.md:289-291 | SOFT | data precision | Grade 12's listed core check weeks (8 to 11, 15, 17 to 21, 23 to 25, 30, 32) are broader than calendar.csv's core-course checks (8, 11, 15, 17, 23, 25, 30, 32). The lists also leave out the health and PE 9 to 12 checks that calendar.csv marks as core (grade 9 week 7; week 16 in every grade; grade 12 week 28), so the grade 10 respond day (week 16) also shares a week with a check. No library check day clashes either way | Refresh the lists from calendar.csv and name which courses count as core |
| frame.md:270 | SOFT | clarity | "the real web only at day 60 or at home": day 60 is the teaching day, not a search day | Name the day meant (or "only at home") |
| frame.md:217 | SOFT | completeness | "each also opens as a retrieval task", but g9-research-question-design (assumed by g10-synthesis-map) has no named retrieval in unit 3 or 4 | Add it to day 19's or day 28's retrieval |

Counts: 2 FIRM, 9 SOFT.

For the layer above: none

For the layers below:
- scope-and-sequence.md lines 46 and 131 (and days.csv if it says the same) place the g8-multiple-views-gather retrieval on day 10. Move it to day 12 to match the fixed frame and the "never a unit's first day" rule.
- The unit 5 plan should not sample unit 3 in check 5, or the frame should name a unit 3 item if the lead wants one.

Checked:
- frames.csv: 8 units, 72 days, 45 minutes, 0.5 a week (18 sessions over 32 weeks), 128 weeks = 4 x 32, term year. Unit days 7+7, 7+7, 5+9, 6+8 = 14 a year and 56 in all, plus 16 check and respond days. frame.py agrees.
- The school-day formula (9n; 9n - 1; 160) gives every stated week: checks in weeks 15/31, 15/31, 11/31, 13/31; respond days in 16/32, 16/32, 13/32, 15/32; units in weeks 2 to 13 and 18 to 29 (grades 9 and 10), 2 to 9 and 15 to 29 (grade 11), 2 to 11 and 16 to 29 (grade 12), day 70 in week 29. All match calendar.csv. Each unit's listed day kinds count to its stated days, and every day reference falls inside its unit.
- All 24 owned rows are placed once (7, 6, 6, 5 by grade) with no intra-grade assumes. All 19 in-band hands_on rows and the 7 grade 8 handoffs match the rows and the 6 to 8 unit numbers.
- 18 owned AASL ids, each the row's un-tilded code, each phrase matching aasl-words.txt and each present in aasl-2018.txt. Every revisited id's owner and grade was verified against library.csv. No `~` code is claimed as owned.
- The model threads (research-cycle, search-plan, lateral-reading, citation) match model_in and model_out.
- Lateral minutes: 39+34+34+34+29+29+39+34+34 = 306 over nine sessions. The 40-minute path gives 9 x 34 = 306. The field study's six 50-minute lessons with about 500 students matches the lens source.
- Check timings: check 4 is 7+10+7+5+6 = 35 minutes; check 8 is 12+14+9 = 35 minutes.
- Supplies total $84. Hours: 13.5 a year and 54 across the band.
- The seven L103 row notes are present. Safety and sensitivity controls match the row teacher notes (no legal advice, no tool-reliability claim, invented hoaxes, privacy, interview consent, stop rule, the 18-or-over consent rule).
- No em dashes, no product or company names, US spelling.
- The fair use index URL and the four-factor and fixation facts are standard.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Readiness retrieval on a unit's first day. Line 143-144 now reads "unit 2's on days 11 (g8-fair-use-basics), 12 (g8-multiple-views-gather) and 13 (g8-diverse-team)". The Seams table (line 209) now reads "unit 2, day 12". The unit 2 cell (line 265) now reads "Opening retrievals (no readiness check): day 10 the lateral routine (unit 1); day 11 g8-fair-use-basics; day 12 g8-multiple-views-gather; day 13 g8-diverse-team."
2. Check 5 sampling. Line 281 now reads "It samples grade 10's unit 4 on new cases: one synthesis map from three sources and one product label."

`frame.py check`: 0 failures. Status flipped to PASS.

Final message to the lead: STATUS PASS. 2 FIRM found and 2 fixed, both self-contradictions: (1) the g8-multiple-views-gather retrieval was on unit 2's first day, against the frame's own "never a unit's first day" rule, and is moved to day 12; (2) check 5 claimed to sample unit 3 but had no unit 3 item. 9 SOFT. For the layer above: none. The scope and sequence still puts that retrieval on day 10 and needs the same move.

<!-- read-hashes {"frame:library-and-research-skills-grades-9-to-12": {"docs/courses/library-and-research-skills-grades-9-to-12/frame.md": "4e705225953e7e7e"}} -->
