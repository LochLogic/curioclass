STATUS: PASS
RIPPLE: yes (d009.md leans on the changed u01-3.md and sources-9.md; it already prints the Dutch context the fix adds)
Line: section social-studies-grade-5 1.3 (trusted final read)

Read in full: docs/courses/social-studies-grade-5/u01-3.md and its pieces (opener.md, exits.md, key-exits.md, research-notes.md, sources-7.md, sources-8.md, sources-9.md), against s01.md, the unit 1 rows of days.csv, items.csv, wrongs.csv, materials.csv, handbacks.csv and sources.csv, the scope and frame lines for unit 1, DEFAULTS.md and the social studies lens. Exit copies (X7a, X7b, X8, X9) match items.csv and wrongs.csv word for word; key-exits.md matches the generated keys; Penn's Frame II/III, Laws XXXIV/XXXV, the 1629 Massachusetts charter oath clause, Hutchinson's banishment and Virginia's 1619/1624 record are right. Each day fits 40 minutes (10+10+9+5+6, 10+8+10+5+7, 10+10+9+5+6; opens_min 20, 18, 20 match). As found the read had 2 FIRM: the plan told the teacher to explain Penn's Laws XXXIV/XXXV (card 6, reserved for Q2) against the opener and s01.md, and day 9 left the goal's "though other nations explored too" without any practice or record, against s01.md's day 9 practice shape and its Dutch decision. Both fixed in the section's own files.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u01-3.md:16 | FIRM (fixed) | contradiction | "Teacher explains ..." then gives Laws XXXIV/XXXV, so a teacher teaches card 6's content before day 13; opener.md:13 holds "voting/worship limits for Q2"; s01.md: "Never rehearse these cards". | Now: explains using day 7's teaching records only; "Teacher background, held for card 6 and never taught before day 13: Penn's 1682 law XXXIV ...". |
| docs/courses/social-studies-grade-5/u01-3.md:122-123; courses/social-studies-grade-5/u01-3/sources-9.md:22 | FIRM (fixed) | contradiction, gap | days.csv day 9 goal: "Why English language and political ideas most shaped the later country, though other nations explored too" (shows: "though other nations explored too = s01-Q3"). s01.md asks for a comparison of which nations explored, and "Use Dutch-to-English New York on day 9". The section and sources-9 had no other colonial power. | sources-9 adds "Another colonial power": New Netherland was a Dutch colony in 1642 (s01-09-dutch, an existing checked row), and other European nations explored and built colonies too. The day 9 plan reads the Dutch context separately; pairs note which colonial power each record names and where a record shows a government continuing. |
| docs/courses/social-studies-grade-5/u01-3.md:95,99,115,131 | SOFT | check | plan.py shape-note FAIL on days 7, 8 and 9 (already in the baseline): the day blocks write "Shape:", and the check wants bold "**Shape**" or "Shared shape". | Write "**Shape:**" in the four day-block lines. |
| courses/social-studies-grade-5/u01-3/sources-7.md:13-21 | SOFT | teaching | All the aim fragments are religious or civic. X7a brings in a profit aim that no day 7 fragment shows, so sorting "different aims" (error D) is thin. | Add one economic-aim fragment from a colony other than Virginia, with a sourced row. |
| docs/courses/social-studies-grade-5/u01-3.md:101 | SOFT | short path | Day 8 is "compressible (shorter block)". The scope folds it into day 7, but the plan gives no folded version. | Add one line on what day 7 carries when day 8 folds. |
| docs/courses/social-studies-grade-5/u01-3.md:113 (s01-X8) | SOFT | item | The stem supplies the finding almost word for word, so a child can pass by copying. The stem was not changed. | For the blind key reader. |
| docs/courses/social-studies-grade-5/u01-3.md:152 | SOFT | sources | The source handoff does not list s01-09-dutch, which day 9 now uses. | Add it to field 11. |
| docs/courses/social-studies-grade-5/u01-3.md:122-124 | SOFT | practice shape | s01.md's day 9 practice is "on a map". The section uses sheet records, because the only atlas belongs to day 10. | Add a simple outline map to sources-9 if a sourced one is made. |

Counts: 2 FIRM (both fixed), 6 SOFT.

Items whose printed task or key changed: none
For the layer above: s01.md Q3 look-for "other influences acknowledged" and the field 7 row "Q3 institutional cause; other influences" still score a component that items.csv s01-Q3 steps ("Institutional mechanism | Lasting use, not exploration alone", per the owner's answer that Q3 steps score only what the stem asks) no longer score. Change both to "lasting use, not exploration alone".
For the layers below: d009.md leans on the changed sources-9.md and u01-3.md. It already prints the Dutch block, so no change is expected; check it at its next read.

Checked: data copies; the facts of the pieces (Penn, the 1629 charter, Hutchinson, Virginia); keys credit every right answer; one ask per exit; each exit is taught before it is assessed (except the profit aim, a SOFT); minutes; no disclosure of belief or family; repair routing against handbacks.csv.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u01-3.md:16: the Penn Laws XXXIV/XXXV text is now teacher background, held for card 6.
2. sources-9.md "Another colonial power" block, and u01-3.md day 9 parts "Explain continuity" and "Sequence work".
Checks: unitplan.py PASS u01-3.md. plan.py: only the 3 shape-note lines from the baseline. gate.py --course social-studies-grade-5: 0 failing, 0 new failing lines, notes only. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:1.3": {"courses/social-studies-grade-5/u01-3/exits.md": "41a10ae1996e8b36", "courses/social-studies-grade-5/u01-3/key-exits.md": "5a00b2e953f6b2c8", "courses/social-studies-grade-5/u01-3/opener.md": "49da40a643d82aa8", "courses/social-studies-grade-5/u01-3/research-notes.md": "2e55616320cfa7d1", "courses/social-studies-grade-5/u01-3/sources-7.md": "ec25700560aa5ce1", "courses/social-studies-grade-5/u01-3/sources-8.md": "78c4c730119d988d", "courses/social-studies-grade-5/u01-3/sources-9.md": "0b9470e5258e0fc0", "docs/courses/social-studies-grade-5/u01-3.md": "24b68de750333960"}} -->
