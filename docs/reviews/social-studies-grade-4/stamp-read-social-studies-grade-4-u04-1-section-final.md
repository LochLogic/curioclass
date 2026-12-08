STATUS: PASS
Line: section social-studies-grade-4 4.1 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/u04-1.md in full and every piece in courses/social-studies-grade-4/u04-1/ (exit-60 to exit-63 with exit-63-images.svg, practice-60 to practice-63, teacher-key, record, source-log, question-board, voyage-map, voyage-accounts, living-peoples, family, opener, source-decisions), judged against s04.md, days.csv rows 60 to 63, the s04 item rows, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. Days, kinds, codes, goals, exits and minutes agree with days.csv and the unit plan (each day sums to 40). Exits X60 to X63 match their items and keys. As found, the read had 3 FIRM: the unit record had no cell for the D4.1 score s04-E6c, and a teaching card printed a Las Casas recorder claim that its cited source does not support, which the plan itself says stays browser check. All 3 are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u04-1/record.md:69 | FIRM | record step with no place | The unit record has no cell for s04-E6c (D4.1 multiple-source support, scored from the Q6 paragraph). s04 field 5 requires Q6's source support in its own cell, so the D4.1 part had nowhere to be recorded. | Added rows "s04-E6c, 1" and "s04-E6c, 2" from the item's two look-fors (done). |
| courses/social-studies-grade-4/u04-1/practice-62.md:15 | FIRM | claim the source does not support | Card 1 says "Later, Las Casas recorded an abstract" and cites Source JOURNAL (the Hanover excerpt page), which does not mention Las Casas (checked 2026-12-08). The plan (u04-1.md:140) keeps the Las Casas attribution as browser check. | Card now reads "...recorded an abstract (source to check)." (done). |
| courses/social-studies-grade-4/u04-1/source-decisions.md:17 | FIRM | pieces contradict the plan | "No Browser check fact remains" contradicts u04-1.md:140 (s04-REC62 and the Las Casas attribution remain browser check). | Replaced with "The Las Casas recorder attribution and s04-REC62 remain browser check." (done). |
| courses/social-studies-grade-4/u04-1/exit-60.md:13 | SOFT | answer near the stem | "Descendants ask for accurate labels" comes close to X60-2's key, "They need accurate labels". This matches s04's case. | Next edit: say only "Descendants will read the labels." |
| courses/social-studies-grade-4/u04-1/exit-61.md:13 | SOFT | answer near the stimulus | The stimulus names the repair area and the daily winds, so X61-1 can be answered by restating it. | Consider a stimulus that needs one inference step. |
| courses/social-studies-grade-4/u04-1/teacher-key.md:17 | SOFT | key coverage | Keys for P60-5 to P60-7, P61-4 to P61-7, P62-5 to P62-9 and P63-4 to P63-5 appear only in the generated day keys. | Add them to key-pages.csv when the page is next built. |
| courses/social-studies-grade-4/u04-1/source-decisions.md:11 | SOFT | stale job notes | The page keeps notes from an old job ("ready for the answer-key read", "awk is missing", rows dated November 23 while the plan says November 25). | Trim to the current source decisions. |
| docs/courses/social-studies-grade-4/u04-1.md:23 | SOFT | ownership | "None last taught here" is correct, but s04 field 5 names section 4.1 as Owner of every Q item. | Listed for the layer above. |

Counts: 3 FIRM, 5 SOFT.

Items whose printed task or key changed: s04-P62-1 (card 1's stimulus gains "(source to check)"; the stem and key are unchanged)
For the layer above: (1) s04.md field 5, Owner column: replace "section 4.1" with Q1, Q2 and Q5 to section 4.2, Q3 and Q4 to section 4.4, Q6 (E6a to E6c) to section 4.5, as the section plans state. (2) sources.csv s04-JOURNAL: the author field "later abstract by Bartolomé de Las Casas" is not on the cited Hanover page. Add a checked free source for the abstract, for example the introduction of a public-domain translation, or keep it as browser check.
For the layers below: d062 prints s04-P62-1 with the Las Casas claim, so add the same "source to check" mark there. Day pages' generated keys hold the practice items the teacher key omits.

Checked:
- Plan fields against s04 and days.csv 60 to 63: goals, kinds, codes, exits X60 to X63, retrieval on 60 and 62, minutes (5+8+17+5+5 and 5+10+15+5+5).
- Every exit and practice card against its item row and the built key. Wrong answers carry register letters.
- Made-up cases are labeled. No invented Native person or testimony. Taíno content is attributed and in the present tense. The family note offers leave-out and the age-18 rule and asks no disclosure.
- Sources: the Hanover page was checked for Las Casas (absent) and the 13 October cotton exchange (present). The LOC page does not tie Las Casas to the abstract.
- Record cells against every judged component of the unit.
Not checked: day files (d060 was opened only to confirm how practice items print).

The read found 3 FIRM. Fixed and re-checked:
1. record.md: added the two s04-E6c rows.
2. practice-62.md card 1: added "(source to check)".
3. source-decisions.md: the browser-check sentence now matches the plan.
Checks: unitplan.py PASS for s04 and u04-1. plan.py prints no line naming u04-1. printday.py check passes, and keypages.py check gives 0 lines. gate.py has 0 failing findings against the baseline and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:4.1": {"courses/social-studies-grade-4/u04-1/exit-60.md": "2e0cf261e91f4ed4", "courses/social-studies-grade-4/u04-1/exit-61.md": "e94d20e792dc631c", "courses/social-studies-grade-4/u04-1/exit-62.md": "41c0e1c0c2c56314", "courses/social-studies-grade-4/u04-1/exit-63.md": "c8631b69157ed72b", "courses/social-studies-grade-4/u04-1/family.md": "5a11a8070e07be1f", "courses/social-studies-grade-4/u04-1/living-peoples.md": "95c802530ed66841", "courses/social-studies-grade-4/u04-1/opener.md": "93f4abae3fedbd44", "courses/social-studies-grade-4/u04-1/practice-60.md": "ce984c23059a99e8", "courses/social-studies-grade-4/u04-1/practice-61.md": "208ffa5c65e03927", "courses/social-studies-grade-4/u04-1/practice-62.md": "1f79e1b9acae10db", "courses/social-studies-grade-4/u04-1/practice-63.md": "6d5840909c90b357", "courses/social-studies-grade-4/u04-1/question-board.md": "2dc2066b9de04992", "courses/social-studies-grade-4/u04-1/record.md": "6b8d5906a61a28d7", "courses/social-studies-grade-4/u04-1/source-decisions.md": "0de5ea4c16905dc4", "courses/social-studies-grade-4/u04-1/source-log.md": "385b566448727afc", "courses/social-studies-grade-4/u04-1/teacher-key.md": "76d99e95007b2a3b", "courses/social-studies-grade-4/u04-1/voyage-accounts.md": "137c390495115279", "courses/social-studies-grade-4/u04-1/voyage-map.md": "a425aa83e67f0a66", "docs/courses/social-studies-grade-4/u04-1.md": "fc8302965bbab1d1"}} -->
