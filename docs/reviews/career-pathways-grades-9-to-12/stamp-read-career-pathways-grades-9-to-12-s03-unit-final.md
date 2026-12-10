STATUS: PASS
Line: unit career-pathways-grades-9-to-12 3

Read docs/courses/career-pathways-grades-9-to-12/s03.md in full, with its facts from scripts/plan_facts.py. I judged it against the frame's unit 3 row, Seams, Models carried, course-level check 2 and the cross-subject rows for Algebra I and SEL; the scope's unit 3 section, readiness table and folds; and days.csv days 43 to 54. The day list matches days.csv word for word (checked by script). These agree with the layers above:
- the kinds count (4, 5, 1, 1);
- the readiness on day 43, with its reteach in day 44's second half;
- the retrieval days 49 to 51;
- day 53's scored set and its three candidate items (who-holds, downturn, percent change);
- the respond day with unit 4's readiness;
- the 64-session and 10-days-short folds;
- the pay-gap controls (health's steps, no student states their group, the private reflection, staying close to home as a real choice).

Every timed session adds up to 45 minutes. That covers days 51 to 54, the three folded days and the readiness check (2 + 4 x 2 = 10). All the arithmetic checks: 25%, 20%, 9.2% and 0.6%, 10.9% and 2.0% with the starting-count misses, 1,363 thousand, about 1.08 million, and $6.67 x 2,000 = $13,340. The figures I checked against the live sources match: BLS table 37 (2025 medians $1,326, $1,089, $1,231, $986, $1,566, $951, with the October note), table 11 (registered nurses 87.3% women) and the June 2020 payroll table (construction -65 and -1,018; manufacturing -46 and -1,317). Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:42 | SOFT | readiness | Item 2 is coded g8-cd5-3-hiring-trends but reads a wage's date. It also gives the answer away, because the only $24 figure sits beside 2024. | Code it "Dated figure reading (APPROACH field 4)", and add a second source row so the student has to choose. |
| s03.md:98 | SOFT | item | Item A asks two things: a supported statement and a conclusion the figure cannot support. | Leave as is, or keep only the second ask. |
| s03.md:153 | SOFT | tools | "Tools: None", while the frame names a who-holds figure reader and an outlook figure reader on a shared screen, each with a paper path. | Write "Tools: the who-holds and outlook figure readers on the shared screen; paper path in full." |
| s03.md:155 | SOFT | wording | "At home, follow the health teacher guidance for finding help" is unclear about who does what. | Write "The teacher page carries health's steps (docs/courses/health/APPROACH.md)." |
| s03.md:177 | SOFT | source | The Colorado wage link asks by ZIP code (80233), which may return a metro area's wage, yet the row labels it Colorado. | Use the link with st=CO, or label the figure with its area. |
| s03.md:94, 177 | SOFT | source | The manufacturing payroll figures in item B (checked correct) and the HVAC and appliance repair projections in item C are missing from the field 10 table. | Add manufacturing to the day 48 row, and HVAC and appliance repair to the day 49 row. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- The day list against days.csv (script), kinds, codes, assessed days and readiness placement.
- The readiness items and reteach; the retrieval days 49, 50 and 51.
- The end test: 10 scored lines with look-fors, Meets and Not yet; unseen items A to C with keys and named misses; minutes.
- Every percent, sum and pay-gap calculation.
- The pay-gap safety and sensitivity controls; the family note; APPROACH unit fields 1 to 10.
- BLS table 37, table 11 (registered nurses) and the June 2020 payroll table.
- unitplan.py check: PASS on s03.md.

Not verified (fetch budget or a cut-off page):
- The electricians row of table 11 (3.5% women and the other shares).
- The electrician 2025 to 35 projections.
- The Colorado and Wyoming wages and projections.
- The apprenticeship.gov accounts (the McShane page did not load).

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:career-pathways-grades-9-to-12:3": {"docs/courses/career-pathways-grades-9-to-12/s03.md": "2c2ee0ab8eddbe4e"}} -->
