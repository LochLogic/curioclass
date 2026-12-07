STATUS: PASS
Line: unit english-language-arts-grade-8 02 (trusted final read)

Read docs/courses/english-language-arts-grade-8/s02.md in full against the frame's unit 2 row, seams, sensitivity and cross-subject lines; the scope's unit 2 section and its text records; and days.csv days 31 to 62. The span, sections, kinds (9/17/4/2) and assessed days match the data. But the plan followed an older day order: letters on 35, reports on 42, RI.8.6 on 34. In the current days.csv and scope, Banneker's allusion is on 34 (RI.8.4 only), the reports and RI.8.9 begin on 35, and the letters' viewpoint and argument analysis waits for 42, after the editorials. That old order ran through the day-list table, the retrieval rows, the goal map, exits E34, E35 and E42, the U6 rows, the error-register repair days, the field 10 placements and the inquiry questions. As a result RI.8.6 was asked on day 35, before it is taught on 39. The NARA Article V wording and the primary-text quotations used in the exits were checked. Minute arithmetic holds on days 46, 59, 60, 61, 47 and 62. Verdict as found: FAIL. All FIRMs are fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:368-376 | FIRM | generated table wrong against data | The day-list rows 34, 35, 37, 39 and 42 have the old goals, codes and notes. For example, day 34 shows RI.8.4; RI.8.6, and days 35 and 42 are swapped. | Rows rewritten by hand from days.csv. plan.py tables was not used because it rewrites every unit. |
| s02.md:55-57 | FIRM | mechanical field wrong | Retrieval rows put e7-author-position on 34, add an e7-evaluate-argument retrieval on 34 that days.csv does not have, and put e7-authors-shape on 37. days.csv and the scope have them on 35 and 39. | e7-authors-shape now on 35 (the reports), e7-author-position on 39 (editorial B). The extra day 34 row is removed. U11 now counts ten retrievals and 89 prompts. |
| s02.md:164-165, 172, 259-260, 267, 311-312, 319 | FIRM | contradicts days.csv; assessed before taught | Goal map, exits and U6 rows put the letter viewpoint work (RI.8.6) on 35 and the reports on 42. E34 asked for the response to a conflicting view on day 34. | Day 35 rows and E35 are now the reports (RI.8.9). Day 42 rows and E42 are now the letters (RI.8.6/8). E34 is rewritten as a RI.8.4 allusion and tone ticket (error B). |
| s02.md:14, 16, 25, 27, 36, 112, 194-195, 211, 234, 238, 242 | FIRM | self-contradiction with days.csv | Q2 is on 35. Acknowledgement is modelled on 34. The Carried line and the word-week text suffixes have the old order. The diagnostic inserts point to "day 42" report maps. Error repairs C, D and S are on the wrong days. Field 10 places texts 01, 05 and 09 on the old days. | Q2 moved to 42. Teaching now reads: allusion 34, conflicting accounts 35 and 37, acknowledgement 39. Carried line and word suffixes corrected. Report maps on day 35. Repairs: C on 39, D on 35, S on 42. Field 10: 01 on 31, 34 and 42; 05 on 35 and 46 to 47; 09 on 34 and 42. |
| s02.md:25 | SOFT | load | Week 7 lists 15 words (week 8 lists 11), above the frame's "about 8 to 10". It also drops the scope's "self-evident" and "exclusion", although the frame names "self-evident". | Trim to about 10 and restore self-evident. |
| s02.md:268 | SOFT | wording | E43's quotation keeps "for-redress", although U3 says page-break hyphens are joined. | Change to "for redress", checked against the scan. |
| s02.md:99 | SOFT | wording | A60.6's prompt is hard to parse because the phrase to omit and the word to retain are not quoted. | Quote "even when the image is sharp" and "does not". |
| s02.md (various) | SOFT | spelling | British spellings: emphasise, recognise, organisers, favour, defence. | Use US spelling. |
| s02.md:267 | SOFT | source note | The Jefferson quotation spells the name "Condozett" with no note. | Add "(spelling of the 1792 printing; Condorcet)". |

Counts: 4 FIRM, 5 SOFT.

For the layer above: none
For the layers below: section plans 2.1 to 2.3 may carry the same old 35/42 order. The plan's exits and goal map had it; the section plans were not opened, so this is not confirmed.

Checked:
- Header, sections and kinds.
- The day-list table against days.csv, after which the stale rows were repaired.
- Retrieval rows against the scope's prerequisites table.
- Taught-before-assessed order for RI.8.6 (taught 39, then 42, then mid-unit 46) and RI.8.9 (taught 35).
- Item minutes and codes on days 46, 59, 60 and 61.
- Response-day minutes.
- Banneker and Jefferson letters, 1791, in the Daniel Lawrence printing of 1792.
- Declaration and Preamble quotations.
- NARA Article V explanation.
- Carey, Jones and Allen, and Clarkson selections. These are taken as read in the plan's checked editions and were not individually re-fetched.
- Sensitivity rules: no Carey role, no reenactment, slavery named plainly.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Day-list rows 34, 35, 37, 39 and 42 rewritten from days.csv.
2. Retrieval rows moved to 35 and 39 and the extra row on 34 removed. U11 count updated to ten retrievals and 89 prompts.
3. Goal map, exits and U6 rows for 34, 35 and 42 realigned. E34 is now an allusion ticket.
4. Inquiry Q2, the Teaching and Carried lines, word-week suffixes, diagnostic report-map day, error repair days C, D and S, and field 10 placements corrected.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-8:2": {"docs/courses/english-language-arts-grade-8/s02.md": "a12e05dd5b5de179"}} -->
