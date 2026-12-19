STATUS: PASS
Line: delta ss:dance-grades-6-to-8
RIPPLE: yes (s03.md's Re7.1.6a item still put the teacher's-spot showing on day 46; fixed under unit 3, see that report)

What changed in scope and days.csv:
- Day 46's note moves the optional teacher's-spot showing to day 47.
- Days 49 and 50 are reworded (Green Table date and place; the figurine looked at beside the Sogdian whirl).
- Unit 5 is split into sections 5.1 (days 65 to 71) and 5.2 (days 72 to 82). Scope's calendar line and the unit column of days.csv agree, and day numbers are unchanged.
- Day 73's source rule and Dance Theatre of Harlem's founding line are updated.
- Day 115 now describes Weave as being about "an interwoven world".
- Day 129 drops the second site dance; the scope arc, candidate line and candidates table agree.
- Day 132's sabar source rule is updated.
- Day 147 names Grand Union's 28 May 1972 performance.
- Day 178 rewords the Charleston line.
Day 47's 3 minutes of slack and its 28-minute written block leave room for a student to show a pattern at the teacher's spot while the class writes, so the move works. Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv days 71 to 73 | SOFT | Once-a-week session 4 merges day 71 (section 5.1) with days 72 and 73 (section 5.2), so one session crosses the new section boundary | Leave to the section-cuts step, or note it there |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: s03.md line 61 said the teacher's-spot showing was on day 46. Fixed to day 47 under the unit 3 node.
Checked:
- Day numbers, codes and kinds are unchanged in every changed row.
- Unit 5's section cells (5.1 for days 65 to 71, 5.2 for days 72 to 82) match scope lines 189 to 191 and the s05.md header.
- Day 47's minutes: 2 + 4 + 28 + 3 = 37 of 40.
- The changed facts (DTH, Weave, Grand Union, Green Table) are verified on the web; see the frame report.
- sequence.py check and plan.py check: 0 failures.
Fixed and re-checked: none in this node's home. unitplan.py check: PASS.

<!-- read-hashes {"ss:dance-grades-6-to-8": {"data/plans/dance-grades-6-to-8/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "7ea32856bf474e22", "docs/courses/dance-grades-6-to-8/scope-and-sequence.md": "ef38b15be6f3bbd3"}} -->
<!-- read-kind delta -->
