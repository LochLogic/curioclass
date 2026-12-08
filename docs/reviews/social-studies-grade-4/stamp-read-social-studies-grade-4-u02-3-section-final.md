STATUS: PASS
Line: section social-studies-grade-4 2.3 (trusted final read)

Read the section plan docs/courses/social-studies-grade-4/u02-3.md in full and every piece of courses/social-studies-grade-4/u02-3/ that is not a day file (opener, key-exits, record, report-frame, report-slips, listener-slips, speaking-roster, practice-27 to practice-29, exit-27 to exit-29, moss-town.svg, tram-route.svg). I judged them against s02.md, the days.csv rows for days 27 to 29 and items.csv s02-X27 to X29, E7, E8, E8b, E11, E12 and P27 to P29. The minutes match days.csv: day 28 is 5/3/25/5/2 and day 29 is 5/6/4/25. Thirty 45-second findings take 22.5 minutes plus 2.5 for transitions. Exit keys match items.csv and the unit plan, and the maps match their keys. Verdict as found: 1 FIRM. Day 29 gives each child practice-29.md together with report-slips.md and listener-slips.md, and both pages printed s02-P29, P29b and P29q. E11, E12 and E8b are scored only from the retained slips. A child who wrote on the practice sheet would have been scored "not yet seen".

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u02-3/practice-29.md:13 | FIRM | same item printed twice | P29, P29b and P29q print on practice-29 and again on report-slips.md:18/27 and listener-slips.md:23. The scored evidence (E11, E12, E8b) comes only from the slips. | Removed the three duplicate items from practice-29. It now points each answer to its one slip ("Write each answer in one place only"). (done) |
| courses/social-studies-grade-4/u02-3/practice-28.md:22 | SOFT | duplicate print | P28q also prints on listener-slips.md:11. It is unscored practice. | Point practice-28 to the listener slip, as on practice-29. |
| docs/courses/social-studies-grade-4/u02-3.md:124 | SOFT | time | After a 1.5-minute partner talk, both scored peer slips (E11 and E12) get about 1.5 minutes. This is tight but follows s02 field 5's 6-minute critique split. | Watch it in trial; consider giving the slips 2 minutes. |
| docs/courses/social-studies-grade-4/u02-3.md:108 | SOFT | agreement | During day 28's findings, others "silently annotate sources". s02 field 5 says others record a checkable detail for day 29's critique. | Say what listeners write. |

Counts: 1 FIRM, 3 SOFT.

Items whose printed task or key changed: none. P29, P29b and P29q keep their stems and keys; only their duplicate print on practice-29 was removed.
For the layer above: none beyond the s02 Owner column listed in the 2.1 report.
For the layers below: d029.md says the "student page incorporates practice-29.md, report-slips.md and today's listener fields". That still works, but its day-29 student page should now show each slip once.

Checked:
- Minutes and roster arithmetic.
- X27, X28 and X29 stems and keys (credit for an unsettled width; a depot list does not show how many trams run).
- How E7, E8, E8b, E11 and E12 are retained and scored.
- Maps against their keys.
- Public pass, private desk findings, and no disclosure.
- unitplan.py, plan.py, printday.py, keypages.py and gate.py.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. courses/social-studies-grade-4/u02-3/practice-29.md. Removed the duplicate P29, P29b and P29q print and pointed each to its retained slip.
Checks: unitplan.py PASS for u02-3.md. plan.py shows no FAIL for days 27 to 29, only the day 29 goal-piece notes. printday.py reports every check item prints on its own day. keypages.py reports 0 lines. gate.py reports 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:2.3": {"courses/social-studies-grade-4/u02-3/exit-27.md": "cc79e7f9f7d65ef5", "courses/social-studies-grade-4/u02-3/exit-28.md": "2ea77ca6aa06d0fd", "courses/social-studies-grade-4/u02-3/exit-29.md": "e4b98baf94ccb978", "courses/social-studies-grade-4/u02-3/key-exits.md": "8be1daf5d09cf828", "courses/social-studies-grade-4/u02-3/listener-slips.md": "ae5c6a0d97466b07", "courses/social-studies-grade-4/u02-3/opener.md": "f341ef63a8a1d3fd", "courses/social-studies-grade-4/u02-3/practice-27.md": "8e68176594bd2982", "courses/social-studies-grade-4/u02-3/practice-28.md": "dac72da160249f03", "courses/social-studies-grade-4/u02-3/practice-29.md": "6b3226890f78c124", "courses/social-studies-grade-4/u02-3/record.md": "cb9cea2ebb69b170", "courses/social-studies-grade-4/u02-3/report-frame.md": "1bb2d165ef0a4494", "courses/social-studies-grade-4/u02-3/report-slips.md": "d0edb394e459376d", "courses/social-studies-grade-4/u02-3/speaking-roster.md": "4ec8354927a87842", "docs/courses/social-studies-grade-4/u02-3.md": "dc6c5ba4568c749e"}} -->
