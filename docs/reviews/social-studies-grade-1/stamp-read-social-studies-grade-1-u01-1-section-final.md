STATUS: PASS
Line: section social-studies-grade-1 1.1 (trusted final read)

Read cold: docs/courses/social-studies-grade-1/u01-1.md in full and its pieces in courses/social-studies-grade-1/u01-1/ (cards-block-corner, cards-exits-1-2, cards-fact-word, cards-mural-questions, cards-question-board, cards-subjects, family, key-exits-1-2, opener, pictures-two-mural-panels, readiness, record), judged against s01.md, days.csv days 1 and 2, items.csv, wrongs.csv, handbacks.csv and sources.csv rows for the section, DEFAULTS.md and UNIT-PLAN.md. The section agrees with the unit plan on its days, goals, codes, owned items (1 and 2, run on day 9), supporting questions and the days that answer them, the hook and the retrieval. Exits X1, X1b, X2 and X2b match items.csv, and the built key matches the data. Both days add up to 30 minutes. Everything pictured is invented and labeled. Found one FIRM: the error F repair was five minutes here, but four in handbacks.csv, in section 1.2 and in the day 3 row. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u01-1.md:33 | FIRM | contradiction with data and section 1.2 | Error F repair said "Five minutes", but handbacks.csv (s01-X2, Return, 4) and u01-2.md (field 4 and day 3: 3 min retrieval + 4 min repair = 7) give four. | "Five minutes:" changed to "Four minutes:" (done). |
| docs/courses/social-studies-grade-1/u01-1.md:33 | SOFT | muddled error example | Error F's wrong example is "a place name with no past", and its repair asks which subject asks about "before". The X2 right answer is civics (who has the job), so the repair practices history, not the civics link. | Wrong example: "a place word taken for the subject"; repair: a door card and the question "Who opens the door each day?", then ask which way of asking it is and what we need to find out. |
| courses/social-studies-grade-1/u01-1/opener.md:28 | SOFT | stray example | Error F's example ("circles the map and says 'the slide'") matches no card in the section. | Use "A child shows geography for the hallway clock question because it says 'hallway'". |
| courses/social-studies-grade-1/u01-1/family.md:14 | SOFT | differs from unit plan | The at-home idea (point to a group at work) is not the unit plan field 8 home task (child and adult take two real tidy-up roles, then discuss pictured community roles). | Add one sentence: "At home you might also tidy up together, each with one job, and say how each job helps." |
| docs/courses/social-studies-grade-1/u01-1.md:28 | SOFT | data drift (for above) | The plan hears the spoken X1b and X2b from a rotating six; the item rows say "Teacher note: ask 3 to 4 children". | Item rows: drop the teacher note or say "the day's rotating six". |
| (plan.py note, day 2) | SOFT | repair slot (for above) | handbacks.csv routes s01-X1 and s01-X1b to day 2's Reopen at 4 minutes each (8 in a 5-minute part). It is one repair. | handbacks.csv: set the s01-X1b row's minutes to 0, as s01-X2b is. |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: (1) handbacks.csv row 1,2,s01-X1b: minutes 4 to 0, since it is the same repair as s01-X1. (2) items.csv s01-X1b and s01-X2b: replace "Teacher note: ask 3 to 4 children" with the rotating six, which matches s01 field 5. (3) s01.md field 4 look-for 1 says "a school gate with a bell", but items.csv s01-R1 (printed by readiness.md) says "a big painted sun". Make the unit plan say "sun", or the item say "bell".
For the layers below: d001.md: printday notes "names 30, which the day never uses" (30 children, harmless). The day 3 file should carry the four-minute F repair.

Checked:
- Days 1 and 2 against days.csv: kinds, goals, codes, no assessed day, the retrieval note.
- Owned items 1 and 2 (s01-E1, s01-E2) on day 9, against the unit plan.
- Exit wording against items.csv and wrongs.csv; the built key block (not edited).
- Minutes: day 1 = 6+5+7+6+6 = 30; day 2 = 5+8+7+6+4 = 30. The spoken turns fit (6 x 40 s = 4 min; 6 x 30 s = 3 min).
- The hook, the supporting questions and the days that answer them (3, 5 and 8).
- Inventions are labeled. No child reports on home or family. The family note is in English and Spanish.
- Reading load (none). Rotation on the record sheet.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked: (1) u01-1.md field 4, error F row: "Five minutes" changed to "Four minutes".
Checks: unitplan.py PASS (u01-1.md); plan.py shows only the course-wide shape-note FAIL lines for days 1 and 2 (in the stored baseline, on every section of the course) plus notes; printday.py and keypages.py report no FAIL; gate.py reports no new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:1.1": {"courses/social-studies-grade-1/u01-1/cards-block-corner.md": "78589a594b7622e1", "courses/social-studies-grade-1/u01-1/cards-exits-1-2.md": "60bd9d450b27be70", "courses/social-studies-grade-1/u01-1/cards-fact-word.md": "f8f8d0d8f7cb9772", "courses/social-studies-grade-1/u01-1/cards-mural-questions.md": "0851cd8caf677205", "courses/social-studies-grade-1/u01-1/cards-question-board.md": "49ba0d39a8b6b60d", "courses/social-studies-grade-1/u01-1/cards-subjects.md": "c62b4d8af5c30c04", "courses/social-studies-grade-1/u01-1/family.md": "8a0806f210c439f3", "courses/social-studies-grade-1/u01-1/key-exits-1-2.md": "21be974e2d969aaf", "courses/social-studies-grade-1/u01-1/opener.md": "c8a59a0a3bf64b4e", "courses/social-studies-grade-1/u01-1/pictures-two-mural-panels.md": "0354eb28a3ac270f", "courses/social-studies-grade-1/u01-1/readiness.md": "10a8f1e652a1d524", "courses/social-studies-grade-1/u01-1/record.md": "868540cebc014546", "docs/courses/social-studies-grade-1/u01-1.md": "e7a653e69bf64932"}} -->
