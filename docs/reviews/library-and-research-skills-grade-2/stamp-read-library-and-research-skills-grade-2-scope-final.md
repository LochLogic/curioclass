STATUS: PASS
Line: ss library-and-research-skills-grade-2 (trusted final read)

Read cold: docs/courses/library-and-research-skills-grade-2/scope-and-sequence.md in full and every row of data/plans/library-and-research-skills-grade-2/days.csv (scope columns only), against frame.md, the course's frames.csv and course-list.csv rows, the nine grade 2 rows of data/progressions/library.csv (library-excluded.csv has no grade 2 entry), the AASL codes named, the grade 2 calendar rows and the host and lean courses' days.csv placements. Units, spans, check and respond days, retrievals, card withdrawal, assessments, minutes and safety controls match the frame. All nine rows are placed, taught before they are assessed, and the two owned ids are checked alone. The read found three FIRM: two stale or wrong facts in the scope and a day 10 shelf that did not match the frame's printed mini-books. All three are fixed. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:137-139 | FIRM | contradicts frame | Says ss2-two-accounts is later "than the frame's table says ... (the frame said 18 to 23, overlapping)". The frame's Cross-subject table now says "taught weeks 22 to 23", so the claim is false. | Changed it to "Two leans come later, as the frame's table says: ... weeks 22 to 23 and ela:e2-compare-texts in weeks 25 to 32 (ELA unit 4 by its days)" |
| scope-and-sequence.md:200 | FIRM | wrong fact | Week 27 is said to hold "two arts courses' checks". calendar.csv shows one, theater, and the frame also says one. | Changed it to "one arts course's check (theater)" |
| days.csv day 10 (and day 7), scope :86-87 | FIRM | contradicts frame; cannot run as written | The frame puts 6 to 8 printed fossil and earth mini-books with call labels on unit 2's shelf, and says no day needs a trade book. Day 10's stand-alone used "the class book corner's information books", which the invented catalog cards cannot find. Days 7 and 10 also did not list the mini-books in their supplies. | Day 10's note now names "the 6 to 8 printed fossil and earth mini-books on the shelf", and its supplies list them. Day 7's supplies now list them too. The scope's unit 2 arc now says the catalog and the shelf hold the 6 to 8 printed mini-books |
| scope-and-sequence.md:41-43 | SOFT | precision | "the gate notes it as a Fluency day's first code". The gate actually notes it as the first day for ~AASL.I.A.2, which is the second code that day. | Accepted |
| scope-and-sequence.md:62 | SOFT | precision | s2-water-where is given as weeks 1 to 4. Its days fall in weeks 2 to 4. Day 4 is still in step. | Accepted |
| days.csv day 24 | SOFT | design | The say-back is marked on the day it is first done. The frame places it there and the day is an inquiry day, not a show-me day. | Accepted |

Counts: 3 FIRM, 3 SOFT.

For the layer above: none.
For the layers below: no unit plans exist yet. s02 should use the 6 to 8 printed mini-books as the day 7, 8 and 10 shelf, with any room books only as additions.

Checked:
- 29 days numbered 1..29 with no gaps. Units 1-6, 7-12, 15-20 and 21-26 make 24 unit days. Checks are days 13 and 27, respond days 14, 28 and 29. This matches frames.csv (4 units, 29 days, 25 min, 1 a week, 29 weeks).
- school_day = 5n for every day, so day n falls in week n. Weeks 13 and 27 hold no grade 2 core check. Week 14 is social studies, 28 is science, 29 is math. Week 27 holds ELD, health, PE and theater (calendar.csv).
- Kinds and assess values match the frame: 'end' on days 5, 11, 19 and 25, 'course' on 13 and 27. Cards are withdrawn on days 4, 10, 18 and 24.
- Retrievals match the frame's Seams table (days 2, 3, 8, 9, 16, 17, 22, 23, 24) and the retrieves column.
- Assessment minutes against 19 working minutes: day 5 is 14, day 11 is 14, day 13 is 14, day 19 is 16, day 25 is 18, day 27 is 18. Day 22 is 3+4+8+3 = 18.
- All nine grade 2 rows are placed. The owned ids AASL.IV.A.2 and AASL.VI.B.2 are checked alone and sampled on the checks. Every ~ code is in the rows. All 15 codes exist in aasl-2018.txt. No ~ code is counted as completed.
- Host and lean weeks were checked against the other courses' days.csv: e2-wh-questions weeks 1-16, e2-text-features and e2-author-purpose weeks 10-12, e2-research 18-24, e2-compare-texts 25-32, ss2-map-parts 1-5, ss2-source-maker 2-8, ss2-two-accounts 22-23, ss2-family-interviews 23-26, s2-plant-needs-test 16-19, s2-seed-pollinator-model 23-25. Days 4, 10, 18 and 23 are in step with their hosts.
- Safety controls match the frame and the rows:
  - the device is optional on day 7, with the stop rule;
  - invented pages are on paper and there is no open search;
  - the interview limits are APPROACH item 8, with a practice card and a printed credit;
  - shaming is avoided, and a "person who knows" is school staff;
  - case sets are neutral (turtle lifespans and pumpkin sizes by kind are true).
- sequence.py check shows 0 failures (one note, on day 2's ~AASL.I.A.2, which the scope explains). frame.py check shows 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md unit 3 Leans: removed the stale "frame said 18 to 23" claim.
2. scope-and-sequence.md Course-level checks paragraph: "two arts courses' checks" is now "one arts course's check (theater)".
3. days.csv day 10 note (stand-alone set and supplies) and day 7 note (supplies) now name the 6 to 8 printed fossil and earth mini-books. The scope's unit 2 arc now says the catalog and the shelf hold them.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:library-and-research-skills-grade-2": {"docs/courses/library-and-research-skills-grade-2/scope-and-sequence.md": "0e33f7c656433e74", "data/plans/library-and-research-skills-grade-2/days.csv": "2d55e0b2ef796e97"}} -->
