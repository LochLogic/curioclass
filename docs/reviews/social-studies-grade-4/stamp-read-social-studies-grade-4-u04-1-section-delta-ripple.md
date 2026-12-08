STATUS: PASS
RIPPLE: yes
Small-change read of section 4.1 after the layer-above pass. s04 field 5 now names section 4.1 as owner of Q6's D1.1 part, and sources.csv adds s04-JOURNAL-ABSTRACT, which checks the Las Casas recorder attribution (opened 2026-12-08). No own file of 4.1 was changed by that pass. As found, three own files still said the attribution was unchecked, and the plan said this section owns no assessment item. Both contradicted the changed unit plan and source rows. All are fixed and re-checked. Exits X60 to X63, the record cells (s04-E6b and s04-E6c included) and minutes still agree with s04 and days.csv.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-4/u04-1.md:23 | FIRM | "Unit assessment items owned: none last taught here" contradicts s04 field 5, where Q6's D1.1 part names section 4.1 as owner. | Now names Q6's D1.1 reader-need part (s04-E6b), last taught on day 60, observed on E60, scored in its own cell on day 78 (done). |
| docs/courses/social-studies-grade-4/u04-1.md:140 | FIRM | "The Las Casas recorder attribution remains browser check" contradicts s04's reserved packet and the new s04-JOURNAL-ABSTRACT row. | Now says the attribution is checked in s04-JOURNAL-ABSTRACT (opened 2026-12-08) and that the Hanover page itself does not state it (done). |
| courses/social-studies-grade-4/u04-1/source-decisions.md:17 | FIRM | Says the attribution remains browser check, against the same rows. | Now only s04-REC62 stays browser check, and the attribution is checked in s04-JOURNAL-ABSTRACT (done). |
| courses/social-studies-grade-4/u04-1/practice-62.md:15 | FIRM | Card 1 still prints "(source to check)" on a claim the layer above now records as checked. Its key, s04-P62-1, names Las Casas as the later recorder. | Removed the mark (done). The credit line keeps Source JOURNAL, whose row now records the supporting source. s04-JOURNAL-ABSTRACT is a teacher reference and is not printed. |
| docs/courses/social-studies-grade-4/u04-1.md:23 | SOFT | Ownership now agrees with s04. This closes the full read's ownership note. | none |

For the lower layers: d062 may still print s04-P62-1's stimulus with "(source to check)", per the full read's lower-layer note. Remove it so the day page matches practice-62.md.

Fixed and re-checked:
1. u04-1.md:23 owner line now agrees with s04 field 5 (re-read).
2. u04-1.md:140 attribution status now agrees with s04 and sources.csv (re-read).
3. source-decisions.md:17 agrees with the plan (re-read).
4. practice-62.md:15 mark removed (re-read).
Checks after the edits: unitplan.py check social-studies-grade-4 gives PASS on every file. printday.py check: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-4:4.1": {"courses/social-studies-grade-4/u04-1/exit-60.md": "2e0cf261e91f4ed4", "courses/social-studies-grade-4/u04-1/exit-61.md": "e94d20e792dc631c", "courses/social-studies-grade-4/u04-1/exit-62.md": "41c0e1c0c2c56314", "courses/social-studies-grade-4/u04-1/exit-63.md": "c8631b69157ed72b", "courses/social-studies-grade-4/u04-1/family.md": "5a11a8070e07be1f", "courses/social-studies-grade-4/u04-1/living-peoples.md": "95c802530ed66841", "courses/social-studies-grade-4/u04-1/opener.md": "93f4abae3fedbd44", "courses/social-studies-grade-4/u04-1/practice-60.md": "ce984c23059a99e8", "courses/social-studies-grade-4/u04-1/practice-61.md": "208ffa5c65e03927", "courses/social-studies-grade-4/u04-1/practice-62.md": "27d795f8a78908f6", "courses/social-studies-grade-4/u04-1/practice-63.md": "6d5840909c90b357", "courses/social-studies-grade-4/u04-1/question-board.md": "2dc2066b9de04992", "courses/social-studies-grade-4/u04-1/record.md": "6b8d5906a61a28d7", "courses/social-studies-grade-4/u04-1/source-decisions.md": "a1553d2eaf433820", "courses/social-studies-grade-4/u04-1/source-log.md": "385b566448727afc", "courses/social-studies-grade-4/u04-1/teacher-key.md": "76d99e95007b2a3b", "courses/social-studies-grade-4/u04-1/voyage-accounts.md": "137c390495115279", "courses/social-studies-grade-4/u04-1/voyage-map.md": "a425aa83e67f0a66", "docs/courses/social-studies-grade-4/u04-1.md": "d030615ddaefbd24"}} -->
