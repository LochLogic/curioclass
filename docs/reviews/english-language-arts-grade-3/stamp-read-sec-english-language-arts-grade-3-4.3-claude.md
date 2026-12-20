STATUS: PASS
Line: section english-language-arts-grade-3 4.3

Re-check after the data pass (2026-12-20): Log item 24 touches this section and I confirmed each change. (a) items.csv s04-P130-14 now reads: Read: "Water pollution happens when harmful things get into water." Draw one example of pollution and label it. That is g3-u4-01 line 70 word for word; the key, steps and text_ref (section 7) fit; d130 and the plan print it by token or id, so nothing else holds the old quotation (searched the folder and the plan). (b) s04-P132-8v2 steps now read "(workers at a treatment plant clean the water)"; the stem, key and text_ref quote g3-u4-03 (paragraph 1, "So workers at a treatment plant clean the water") and g3-u4-01; no page prints the old steps. (c) The discussion record: the log reverted used_days (130 132 141 149 156) and changed the piece title to "days 130, 132, 141, 149 and 156". I confirmed the title, materials.csv row 174 and the plan list the same days, and that day 151 is not named in the plan or the piece; resolved. The earlier data fixes for the lead are all resolved. Both mechanical checks are clean, and the plan is unchanged from the first read. One SOFT remains open: the s04.md map of Read Population Growth = s04-X129v2 (exit on Water Paths) is a scope-level note.

I read the section plan (docs/courses/english-language-arts-grade-3/u04-3.md) in full, its four pieces (cards-exits-128-132, discussion-record, four-category-sheet, opener), and the texts the days lean on (g3-u4-01, -03, -04, p131, fl26, and the Kitui lines of g3-u4-02). I judged them against s04.md, the days.csv rows for 128 to 132, the items, wrongs, handbacks and materials rows, and the #1779 diff. After PR #1779 every exit and check quotation in the section matches its text as written: X129v2, X131, P129-13v2, P128-12v2, P132-8v2 and the P131 strip ("They log the damage"). The plan's day blocks match the day pages part for part. One real fault was found and fixed: the plan's day 131 Items line gave 15/8/7/10 minutes, against 12/6/6/16 in the plan's own section 3, the unit plan and the day page. The plan is left with 3 SOFT points, all fixed in place. All three mechanical checks are clean after the fixes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-3/u04-3.md, day 131 "Items" part | FIRM | other (contradicts itself and the layers above) | Part minutes read "*15 min.* A5, *8 min.* A7, *7 min.* A6, *10 min.* A8 and A9". Section 3, the unit plan rows 131 and the day page give RI.3.9 12, RI.3.2 6, RI.3.1 6, L.3.1a and L.3.1f 16 (8 each). | Plan now reads *12 min.* s04-A5, *6 min.* s04-A7, *6 min.* s04-A6, *16 min.* s04-A8 and s04-A9 (total still 40). |
| u04-3.md, section 4, error F | SOFT | other | F said "7 minutes"; sections 4.2, errors.csv and day 132's repair slot all use 6. | Changed to "6 minutes". |
| u04-3.md, section 11 | SOFT | other | "Still to make" listed P131A and P131B, the four-category sheet, the discussion record and the exit cards as unmade; they are in the folder. The Population Growth wording is already checked against the retained file. | Rewritten: made list, still to print (exit slips, panel copies), source checked, norms wording from memory. |
| u04-3/four-category-sheet.md:6 | SOFT | other | Header listed use on 128, 129 and 137; materials.csv also uses it on 144 (A19 retained folder). | Header now "used again on 129, 137 and 144". |

Counts: 1 FIRM, 3 SOFT (all fixed).
Items whose printed task or key changed: none
Data fixes for the lead:
- materials.csv "discussion record" row (made 130): used_days is "130 132 141 149 156", but s04.md says six devices record the discussion on 151, and the piece header names 151. Add 151 to used_days, or drop 151 from the piece header. RESOLVED: the piece header now omits 151.
- items.csv s04-P132-8v2 steps field still says "(drinking water is cleaned first)", but after #1779 the shared point is "workers at a treatment plant clean the water". Change it to "names a point both texts share (workers at a treatment plant clean the water)". RESOLVED.
For the layer above: none (see the days report for the P130-14 quotation, a data row)
For the layers below: day 130 prints s04-P130-14 with a quotation that is not in the book (see the days report). Days 129 to 132 were adjusted in place for the plan edits above; plan and day parts now match word for word.
Checked / not checked:
- Checked: plan against s04.md, days.csv, handbacks, errors, wrongs, materials and items; every exit text, key and wrong set; piece content and grade 3 fit; no key printed on a child page; US spelling, no em dashes, no product names.
- Checked: plan word cap (PASS) and the plan-versus-day parity script (0 differences).
- Not checked: art (never judged), CSV bodies outside my ids, other sections' files, git history, docs/reviews.
The read found 1 FIRM.
Fixed and re-checked: (1) plan day 131 Items minutes corrected to 12/6/6/16, still right; plus the three SOFTs of the first read. After the data pass: P130-14 quotation, P132-8v2 steps and discussion-record days confirmed.
Checks after fixes: clean (daycheck 0 FAIL; unitplan check 39 PASS, 0 FAIL, 2026-12-20, after the data pass)

<!-- read-hashes {"section:english-language-arts-grade-3:4.3": {"courses/english-language-arts-grade-3/u04-3/cards-exits-128-132.md": "e954af2123513a82", "courses/english-language-arts-grade-3/u04-3/discussion-record.md": "75254b8a75102fa8", "courses/english-language-arts-grade-3/u04-3/four-category-sheet.md": "e7d57013d16610d8", "courses/english-language-arts-grade-3/u04-3/opener.md": "f55cdcf34895950c", "docs/courses/english-language-arts-grade-3/u04-3.md": "ae8779cf3153df47"}} -->
