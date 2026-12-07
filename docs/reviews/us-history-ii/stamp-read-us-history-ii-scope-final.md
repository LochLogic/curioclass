STATUS: PASS
Line: ss us-history-ii (trusted final read)

I read docs/courses/us-history-ii/scope-and-sequence.md in full and every row of data/plans/us-history-ii/days.csv (scope columns only: day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). I judged them against the frame (frame.md, frames.csv, course-list.csv), the 25 owned `us2-` progression rows (none excluded at grade 12), the social studies lens, DEFAULTS.md and the named Massachusetts and C3 codes. The scope and days.csv agree with the frame on units, spans, checks, seams, sensitivity controls and the senior-calendar cut order. Every owned row and code is taught before it is assessed. Two days.csv rows added readiness checks that the frame and scope do not have, and one of them states a false fact. I removed both. After the fix the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 85 | FIRM | contradiction with frame and scope; false fact | assess=readiness and the note "Last ten minutes: unit 7's readiness check on ss8-civil-rights-laws (last used grade 10)." The frame and scope instead put a conditional check on day 86: score it for readiness if Government unit 2 has not checked the learner, otherwise retrieve. The scope's readiness table has no day 85 check. ss8-civil-rights-laws is a grade 8 row, not grade 10 | Cleared `assess` and deleted that sentence from the note |
| days.csv day 123 | FIRM | contradiction with frame and scope | assess=readiness and the note "Last ten minutes: unit 10's readiness check on wh2-soviet-collapse (last used grade 10)." The frame and scope instead put a conditional check on day 130 (scored for readiness if Economics has not checked the learner). Day 123 already holds the respond day and the capstone-question choice. s09 confirms: "Unit 10 uses retrieval on 130, not readiness here" | Cleared `assess` and deleted that sentence from the note |
| days.csv day 5 | SOFT | lean not in frame | The note leans on math:7.RP.A.3 (percent change), but the frame's cross-subject table and the progression row name only alg1-graph-features-rates for us2-econ-toolkit (7.RP.A.3 is placed in unit 7). It is retrieval only, so it does no harm | Optional: add the lean to the frame's table, or drop it from the day |
| days.csv day 46 | SOFT | kind | Fluency on the first day of MA.USII.T3.4 (sequence.py note). The grade 10 readiness items cover the map, so this is defensible | Optional: Understanding |
| days.csv days 132, 134, 135 and on | SOFT | wording | "within last ten of the twenty grouped-repair minutes" is missing an article and is hard to parse (it recurs in several rows) | Accepted |

Counts: 2 FIRM, 3 SOFT.

For the layer above: none required. One observation: `sequence.py`'s rule-2 notes now say a readiness check is owed for ss8-civil-rights-laws and wh2-soviet-collapse, both reported as "last used grade 10". The frame deliberately makes both conditional, scored on day 86 and day 130 depending on whether Government or Economics checked the learner. These are notes, not failures. If the owner wants the tool and the frame to agree, the change belongs in the tool's rule or a recorded exception, not in this scope.

For the layers below:
- s10.md has one UK spelling, "centre". It is an existing lint line in the gate baseline.
- The unit plans s07 and s10 should keep the conditional readiness on days 86 and 130, with no check on day 85 or day 123. s09 line 172 already says this.

Checked:
- Day spans: 12+13+14+15+10+17+17+11+10+11+11+13 = 154 unit days, plus 6 course-level days (40-41, 84-85, 146-147) = 160. That is 50 minutes a day, 5 a week, 32 weeks, matching frames.csv.
- Days are numbered 1 to 160 with no gaps, and stretch/unit values match the 12 units.
- Each unit has an end-of-unit assessment followed by a respond day. No unit is over 25 days, so none needs a mid-unit assessment.
- Week claims hold, using week = (day-1)//5+1: day 40 is week 8, day 84 week 17, day 146 week 30, and days 159 and 160 week 32. The fall half ends at day 80 inside unit 6, and the spring half opens with days 81 to 83 and then the checkpoint on days 84 and 85.
- Readiness checks fall where the frame places them: in the last ten minutes of days 1, 25, 41, 56, 66, 102, 113 and 134, each with a reteach station. The conditional checks on days 86/87 and 130 match the frame. Retrieval of the us1 rows is on days 7, 13, 18, 28, 32, 42, 57, 75, 86, 93, 116, 120, 136 and 148.
- Capstone timing: the question is chosen on day 123 (unit 9's respond day), and the source set gets part of day 128 and part of day 135. The ELA 12 milestones match: source list day 135, draft day 145, rehearsal by day 147, talks days 150 to 156, paper day 158. Unit 11's cut order (survey, then Native self-government, then 2008) matches the frame's order of keeping.
- Every one of the 25 us2 rows is taught and then assessed on its unit's end day, and every standard code exists in ma-hss-2018.txt or c3-indicators.txt and is used as written. This includes T2.4a to k as a menu with one case in depth, and all lettered parts of T1.3, T1.9, T2.1, T3.5, T3.8, T4.5, T4.7 and T4.8. The owned C3 codes D2.Geo.8, D2.Geo.9, D2.Civ.12 and D4.3 to D4.5 are all placed. Each row's `assumes` order holds.
- Facts and dates checked: the panics of 1907, 1933 and 2008; the Fed founded 1913; Tulsa 1921; the 1924 quotas and Indian Citizenship Act; Buck v. Bell 1927; Sacco and Vanzetti (trial 1921, execution 1927); Evian 1938; the St. Louis 1939; the War Refugee Board 1944; Korematsu 1944, the 1988 redress and the 2018 repudiation; about 120,000 incarcerated; Sputnik 1957; Mendez 1947; Brown 1954; Swann 1971; Keyes 1973; Milliken 1974; the Boston order 1974; METCO 1966; Shelby County 2013; the 2023 affirmative action ruling; Obama 2008; the 26th Amendment 1971; Kent State 1970; Saigon 1975; Wounded Knee 1973; Goodridge 2003; Obergefell 2015; Roe 1973 and Dobbs 2022; Hamdi 2004; Boumediene 2008; the Freedom Act 2015; Afghanistan 2001 to 2021; Iraq 2003 to 2011; the Berlin Wall 1989; the Soviet collapse 1991. The Menominee and Klamath restorations support "won back recognition".
- Day 9's "Work of Giants" is the Chinese Historical Society of America's railroad worker project, as s01 links it.
- Safety and sensitivity controls match the frame: no simulation or role play, Nazi propaganda only with framing, incarceration never called relocation, rulings stated as decided, LGBTQ history under values rule c, no family disclosures, a made-up asset only, Native nations in the present tense, Since Time Immemorial credit lines in units 3, 6, 9 and 11, the paper path, and informed action as the student's choice through the school.
- `sequence.py check us-history-ii`: 0 failures, before and after the fix. `frame.py check`: us-history-ii has 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv day 85: cleared `assess` (it was readiness) and removed the note sentence claiming a unit 7 readiness check on ss8-civil-rights-laws "last used grade 10".
2. days.csv day 123: cleared `assess` (it was readiness) and removed the note sentence claiming a unit 10 readiness check on wh2-soviet-collapse.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (it adds two rule-2 notes, listed above); gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:us-history-ii": {"docs/courses/us-history-ii/scope-and-sequence.md": "1492c1739d7545d6", "data/plans/us-history-ii/days.csv": "e3f8e23e9956804b"}} -->
