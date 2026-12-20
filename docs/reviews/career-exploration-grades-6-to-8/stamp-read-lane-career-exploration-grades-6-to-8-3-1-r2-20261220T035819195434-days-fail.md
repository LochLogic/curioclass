STATUS: FAIL
Line: days career-exploration-grades-6-to-8 34,38,40,42-45

I read all seven assigned days in order, the complete unit and section plans, all 39 section pieces, the relevant course rules and CSV records, and the adjoining handoffs. The teaching days run their assigned engines, preserve individual evidence and protect private plans. Day 44 checks the intended work. Day 45 has one FIRM because its independent route-identification retry repeats an assessment question. The seven days need that correction before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d045.md:40,46-48` | FIRM | engine | The independent Q8 retry repeats Q8B from `items.csv:126`. Both give four college semesters at two semesters per year and ask for the route by years. A student who missed the apprenticeship identification gets no independent retry of that identification either. `ENGINES.md:108` requires a parallel case, never the same item. | Keep the guided contrast. Replace the independent alternative with two fresh notices. “A repair shop pays learners for supervised work and requires related instruction under a training agreement. A college program lasts six full-time terms at three terms a year. Name both routes, giving the college route in years.” Accept apprenticeship and two-year study. Keep the answers covered until collection. Retain the separate Q8a school-link retry. |
| `d038.md:32-34,54` | SOFT | key | The classroom map makes Planning & Logistics the intended answer. The [national framework](https://careertech.org/career-clusters/supply-chain-transportation/) also puts management of trucking and logistics services under Ground & Rail Transportation. The branch-only response cannot distinguish a reasoned alternative from error P, choosing by the word “trucks.” | Ask students to underline the scheduling action as well as supply the branch. Keep Planning & Logistics as the expected answer. Admit another supported placement when the explanation identifies the scheduling responsibility. Retain P for an answer based only on the vehicle. |
| `d044.md:43,110,116` | SOFT | key | Q8 and Q8a are marked independently, but the two blanks invite route names alone. A student who misnames a route can understand its school requirement without leaving separately visible evidence of that understanding. | Give each notice two labeled spaces on the numbered response paper, “Route ___ School requirement ___.” Keep the existing four minutes and the two independent marks. |
| `d045.md:34,38,48` | SOFT | handoff | The fuel retry tests the effect of changing a rate over a fixed distance. This addresses Q3 well. For an E43 student who still believes the shorter route always saves fuel, it leaves the original faulty inference untested. | For an E43 priority, give a separate fresh comparison with unequal distances and fuel totals. Ask for a revised fuel-saving recommendation supported by both totals. Keep the existing rate retry for Q3. |

**Counts: 1 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 34 | 0 | 0 |
| 38 | 0 | 1 |
| 40 | 0 | 0 |
| 42 | 0 | 0 |
| 43 | 0 | 0 |
| 44 | 0 | 1 |
| 45 | 1 | 1 |

**Data fixes for the lead:**

- `days.csv:41`, day 40, `note`. Change “SEL unit 13, school days 3 to 25” to “SEL unit 13, school days 13 to 25,” matching `frame.md:130` and `scope-and-sequence.md:126`. Regenerate the corresponding unit-plan day-list row.
- `ledger.csv:308`, `u03-1`, day 40, `case`, `market deliveries`. Replace the note with “Day 40. Compare unequal whole-trip distances and weigh noise effects near a reading garden.” The current note describes unequal legs and effects near a market. `market.md:14-20` supplies whole-trip distances, and `effects.md:14` identifies the affected place.
- If the day 38 SOFT is adopted, update `items.csv` row `s03-X38`, retaining its id, to request the action evidence and recognize supported alternatives. Keep `wrongs.csv` error P for vehicle-only reasoning. Coordinate the matching printed map and section exit wording.

**For the layer above:**

The day 40 SEL reference and market-deliveries ledger description need the corrections above. Neither prevents the lesson from running. No change to the progression, unit goals, assessment coverage or section timing is needed for the FIRM.

**Checked / not checked:**

- Read the assigned teacher, student and At home pages, the section pieces, the unit and section plans, the specified course-wide rules, and the relevant assessment, error, material, source, ledger and handback rows. Checked adjacent-day handoffs through day 46.
- Both `dayshape.py report` commands returned zero exceptions across 78 teaching days and 78 plan days. The requested `shape` command confirmed the course engines and floors.
- `lesson.py check` could not use a temporary directory in the read-only sandbox. Its rerun without browser printing reported zero failures for every section day and all 39 pieces. The repository-wide process had not finished at last check. `frame.py check` returned zero failures. Printed page and ticket fit remain unchecked.
- The day 44 mechanical NOTE about missing response groups is informational. Day 45 supplies the four groups and assigns the teacher to the largest.
- Checked the part arithmetic, transitions, simultaneous work, teacher checks and collection arrangements for 30 students. No demonstrated one-adult timing failure.

| Day | Minutes by part | Total | On your own | At home |
|---|---|---:|---:|---:|
| 34 | 1 + 3 + 3 + 5 + 7 + 10 + 7 + 9 | 45 | 12 | 40 |
| 38 | 5 + 9 + 6 + 15 + 5 + 5 | 45 | 15 | 35 |
| 40 | 5 + 5 + 5 + 12 + 8 + 5 + 5 | 45 | 30 | 35 |
| 42 | 7 + 6 + 6 + 14 + 6 + 6 | 45 | 14 | 35 |
| 43 | 5 + 3 + 7 + 12 + 5 + 8 + 5 | 45 | 32 | 40 |
| 44 | 3 + 12 + 20 + 5 + 5 | 45 | 37 | 40 |
| 45 | 5 + 15 + 10 + 10 + 5 | 45 | 20 | 40 |

- Day 34 retains five minutes for cleanup and counting six pairs of scissors back in. The two-day project provides 10 + 12 = 22 individual minutes out of 90, exceeding the 18-minute run floor. Day 38 and day 42 partner exchanges take 2 × 45 seconds = 90 seconds with 15 pairs working simultaneously. Day 44 reserves 30 × 5 = 150 minutes of teacher marking after class.
- Verified the day 38 pay and outlook figures against the federal occupational profiles for [truck drivers](https://www.bls.gov/ooh/transportation-and-material-moving/heavy-and-tractor-trailer-truck-drivers.htm), [logisticians](https://www.bls.gov/ooh/business-and-financial/logisticians.htm) and [aircraft mechanics](https://www.bls.gov/ooh/installation-maintenance-and-repair/aircraft-and-avionics-equipment-mechanics-and-technicians.htm). The aircraft card correctly uses the occupation-specific 5% projection.
- Verified the other six profiles available for day 43 revision against [machine workers](https://www.bls.gov/ooh/production/metal-and-plastic-machine-workers.htm), [quality control inspectors](https://www.bls.gov/ooh/production/quality-control-inspectors.htm), [industrial engineers](https://www.bls.gov/ooh/architecture-and-engineering/industrial-engineers.htm), [electricians](https://www.bls.gov/ooh/construction-and-extraction/electricians.htm), [carpenters](https://www.bls.gov/ooh/construction-and-extraction/carpenters.htm) and [construction managers](https://www.bls.gov/ooh/management/construction-managers.htm).
- Checked branch definitions against the [National Career Clusters Framework guidebook](https://careertech.org/wp-content/uploads/2025/06/Guidebook-National-Career-Clusters-Framework.pdf). Checked safety and access claims against [Talking Safety](https://archive.cdc.gov/www_cdc_gov/niosh/talkingsafety/states/ne/entireNE.pdf#page=40), [machine guarding guidance](https://www.osha.gov/etools/machine-guarding/introduction/guards), [school science safety guidance](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction), [scissor hazard guidance](https://myusf.usfca.edu/usf-stages/costume) and [reasonable accommodation guidance](https://www.eeoc.gov/publications/small-employers-and-reasonable-accommodation).
- Checked the dated classroom calculations, the preservation of actual versus simulated results, the four revised attachments and the private plan evidence. No full blind key read, classroom trial, rendered-art review or independent verification of day 41's seven program listings was performed.
- No finding rests on memory. Classroom feasibility judgments are estimates from the written tasks and minutes.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**

<!-- read-hashes {"day:career-exploration-grades-6-to-8:34": {"courses/career-exploration-grades-6-to-8/u03-1/d034.md": "dd9aaf3d551afe26"}, "day:career-exploration-grades-6-to-8:38": {"courses/career-exploration-grades-6-to-8/u03-1/d038.md": "7f78f806a5c59aa8"}, "day:career-exploration-grades-6-to-8:40": {"courses/career-exploration-grades-6-to-8/u03-1/d040.md": "4318e58f8f7fd8a5"}, "day:career-exploration-grades-6-to-8:42": {"courses/career-exploration-grades-6-to-8/u03-1/d042.md": "072d34eb26beae2f"}, "day:career-exploration-grades-6-to-8:43": {"courses/career-exploration-grades-6-to-8/u03-1/d043.md": "5be9afc1c6ff4844"}, "day:career-exploration-grades-6-to-8:44": {"courses/career-exploration-grades-6-to-8/u03-1/d044.md": "09ec9fd16f09712b"}, "day:career-exploration-grades-6-to-8:45": {"courses/career-exploration-grades-6-to-8/u03-1/d045.md": "68764148987ac604"}} -->
