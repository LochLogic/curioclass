STATUS: FAIL
Line: unit health-grades-3-to-5 20

I read s20.md in full with its generated facts, the frame, scope and sequence, both day rows, the grade 5 body-safety progression row and its grade 4 and 6 handoffs. The read found two hard faults. The written plan now teaches and checks the full telling step. The generated version still assigns unit 20 ownership of two indicators that the frame places elsewhere.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:12 (generated field 2, lines 17 and 18) | FIRM | Indicator ownership | Both generated entries say the indicator is “owned and assessed in this unit on its unmarked days.” The frame assigns S4.5.4 to unit 12 and S3.5.1 to unit 3. Day 85 explicitly says the codes are practiced only. | Have the shared facts renderer label each indicator “practiced here” when the unit has no ownership of it. Use ownership wording only for a code the unit owns. |
| s20.md:20 and s20.md:45 | FIRM | Skill steps | The frame's help card includes telling why it matters. The written sequence went from what happened straight to what help was needed. The item 1 guide could give full credit for “Coach, the volunteer rubbed my shoulders. Can you help?” without any sign of what troubled Ari. | Model the missing step and mark it separately. Accept a concrete detail showing that the touch was unwanted, including Ari moving away. Fixed. |
| s20.md:39 | SOFT | Materials | Day 85 begins without the step card, then asks pairs to return “scripts and cards.” A teacher could be unsure which cards to hand out. | Say “collect Kit's scripts” after partner feedback. |

Counts: 2 FIRM, 1 SOFT.

For the layer above: The frame, scope, days.csv and progression agree. The lead needs to correct the shared facts renderer so both indicators display as practiced in unit 20, then rerun the facts view.

For the layers below: none.

Checked:

- Both day-list rows match days.csv word for word. Section 20.1 owns all five items. Day 84 retrieves grade 4 unit 13 with its leave-out bridge. Day 85 is the unit check. The grade 5 year-end check on day 88 excludes this unit.
- Checked the two NHES practice codes and both HECAT outcomes against the named standards lines. Checked the objectives, five fictional scenes, model, pair rehearsal, feedback, card withdrawal, exit, and teacher look-fors and sample responses for the five items. Item 1 remains an unaided telling line.
- Day 84 uses 5 + 7 + 8 + 4 + 4 + 2 = 30 minutes. Day 85 uses 5 + 2 + 7 + 9 + 4 + 3 = 30 minutes. Fifteen pairs work concurrently and students complete the check individually. Marking takes an estimated 30 × 2 = 60 minutes after class. The next lesson counts the four-minute retry once.
- Checked the bilingual day 82 notice, who chooses, unit 18 alternative, written rehearsal, adult response to disclosure and private route to help. The cited sources support the no-blame fact and the hotline's guidance role. The frame's federal prevention page retains its browser-check flag. [CDC HECAT, grades 3 to 5, pp. V-4 and V-5](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_v.pdf) and [hotline service description](https://childhelphotline.org/how-it-works/).
- The course checker printed `PASS docs/courses/health-grades-3-to-5/s20.md` before and after the edit. It printed no unit 20 section-file findings. A fresh facts render still contains the ownership error.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 now teaches why the touch mattered to Lee. Field 5 tells the teacher how to recognize that step in Ari's words and mark it separately. The generated ownership finding remains open.

unitplan.py check: 0 failures on s20.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-3-to-5:20": {"docs/courses/health-grades-3-to-5/s20.md": "4fdc98faee27b4d3"}} -->
