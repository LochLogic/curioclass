STATUS: PASS
Line: section social-studies-grade-4 7.1

Read the full section plan docs/courses/social-studies-grade-4/u07-1.md, all pieces in courses/social-studies-grade-4/u07-1/ (cards 137-141, town-pictures, evidence-sheet, exit-137-record, exit-masters, repair-cards, question-board, locator, record, family, opener, teacher-key, group-record, end-record), the five days, s07, the days.csv rows, items.csv, wrongs.csv, handbacks.csv and sources.csv rows for every source used, DEFAULTS, ENGINES and the lens. One FIRM found: the plan's exit keys and wrong answers did not match the data word for word (and X139's wrong letter conflicted with the plan's own hand-off). Fixed in the plan. Mechanical checks: 0 FAIL before and after. The pieces are correct, grade 4 sized, and no child page prints a key. The Joplin claim ("other schools also added shelters") was confirmed against the NIST page; the Nixon 1907 and the Mashpee 1665 dates could not be opened (403 / not in sources.csv).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u07-1.md:27,29,31,33 | FIRM | other (copies of data) | E138 to E141 keys and Wrong lines differ from items.csv/wrongs.csv; E139 wrong marked (A) but data says (I) and the plan's own hand-off sends I to 140 | Replaced with the data words; E139 wrong now "All African Americans had one kind of work." (I) |
| u07-1.md:69 | FIRM | other | Error table row I listed 138 and 141 only, yet E139 wrong is I | Row I now reads "138, 139 and 141" |
| days.csv check_min for 137-141 | SOFT | other | Data part labels/minutes (e.g. 137 "Questions and evidence 10; Regional Voices 10; Evidence selection 6") do not match the plan's parts (8/14/4); both sum to 40 | None here; see layer above |
| cards-138.md (MW-T) | SOFT | content | The 1665 deed date is not in the sources.csv row (only 1685 and 1620) | Data owner adds it; see data fixes |
| cards-141.md (NIX) | SOFT | content | "arriving in 1907" not re-opened (TSHA returned 403); sources.csv says "practice after 1907" | Lead to confirm on the TSHA page |
| evidence-sheet.md vs day student pages | SOFT | other | Two tables (evidence-sheet and page table) for the same annotation | None |

Counts: 2 FIRM (fixed), 3 SOFT.
Items whose printed task or key changed: none (plan copies only; no item row touched).
Data fixes for the lead: sources.csv s07-MW-T: add "1665 deed reserving land, confirmed 1685" to citation/why (the card and plan use 1665). Confirm s07-NIX year (1907 arrival vs practice date).
For the layer above: days.csv check_min for 137-141 could be re-split to the plan's parts (e.g. 137: Warm-up 5; Teach 5; Together 8; On your own 14; Partners 4; Exit 4). Non-blocking; both total 40.
For the layers below: none.
Checked / not checked:
- Checked: plan vs unit plan, days.csv, items, wrongs, handbacks; card facts vs sources.csv; Joplin against NIST page; part minutes (all days 40).
- Not checked: Nixon and Mashpee pages (not reachable or not in data); art; blind keys.
The read found 2 FIRM. Fixed and re-checked: 1. u07-1.md exit keys and wrongs set to data wording; 2. error table row I now includes 139.
Checks after fixes: clean

<!-- read-hashes {"section:social-studies-grade-4:7.1": {"courses/social-studies-grade-4/u07-1/cards-137.md": "1f3eff70432b02da", "courses/social-studies-grade-4/u07-1/cards-138.md": "b71b834dd90f3179", "courses/social-studies-grade-4/u07-1/cards-139.md": "591672d3a96b8e12", "courses/social-studies-grade-4/u07-1/cards-140.md": "dc56d54dc252c81c", "courses/social-studies-grade-4/u07-1/cards-141.md": "84004b74258c1762", "courses/social-studies-grade-4/u07-1/end-record.md": "753ed6281600ebd3", "courses/social-studies-grade-4/u07-1/evidence-sheet.md": "e6731148e1927b9c", "courses/social-studies-grade-4/u07-1/exit-137-record.md": "0de52f17c8a473ab", "courses/social-studies-grade-4/u07-1/exit-masters.md": "d3a5047e732ccfbe", "courses/social-studies-grade-4/u07-1/family.md": "d407144875633b56", "courses/social-studies-grade-4/u07-1/group-record.md": "1d441cd195dbc6be", "courses/social-studies-grade-4/u07-1/locator.md": "ce7ac14257944af2", "courses/social-studies-grade-4/u07-1/opener.md": "d26bcac384be1309", "courses/social-studies-grade-4/u07-1/question-board.md": "44b5c370123d8088", "courses/social-studies-grade-4/u07-1/record.md": "cda1ffaaf0348b43", "courses/social-studies-grade-4/u07-1/repair-cards.md": "da23eb594a0f23b5", "courses/social-studies-grade-4/u07-1/teacher-key.md": "c01b5fd4f65165e3", "courses/social-studies-grade-4/u07-1/town-pictures.md": "b6ce6066cf1942a8", "docs/courses/social-studies-grade-4/u07-1.md": "01adcc17774e8b2b"}} -->
