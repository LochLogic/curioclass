STATUS: PASS
Line: section english-language-arts-grade-2 3.11

Read cold, first read (state bare): the section plan docs/courses/english-language-arts-grade-2/u03-11.md in full, all five pieces (opener, cards-exits-113-116, matched-reading-card-day-113, panel-sheet-days-113-115, task-sheets-day-116), the four days for hand-off, the unit plan s03, the days.csv rows 113 to 116, the items, errors, handbacks and materials rows they use, DEFAULTS, ENGINES, LESSON-DAY and the ELA lens. The plan agrees with days.csv on days, kinds, goals, codes, minutes and exits, and its exit stems and keys match items.csv word for word. Six FIRM faults were found in the plan and pieces (a reversed error definition, a missing "must explain" page, a coverage gap for RI.2.3, a group-name contradiction, a marking contradiction, a reading-load contradiction). All six are fixed in the section's own files. Mechanical checks: 0 FAIL lines before and after.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| opener.md (errors, plain words) | FIRM | content | Error R was written as "a describing word for an action put on a thing", the reverse of the plan table and the unit plan ("Using dusty to describe how it lands is R"). | Now "A describing word for a thing used for an action (R), such as dusty for how a bee lands." |
| u03-11.md section 1 and opener.md | FIRM | content | The plan says "The teacher page must explain: why the same twelve cells are marked on every child and how the panel works". No piece did. | Added "Why the same twelve cells, and how the panel works" to opener.md (the twelve cells, one observation each, panel of ten from the twenty, rotation, one question card each, the teacher's role, no results said to the class). |
| u03-11.md section 1 and 3 (RI.2.3) | FIRM | ladder | The plan listed RI.2.3 on 115 and 116 only, yet kept it "from each child across 113 to 115". The unit plan says "not just today's ten". Children 1 to 20 were never asked to join steps (A100 is day 115 only), so 20 of 30 children had no RI.2.3 evidence. | RI.2.3 now 113 to 116; the 113 and 114 turns carry a 10-second "steps joined with so or because, asked as on day 115" (taken from "thanks and moving" on 113, 25 to 15 s, and from the poster on 114, 40 to 30 s; both turns still 180 s). Evidence lines updated. Day pages changed to match (see the days report). Data change listed below. |
| u03-11.md section 4 | FIRM | other | The "if many" column named a "facts group" and a "process group", but day 116 runs four groups: meaning, sentences, story, media. | Facts and process rows now say "story group"; V, W say "media group"; U names the media group. |
| u03-11.md section 3 and opener.md | FIRM | other | Marking line "Every exit is marked on that scale" against "Check-day reflections and tickets are unscored". | Opener now: "recorded on that scale ... but a Check-day exit is not scored." |
| u03-11.md section 1 and 9, matched-reading card | FIRM | other | "Nothing else printed exceeds a poster label" and "every other stem is read aloud" contradicted a 55-word printed card and the 42-word reader children read. | Reading load now names C2 (about 31 words, counted), the 42-word reader, and says card directions, task sheets and feedback notes are read aloud; the card opens "Your teacher reads these lines aloud." |
| u03-11.md section 1 | SOFT | other | "The other twenty are the panel" against section 5 (ten of the twenty). | Reworded to ten of the other twenty, each child once. |
| u03-11.md section 6, task-sheets-day-116.md | SOFT | other | The piece lists four tasks; the plan and day named three (materials.csv also names three). | Plan and day 116 now name "match the drawing". Data row listed below. |
| u03-11.md section 6, day 116 groups | SOFT | other | "Review reflect, improve, select, arrange, connect, evidence, clarify and revise on the feedback sheet" gives the teacher nothing to do. | Left; delete the sentence at the next edit. |
| u03-11.md section 4, day 116 media group | SOFT | other | Error X (a register error owned by 118) is named on 116 with no row in the table. | Left; add an X row or drop "(error X)". |
| matched-reading-card-day-113.md | SOFT | other | The card says "cycle 19 reader" and never names Dawn in the Garden. | Left; the teacher names it aloud. |

Counts: 6 FIRM, 4 SOFT (all 6 FIRM fixed; SOFT under the 6 limit).
Items whose printed task or key changed: none.
Data fixes for the lead:
- data/plans/english-language-arts-grade-2/items.csv: s03-A100 is day 115 only. For RI.2.3 on 113 and 114 add two rows with the same stem and key (new ids, for example s03-A100c day 113 and s03-A100b day 114), or make A100 usable on 113 to 115.
- days.csv rows 113 and 114: add RI.2.3 to codes and the new item to shows, so the pages and the row agree.
- items.csv: P1 prompts s03-A78, s03-A79, s03-A79b exist on day 113 only, so the poster facts of children 11 to 30 (W.2.7, W.2.8) have no stem on 114 and 115. Add the same three prompts for 114 and 115.
- errors.csv stretch 3, letter R: the error says "An adjective modifies an action" but the example "A slowly slug" is an adverb on a thing. Use "The bee lands dusty" beside "The bee lands gently".
- materials.csv row "task sheets for response groups": note should add "or match the drawing".
For the layer above:
- s03.md exit table rows 113, 114 and 116 (picture exits: "poster labels nectar as food...", "tiny...", "Feedback: Explain where pollen arrives...") differ from items.csv s03-X113 (beetle note), s03-X114 (scratchy) and s03-X116 (beetle lands). Only 115 agrees. Change the three rows to the items.csv stems and keys (evidence: items.csv rows s03-X113, X114, X116).
- s03.md C2 (113): the C2 oral is 5 topic minutes for 30 children, so the oral of children 11 to 30 is heard on 114 and 115, after written feedback. Their independent evidence is the 113 drawing, kept. Say so in the C2 row, or move the oral to a station that fits.
- s03.md marking line "20 after 113, 114 and 115": after each day the teacher owes written feedback on ten talks (12 cells), 30 poem drawings and 30 story drafts. At even a minute each that is about 70 minutes a day, not 20.
- texts/g2-u3-chk-poem.md says "word count: 46"; the poem is 31 words. texts/g2-u3-cr19.md picture line says "pyjamas" (US: pajamas).
For the layers below: none (days read separately; see the days report).
Checked / not checked:
- Checked: plan against s03, days.csv, items, errors, handbacks, materials; exit stems and keys; verse and poem against the unit plan; reader and card against each other; turn arithmetic (180 s each day); block minutes (60 and 60); recorder 10 x 2.5 min; P6 coverage 1 to 30 over 113 to 117; hand-off to 117.
- Not checked: art; every check item key (only the exit and P4 keys read); text 01 facts beyond paragraph 2 of 01-d (matches the key).
The read found 6 FIRM. Fixed and re-checked: (1) opener R definition; (2) opener explains twelve cells and panel; (3) RI.2.3 asked in every child's turn, plan and days 113 and 114; (4) group names in section 4; (5) opener marking wording; (6) reading-load wording in plan and card.
Checks after fixes: clean (daycheck 0 FAIL; dayshape triage ok 110).

<!-- read-hashes {"section:english-language-arts-grade-2:3.11": {"courses/english-language-arts-grade-2/u03-11/cards-exits-113-116.md": "7c0fb4c5e99868ae", "courses/english-language-arts-grade-2/u03-11/matched-reading-card-day-113.md": "58e0a62de4115e25", "courses/english-language-arts-grade-2/u03-11/opener.md": "a73d814da4065931", "courses/english-language-arts-grade-2/u03-11/panel-sheet-days-113-115.md": "a9809124feca983a", "courses/english-language-arts-grade-2/u03-11/task-sheets-day-116.md": "7b48861f24b729f5", "docs/courses/english-language-arts-grade-2/u03-11.md": "efcad761fa797428"}} -->
