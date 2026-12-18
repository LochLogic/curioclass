STATUS: PASS
RIPPLE: yes (unit plans s08.md and s09.md carry the new day 113 and 127 observations and are read in this batch; s07.md line 168 still calls day 97 a "D1.1 observation", which the day 97 row does not mark)

delta ss:social-studies-grade-5

The diff is in data/plans/social-studies-grade-5/days.csv only: new `retrieves` cells on days 80, 81, 85, 89, 91, 97, 105, 113, 119, 127, 150 and 155; days 113 and 127 set to assess=observe; one new note on day 113. The parent diff is empty. No FIRM found.

| file:line | FIRM or SOFT | what is wrong | exact fix |
|---|---|---|---|
| data/plans/social-studies-grade-5/days.csv:86 (day 85) | SOFT | `retrieves` is `ss4-political-map;ss4-map-scale` with no space. docs/pipeline/briefs/sequence-write.md asks for `; `-separated cells. Day 113 uses `; `. split_list strips the pieces, so it parses either way. Day 60 (line 61), outside this diff, has the same spacing. | Set day 85 to `ss4-political-map; ss4-map-scale` and day 60 to `ss3-founding-ideas; ss3-levels-of-government; ss4-national-capital` (data fix for the lead). |
| data/plans/social-studies-grade-5/days.csv:114, 128 (days 113, 127) | SOFT | sequence-write.md defines `observe` as "K to 2 only, an observation task standing for the end-of-unit assessment". Grade 5 now uses it for a D1.1 observation outside the end-of-unit assessment. sequence.py and unitplan.py both accept it (0 failures), and the commit names it the L208 call. | No change to the data. The lead either widens the sequence-write.md definition (for example "observe: an observation task recorded for a code; K to 2 may use it in place of the end-of-unit assessment") or confirms the L208 call covers it. |
| data/plans/social-studies-grade-5/days.csv:128 (day 127) | SOFT | Day 113's note explains its observation ("E113 is the six-minute D1.1 observation ... Mark after class."). Day 127 is marked observe, but its note does not say so. | Append to day 127's note: `. E127 is the six-minute D1.1 observation. Mark after class.` (data fix for the lead). |
| docs/courses/social-studies-grade-5/scope-and-sequence.md:108, 117 | SOFT | The unit 8 and unit 9 bullets name only the day 125 and 141 end-of-unit assessments. They are silent on the D1.1 observations now on days 113 and 127. Units 1 to 4 name their D1.1 assessment, so the page no longer says where D1.1 is assessed in units 5 to 9. Silence, not a contradiction. | Add to line 108: `D1.1 is observed on day 113 (final six minutes), not on 125.` Add the same to line 117 with day 127 and 141. Optionally add one line in "The year at a glance": `D1.1 is assessed in units 1 to 4, observed on days 113 and 127, practiced in units 5 to 7 and assessed in unit 10.` |

## For the layer above

None. Every new `retrieves` id is an assumed row in the progression (data/progressions/social-studies.csv). ss5-republic-growth assumes ss4-map-scale, ss4-westward-growth and ss4-political-map. ss5-new-england-industry assumes ss4-regions-resources and ss4-trade-north-america. ss5-native-sovereignty-removal assumes ss4-westward-growth. ss5-slavery-expansion assumes ss4-choice-and-force. ss5-civil-war assumes ss4-choice-and-force and ss4-mexico-lands. ss5-civil-rights-research assumes ss4-canada-mexico-research. ss5-informed-action assumes ss4-disasters-response. Two retrievals go beyond these. Day 80 retrieves ss4-westward-growth, and day 81 retrieves ss4-national-capital (whose hands_on is ss5-constitution), under ss5-first-presidents, which assumes nothing. Retrieving an earlier row is allowed, so this is not a fault. In-year retrievals: day 119 retrieves ss5-constitution (unit 5) and day 127 retrieves ss5-reconstruction-amendments (unit 8).

## For the layers below

- s07.md:168 lists day 97's exit as "D1.1 observation, recorded today." Day 97 has no assess value, and the new call makes units 5 and 6 "practiced, not assessed". Unit 7 should say practiced (s07.md:20 still reads "Part: explain importance"), or the lead marks day 97 observe. This is an owner call to make the units consistent.
- Days 113 and 127 have blank `exit` and `check_min`: the observation takes the exit's place. Day 113's `opens_min` is 14 (Teach 7, Together 7). The section plan (u08-1.md) carries the full minutes, so this is not checked here.

## Checked and not checked

Checked:
- Every hunk in the diff against the current days.csv.
- Every `retrieves` id: each exists as a skill_id row of the right grade in data/progressions/social-studies.csv.
- Each retrieval matches the note's prose, and the row's own skill assumes it (exceptions above).
- Items s06-X80, s08-X113a, s08-X113b and s09-X127 in items.csv: day, code D1.1.3-5, part `importance`.
- parts.csv D1.1.3-5 rows for 8.1 and 9.1.
- The "E113" label matches the course's E-number habit (day 56 "E56", items s04-X56a/b, u08-1.md "E113, X113").
- D1.1 is taught before each observation, on days 1, 15, 27, 44, 60, 80 and 97.
- `python -X utf8 scripts/sequence.py check social-studies-grade-5`: 0 failures.
- `scripts/unitplan.py check social-studies-grade-5`: all PASS.

Not checked: the frame beyond its D1.1 lines, later.csv L208 itself (out of brief), and days.csv lower columns beyond days 80, 113 and 127.

## Fixed and re-checked

Nothing fixed: no FIRM, and the scope's data fixes go to the lead.

<!-- read-kind delta -->

<!-- read-hashes {"ss:social-studies-grade-5": {"data/plans/social-studies-grade-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "9588e96f3ec65391", "docs/courses/social-studies-grade-5/scope-and-sequence.md": "3c5dc2b140664b14"}} -->
