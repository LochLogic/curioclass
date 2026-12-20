STATUS: PASS
Line: section english-language-arts-grade-3 2.8

I read the section plan u02-8.md in full (its day blocks are part of the plan and were checked for minutes and engines, not the older day pages), the opener, three-box plan, discussion card, exit cards 67-72 and the day 71 item sheet, against s02.md, the days.csv rows 67-72, the items for E67-E72 and A67-A76/A119, ENGINES/DEFAULTS and the PR #1779 diff (its only hit on this section is the s02-A61 key, which the plan does not quote). Part minutes add up on every day (30+60; day 71 35+15+5+30+5). The plan passes the unitplan check. Four FIRM faults in my files were fixed; one remaining FAIL line needs a CSV change.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-8/item-sheet-day-71.md items 5-11 | FIRM | other | Sheet order (vocab items, then RI.3.3/RI.3.8, sketch last) contradicted the plan's 20 / 8 / 7 minute order (paragraph incl. A119, A74-A76, A71-A73) | Reordered: 1-5 paragraph and sketch, 6-8 A74-A76, 9-11 A71-A73; intro line now "Items 1 to 5" |
| u02-8/item-sheet-day-71.md item 7 (A75) | FIRM | content | Quoted sentence 2 as "These layers form a cocoon." but the panel reads "These layers form a cocoon, a covering around the frog." (PR #1779 rule: quote as written) | Quoted in full |
| docs/.../u02-8.md Part 2(a) key | FIRM | key | Said "breeds in pools"; Panel D and A74 key say "temporary water" and eggs | Key now "breeds in temporary water and the females lay large groups of eggs" |
| docs/.../u02-8.md section 1 "Limits" | FIRM | other | Said pages 13-14 are not read, but the day 71 exit X71bv2 shows a page 14 sentence (verified verbatim in g3-u2-06) | Now says not read before the day 71 sheets are collected; the exit then shows one page 14 sentence |
| docs/.../u02-8.md section 3 "Items owned" | SOFT-fixed | content | "seven 71A rows" and "two 71 rows"; data has eight and three (A67-A73, A119; A74-A76) | Counts and ids corrected |
| docs/.../u02-8.md section 11 | FIRM | other | Said practice clips only on 68 and 71; the day blocks and field 5 table run practice 68-72, finals 70-72 | Rewritten to follow field 5 |
| u02-8/opener.md recordings paragraph | SOFT-fixed | other | Garbled sentence | Rewritten, same dates as field 5 |
| u02-8/d069.md, d070.md line 7 | FIRM | mechanical | "note card" listed as material but not used those days (materials.csv FAIL) | Removed from both materials lines |
| d068 / materials.csv | FIRM | mechanical | d068 really uses the note card (plan block, s02-P68-8); materials.csv used_days lacks 68 | Data fix below. NOW RESOLVED: materials.csv note card used_days is "57 60 61 62 63 67 68" |
| plan day 68/69 exit (X68d, X69) | SOFT | engine | The typed exit items are run in On your own turns; the paper exit asks a compare/plan task | None; the device turn cannot run in a 5 minute whole-class exit |
| item sheet Panel D sentence 1 | SOFT | content | 16 words vs the text registry's "under 15" | None (53-word total matches) |
| u02-8.md days 68-70 | SOFT | one-adult | Recording clips run beside the teacher group with no named supervision beyond the local routine | None |

Counts: 6 FIRM (5 fixed, 1 needs CSV data fix), 3 SOFT (plus 2 SOFT-level fixes)
Items whose printed task or key changed: s02-A75 (sheet quotes sentence 2 in full; task unchanged); sheet numbering of A119, A74, A75, A76, A71, A72, A73 changed (stems unchanged)
Data fixes for the lead: none now (the note card row was updated by the data pass, log entry 1)
For the layer above: s02.md lines 103-105 (reserved Panel D) read "in its burrow." and "temporary pools"; the registry (ela-texts.csv g3-u2-pD, 53 words), keys A71 and A74 and the sheet read "in its burrow, a hole in the ground." and "temporary water". Change s02.md to the sheet wording (53 words).
For the layers below: none (days not read; two materials lines edited as above)
Checked / not checked:
- Checked: plan, pieces, part minutes, unit plan and days.csv agreement, E67-E72 and A67-A76 text/keys, Panel D, page 14 and A61 after #1779, dayshape/unitplan/daycheck.
- Not checked: day pages beyond the two lines; art; other sections.
The read found 6 FIRM. Fixed and re-checked: 1 sheet order; 2 A75 quote; 3 key text; 4 page 14 limit; 5 section 11 recordings; 6 d069/d070 materials. d068 was left for the CSV; the data pass fixed it (7).
Checks after fixes: clean (daycheck u02-8 0 FAIL lines, unitplan check 39 PASS 0 FAIL, re-run 2026-12-20; the earlier materials.csv FAIL for day 68 is gone)

Finding status after the data pass: all six FIRM are resolved (the d068 materials FIRM, the one left open, is now closed by the CSV change). SOFT items stay as listed: the typed exit items in On your own turns, Panel D sentence 1 at 16 words against the registry's "under 15", and clip supervision on days 68 to 70 are open and need no change. The layer-above note stays open and is not mine: s02.md lines 103 to 105 (reserved Panel D) still read "in its burrow." and "temporary pools", while the registry, the keys A71 and A74 and the sheet read "in its burrow, a hole in the ground." and "temporary water"; the lead changes s02.md to the sheet wording.

Re-check after the data pass (2026-12-20)
The data-fix log entry that touches this section is 1: materials.csv "note card" used_days is now "57 60 61 62 63 67 68". I confirmed it in the file. d068.md line 8 lists "the note card" and its Together/On your own block builds the three-box plan from the note card (s02-P68-8), so the use is real and matches the plan block for day 68; d069 and d070 correctly no longer list it (my earlier edit stands). The daycheck FAIL that named day 68 no longer appears. No other log entry touches days 67 to 72, items E67 to E72 or A67 to A76, A119, the Panel D text, or this section's pieces. The item-sheet-day-71 numbering, the A75 full quote and the plan keys I fixed earlier are unchanged. The earlier open data FIRM is resolved. Items whose printed task or key changed by the data pass: none. daycheck u02-8 and unitplan are clean.

<!-- read-hashes {"section:english-language-arts-grade-3:2.8": {"courses/english-language-arts-grade-3/u02-8/cards-exits-67-72.md": "905ea23260805775", "courses/english-language-arts-grade-3/u02-8/discussion-card.md": "a041babab55234a9", "courses/english-language-arts-grade-3/u02-8/item-sheet-day-71.md": "7d9159775562e49d", "courses/english-language-arts-grade-3/u02-8/opener.md": "125a11d32613985d", "courses/english-language-arts-grade-3/u02-8/three-box-plan.md": "8fd6915684ccca2a", "docs/courses/english-language-arts-grade-3/u02-8.md": "67e9721c43bf9d37"}} -->
