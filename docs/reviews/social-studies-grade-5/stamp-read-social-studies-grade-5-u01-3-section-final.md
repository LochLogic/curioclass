STATUS: PASS
Line: section social-studies-grade-5 1.3 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-5/u01-3.md in full and every non-day piece of courses/social-studies-grade-5/u01-3/ (exits.md, key-exits.md, opener.md, research-notes.md, sources-7.md, sources-8.md, sources-9.md), judged against s01.md, days.csv days 7 to 9, items.csv, sources.csv rows s01-07 to s01-09, DEFAULTS.md and UNIT-PLAN.md. As found, the content is accurate. Penn's 1682 Frame II and III (freemen choose the council, one third replaced yearly), Laws XXXIV and XXXV (electors and officers limited to Christians, worship protected for those acknowledging God), the 1629 Massachusetts charter oaths, Virginia's 1619 assembly continuing after 1624, Hutchinson's banishment and Williams's position all agree with their sources. Each day runs 40 minutes (opens_min 20, 18, 20). One hard fault: the day 7 half-slip printed s01-X7b, which items.csv puts in the student-page Exit box and day 7 prints there too. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-5/u01-3/exits.md:26 | FIRM | same item on two pages | s01-X7b (items.csv practice "Exit box") was printed on the day 7 half-slip as well as the student-page Exit box. A child answers it twice and the scored copy is ambiguous. | Removed the X7b block from the half-slip and replaced it with "s01-X7b is in the covered student-page Exit box, not on this slip." The plan's day 7 exit line now says X7a half-slip, X7b Exit box. |
| docs/courses/social-studies-grade-5/u01-3.md:152 | SOFT | stale note | "sources.csv rows still to make", but rows s01-07-* to s01-09-* exist and are checked. | Next edit: drop the clause. |
| docs/courses/social-studies-grade-5/u01-3.md:35 (X7a) | SOFT | weak exit | The stem states both aims, so "compare" can be passed by copying. | Next item revision: give the documents' details, not the aims. |
| docs/courses/social-studies-grade-5/u01-3.md:14 | SOFT | narrower than unit plan | Penn for the whole class matches items.csv s01-Q2b, but s01.md Q2 offers cards 6 to 8 by founder. The fault is above. | See For the layer above. |
| docs/courses/social-studies-grade-5/u01-3.md:28 | SOFT | owner | The section claims Q2 and Q3, but s01.md's Owner column says 1.1. | See For the layer above. |

Counts: 1 FIRM, 4 SOFT.

Items whose printed task or key changed: none in wording. s01-X7b no longer prints on the half-slip (it stays in the Exit box).
For the layer above:
- s01.md Q2 and cards 7 and 8 (Williams, Winthrop) and the X8 Williams and Winthrop options conflict with items.csv s01-Q2b (Penn and card 6 only). Make s01.md Penn-only, or add item rows for the other founders.
- s01.md card 6 says Penn limited "office" to Christians. Law XXXIV also limited electors (items and this plan say so). Correct card 6.
- s01.md Owner column: set Q2 and Q3 to section 1.3.
- s01.md X7 to X9 prose differs from items.csv s01-X7a/X7b/X8/X9. Rewrite it from the rows.
For the layers below: d007 already prints X7b only in its Exit box and generates an X7a half-slip; nothing changes there.

Checked:
- Plan against days.csv days 7 to 9 and s01.md.
- Every exit and the owned Q2 and Q3 keys against items and the built key-exits.md.
- Penn, Williams, Hutchinson, Winthrop and charter facts against sources.csv rows and the Avalon texts as recorded.
- No child reports a belief.
- Minutes per part.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. exits.md: removed the duplicate s01-X7b. u01-3.md day 7 exit line updated.
Checks: unitplan.py PASS (u01-3.md). plan.py shows no line naming u01-3.md. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:1.3": {"courses/social-studies-grade-5/u01-3/exits.md": "41a10ae1996e8b36", "courses/social-studies-grade-5/u01-3/key-exits.md": "5a00b2e953f6b2c8", "courses/social-studies-grade-5/u01-3/opener.md": "49da40a643d82aa8", "courses/social-studies-grade-5/u01-3/research-notes.md": "2e55616320cfa7d1", "courses/social-studies-grade-5/u01-3/sources-7.md": "ec25700560aa5ce1", "courses/social-studies-grade-5/u01-3/sources-8.md": "78c4c730119d988d", "courses/social-studies-grade-5/u01-3/sources-9.md": "af2af32a3880f4f4", "docs/courses/social-studies-grade-5/u01-3.md": "0ea8450a0b1d7b59"}} -->
