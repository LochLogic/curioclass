STATUS: PASS
Line: ss english-language-development-grades-9-to-12 (trusted final read)

I read docs/courses/english-language-development-grades-9-to-12/scope-and-sequence.md in full. I read all 640 rows of data/plans/english-language-development-grades-9-to-12/days.csv, scope columns only (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). I checked both against the green frame (frame.md, the frames.csv and course-list.csv rows) and against the 52 owned progression rows (data/progressions/eld.csv, grades 9 to 12). I also read the ELD lens, STANDARD, APPROACH, eld-edges.md and the AGENTS.md read rules, and grepped the 104 WIDA ids. The scope agrees with the frame on all of these: 36 units in order with the frame's names and day spans, 640 days, 45 minutes, 5 sessions a week, 32 weeks a year, and the course-level checks in weeks 17 and 32 (week 16 in grade 12). Every owned row is placed, taught before it is assessed and checked, and every `assumes` order holds. The read found 9 FIRM faults. Three are contradictions between the scope and days.csv, three are wrong content in a day's goal, one is a host used before it opens, one is a false claim about check coverage, and one is a Fluency day that practices forms the course has not taught yet. All 9 are fixed in the scope's home. The SOFTs are kept or accepted. The read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:13 | FIRM | scope vs days.csv count | Says "Fluency is 103 of the 532 teaching days". days.csv holds 93 Fluency days out of 508 teaching days (640 - 88 Check - 44 Respond). | Changed to "Fluency is 93 of the 508 teaching days, about a fifth" (18 percent). |
| scope-and-sequence.md:825 (For the lead item 5) | FIRM | scope contradicts itself and days.csv | Says grades 9 to 11 list carried ids in `codes` "without the progression's `~`". Line 11 and every grades 9 to 11 row of days.csv use `~`. | Rewrote: the carried ids are listed with `~`, and grade 12's owned ids have none. |
| days.csv day 272 (grade 10 day 112); scope:373 | FIRM | host used before it opens; contradicts the frame | Day 112 reads Chemistry unit 9's sea-ice claim. The frame and the scope ("the days that read it sit on or after day 113") say the feedback data start on day 113. | Day 272 now applies the forms to a second claim from Chemistry unit 5's data (retrieved). Day 273 now reads the sea-ice claim on day 113, the day the unit opens, and its codes gain the Interpretive id. The arc was rewritten to match, and "Chemistry opens unit 9 today" now says "on day 113". Kinds are unchanged. |
| scope:295 and days.csv day 187 (grade 10 day 27, note) | FIRM | scope contradicts days.csv | "From here [day 27] the imperial motive source is used", but days 18, 23 and 25 (course days 178, 183, 185) already read and use it. | Both places now say that the account read from day 18 is ELD's own short sourced text, read for its language before the host teaches it, and that the alternate route uses the Industrial Revolution sources alone. |
| days.csv day 19 (unit 1) | FIRM | ladder gap (Fluency on forms not yet taught) | "Practice of forms already met" rehearses dense noun groups and hedged statements. Grade 9 first teaches these on days 27 and 30 (unit 2). | Goal now practices the unit's own forms: past perfect ('had') and a reflective 'looking back, I' clause. |
| days.csv day 522 (grade 12 day 42, unit 30) | FIRM | wrong content | For students on the earthquake and orbits routes, the goal tells them to mark "the chain from farm nutrients to bloom to toxin to plant". | Changed to "its chain of causes". |
| days.csv day 569 (grade 12 day 89, unit 33) | FIRM | wrong content | A speech from ELA unit 6 is said to define 'double consciousness', which is Du Bois's term from day 82. | Changed to "how it defines a key term". |
| scope:767 (Owned codes on a check) | FIRM | false claim | Says unit 9 (SS Argue) is "checked again the next year through ... that year's check". Grade 10 has no SS Argue on any check, because unit 18 is its last unit. | Units 18 and 27 are now named as checked the next year (units 24 and 34). For unit 9's SS Argue the text says it has no grade 10 check and returns on the grade 11 year-end check (unit 24). |
| scope:661 (unit 31 candidate cell) | FIRM | scope vs days.csv | Names day 59 as "the own-course application day". In days.csv, day 59 applies the forms to a second method for the same question, and the own-course method is on days 56 and 58. | Changed to "(days 56 and 58, where each student also explains a method from their own course)". |
| days.csv days 188, 398 | SOFT | punctuation | A period is missing before "On the ... route". | Not fixed (no other edit in these lines). |
| days.csv days 401-402, 558-559 | SOFT | codes incomplete | `skills` lists g11-si-narrate and g12-si-narrate, but `codes` and the scope's checks table give only one SI id. | Accepted. |
| days.csv units 11, 12 | SOFT | skills label | g10-si-explain and g10-si-argue are listed as "begun" where the frame names a review use. This is recorded as chosen in For the lead item 4. | Accepted. |
| scope Shorter path (grade 10 day 130, grade 12 day 92) | SOFT | fold-in rule | The fold-in lists include stage-labeling Understanding days, although the rule says "none a first teaching" (the model is not new on those days). | Accepted. |
| scope:3 | SOFT | stale banner | "Held on C11 ... no expert read" still stands at the top of the page. | Left for the lead. |
| scope Seniors who leave early | SOFT | wording | Days 144 and 147 are called Fluency days "on review forms", but they practice unit 36's own forms. | Accepted. |

Counts: 9 FIRM, 6 SOFT.

For the layer above:
- frame.md, Course-level checks "Weeks" paragraph: "grade 9, 10 and 11's are checked again in the next year's checks through the matching unit" is false for unit 9 (SS Argue), because grade 10's matching unit 18 is on no grade 10 check. It should be corrected the same way as the scope.
- frame.md, unit 11 plans to read an imperial motive account from the start of the unit (days 17 to 30), but World History II unit 3 opens on day 27. The frame's list of units that run a few days ahead of their host (16, 27, 29, 33, 20) should name unit 11 with an "If later" line.
- frame.md, units 4, 14, 23 and 32: the end-of-unit days in the cells and in the Course-level checks table (76 and 77 with respond 78; 73 and 74 with respond 75) are still stale. The scope's For the lead item 1 already records this.

For the layers below: none (no unit plans exist yet).

Checked:
- frames.csv: 36 units, 640 days, 45 minutes, 5 a week, 128 weeks (32 a year). days.csv numbers days 1 to 640 with no gaps, and school_day = day - 160 x (grade - 9) on every row.
- Unit spans, day counts and U/F/A/C/R counts per unit in days.csv match the scope's tables. Unit spans and counts match the frame (154 unit days a year). Week numbers in the tables and headings recomputed correctly.
- Course-level checks are on days 81 to 83 and 158 to 160 (weeks 17 and 32), and on days 78 to 80 (week 16) in grade 12. The unit and id sampling matches the frame.
- End-of-unit Check pairs and respond days close every unit. The moved days for units 4, 14, 23 and 32 are disclosed in For the lead. Unit 28's and 36's draft, feedback and revision days are 11 to 13 and 150 to 152, as the frame says. The senior fold (5 days) matches the frame.
- All 52 owned rows are placed and taught before they are assessed, and each is on an end-of-unit check. Every `retrieves` entry was taught earlier or is a grade 8 row. The rows in the earlier-rows table match `retrieves` on each unit's day 2.
- All 1,000+ codes are valid WIDA ids: `~` on carried ids in grades 9 to 11 and on every SI id, and none on grade 12's owned content ids. Arc day claims (hook, retrieval, Language Dive, SI move, build, independent piece, read, apply, seminar, audience, self-check) all match the days.csv goals.
- Arithmetic: seminars run 10 groups x 6 minutes over two days; fold-ins save 45 minutes and cost 8 (37 net); feedback is 30 drafts x 3 minutes.
- Facts: 'The Cask of Amontillado' 1846; 'An Occurrence at Owl Creek Bridge' 1890; Common Sense 1776; The Souls of Black Folk 1903, chapter 1; Twain's 'Two Views of the Mississippi' 1883; FDR's First Inaugural 1933; Toledo's water event 2014; the 1877 troop withdrawal from the South Carolina and Louisiana statehouses; the false friends actual and eventualmente; the non-cognates aunque/although and demostrar/prove.
- Safety controls: no immigration-status or family question, no translating for others, invented characters and applicants allowed, family notes in English and Spanish, students 18 or over receive their own family note, the paper path, and no tool that records a voice. These match the frame.

Not checked: unit plans, section plans, days, items.

The read found 9 FIRM. Fixed in the scope and re-checked:
1. scope:13: the Fluency count was changed to 93 of 508.
2. scope:825: For the lead item 5 now matches the `~` used in `codes`.
3. days.csv days 272 and 273, with the scope's unit 16 arc and Why this order: the sea-ice claim is now read on day 113, and day 112 works on the unit 5 data.
4. scope unit 11 (Why this order) and days.csv day 187 note: the imperial motive line is corrected.
5. days.csv day 19: the Fluency goal now practices the unit's own forms.
6. days.csv day 522: the earthquake and orbits routes no longer read "farm nutrients".
7. days.csv day 569: 'double consciousness' is removed from the unit 6 speech.
8. scope Owned codes on a check: unit 9's check coverage is now stated correctly.
9. scope unit 31 candidate cell: the day citation now points to days 56 and 58.

SOFT fixes applied: "today" changed to "on day 113" in the unit 16 line that was already being edited. Other SOFTs accepted. sequence.py check: 0 failures; frame.py check: 0 failures for this course; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-development-grades-9-to-12": {"docs/courses/english-language-development-grades-9-to-12/scope-and-sequence.md": "451af4f100fbb404", "data/plans/english-language-development-grades-9-to-12/days.csv": "f1566179760f61c3"}} -->
