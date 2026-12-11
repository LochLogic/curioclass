STATUS: FAIL
Line: unit physical-education-grades-6-to-8 2

I read the merged Unit 2 plan and its rendered facts against the frame, scope and sequence, days 14 to 24, three progression rows and their handoffs, four indicator paraphrases and the shared PE guidance. The cold read found five hard faults. Four were repairable in the plan. The rendered field 4 still assigns four retrievals to day 24, which the scope reserves entirely for response.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:92 | FIRM | Safe surface and clearance | The soft-floor rule covered jumps but left the ladder and reaction drills available on a hard floor. The small-room fallback allowed movement in place even where students lacked arm's-length clearance. | Require a dry, non-slip, yielding surface for the four drills. Give a grounded warm-up on a dry hard floor. Move the class if personal clearance is unavailable even in place. Fixed. |
| s02.md:22 (rendered field 4) | FIRM | Retrieval schedule | The generated table labels g5-fitt, g4-pulse-body, g5-tech and g5-food-drink as day 24 retrievals. The day 24 retrieval cell is empty. Its note cites earlier uses to explain the day 25 pulse retrieval. The written plan and scope both reserve day 24 for response. | Generate this course's scheduled retrieval days from its retrieves column. An empty cell on day 24 adds no retrieval. Re-render field 4 and verify all four day 24 entries disappear. Open. |
| s02.md:50 | FIRM | Baseline before scoring | A student first able to jump on check day could have the landing scored that day without the observed baseline and intervening practice used to judge growth. | Keep the mark unobserved, take any missing baseline when the student can first try the jump, give practice with feedback and check on a later day. Fixed. |
| s02.md:48 | FIRM | Short-period timing | Eight minutes for knowledge, three for warm-up and 21 for stations leave three. A separate two-minute cool-down and three-minute closure would take the period to 37 minutes before clearing tape. | Use existing or imaginary lines on a suitable surface. Incorporate two minutes of cooling down into the three-minute private closure and use the last minute to mark the cue and return the sheet. Fixed. |
| s02.md:10 and 113 | FIRM | Day 15 teaching and key | The day goal asks why holds follow warming up. The model taught the order, and the passing sample could earn credit for repeating the order. | Teach how movement warms the muscles and what a later hold practices. Require that explanation in the exit and use an order-only answer as the miss. Fixed. |
| s02.md:35 | SOFT | Cue recall | Item 1a's direction to put one foot in each box supplies part of the foot-placement cue subsequently requested in 1c. Quickness and control still need independent evidence. | Ask 1c privately before giving the directions for 1a. |
| s02.md:42 | SOFT | Conduct record | Item 6's Day cell says 23. Its prompt and key correctly place observation on day 22 and closing the record on day 23. | In the Day cell write “22, close on 23.” |

Counts: 5 FIRM, 2 SOFT.

For the layer above: The frame, scope and days.csv agree. Correct the shared field 4 generator used by plan_facts.py so its scheduled retrieval dates come from this course's retrieves column, including empty cells. Preserve the day 24 note and the day 25 pulse retrieval.

For the layers below: none.

Checked:

- All 11 day-list rows match days.csv word for word. Section 2.1 owns every item. The kind counts are three Understanding, three Fluency, three Application, one Check and one Respond.
- Checked the grade 5 FITT handoff, the day 15 pulse check, the day 22 safety retrieval, both shortened-year paths, the grade 6 mid-year drill and five-activity sort, and the returns in units 3, 10 and 14.
- Followed individual teacher-watched first tries through partner feedback, the routine and the no-contact game. The cue card goes away on day 22. Checked the day 16 and 23 landing guide, the day 22 conduct mark, each teaching-day exit, check cases, keys, contrasting responses and private response groups.
- The 45-minute check uses 8 + 5 + 22 + 3 + 3 + 4 minutes. Six groups of five get 220 seconds each. Five 35-second turns leave 45 seconds per group. The shortened check uses 8 + 3 + 21 + 3 minutes. Each of its six groups has 35 seconds left after five turns.
- Checked equipment, personal space, wet and hard surfaces, heat and water breaks, dry-land and noncontact limits, injury roles, private fitness information, the bare-room version and family guidance in both languages. The plan identifies the guides for its later power-jump safety read. There is no course DEFAULTS.md.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 8 now specifies the required surface and personal clearance for all four drills and the alternatives available when either is missing.
2. Field 5 now gives the teacher a baseline, practice and later check sequence for a student who missed the landing work.
3. Field 5 now fits the shorter period with six full rotations, a cool-down during closure and no tape setup or clearing.
4. Field 2 and the U3 day 15 key now distinguish an explanation of stretch timing from a recital of the sequence.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-6-to-8:2": {"docs/courses/physical-education-grades-6-to-8/s02.md": "b483c63501f10185"}} -->
