STATUS: PASS
RIPPLE: none
Nodes read: unit:english-language-arts-grade-4:4

Read: the changed lines of docs/courses/english-language-arts-grade-4/s04.md in diff-g4u4b.txt (2 lines, X143 and the W.4.10 line of day 156, not three) and in diff-g4u4.txt (31 lines), with the plan around them. All 33 lines stand in the page. Every changed question, key and wrong answer on them says what its row in items.csv and wrongs.csv says, except line 161, whose key and wrong answer match but whose question does not (finding 2). The new lines for X143 and J1-portfolio match u04-5.md line 45 and u04-7.md line 45. No minutes changed. No em dash in the page. No FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| 1. s04.md:196, D3-who, whose, whom, which, that, where, when, why | SOFT | All eight quotes start "Join using"; the rows start "Fill the blank from the scene. Then join using". The line does say each blank is filled from the scene, so nothing is lost. | On line 196 replace each of the 8 `"Join using` with `"Fill the blank from the scene. Then join using` |
| 2. s04.md:161, A2 (row s04-A2-evidence) | SOFT | Quotes a question no child is asked. The row is scored from the A2 answer. | `"Use two scene details to support your character explanation."` becomes `A2-evidence: "Scored from your A2 character explanation. Write nothing here."` |
| 3. s04.md:195, D2-idiom | SOFT | Same. | `"Record the idiom meaning from the same D2 response."` becomes `"Scored from your D2 door explanation. Write nothing here."` |
| 4. s04.md:197, D1 (row s04-D1-evidence) | SOFT | Same. | `"Support your theme explanation with two scene details."` becomes `D1-evidence: "Scored from your D1 theme explanation. Write nothing here."` |
| 5. s04.md:275, J1 oral record (row s04-J1-oral-record) | SOFT | Same. | `"Keep your earlier speaking record with this release."` becomes `J1-oral-record: "Scored from your day 152 speaking record. Write nothing here."` |
| 6. s04.md:276, J1 process record (row s04-J1-process-record) | SOFT | Same. | `"Keep your dated writing trail with the release."` becomes `J1-process-record: "Scored from your G2 revision record. Write nothing here."` |
| 7. s04.md:108, X120 key | SOFT | Doubled end mark. | `Who could attend the meeting?.` becomes `Who could attend the meeting?` |

Counts: 0 FIRM, 7 SOFT.

Stem check by script (_scratch/keydelta-2026-12-22/chk.py in the worktree): 121 quoted questions in the field 4 and field 5 tables. 108 match their row's stem word for word. 13 do not: the 8 in finding 1 and the 5 in findings 2 to 6. Only line 161 is among today's changed lines (its wrong answer changed, not its question). The D3 keys leave out the row's added sentence, "The scene supplies ...", which is no conflict.

CSV changes for the lead: none.
Fixed: none; no page was edited.
Checked against the text: installments 2, 3, 8, 12, 14, 17 and 20 (last paragraphs), the day 123 and day 137 scenes, the g4-u4-05 reserved ending and the g4-u4-06 garden and composting articles.
Not checked: the text of installment 10 (X132) and the Burn page (X126, C1), where only plan against row was compared; the lines that quote no question (reading records and the E1 code lines); the section plans and day pages beyond the lines named; the layers above.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-grade-4:4": {"docs/courses/english-language-arts-grade-4/s04.md": "6b880ae0f39c1a5f"}} -->
