STATUS: FAIL
Line: section physical-education-grades-k-to-2 10.1

I read the complete section plan, all 11 supporting pieces, the unit plan, applicable course rules and relevant CSV records. The progression from controlled sends to cooperative play is coherent, and the assessment distinguishes accuracy, technique, knowledge and conduct. Three FIRM findings remain. The section is not ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-1.md:309–317 | FIRM | timing | The second single-lane response round requires coached movement and a separate unaided toss from each assigned sender. With 30 children needing movement work, 15 pairs receive 16 seconds each. Using the plan's own four-second movement allowance on line 275, four sends per pair consume all 16 seconds before changing pairs. With the four-second change on line 317, 15 × 20 + 30 seconds for contrast + 30 for reset = 360 seconds in a 300-second round. | In the single-lane version, assign each movement child's actual coached priority retry to the first visit, including swing or force where needed. Rehearse the other correction empty-handed. Reserve the second visit for the fresh unaided sends, six seconds each way and four seconds to change. Keep the separate exit visit during independent work. |
| u10-1.md:15,150–152,167,311 | FIRM | handoff | The return schedule starts on 103, losing the incoming day 101 hand-back. The last day saves reminders for midyear without routing the immediate day 113 hand-back. `handbacks.csv:208,221` requires both. The actual day pages correctly include them. | Add six private ten-second reminders from day 101 during the first marching minute on 102. At the end of 112 specify six private ten-second reminders from X112a or X112b during day 113's opening movement. Each costs 6 × 10 = 60 seconds within the allocated minute. Preserve existing assessment marks. |
| faces.md:10, opener.md:22, u10-1.md:310 | FIRM | content | The bottom pair is reserved for fresh interpretation on 112. The bottom-right happy portrait repeats the first and fourth practice portraits exactly, including hair, brows, eyes and mouth. A previously taught portrait is being supplied as a fresh case. | Replace only the bottom-right portrait with a distinct original happy face. Keep the expression recognizable, reserve the bottom pair for 112 and retain the separate assessment portraits. |
| u10-1.md:275 | SOFT | timing | The day 109 watch budgets 4 + 4 + 3 + 4 + 3 + 4 + 4 + 4 = 30 seconds per child. Five turns and the nominal change consume 180 seconds exactly. Saving ten briefing seconds leaves at most 2.5 seconds per internal helper change across four changes, before interruptions or an additional feed. | Give an explicit change procedure with the incoming child already beside the correct mark and the departing helper clearing on the stop. State how an interrupted turn is carried forward when the saved seconds are exhausted. |
| u10-1.md:170,198,241,255 | SOFT | engine | These `On your own` parts depend on a receiver or active partner. Day 107 is explicitly the pair game throughout. The movement engine permits partner practice, so the five-minute floor is available, but the role names misdescribe the organization. | Name the receiver-dependent portions `Partners`, or give genuinely individual rehearsal before partner play. Keep the same minutes and explain where the previous exit group works. |
| u10-1.md:351 | SOFT | other | The final source paragraph contains production instructions and an unexplained reference to “plan read C.” It also mixes a December 12 historical check with December 14 source records. | Retain the source links and local verification instruction. Remove the internal read reference and use the source register's documented dates consistently. |
| lanes.md:10–16, opener.md:14–16 | SOFT | safety | The small-room directions require clearance around movers but leave the room perimeter unspecified. The cited activity-room guidance specifies a separate perimeter safety zone. | Add a continuous clear perimeter of at least one meter in activity rooms, alongside the existing arm-space and door-clearance requirements. |

Counts: 3 FIRM, 4 SOFT.

**Data fixes for the lead**

- None required for the three FIRMs. The existing hand-back rows are correct.
- If the single-lane short-course issue below is resolved with an alternative opening, update the common `days.csv` `by_hand` text on rows 102–112 accordingly.

**For the layer above**

- `s10.md:103–105`, `frame.md:88–91`, `scope-and-sequence.md:313–321` and `days.csv:103–113` need a consistent small-room provision for the 64-session route. The unit promises a single watched lane in a small room. The CSV requires relocation for 15 parallel lanes on day 109. The section follows that requirement. A one-minute distance station affords only 60 ÷ 15 = 4 seconds per pair in one lane, before a role reversal or moving back after success. Specify an executable single-lane folded practice schedule, or explicitly identify the additional space as required access for that route. Retain the distance, tape-target, face and encouragement practice and independent closure.

**For the layers below**

- Day 112 repeats the overfilled second single-lane visit. Its home restart also loses the fresh missed-roll situation.
- Days 102, 104, 107 and 108 use partner-dependent work under the solo heading.
- The day 109 watch and both assessment days warrant particular attention to transitions. See the days report.

**Checked / not checked**

- Read `u10-1.md`, `s10.md`, all 11 pieces, relevant frame and scope lines, `DEFAULTS.md`, engine and lesson rules, section-plan requirements and applicable repository read rules.
- Checked the relevant days, items, wrong answers, parts, errors, materials, hand-backs, ledger and source records. Compared the SVG content with the intended tasks and keys. The repeated portrait finding concerns stimulus identity, not drawing quality.
- Both requested `dayshape.py` reports completed with zero findings for this section. The three reported day faults were in unit 7.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check` returned zero failures. The individual in-memory lesson and piece checks returned no failures.
- Verified the six indicator meanings against the [2024 National Physical Education Standards](https://shapeamerica.org/standards/pe/new-pe-standards/), room precautions against [Nova Scotia Physical Education Safety Guidelines, page 296](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=308), and warm-weather provisions against [CDC heat guidance](https://www.cdc.gov/heat-health/about/index.html).
- The error register identifies its anticipated errors as from memory. Activity timings and performance targets are original, untested choices. No live class, individual medical plans or rendered print pages were checked.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-k-to-2:10.1": {"courses/physical-education-grades-k-to-2/u10-1/faces.md": "aaae3a307226107d", "courses/physical-education-grades-k-to-2/u10-1/family.md": "2732da07f0617f29", "courses/physical-education-grades-k-to-2/u10-1/first.md": "c634238254b09b6b", "courses/physical-education-grades-k-to-2/u10-1/landing.md": "5d1c32bf310f2c92", "courses/physical-education-grades-k-to-2/u10-1/lanes.md": "cc4a3b30bbe0a893", "courses/physical-education-grades-k-to-2/u10-1/movement.md": "508f1ed79bd71447", "courses/physical-education-grades-k-to-2/u10-1/opener.md": "0639467c2c189c78", "courses/physical-education-grades-k-to-2/u10-1/record.md": "44382fda3c1d23d5", "courses/physical-education-grades-k-to-2/u10-1/return.md": "e3c7755d6bc80a06", "courses/physical-education-grades-k-to-2/u10-1/second.md": "a8cabab3ac0fa9cb", "courses/physical-education-grades-k-to-2/u10-1/waiting.md": "152677270802b3d1", "docs/courses/physical-education-grades-k-to-2/u10-1.md": "da1bf27ef649dcd5"}} -->
