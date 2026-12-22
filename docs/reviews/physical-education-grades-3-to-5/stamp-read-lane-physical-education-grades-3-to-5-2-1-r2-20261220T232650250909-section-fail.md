STATUS: FAIL  
Line: section physical-education-grades-3-to-5 2.1

I read the complete section plan for days 12 to 22 against the unit plan, relevant course rules, progression and ledger rows, and day engines. The teaching sequence, assessment structure and retrieval generally agree with the layers above. One FIRM remains. The respond day loses a separately assessed catching cue. The section is not ready for final read. The section folder does not exist in this checkout, so there were no separate pieces to inspect.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-1.md:30,224-230 | FIRM | handoff | Item 2 records hands out, tracking and giving separately, as required by `s02.md:49,62`. Receive assigns B for stiff arms, H for tracking and a separate task for control. A child who tracks the ball, gives on contact and secures three catches across both heights but consistently keeps the hands against the body has a missing cue with no assigned repair. Day 22 requires practice on the cue each child needs. | Add a Receive branch for hands out. Demonstrate waiting with hands against the body and reaching toward the arriving ball. Practice reaching into the ball's path with a slow, reachable feed, then independently retry at a different reachable height. Record the reach separately from tracking, giving and control. |
| u02-1.md:99,146 | SOFT | timing | The single-lane alternative leaves the first three station rounds underspecified. Fifteen pairs sharing 240 seconds have 16 seconds per pair per round, including switches. The explicit exchange allowance later in the same part is 20 seconds per pair, which would require 300 seconds. The final five-minute exchange fits exactly. | Specify the shorter live turn for the first three rounds. Have each partner rehearse one attempt behind the line and take one live attempt, with feedback during the next wave. Reserve the stated 20 seconds per pair for the final exchange. |
| u02-1.md:78,85,200 | SOFT | timing | The error table promises five minutes for the day 20 Roll repair. The conduct watch takes 6 × 30 = 180 of the opener's 300 seconds, leaving 120 seconds for the hand-back, contrast and initial practice. The plan does not say explicitly how the remaining repair practice and retry overlap the conduct watch. | Specify that the six conduct waves use the floor roll, with waiting children rehearsing the release independently. Identify the last minute as the retry, keeping the conduct observation unaided and the assessment gate out of sight. |
| u02-1.md:15,95,256 | SOFT | safety | The small-room alternative controls the sends and checks footing, but does not identify the perimeter clearance or door hazards addressed by both cited safety guides. | Add a small-room instruction to mark a clear perimeter of at least one meter, protect against opening doors and keep traffic outside the activity area. Use the existing shadow alternative when that clearance is unavailable. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead: none. The existing `ledger.csv:180` definition of hands out supports the missing repair.

For the layer above: none.

For the layers below: none identified. No day files were available for a separate day read.

Checked / not checked:

- Read all eleven planned days, seven assessment items, eight teaching exits, error responses, alternate year paths and access provisions.
- Checked every column of `days.csv` rows 12 to 22 and the corresponding ledger entries. The course data directory contains only `days.csv` and `ledger.csv`. No separate items, wrongs, parts or materials CSV was available.
- All eleven day totals are 35 minutes. The teaching days meet the movement engine's five-minute individual or partner floor. Day 22 provides nine independent minutes.
- The principal check rotations balance. Day 20 uses five visits of 120 + 90 + 30 seconds. Day 21 uses six visits of 40 + 100 + 40 seconds, followed by Sky's four-minute visit. These are planned allowances, untested with children.
- Both verbose `dayshape.py report` runs completed with no finding for section 2.1. They reported faults in other sections. `frame.py check physical-education-grades-3-to-5` returned zero failures.
- The filtered `lesson.py check` could not finish because the read-only sandbox had no usable temporary directory.
- Verified the general equipment, footing and room precautions against the [Nova Scotia Physical Education Safety Guidelines, printed page 296](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=308), [SPHEReS Indoor Facilities](https://myspheres.ca/en/fundamental-reading/indoor-facilities/) and [SPHEReS Instructional Considerations](https://myspheres.ca/en/supplemental-reading/instructional-considerations/). The dedicated flying-object safety review and individualized adapted PE review remain outstanding.
- The low-roll and underhand teaching cues and invented error examples remain marked from memory in the plan. No separate student materials, rendered pictures or generated answer keys were available to check.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-3-to-5:2.1": {"docs/courses/physical-education-grades-3-to-5/u02-1.md": "658636e90aa52da1"}} -->
