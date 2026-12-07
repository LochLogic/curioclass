STATUS: PASS
Line: ss civics-government-and-civic-life (trusted final read)

Read cold: docs/courses/civics-government-and-civic-life/scope-and-sequence.md in full and every row of data/plans/civics-government-and-civic-life/days.csv (scope columns only), against the frame (frame.md, frames.csv and course-list.csv rows), the 27 grade 8 rows of data/progressions/social-studies.csv (none excluded at grade 8), the social studies lens, DEFAULTS.md, and the named codes in the MA 2018 and C3 standards files. Unit count, order, names, spans, course-level checks, total days, weeks, code placement and the frame's safety controls all agree. The read found two FIRM faults, both in days.csv. Day 148 carried a readiness check on ss5-informed-action that the frame and scope do not place, with a false "last used grade 5" claim. Day 16's unit 2 sensitivity flag left out the Native nations' accounts the frame names. Both are fixed. The verdict after fixes is PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 148 | FIRM | contradiction with frame and scope; false fact | assess = readiness, with the note "unit 10's readiness check on ss5-informed-action (last used grade 5)". The frame places readiness checks before units 2 and 6 only, and scope "For the lead" 1 says the same. The progression row ss8-civic-action and the frame's seam table call ss5-informed-action a maintained skill kept in use by ss6-mena-settlement and ss7-athenian-democracy, so "last used grade 5" is false. | Cleared assess and note on day 148 (now blank). Nothing else changed. |
| days.csv day 16 | FIRM | safety control not carried as the frame places it | The frame's unit 2 row says "Sensitivity read (Black historians' scholarship and Native nations' own accounts studied first)". Day 16's unit flag named only Black historians' scholarship. | "Sensitivity read (unit 2: Black historians' scholarship studied first)" changed to "Sensitivity read (unit 2: Black historians' scholarship and Native nations' own accounts studied first)" |
| scope-and-sequence.md:141 | SOFT | stale note | "the frame's 'about day 157' becomes about day 158". The frame already says about day 158. | none (accepted) |
| days.csv day 49 | SOFT | wording | "its leaders and parties" on a check before unit 4 (parties, MA.8.T3.5). Read as congressional party leaders (day 38), it holds, but the wording is loose. | none (accepted) |
| days.csv day 129 | SOFT | precision | The goal names only the means of change and an unseen policy source. The codes also list MA.8.T4.13, D2.Civ.6 and D2.Eco.9, and scope line 5 promises a prompt per code part. Other units spell these parts out. | none (accepted; for the unit 8 plan) |
| days.csv days 17, 18 and later practice notes | SOFT | layer | Exit-level and minute-level instructions ("reserve the ... grievance for exit 17") sit in the scope's note column. | none (accepted) |

Counts: 2 FIRM, 4 SOFT.

For the layer above: sequence.py rule 2 (unit_skeleton one-hop count) now prints the note "unit 10 (rule 2): ss5-informed-action (last used grade 6)". So its counter treats the row as owed a readiness check. The frame and progression treat it as maintained through grade 7 (retrieval, no readiness). This is an owner call on whether the count or the frame's seam reading stands. The fix follows the frame. The gate reports the line as a note, not a failure.

For the layers below:
- docs/courses/civics-government-and-civic-life/s10.md section 3 "Handoffs" and section 4 "Readiness check, whole" quote the removed day 148 readiness check and its "last used grade 5" note. Both need to drop it, keeping the day 149 and 150 retrieval tasks.
- Unit 8 plan: make the day 129 assessment carry a prompt for each listed code (MA.8.T4.12, MA.8.T4.13, D2.Civ.6, D2.Civ.13, D2.Civ.14, D2.Eco.9).

Checked:
- Units and days: 10 units, 148 unit days: 15+15+17+12+13+19+20+11+14+12. Spans 1-15, 16-30, 31-47, 52-63, 64-76, 77-95, 100-119, 120-130, 131-144, 149-160. Checks 48-51, 96-99 and 145-148: 2 check days plus 2 respond days each, 12 in all, 160 total. Each matches the frame and frames.csv (160 days, 50 minutes, 5 a week, 32 weeks).
- Day numbering: days.csv is numbered 1 to 160 with no gaps. Stretch and unit values match the units. Kinds are Understanding, Application, Fluency, Check and Respond. school_day is blank as the scope states. Every unit has an end assessment on its second-to-last day and a respond day last. No unit is over 25 days.
- Weeks: (day-1)//5+1 gives every stated week range (for example 31 to 47 is weeks 7 to 10, 96 to 99 is week 20, 145 to 148 is weeks 29 to 30, 149 to 160 is weeks 30 to 32).
- Arcs: every unit's arc day counts match days.csv (for example unit 7: 5/3/4/6 plus 2; unit 6: 5/3/9 plus 2).
- Standards placed: all 56 MA.8 grade 8 codes, including T5.6a to c and T6.8a to c. Every C3 code in the frame's owned column is on a day. Every code exists in the standards files. No `~` codes. Every assessed code is taught on an earlier day.
- Progression rows: all 27 grade 8 rows are placed and assessed. Their `assumes` orders hold: retrieval tasks on days 1, 20, 31 and 100, and readiness checks on days 15 and 76 for units 2 and 6.
- Facts: Franklin's 1751 letter to Parker and the Albany Plan (1754); the 1988 congressional resolution; Marbury (1803); Bill of Rights (1791); 19th Amendment (1920); 26th (1971); ADA (1990); Plessy (1896); Brown (1954); Medicine Creek Treaty (1854); the 22nd Amendment's limit after succession; House 2, Senate 6 and President 4 year terms; Article III good-behavior tenure; Title II and Title VII of the Civil Rights Act; the Articles' weaknesses; Barnette over Gobitis.
- Controls carried: the Declaration slur control (days 17, 19); Dred Scott summarized (day 87); no role play (days 23, 78); party and family neutrality (day 52); status questions barred (days 64, 66); family finances (day 112); Native nations in the present tense with restricted knowledge left out (days 9 to 12, 103, 104); Since Time Immemorial credit lines (days 103, 104); the paper path (day 136); safe action routes (day 153); the 2015 ruling under values rules (day 83). Every unit's first day carries its sensitivity flag.
- Scripts: sequence.py check gives 0 failures before and after the fixes. frame.py check gives 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv day 148: removed the readiness assess value and its note (the readiness check the frame does not place, and the false "last used grade 5").
2. days.csv day 16: the unit 2 sensitivity flag now names Native nations' own accounts beside Black historians' scholarship, as the frame does.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (one rule 2 note, see "For the layer above"); gate: 0 new failing lines (1 new note line, not blocking). Result after fixes: PASS.

Final message to the lead: The read passes after two fixes, both in days.csv; scope-and-sequence.md is unchanged. Day 148 had a readiness check on ss5-informed-action that the frame does not place, with a false "last used grade 5" note: removed. Day 16's unit 2 sensitivity flag now names Native nations' own accounts, as the frame does. Counts: 2 FIRM (fixed), 4 SOFT. Gate: 0 new failing lines (one new rule 2 note, an owner call listed above). The unit 10 plan (s10.md sections 3 and 4) still quotes the removed readiness check and needs updating.

<!-- read-hashes {"ss:civics-government-and-civic-life": {"docs/courses/civics-government-and-civic-life/scope-and-sequence.md": "6fd3983143a172c2", "data/plans/civics-government-and-civic-life/days.csv": "30c50b2bb94eb48c"}} -->
