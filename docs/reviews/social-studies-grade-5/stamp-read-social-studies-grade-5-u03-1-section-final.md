STATUS: PASS
Line: section social-studies-grade-5 3.1 (trusted final read)

Read the section plan docs/courses/social-studies-grade-5/u03-1.md in full and every piece in courses/social-studies-grade-5/u03-1/ (opener, question-board, nation-notes, cause-chain, exit-masters, fresh-slips, repair-guide, record, family, key-u3, plus ohio-exit.svg and ohio-base.svg), against s03.md, days.csv rows 27 to 29, items.csv, parts.csv and sources.csv. As found, day 28 taught and carded a Delaware Nation note from a page sources.csv records as not reached (replaced by Delaware Tribe of Indians), and the nation-notes sheet lacked the park refuge and Delaware Tribe notes that P28's key scores. The plan also left out Q3a and Q3b, which parts.csv and days.csv place in 3.1. Both are fixed. The rest agrees with the layers above, and every day fits its 40 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-1/nation-notes.md:14-34; exit-masters.md:38; key-u3.md:29, 453; u03-1.md:37, 87, 130 | FIRM | claim not supported; piece/key mismatch | A Delaware Nation note is cited, but sources.csv s03-lenape says that URL timed out and was replaced. P28's key scores Oneida, park refuge and Delaware Tribe notes, and the sheet printed only two of them (one unreached). | Done: the notes now come from s03-oneida, s03-refuge and s03-lenape-alt with a three-row annotation table; the X28 card and key card note say Delaware Tribe of Indians; the register entry was rewritten from sources.csv; the plan was updated. |
| u03-1.md:33 | FIRM | contradicts data | The plan claims only Q9a and Q9b. parts.csv puts MA.5.T2.1 causes and costs in 3.1, and days 28 and 29 show Q3a and Q3b. | Done: owns Q3a, Q3b, Q9a, Q9b. |
| question-board.md:16 | SOFT | alignment | The answer days list resistance as "32 and 36"; the unit plan says 32, 36 to 37. | Add 37. |
| family.md:12-13 | SOFT | alignment | It leaves out the Native nations' aims and women's work named in unit field 9. | Add one clause. |
| u03-1.md:21, 118 | SOFT | alignment | Hall is called grade 3 review only, but sources.csv s02-hall shows a unit 2 reminder (unit plan: "unit 2's petition"). | Name both. |
| exit-masters.md:53 | SOFT | weak exit | Panel A states debts and defense costs, so X29a is close to read-off. | Optional rewording at the next item pass. |
| question-board.md:24-27 | SOFT | layout | Two annotation rows for sorting three questions; no place for T27's four parts (practice only). | Add rows. |
| key-u3.md:445-525 | SOFT | register | The register leaves out s03-north42 and s03-house42. | Add the two rows. |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: s03-X28 (exit card source sentence), s03-P28 (printed source notes; stem and key unchanged)
For the layer above: (1) s03.md field 10 community sources lists Delaware Nation as reached, and error T uses "the Delaware Nation's account", but sources.csv s03-lenape says that page timed out and was replaced by Delaware Tribe of Indians (s03-lenape-alt, s03-refuge). Change both to the Delaware Tribe of Indians and park refuge notes. (2) s03.md field 5 Owner column reads "section 3.1" for every Q row. Set Q1, Q2a, Q2b to 3.3; Q3a, Q3b, Q9a, Q9b to 3.1; Q3c, Q4a, Q4b to 3.2; Q5, Q6a, Q6b to 3.4; Q7a, Q7b, Q8a, Q8b to 3.5 (parts.csv, days.csv shows).
For the layers below: day 28's file should print the three-note sheet and the new X28 card wording.

Checked:
- Days 27 to 29: kinds, goals, codes, minutes (each 40), exits X27a/b, X28, X29a/b against items.csv word for word.
- Pieces against item keys and steps; record look-fors against steps.
- Facts: Proclamation reservation, Hall 1777 petition, Congress 1765 and Declaratory Act claims; Native nations shown with their own aims, with no allegiance inferred from location.
- Safety and sensitivity: no disclosure, no roles assigned, invented cases labeled.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. Day 28 sources: nation-notes.md, exit-masters.md, key-u3.md (card note and register), u03-1.md (E28, day 28, references, fallback line).
2. u03-1.md field 3 ownership now includes Q3a and Q3b.
Checks: unitplan.py PASS for u03-1.md; plan.py only the baseline shape-note line for days 27 to 29; printday.py and keypages.py no FAIL; gate.py 0 new failing lines, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:3.1": {"courses/social-studies-grade-5/u03-1/cause-chain.md": "83b2e8dea48b6b39", "courses/social-studies-grade-5/u03-1/exit-masters.md": "a7dd05d40d3fd954", "courses/social-studies-grade-5/u03-1/family.md": "7c9b007d5adc8112", "courses/social-studies-grade-5/u03-1/fresh-slips.md": "3fb94e6da97f2637", "courses/social-studies-grade-5/u03-1/key-u3.md": "1d40927ef6aca358", "courses/social-studies-grade-5/u03-1/nation-notes.md": "d491934cceec3a63", "courses/social-studies-grade-5/u03-1/opener.md": "582fce41217139f9", "courses/social-studies-grade-5/u03-1/question-board.md": "0137fdc7bafd33bf", "courses/social-studies-grade-5/u03-1/record.md": "082105d1cb209212", "courses/social-studies-grade-5/u03-1/repair-guide.md": "b18822a971813d10", "docs/courses/social-studies-grade-5/u03-1.md": "78f8ed8fe8a59848"}} -->
