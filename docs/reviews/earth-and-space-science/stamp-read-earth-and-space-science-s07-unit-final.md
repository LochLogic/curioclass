STATUS: PASS
Line: unit earth-and-space-science 7

I read docs/courses/earth-and-space-science/s07.md in full, with its facts from data from plan_facts.py. I judged it against the frame (the unit 7 row, the Seams rows, the models table, the course-level checks), the scope and sequence's unit 7 section and its tables, days.csv days 106 to 123, the progression rows ess-climate-proxies and ess-climate-model-test with their assumed rows, the Chemistry days the reteach cites (118, 127, 133), APPROACH-SCIENCE, UNIT-PLAN, the lens, the rubric and DEFAULTS. The unit plan agrees with the layers above:
- Day span 107 to 123, its four sections, the kinds and the day list all match.
- The readiness check sits on day 106 and the reteach on day 108. Retrieval falls on days 107, 110, 114, 115 and 116.
- The report is drafted on day 119 and scored after revision on day 121. The sitting is on day 122 and the respond day, with the sky log readiness check, is day 123.
- The safety controls for the wood rounds match the frame and days.csv.
- The storyline runs from the ice record to calibrated proxies to a one-box model tested and found to fail on abrupt change. The model is revised at named points with named evidence.

I recomputed every number in the items and keys and found them all right: the readiness keys, the retrieval prompts, the forcing column (4 log2(C/320) gives 1.53, 1.56, 1.61 and 1.65), the model steps (0.90, 0.94, 0.98, 1.03), the earlier case (0.025 °C, then 0.20 °C), the four Pine Sound strips' dates and calibrations, and the ice-strip layer count of 10 a span. I checked the NCA5 Northwest table 27.1 values against the source (2050: 0.60 and 1.03 ft; 2100: 2.64 and 5.98 ft; Tacoma 0.9 and 1.6 ft; baseline 1991 to 2009) and they are right. Every part fits its minutes. Verdict as found: PASS, with no FIRM faults.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:101 | SOFT | item, one ask | Report prompt 2 bundles several asks: plot, quantify a miss, step the earlier case, compare it with the ice record, and name a revision. That is two parts of CUR-ESS.21 (the measured record and the natural records) in one prompt. | Split it into 2a (plot model and measurements; quantify one miss) and 2b (step the earlier case against the ice record; say what needs revision), each with its own look-fors. |
| s07.md:64 | SOFT | retrieval row | The row cell reads "Chemistry unit 9", not a progression row id. | Write "chem-earth-energy-climate; chem-climate-forecast (Chemistry unit 9)". |
| s07.md:25-28 | SOFT | three dimensions | The outcome table paraphrases the work but does not name each practice, core idea and crosscutting element, as APPROACH-SCIENCE field 2 asks. | Name the elements in each row: for example, "Practice: analyzing and interpreting data; CCC: stability and change". |
| s07.md:176-178 | SOFT | tools (rule 8, 10) | No use of either tool is given one named job (show why, practice with feedback, or check unaided), and there is no TOOL-ASKS.md link. The course has no TOOL-ASKS.md yet. | Name one job for each use, and add the link once the file exists. |
| s07.md:100-102, 119-121 | SOFT | owner convention | The report parts are owned by 7.4, where they are written, while the sitting parts are owned by 7.2, where they are taught. Each choice is defensible, but the two are mixed. | Say which convention applies in one line, or use the teaching section (7.3) for the report parts. |
| s07.md:86-90 | SOFT | data check | The CO2 and GISTEMP values for 2021 to 2025, and the 2010 anomaly (+0.73), could not be checked: their hosts are blocked from this session. They match the values I know to within about 0.04 ppm. | Re-check them against the two linked files before the day pages are built. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none. Tooling note: plan_facts.py prints "CUR-ESS.20/21: no own-word line in the standards file; code not found" and "Standards files: ." But data/standards/curio-science-electives.txt holds both lines (24 and 25). The skeleton's standards lookup should read that file.
For the layers below: none. No section plans exist.

Checked:
- Day list against days.csv; header, sections, kinds and days.
- Readiness on day 106, the reteach on day 108, and retrieval rows against the frame Seams and the scope table.
- The Chemistry pages the reteach cites (days 118, 127, 133).
- All item keys and arithmetic: readiness items, retrieval prompts, the forcing column, model steps, the earlier case, and the four Pine Sound strips with the ice layer count.
- Timing: day 106 (10 min), 108, 110, 119, 121, 122 (5 + 40 + 5, items 12 + 18 + 10), 123.
- Look-fors and two samples on every teacher-judged item; error letters; marking and response time.
- Safety (wood rounds, allergies, no cutting, handwashing); the three paths; cost; the sensitivity sources for climate worry.
- Facts:
  - NCA5 table 27.1 checked against the source.
  - From memory, not opened this session: the Severinghaus and Brook value (9 ± 3 °C at about 14.7 ka), the Köhler value (about 10 ppm over about two centuries) and the Steffensen anchor (11,700 b2k).
- APPROACH-SCIENCE fields; unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:earth-and-space-science:7": {"docs/courses/earth-and-space-science/s07.md": "14709fbe8eb1d949"}} -->
