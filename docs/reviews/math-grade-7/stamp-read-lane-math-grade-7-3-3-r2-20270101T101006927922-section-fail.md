STATUS: FAIL  
Line: section math-grade-7 3.3

I read `u03-3.md` in full, all five section pieces, the complete unit plan, the applicable course rules and data, and the four receiving day pages. The circle mathematics, assessment coverage and progression from labeled models to independent work are sound. The section needs corrections before final read. The shortened response day loses its check of every student's assignment, two assessment features lack a matching independent retry, and a general transition instruction contradicts the timed activities.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-3.md:209,216-219` | FIRM | engine | The 45-minute version drops the entire comparison part, including the only `Show: cards` and the teacher's check of each assignment. Using recorded groups directly retains the grouping decision but loses I2. `ENGINES.md:53,108,155` requires the check during sorting. The opening currently shows only the meaning of an earlier ordered pair. | On the short day, retain the assignment check inside the opening. Allow 60 seconds to open the packet and identify the cue, 60 for retrieval, 90 to scan the retrieval and 90 to check 30 folded row cards at three seconds each against the prepared record. Correct mismatches privately as the repair starts. Print `Show: cards` and the teacher move in that part on both the plan and day 44. Drop only the separate comparison. |
| `u03-3.md:218-227`, `repair.md:30-31,51-52`, `opener.md:29-30` | FIRM | handoff | Unit field 5 and the section's line 83 score height and preservation separately. The response promises an independent retry of the selected feature. The F comparison mentions both, but its independent task asks only about edges. A student who omitted height or preservation can complete that retry without showing either. Day 44 explicitly promises to check these features at lines 47 and 62. | Add two selectable instructions to the F retry. For height, draw the 24-sector strip from a circle of radius 10 units, mark a radial side and label the height it approaches. For preservation, match the 12 original sectors to the rearranged sectors and explain why the covering stays fixed. Assign only the missed feature. Add corresponding checks to the opener, plan, day and item data. Keep the existing curvature choice. |
| `u03-3.md:131,135,176,217` | FIRM | timing | The instruction to reserve the last minute of **each** part for clearing, filing or passing materials conflicts with explicitly occupied minutes. Day 42's last two Together minutes require 90 seconds alone and 30 checking. With the final minute reserved, only 60 of the required 120 seconds remain. Day 44's comparison also occupies 120 + 150 + 30 = 300 seconds before any separate clearing minute. | Replace the blanket last-minute instruction with the specific transitions already scheduled in the day blocks. State that the two-minute retries retain all 120 seconds, assignments are confirmed during the final 30 seconds of comparison, and papers are cleared or passed at the named collection and filing times. |
| `u03-3.md:107` | SOFT | handoff | “More than ten of thirty” gives the right result for the assumed class but loses the portable threshold in `UNIT-PLAN.md:114` and the kit's lesson 48. The opener and days use the portable version. | Write “If more than a third of the class are nearly or not yet” and retain the smaller-group branch. |
| `u03-3.md:5-7` | SOFT | other | The header omits the day range and counts by kind requested in `UNIT-PLAN.md:238-239`. The four blocks themselves supply the correct information. | Add “Days 41 to 44. Two Application days, one Check day and one Respond day.” |
| `u03-3.md:53-79` | SOFT | content | Several displayed assessment prompts depend on information left in the unit plan. In particular, the diameter question lacks the 6.5 cm radius and the cord question lacks the 15 m display description. The actual item rows and student page include both givens, so the assessment is runnable. | Either give the complete stems from `s03-E1c` and `s03-E2a` or retain only the ownership and shape notes, pointing to unit field 5 for complete items as `UNIT-PLAN.md:250-253` directs. |

Counts: 3 FIRM, 3 SOFT

Data fixes for the lead:

- `items.csv`, `s03-P44-7`, retain the existing curvature comparison and add the selectable height and preservation prompts described above. Add the corresponding answers and look-fors. The height approaches 10 units. Every original sector appears once without gaps or overlaps, preserving area. Raise the item version.
- `wrongs.csv`, retain the existing `s03-P44-7` curvature error. Add a height example of 20 units under A and a preservation example claiming that moving the pieces changes the covered area under `x`.
- `ledger.csv`, the `u03-3` day 44 “Separate strip repairs” case should also record the radius-10 height task and the 12-sector preservation task.

For the layer above: none.

For the layers below: Carry the corrected short-day assignment check and the independent height and preservation choices into `d044.md`. Days 41 and 42 also fall short of their recorded proportional-retrieval allocations, as detailed below.

Checked / not checked:

- Read `areas.md`, `choices.md`, `disk.md`, `opener.md` and `repair.md`. Checked diagram content, dimensions, blank assessment supports, group instructions, hidden checks and answer space in the source.
- Checked unit field 5 against the nine assessment rows, their wrong-answer rows and the private component record. The allocation is five E1 features, eight E2 features and seven E3 features.
- Verified the source mapping against [Lesson 9, Applying Area of Circles](https://im.kendallhunt.com/MS/teachers/2/3/9/preparation.html) and [Lesson 10, Distinguishing Circumference and Area](https://im.kendallhunt.com/MS/teachers/2/3/10/preparation.html). The mapped instructional purposes are supported.
- Verified the dissection and proportionality references in the [Geometry Progression, page 8](https://mathematicalmusings.org/wp-content/uploads/2016/03/ccss_progression_g_7_hs_2016_03_27.pdf) and [Ratio Progression, pages 8 and 9](https://commoncoretools.wordpress.com/wp-content/uploads/2012/02/ccss_progression_rp_67_2011_11_12_corrected.pdf). Predictions of student errors A, B, C, D, G and I remain from memory, as identified in the error register.
- Both requested day-shape reports returned zero engine findings. The structural frame check returned zero failures. Direct nonprinting checks of all five pieces returned no failures.
- The filtered full `lesson.py check` stopped because the read-only sandbox has no usable temporary directory. Printed pagination and physical handwriting fit remain unverified.
- No earlier reports, prohibited folders or Git history consulted. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.3": {"courses/math-grade-7/u03-3/areas.md": "21b69d2cb960f3df", "courses/math-grade-7/u03-3/choices.md": "05b3a3ab97988d73", "courses/math-grade-7/u03-3/disk.md": "08f78222e2ccaed6", "courses/math-grade-7/u03-3/opener.md": "55fcb30f77bf0039", "courses/math-grade-7/u03-3/repair.md": "6b9d86be42817379", "docs/courses/math-grade-7/u03-3.md": "1c63d6f2eb034da2"}} -->
