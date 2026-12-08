STATUS: PASS
Line: section social-studies-grade-3 3.1 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u03-1.md in full and all 14 pieces in courses/social-studies-grade-3/u03-1/: blank-day50-record, blank-school-needs-day49, blank-wonder-day49, cards-board-day50, cards-day51-resources, cards-day52-work, cards-exits-49-52, cards-needs-day49, cards-sort-day50, family, key-exits-49-52, opener, readiness and record. I judged them against s03.md, days.csv days 48 to 52, the s03 rows of items.csv and the rules. As found, the read was a FAIL with 5 FIRMs. The plan disagreed with items.csv and its own pieces on which items it owns, which exit cases it uses and E51's error letter. The day 50 repair broke the unit plan's more-than-a-third rule. The day 50 record had no place for the reasons that Q11 scores. Exit timing, safety (no worker named without agreement, no family disclosure) and the family note are sound. Every day sums to 40 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-1.md:5 | FIRM | plan contradicts pieces | Header names "the potter and window cleaner, the bicycle repairer" as exit cases. The cards are the potter and plumber and a garden-cart repairer. | Changed to "the potter and plumber, the garden-cart repairer" (done) |
| u03-1.md:27 | FIRM | contradicts data | Says "none numbered here", but items.csv puts Q10 and Q11 in unit 3.1 | Now "Q10 (D1.1, judged from the day 49 exit) and Q11 (D1.2, judged from the day 50 record)" (done) |
| u03-1.md:32 | FIRM | copy of data | E51 files the wrong answer "The water" under A. wrongs.csv and the key file it under U, and the answer wording differs from the item. | Changed to (U) and the item's answer wording (done) |
| u03-1.md:79 | FIRM | contradicts layer above and itself | The day 50 repair always gives the more-missed gap to the whole class. Unit plan field 4, rule 6 and the plan's own Y row send a gap to the whole class only when more than a third missed it. | Rewritten: a gap missed by more than a third goes whole class (one linked sequence if both gaps do); a gap missed by a third or fewer goes to a named group of up to 6 at the side table (done) |
| blank-day50-record.md:18; u03-1.md:35 | FIRM | record step with no place | Q11 and look-for (3) score a reason for each reading of "needs". The sheet and frame have no space for reasons. | Added "One way: ___ because ___ / Another way: ___ because ___" to the sheet and the frame (done) |
| record.md:19 | SOFT | clarity | "Exits ... are heard from the day's six" reads as if only six children do the written exits | Say that every child writes the exit and the teacher hears six aloud |
| items.csv s02-R9 to s02-R10c | SOFT | data | Readiness rows are coded D1.1.3-5, not ss1-choices and ss1-saving | For the layer above |
| s03.md field 5 Q3 | SOFT | data vs unit plan | Unit plan says section 3.1 owns Q3; items.csv puts it in 3.2 | For the layer above |
| cards-exits-49-52.md:37 | SOFT | weak exit | The card says almost word for word which business divides the tasks (E52) | Let the shop line carry the detail, without "each do one task on the same book" |
| s03.md exit table days 50, 51 | SOFT | layer drift | Unit plan prompts (loaf and bicycle; bicycle repairer) differ from the section's cases (potter and plumber; garden carts). items.csv follows the section. | For the layer above: align the unit plan prompts |
| plan.py | SOFT | gate | "FAIL shape-note" for days 49 to 52 (course-wide rule, 91 lines in the course) | Add a "Shared shape" note when the course adopts it |

Counts: 5 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: s03.md field 5: make Q3's owner "section 3.2" to match items.csv. Recode items s02-R9 to s02-R10c to ss1-choices and ss1-saving codes. In s03.md's daily exit table, change days 50 and 51 to the potter and plumber and the garden-cart repairer.
For the layers below: none

Checked:
- Plan against s03.md fields 4, 5 and 6 and days.csv days 48 to 52 (goals, codes, notes, retrieval, readiness reteach)
- Every exit card against items.csv and its built key
- Rule 4 (no reused case), reading load, sensitivity (no worker named, no family disclosure), family note in English and Spanish
- Minutes for each day (40 each)
Not checked: day files.

The read found 5 FIRM. Fixed and re-checked:
1. u03-1.md header exit cases now match the cards.
2. u03-1.md field 3 now names Q10 and Q11 as owned.
3. u03-1.md E51 now uses the item's answer and the U letter.
4. u03-1.md day 50 repair now follows the more-than-a-third rule.
5. blank-day50-record.md and the plan's frame now have a "because" for each reading.
Checks: unitplan.py PASS for s03.md and u03-1 to u03-5; plan.py names this section only in course-wide "FAIL shape-note" lines (91 in the course, present before this read; listed as SOFT); printday.py and keypages.py no FAIL; gate.py against its stored baseline: 0 failing findings, 0 new note lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:3.1": {"courses/social-studies-grade-3/u03-1/blank-day50-record.md": "b98f60155c4efda3", "courses/social-studies-grade-3/u03-1/blank-school-needs-day49.md": "b6f9f5ad8365a62c", "courses/social-studies-grade-3/u03-1/blank-wonder-day49.md": "3cff32b5b9b7cfcf", "courses/social-studies-grade-3/u03-1/cards-board-day50.md": "47a2e53c9779db45", "courses/social-studies-grade-3/u03-1/cards-day51-resources.md": "12e1643c213d9a7a", "courses/social-studies-grade-3/u03-1/cards-day52-work.md": "6572058e9e08f31a", "courses/social-studies-grade-3/u03-1/cards-exits-49-52.md": "bab1d7e77cd27573", "courses/social-studies-grade-3/u03-1/cards-needs-day49.md": "5bde55edbf619672", "courses/social-studies-grade-3/u03-1/cards-sort-day50.md": "991f660ca56d6d27", "courses/social-studies-grade-3/u03-1/family.md": "6c64894133e393c4", "courses/social-studies-grade-3/u03-1/key-exits-49-52.md": "4c594036f72c5db4", "courses/social-studies-grade-3/u03-1/opener.md": "9ad016d431292bb1", "courses/social-studies-grade-3/u03-1/readiness.md": "5bf384576873d7ae", "courses/social-studies-grade-3/u03-1/record.md": "183ed16c52c2b861", "docs/courses/social-studies-grade-3/u03-1.md": "9fa17cd0e23b8089"}} -->
