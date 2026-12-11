STATUS: PASS
Line: unit health-grades-6-to-8 9

The contributor read checked the rendered unit plan against the course frame, scope and sequence, day ledger, progression seams, two carried NHES indicators, HECAT Module V, and the health approach and safety guidance. Days 42 and 43 use scripted help-seeking with fictional cases. The day 42 retrieval has a leave-out bridge, both step cards are withdrawn before the independent exit, and day 43 uses two unseen cases. The plan is ready for its final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s09.md | | | No findings on the text read. | |

Counts: 0 FIRM, 0 SOFT.

For the layer above: The general Child Welfare Information Gateway prevention link in the frame's sensitivity source list did not open in the automated reader. Replace or supplement it with the [CDC child sexual abuse overview](https://www.cdc.gov/child-abuse-neglect/about/about-child-sexual-abuse.html), which the unit uses for the prevention background.

For the layers below: None.

Checked:

- The day list matches the two ledger rows. The scope and sequence is green, and unit 9 is open. The plan uses the grade 5 handoff on day 42, leaves the day 38 bilingual opt-out route in place, and names the unit 20 bridge on day 91.
- The teacher models telling and gives feedback before the assessment. The check samples recognizing a need for help, selecting a second trusted adult, scripting a spoken request and writing a private note. The five short items apply the five facts and the valuing item scores the reason. Both sessions total 45 minutes. Thirty first slips take about 10 minutes of the 19-minute independent block.
- Checked the helpline purposes and the 2025 survey's 9 percent finding for ages 9 to 12. Used the survey only as a measure of belief. The error register labels all seven anticipated errors “from memory.” The inaccessible frame link supplied no teaching fact.
- `python -X utf8 scripts/plan_facts.py health-grades-6-to-8 s09.md` rendered the plan. `python -X utf8 scripts/check_safety.py` passed. The lane runner owns the course gate.

Not checked: section plans, days, standalone items, or local reporting and opt-out contacts.

The read found 0 FIRM. Before the read, the draft's day-span header and card-withdrawal wording were made explicit, and the prose was shortened to fit the cap.

unitplan.py check: 0 failures on s09.md. The course-wide invocation returned 1 for the unfinished s10.md starter. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-6-to-8:9":{"docs/courses/health-grades-6-to-8/s09.md":"2d0e961c3ee80529"}} -->
