STATUS: FAIL  
Line: section health-grades-k-to-2 17.1

I read the complete section plan, all 16 non-day pieces, the unit plan, the relevant course rules and ledger rows, and the preceding teaching and feedback instructions needed to judge day 82. The section preserves the assessment goals, separates choices from explanations, and provides substantial safeguards for sensitive content. One defect in the assessment paper threatens the private return and repair process. The section needs a correction before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/health-grades-k-to-2/u17-1/spaces.md:8-11` | FIRM | handoff | The response sheet has six boxes but no owner field. `opener.md:26` makes this the only sheet taking marks. `u17-1.md:96,100,107` requires collecting it in row stacks, assigning individual feedback and returning it privately. Numbered folders alone cannot identify a detached, folded sheet. The print instruction to match folder numbers does not explicitly put that number on the sheet. This breaks lessons 37 and 58 in `lessons.txt` and puts private feedback at risk. The blank-piece renderer at `scripts/lesson.py:3705-3711` supplies no automatic identification line. | Add a small `Folder no. ____` field visible on the outside of the folded sheet. Require the teacher to enter the matching number before distribution, including on folded scrap substitutes. Keep all six drawing spaces and the existing masking order. |
| `docs/courses/health-grades-k-to-2/u17-1.md:36,81` | SOFT | content | The practice description for `s17-E2` in `items.csv:860` says every practice action is supplied. Sam independently chooses a destination in the section plan and in `s17-P81-6`. The assessment still demands a new decision about maintaining a limit, so this discrepancy does not give away the answer. | Replace the final sentence of the assessment row's practice description with the section's distinction between Jo's scripted response and Sam's independent choice of destination. |
| `courses/health-grades-k-to-2/u17-1/family.md:14-22` | SOFT | handoff | The advance note omits the pool conversation preview included in `s17.md:81-85`. Day 79 already instructs the teacher to prepare that preview separately, and `home.md` supplies the actual task on day 81, so the hand-off survives. The two sets of advance instructions could nevertheless produce different packets. | Include the bilingual day 81 conversation preview from unit field 9 in `family.md`. Identify that page as the advance preview alongside `leave17.md`, and retain `home.md` for day 81. |
| `docs/courses/health-grades-k-to-2/u17-1.md:117,134` | SOFT | other | The plan still describes several prerequisite sections as planned only and lists the section's completed pieces as work remaining. The referenced boundary strip, help pictures and face card exist. | Update the availability statements to identify the existing materials. Retain the pending local procedures, sensitivity read and dated health expert read. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead:

- `items.csv:860`, `s17-E2`, `practice` cell. Replace “Supply every practice line and action in advance.” with “Script Jo's response in full. Sam already seeks help and chooses only the destination.”
- `materials.csv:396`, Private response sheet, `note` cell. Specify that the matching folder number is entered on the outside of each folded response sheet before distribution.

For the layer above:

- `s17.md:17` and `days.csv:82` prescribe different day 81 allocations. The unit plan gives 2 + 3 + 5 + 6 + 7 + 5 + 2 = 30 minutes. The ledger and section give 5 + 6 + 5 + 3 + 5 + 6 = 30. Reconcile the unit's timing sentence with the ledger, explicitly locating the hook, preparation and face check in the revised allocation. Preserve the five independent minutes and the full assessment preparation.
- `s17.md:69` describes finding each sheet's first visible missed step in the five-minute scan. `days.csv:83` and the section allocate that scan to the first two marks and another ten teacher minutes to the other four. State the complete arrangement in field 7, including the additional 150 seconds for folder cues and separate clarification time. The classroom scan alone is 30 × 10 seconds = 300 seconds. The additional scan is 30 × 20 seconds = 600 seconds.

For the layers below:

- Day 82 must reconcile its growth-marker directions with the section's error D rehearsal and `retry.md`. See the days report.
- Carry the response-sheet identification fix into day 82's preparation and paper substitute.

Checked / not checked:

- Checked the section's standards, two-day sequence, disclosure safeguards, alternative supervision, bilingual notices, teaching materials, assessment ownership, repairs and return windows against the named upper layers.
- Checked day 81's planned engine allocation. The full plan totals 30 minutes, including eight partner minutes and five independent minutes. The short allocation totals 20 minutes plus seven explicitly assigned classroom-routine minutes.
- Both requested day-shape reports returned zero findings across 55 teaching days. The frame check returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only course check with browser printing disabled returned zero failures for both section days and all 16 pieces. Printed page fit remains unverified.
- Verified the referenced standards against [National Health Education Standards](https://shapeamerica.org/standards/health/new-he-standards/) and [CDC HECAT Module SH](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_sh.pdf). The section identifies practice without claiming an additional indicator.
- Verified the growth and tooth-loss facts against [MedlinePlus Child Development](https://medlineplus.gov/childdevelopment.html), [Eruption Charts](https://www.mouthhealthy.org/all-topics-a-z/eruption-charts) and [Characteristics of Life](https://science.nasa.gov/astrobiology/learning-resources/alp/characteristics-of-life/).
- Checked privacy and disclosure guidance against [HealthyChildren body-boundary guidance](https://www.healthychildren.org/English/ages-stages/preschool/Pages/Sexual-Behaviors-Young-Children.aspx), [Responding to a Disclosure](https://childhelp.org/wp-content/uploads/2026/11/Responding-to-a-Disclosure.pdf), [Childhelp guidance](https://childhelphotline.org/) and [988 Lifeline](https://988lifeline.org/). Local procedures and actual supervision arrangements remain unverified.
- Inspected picture content for factual agreement only. Error predictions, including E, remain explicitly marked as memory-based in the plan. Classroom timings are estimates, untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:health-grades-k-to-2:17.1": {"courses/health-grades-k-to-2/u17-1/books.md": "5f2c370c55b91a95", "courses/health-grades-k-to-2/u17-1/doors.md": "a6e07c65f11dbd4b", "courses/health-grades-k-to-2/u17-1/drawer.md": "b7e6a7c17439d141", "courses/health-grades-k-to-2/u17-1/family.md": "7a3f1f6877dc104a", "courses/health-grades-k-to-2/u17-1/growth.md": "359e93e4fe737b65", "courses/health-grades-k-to-2/u17-1/home.md": "a91cd147ae03ab39", "courses/health-grades-k-to-2/u17-1/kite.md": "a7f81ee8d5220eee", "courses/health-grades-k-to-2/u17-1/lines.md": "1e3c4fc8b777174e", "courses/health-grades-k-to-2/u17-1/opener.md": "735cbd85db8d60a4", "courses/health-grades-k-to-2/u17-1/play.md": "fe39c33c7cb95ba6", "courses/health-grades-k-to-2/u17-1/pool.md": "cc5cd8d5e7f74c5e", "courses/health-grades-k-to-2/u17-1/record.md": "b39f5c635e41ff18", "courses/health-grades-k-to-2/u17-1/retry.md": "259552c422b034f7", "courses/health-grades-k-to-2/u17-1/route.md": "a9852accf09e402c", "courses/health-grades-k-to-2/u17-1/spaces.md": "2f77d22e32d2fdf3", "courses/health-grades-k-to-2/u17-1/table.md": "bfd88e89adecfa93", "docs/courses/health-grades-k-to-2/u17-1.md": "bea96829ec1b2dd1"}} -->
