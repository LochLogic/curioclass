STATUS: PASS
Line: frame economics (trusted final read)

Read docs/courses/economics/frame.md in full against its frames.csv and course-list.csv rows, all 25 `econ-` rows of data/progressions/social-studies.csv (no economics or grade 12 entries in social-studies-excluded.csv), the one-hop seam rows (ss8-public-budget, wh2-industrial-revolution, ss7-silk-road-trade, ss1-choices, ss1-saving, ssk-i-think-because), DEFAULTS.md, the social studies lens and the AGENTS.md rules. The frame agrees with frames.csv (9 units, 80 days, 50 minutes, 5 a week, 16 weeks, spring), places every owned row once with its full codes, and covers every MA ECON and PFL code in the 2018 framework. As found, the read failed on one FIRM: the unit 8 day budget put the first tax return on the unit's third day (course day 61), before advertising, ways to pay and the informed action, while the econ-earning-income row sets it on day 64, alongside identity protection. That is fixed below; the rest are SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/economics/frame.md:20-24 | FIRM | contradicts layer above | Unit 8 budget orders job, budget, tax return, advertising and consumer protection, insurance, action. That puts the tax return on day 61, but econ-earning-income says "On day 64, apply this row alongside identity protection". The "if day 4 overruns" line then pointed at the wrong day | Reorder: job (1); labor market and budget (1); advertising, ways to pay and consumer protection (1); informed action (2); first tax return opening identity protection (1, day 64); insurance, identity finished (1); assessment; respond. "if day 4 overruns" becomes "if day 3 overruns" (done) |
| docs/courses/economics/frame.md:3 | SOFT | spelling | "catalogue id" is UK spelling | "catalog id" |
| docs/courses/economics/frame.md:71 | SOFT | spelling | "counsellors'" is UK spelling | "counselors'" |
| docs/courses/economics/frame.md:139 | SOFT | spelling | "whole-number labour costs" is UK spelling (copied from the econ-trade row) | "labor costs" |
| docs/courses/economics/frame.md:104, 107 | SOFT | wording | "readiness check before the unit opens" reads as a day outside the unit. The rows say the check "opens its unit", and the unit 7 budget puts it inside day 1 | "readiness check that opens the unit (inside day 1)" |
| docs/courses/economics/frame.md:105 | SOFT | precision | "US History II unit 3 used it earlier the same year" holds only for a grade 12 student taking US History II. The row says the courses between do not teach it, and a grade 11 student has not had US History II | Add "for a grade 12 student taking US History II", or drop the parenthesis |
| docs/courses/economics/frame.md:103 | SOFT | precision | "US History I used it in grade 11" applies only to a grade 12 student who took US History I. The frame says no row assumes it | "(a student who took US History I met it again there)" |
| docs/courses/economics/frame.md:36 | SOFT | precision | The tax return is listed as an addition with no home code. The econ-earning-income row now holds it in its notes, though PFL.T1.1 and T1.2 do not name taxes. The count stands, but the wording could note that the row places it | "a first tax return (1, unit 8, placed by econ-earning-income's notes, no code)" |
| docs/courses/economics/frame.md:127 | SOFT | ladder note | claim-evidence-reasoning is listed as retrieved in unit 2 (econ-price-controls). Only econ-financial-regulators names it as model_in | Fine as a scope and sequence choice. Could name unit 9 (econ-financial-regulators) as the row-backed use |

Counts: 1 FIRM, 8 SOFT.

For the layer above:
- data/progressions/social-studies.csv, econ-trade notes: "whole-number labour costs" and "labelled" use UK spelling. Change to "labor costs" and "labeled".
- data/progressions/social-studies.csv, econ-earning-income notes: the row names a course day ("On day 64"), which ties a progression row to the days layer. Suggest "Late in its unit, alongside identity protection, ..." so a renumbering below cannot contradict the row. This is only a suggestion; the row as it stands is not wrong.

For the layers below:
- none. days.csv already has the tax return on day 64 and consumer protection on day 61, which now match the frame.

Checked:
- Unit days 8+10+9+7+8+7+7+9+11 = 76, plus 2 course checks with 2 respond days = 80 = 16 weeks x 5 = 80. Units 7, 8 and 9 budgets total 7, 9 and 11. Each unit's days include its check, its respond day, and its readiness or retrieval task.
- Day references fall in their unit's range (unit 4: 28 to 34; unit 7: 52 to 58; unit 8: 59 to 67; unit 9: 68 to 78). Antitrust is day 29, taxes 32, tariffs 54, consumer agency 61 and 62, saving policy 69, college aid 72 and regulators 75.
- 25 rows: 3, 3, 3, 2, 2, 2, 2, 3 and 5 per unit. Each unit's standards list equals the union of its rows' codes, and every ECON.T1.1 to T7.8 and PFL.T1.1 to T4.2 code in ma-hss-2018.txt is owned. C3 ownership (D2.Eco.1 to 15, D2.Geo.11) matches, and D4.7 is practiced. The RH and WHST codes named exist, and WHST.11-12.6 is correctly not claimed.
- Seams: every `assumes` (ss8-public-budget, wh2-soviet-collapse, wh2-industrial-revolution, wh2-postwar-prosperity, wh2-great-depression, ss7-roman-economy, wh2-globalization) is listed with its row and handoff kind. ss8-public-budget and wh2-industrial-revolution `hands_on` match the econ rows. The model sources (ss1-choices, ss1-saving, ss7-silk-road-trade, ssk-i-think-because) have the stated model_out.
- Math leans: 7.RP.A.3, F-LE.A.1c and A-SSE.B.4 fit as described.
- Principles of Economics 2e chapter mapping fits (ch 16 insurance, 17 financial markets, 23, 29, 33 and 34 trade).
- Teacher background, verified: the FOMC held the federal funds target range at 3.75 to 4.00 percent on October 28, 2026 by a 10 to 2 vote (federalreserve.gov press release). The USTR section 301 tariffs on 60 economies were announced in July 2026 (ustr.gov, July 2026 press release).
- Teacher background, taken as right from knowledge: Public Law 119-21 and its provisions (Trump accounts, Parent PLUS caps, Grad PLUS end, the 529 K-12 limit), the 2026 standard deduction of $16,100, the IRA limit of $7,500 and the employee deferral limit of $24,500. Also the search monopoly remedies of September 2, 2025, the HSR Act of 1976, the copper section 232 tariff from August 1, 2025, and Learning Resources v. Trump (February 20, 2026, 6 to 3).
- Safety and sensitivity controls match the rows' notes: made-up offers and brands only, no family finances asked, scams shown as patterns, both lines of evidence on contested questions, and a printed path for every source.
- `frame.py check`: economics 0 failures.

Not checked: scope and sequence, days.csv (opened only to confirm the unit 8 finding), unit plans, days.

## Fixed and re-checked
1. FIRM, unit 8 day order (frame.md lines 20 to 24). The text now reads: "the labor market, income risk and the first-year budget, pay stub and withholding inside it (1); advertising evidence, ways to pay and consumer protection (1); the informed action (2); a first tax return, which opens identity protection (1, day 64, as econ-earning-income sets); insurance quotes, identity protection finished (1); assessment (1); respond day (1). The tightest unit: if day 3 overruns, consumer protection is finished in the action days". The unit still totals 9 days. The Teacher background line "before teaching days 61 and 62" now lands on consumer protection (day 61) and the action day that checks public advice (day 62).

`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:economics": {"docs/courses/economics/frame.md": "9496890ad9a10f2f"}} -->
