STATUS: PASS
Line: section social-studies-grade-4 5.6 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-4/u05-6.md and its 33 pieces in courses/social-studies-grade-4/u05-6/. These include the opener, teacher-key, checklist, end-check, the assessment context, maps, B, river inset and grid, cards, practice, exits, sources and stimuli for days 98 to 101, fresh-attempt, group-records, and the course-level check 2 pieces (sources-104, sources-105, key-checks-104-106, record-checks-104-106, fresh-106). I judged them against s05.md, days.csv rows 98 to 106, the items.csv rows for unit 5, the scope, frame, DEFAULTS, UNIT-PLAN and the lens.

These agree with the layers above: the exits E98 to E101; Q9 ownership; day 102's minutes (1+3+4+3+2+2+4+5+4+8+4 = 40); day 103's 5/20/10/5; the R103 components; and the sensitivity controls. Facts checked include the 1917 Virgin Islands purchase, Polk's May 11, 1846 wording (verified on the Avalon text), the 21,269 signatures on the Hui Aloha Aina petition, the July 7, 1898 joint resolution, Public Law 103-150, the 1820 law and its 1854 repeal, and the course-check facts (Page-Ladson 14,550 years, Columbus to Santangel, February 15, 1493, Cabot's grant of March 5, 1496).

Found: six FIRMs, each a contradiction with the layer above. All are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u05-6.md:165 | FIRM | contradicts layer above | Day 102 after-class marking is given as "two minutes each, sixty minutes for thirty". s05.md field 7 and days.csv say four minutes, 120 for thirty. | "After-class marking: four minutes each, 120 minutes for thirty, untested." (done) |
| courses/social-studies-grade-4/u05-6/opener.md:54 | FIRM | contradicts layer above | Same sixty-minute day 102 marking claim. | "about four minutes per child, 120 minutes for thirty, untested" (done) |
| docs/courses/social-studies-grade-4/u05-6.md:64 | FIRM | contradicts layer above | The 103 groups add N, S and M to the groups. s05.md field 7 sets four groups (B/L/I/P; A/C/E/F/H/O/T; D/G/K/Q; J/R) and says "N, M, S and U use the written move". | Group line now copies the unit plan's groups and adds "N, M, S and U use the written move." (done) |
| courses/social-studies-grade-4/u05-6/group-records.md:12-22 | FIRM | contradicts layer above | The four group records were access, sources, residence and continuity, and they sent I and J to written moves. That puts S and M in groups and leaves the unit plan's consent/coercion and effects groups out. | Reorganized under the unit plan's four groups: I/F marking goes to consent and coercion, the ferry to mechanism and order, the gate notices to sources and claims, and E marking to effects. Residence and continuity become written moves for N, M, S and U. No record text and no item id changed. (done) |
| docs/courses/social-studies-grade-4/u05-6.md:157,172 | FIRM | claim the layer above does not support | "overriding copied three-gain goal" and "The unchanged scope goal names three gains". The scope (day 102 bullet) and the days.csv goal both say four gains. | "Four gain rows." and "The scope goal, the section check and data all ask four gains." (done) |
| courses/social-studies-grade-4/u05-6/assessment-context.md:13 | FIRM | contradicts layer above | "Students supply the national parties" and bare method cards. s05.md's packet A gives "Louisiana, France's claim, 1803" and "Alaska, Russia's claim, 1867", plus method cards "agreement with Britain" and "war with Spain ended by the Treaty of Paris". The Q2 keys then demand recalled parties. | Labels and method cards now copy the unit plan's packet A, and the sentence about supplying parties is cut. (done) |
| courses/social-studies-grade-4/u05-6/exit98-record.svg (via exit-098.md:19) | SOFT | give-away (part) | The map label "Caribbean Sea" answers the sea blank, which X98-1's look-for counts. The location judgment (circle the shaded islands) is still real. | Drop the sea blank, or remove the sea label from the record. |
| courses/social-studies-grade-4/u05-6/teacher-key.md:22-23 | SOFT | error letter | X98-1's wrong answers are filed as E (Mexico's boundaries) and as midpoint placement. s05.md codes E98 "E and F". Neither letter describes a sea-location or year-spacing error. | Listed for the layer above. |
| courses/social-studies-grade-4/u05-6/teacher-key.md:26 | SOFT | error letter | P98-1's spacing wrong is filed under H (chronology proves cause). | Item row: refile. |
| courses/social-studies-grade-4/u05-6/exit-099-stimulus.md:14, exit-100-stimulus.md:14 | SOFT | credit | "Map shapes: United States Geological Survey" is printed on invented schematics. | "Original schematic, ours." |
| courses/social-studies-grade-4/u05-6/sources-104.md etc. | SOFT | home | The course-level check 2 pieces (days 104 to 106, unit C) live in this section's folder and node. The days have no section, so they were read for facts and safety only. | The lead decides whether they get their own node. |

Counts: 6 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: s05.md, E98 row "E and F", and wrongs.csv for s05-X98-1 file a sea-location error and a year-spacing error under letters that do not describe them (E is Mexico's borders; F is Texas sequence). Either add register letters for "map location misread" and "equal years not equal gaps", or refile. Also refile wrongs.csv for s05-P98-1 (H).
For the layers below:
- d102.md line 25, "Do not supply national parties", now disagrees with packet A as fixed (France's and Russia's claims and the method-card parties are read).
- d103.md, Feedback and Groups: it still runs groups as access, sources, residence and continuity, with I and J as written moves. It should follow the unit plan's four groups, as group-records.md now does.

Checked:
- The plan against s05.md: exits, Q9 ownership, the assessment packet A to G, field 7 marking and groups, and the closing day.
- Day rows against days.csv and the scope.
- Key blocks against items.csv, and every exit, fresh and group item for one ask, give-aways and fair keys.
- Assessment context facts and the Polk quotation, verified at the source.
- Sensitivity, and time for thirty.
- unitplan.py (u05-6 PASS), plan.py (no FAIL naming 5.6 or days 98 to 103), printday.py, keypages.py, gate.py.

Not checked: day files, except d102 and d103 opened to confirm findings. The course-level check 2 pieces were not judged against a parent plan. I did not read the progression rows in depth.

The read found 6 FIRM. Fixed and re-checked:
1. u05-6.md day 102: marking time is now four minutes each, 120 for thirty.
2. u05-6/opener.md: the same marking-time fix.
3. u05-6.md field 4: the 103 groups now match the unit plan, with N, M, S and U as written moves.
4. u05-6/group-records.md: reorganized under the unit plan's four groups; no record text or ids changed.
5. u05-6.md day 102: the false "scope names three gains" statements are replaced with four gains.
6. u05-6/assessment-context.md: packet A labels and method cards now match the unit plan.

Checks: unitplan.py PASS for u05-6.md. plan.py: no failing line names 5.6. printday.py: every check item prints on its own day's page. keypages.py: 0 lines. gate.py --course social-studies-grade-4: 0 new failing findings, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:5.6": {"courses/social-studies-grade-4/u05-6/assessment-a-river.md": "8f07f669438ac60c", "courses/social-studies-grade-4/u05-6/assessment-b.md": "21340e8e5b44e3b4", "courses/social-studies-grade-4/u05-6/assessment-context.md": "c61d46f1a7c69dda", "courses/social-studies-grade-4/u05-6/assessment-grid.md": "839415b5e262abd7", "courses/social-studies-grade-4/u05-6/assessment-maps.md": "0d89f7c7491c41c0", "courses/social-studies-grade-4/u05-6/cards-098.md": "ff3658d1cb7217e2", "courses/social-studies-grade-4/u05-6/cards-099.md": "7a8db809e6011e61", "courses/social-studies-grade-4/u05-6/cards-100.md": "b1a39ae83b09fc8a", "courses/social-studies-grade-4/u05-6/cards-101.md": "1adc1b01d1695d8e", "courses/social-studies-grade-4/u05-6/checklist.md": "afa452409bbde7d2", "courses/social-studies-grade-4/u05-6/end-check.md": "ff7ca4bdd9e73e37", "courses/social-studies-grade-4/u05-6/exit-098-sources.md": "731cda9c65cc9195", "courses/social-studies-grade-4/u05-6/exit-098.md": "718c3a4a582c4bf8", "courses/social-studies-grade-4/u05-6/exit-099-sources.md": "c0fc2efa463bdd41", "courses/social-studies-grade-4/u05-6/exit-099-stimulus.md": "251c7a7e176a23c4", "courses/social-studies-grade-4/u05-6/exit-099.md": "249f73998f1ac759", "courses/social-studies-grade-4/u05-6/exit-100-sources.md": "1bef6000e230f2cb", "courses/social-studies-grade-4/u05-6/exit-100-stimulus.md": "4011b0654ac32bb7", "courses/social-studies-grade-4/u05-6/exit-100.md": "0c5752923c375abb", "courses/social-studies-grade-4/u05-6/exit-101-sources.md": "e660af5653e1c6f0", "courses/social-studies-grade-4/u05-6/exit-101.md": "3fa81f64ef957a20", "courses/social-studies-grade-4/u05-6/fresh-106.md": "18ddf532e7067527", "courses/social-studies-grade-4/u05-6/fresh-attempt.md": "cc97d082a79ba1d8", "courses/social-studies-grade-4/u05-6/group-records.md": "6d7dd1f22eaae61e", "courses/social-studies-grade-4/u05-6/key-checks-104-106.md": "b1944a854d1a7f2e", "courses/social-studies-grade-4/u05-6/opener.md": "03821c799c2a0655", "courses/social-studies-grade-4/u05-6/practice-098.md": "8c9ca5af2764b8cf", "courses/social-studies-grade-4/u05-6/practice-099.md": "179d4b0a2dcbe4c4", "courses/social-studies-grade-4/u05-6/practice-100.md": "ccddca50613e0c9e", "courses/social-studies-grade-4/u05-6/practice-101.md": "b4b37be2c2b4cfe9", "courses/social-studies-grade-4/u05-6/record-checks-104-106.md": "67679ab83b3ebe0b", "courses/social-studies-grade-4/u05-6/sources-104.md": "4a84f34bd3124a54", "courses/social-studies-grade-4/u05-6/sources-105.md": "e1b908beafa4c87f", "courses/social-studies-grade-4/u05-6/teacher-key.md": "be92fa5ba6030d26", "docs/courses/social-studies-grade-4/u05-6.md": "0c0509f794a9e06b"}} -->
