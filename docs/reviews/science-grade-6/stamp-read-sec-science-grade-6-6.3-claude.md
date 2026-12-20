STATUS: PASS
Line: section science-grade-6 6.3

I read the section plan docs/courses/science-grade-6/u06-3.md in full and all 14 pieces in courses/science-grade-6/u06-3/ (opener, investigation, history, checkpoint, revision, recovery, sequence, growth, algae, needs, case-147, case-149, case-150, case-151, case-152). I also read the shared u06-1 and u06-2 pieces the days lean on (record, timeline, board, fields, bench, comparison). I checked them against s06.md, the days.csv rows for 147 to 152, and the items, wrongs and parts rows for X147 and X149 to X152, P1 to P4, M1a to M3c and the P147a to P152c practice items. The plan agrees with the data. The days, kinds, goals, codes, opens and minutes, check_min split, tools, materials, safety and item stems and keys match word for word. The pieces exist, say what the plan says, fit grade 6, and print no key or right-answer line. The P and M scoring, the 24 off-scope minutes and the day 147 five-minute interpretation close on error H all match s06. The plan passes unitplan.py check. The one fault in the layers below was a day 147 part with no role word (see "For the layers below"), now fixed. The plan and pieces needed no edits.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/science-grade-6/u06-3/investigation.md:P2 | SOFT | other | Plan section 3 says to print a "procedure checklist" on the personal record. The record prints the recorded attempt to critique but no checklist. s06 also names a supplied checklist for the no-kit path. The attempt does the same job. | Optional: add one line, "Safe steps: secure slide; start low; coarse then fine; center; fine only at high power," to the Supplied analysis half of P2 (only if the lead wants it). |
| docs/courses/science-grade-6/u06-3.md:day 151 Groups | SOFT | timing | Five turns at 60 seconds including handoff is 5 x 60 = 300 s, exactly the 5-minute part, with no slack. The plan already routes slower turns to supplied fields. | Leave. Day 142 timings decide the route. |
| courses/science-grade-6/u06-3/case-147.md:label 3 | SOFT | content | "Never-living synthetic mineral chalk" is labeled synthetic, so it is right. Natural chalk is made of ancient shells, so a child may object. | Leave. "Synthetic ... made from mineral powder" is already printed. |
| docs/courses/science-grade-6/u06-3.md:E152 | SOFT | other | Practice Supply cards (bone, root, single exposed cell) share the two routes the exit asks for in a new pond case. The plan already says to keep the paired pond diagram out of practice, so this is a near transfer. | Leave. |

Counts: 0 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: d147.md had a part named "Finish the investigation record" that does not start with a role word. dayshape listed it as triage class A. The day's Exit ticket was 3 minutes but the plan's is 5. Fixed in d147 (see the days report). No other day fault found that the plan caused.
Checked / not checked:
- Checked plan against s06, days.csv, items, wrongs and parts: stems, keys, errors A, B, C, D, F and H and their returns, minutes and phases, tools, safety and the P and M scoring routes.
- Checked piece text and drawings against the plan's keys. The SVG geometry agrees for the three labels, the side scrape (gap filled, speck B, cell C unchanged), the root patch (+ on one cell in picture 1 and two in picture 2), the bone and skin lineages, the marker order and the count tables (10, 40, 160 and 10, 10, 8).
- Hand-offs to 6.4: day 153 Warm-up returns E152. Day 154 reuses Tracking two patches and Recovery and cell replacement.
- Not checked: the real source text of Growth on gel (OpenSciEd lesson 10 secondary data). Real celery and yeast cell sizes against the drawings, which are labeled invented for practice. Art quality.
The read found 0 FIRM in the plan and pieces. Fixed and re-checked: none needed in the plan or pieces.
Checks after fixes: clean (daycheck u06-3: 0 FAIL; dayshape: 142 of 142 ok; unitplan check: PASS u06-3).

<!-- read-hashes {"section:science-grade-6:6.3": {"courses/science-grade-6/u06-3/algae.md": "1e452c186ceb25f4", "courses/science-grade-6/u06-3/case-147.md": "5fa59127047f482d", "courses/science-grade-6/u06-3/case-149.md": "999def3496f92381", "courses/science-grade-6/u06-3/case-150.md": "0922a7ea60bfa99e", "courses/science-grade-6/u06-3/case-151.md": "f925c558357e5c85", "courses/science-grade-6/u06-3/case-152.md": "34f8e43908bafcfa", "courses/science-grade-6/u06-3/checkpoint.md": "93d152f27a48c389", "courses/science-grade-6/u06-3/growth.md": "a925c4e393325ff0", "courses/science-grade-6/u06-3/history.md": "6b1c0dc4f4a82e37", "courses/science-grade-6/u06-3/investigation.md": "530f03e5578b1e7d", "courses/science-grade-6/u06-3/needs.md": "afd499f0d86647bc", "courses/science-grade-6/u06-3/opener.md": "1db34d4eb127bc74", "courses/science-grade-6/u06-3/recovery.md": "0b06a8aed3a66c47", "courses/science-grade-6/u06-3/revision.md": "511ad0d2ee6d1472", "courses/science-grade-6/u06-3/sequence.md": "f8264f0dfe0db08f", "docs/courses/science-grade-6/u06-3.md": "670f4113e718da02"}} -->
