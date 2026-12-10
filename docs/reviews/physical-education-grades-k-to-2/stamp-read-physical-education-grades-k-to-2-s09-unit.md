STATUS: FAIL
Line: unit physical-education-grades-k-to-2 9

I read unit 9 in full, including the facts rendered with the plan, against the band frame, scope and sequence, day ledger, progression and PE guidance. All 11 day-list rows match the ledger word for word. The read found five hard faults. Two are fixed in the plan. Two remain in the generated facts, and the low-equipment path still has no way to complete the required conduct observation when the school has carpet or dry grass but no movable mat.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s09.md:6, rendered field 2 | FIRM | Indicator ownership | The rendered text says all three tilde indicators begin here and are owned later. Kindergarten units 1 and 2 already own jumping and still balance. The rope indicator also began in kindergarten. | Render S1.2.2 and S1.2.5 as used in a new setting after kindergarten ownership. Render S1.2.16 as a further try toward grade 2 ownership. |
| s09.md:10, rendered field 2 | FIRM | Model handoff | The rendered text says the frame names no model for this unit. The frame's cue-words row applies to every later motor unit, and both grade 1 progression rows carry it in and out. | Render cue-words as carried from kindergarten in field 2. |
| s09.md:92 | FIRM | Equipment and conduct | Carpet or dry grass meets the frame's surface requirement. If no mat can be borrowed, students can do the skill tasks but the teacher cannot observe the required paired mat carry. Leaving the mark open records that gap. | In the frame and the day 99 conduct note, allow a pair to carry and place a folded towel together when no mat is available. Use it only for the handling observation. Keep the soft-surface requirement for movement. |
| s09.md:8 | FIRM | Short-period timing | At 20 minutes, six two-minute baseline groups, three minutes of equipment handling and two minutes each for warm-up and cool-down use 19 minutes. That leaves one minute for retrieval, the demonstration and closure together. | Use six 90-second observation groups in the short period and model the carry during setup. The revised field 7 budgets the full 20 minutes. |
| s09.md:39 | FIRM | Scoring and response | A child can take off on both feet, land on stiff knees and hold for two counts. That misses the soft-landing criterion but fits neither the takeoff error C nor the balance error D. The response groups had no move for that child. | Add error G to both forms of item 2 and the register. On day 101, watch a small jump with knees bending on landing before returning the child to the rope. |
| s09.md:56 | SOFT | Exit coverage | The day 92 exit samples shifting onto the knees. Transfer onto the back is taught but is only visible in practice. | During the watched practice, also note a controlled shift onto the back. Keep the exit to one performance. |

Counts: 5 FIRM, 1 SOFT.

For the layer above: In frame.md's unit 9 conduct clause and the days.csv day 99 conduct note, add “If no mat is available, carry and place a folded towel with a partner for this observation.” Keep the towel out of the movement stations. The separate renderer fixes are to distinguish reused indicators from preparation for later ownership and to include the frame's cue-words model for every later motor unit.

For the layers below: none.

Checked:

- Section 9.1 spans days 91 to 101. I compared every printed day, school day, kind, goal, code and note with days.csv, and checked skills, retrievals on days 91, 94 and 96, checks on days 99 and 100, and response on day 101.
- I checked the two grade 1 skills, their kindergarten prerequisites and grade 2 handoffs, the five named indicator codes, the day 97 balance story, day 98 cue-card withdrawal and the mid-year return on days 123 and 124. Neither skill carries a cross-subject prerequisite.
- I checked the teaching-day exits and assessment tasks against their goals, the section owner, look-fors, sample performances, cue-specific response and private growth record. The conduct schedule covers 3 pairs on each of 5 practice days, or 30 children.
- Each full check day needs 9 minutes for individual observations and changeovers. Five children at 30 seconds plus 30 seconds to change groups makes 3 minutes, repeated for 3 groups. The other 8 focus minutes remain available for activity. The short-period version preserves the same check and closure.
- I checked the 64-session folds, PE unit fields, English and Spanish home activity, spacing, partner roles, rope clearance, soft surfaces, weather, medical alternatives and movement-focused language. This unit uses original dry-land tasks. The named external mat guidance remains marked for the separate safety read. The course has no DEFAULTS.md.
- The checker printed `PASS docs/courses/physical-education-grades-k-to-2/s09.md` before and after editing. It printed no unit 9 section-plan lines.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 7 now fits the day 91 baseline and both check-day rotations to the 20-minute period while retaining retrieval, modeling and closure.
2. Fields 5, 6 and 7 now link a hard landing on either check day to error G and a watched soft-landing retry on day 101.

unitplan.py check: 0 failures on s09.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:9": {"docs/courses/physical-education-grades-k-to-2/s09.md": "c5ff7a3f8e8875c0"}} -->
