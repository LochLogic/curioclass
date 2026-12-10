STATUS: PASS
Line: unit physical-education-grades-k-to-2 22

Read s22.md with its rendered facts against the course frame, scope and sequence, days 229 to 240 in days.csv, the two owned progression rows and their handoffs, the cited indicator ids, and the physical education approach, standard and lens. The final plan fits the scheduled days and preserves the dry-land skill, knowledge, conduct and personal reflection evidence.

| File and location | Severity | Kind | What is wrong | Exact fix |
|---|---|---|---|---|
| s22.md, field 7, initial read | FIRM, fixed | Assessment timing | The group skill visit and the private knowledge prompts need distinct time within the focus block. Treating both as a single three-minute group visit leaves too little time for five children to respond. | Keep three three-minute skill visits on each assessment day. Use nine minutes of review for fifteen individual knowledge and reflection turns, including transitions. |

Counts: 0 FIRM, 0 SOFT remaining.

For the layer above: Clarify the “two to three minutes a group” note in days.csv on 238 and 239 and in the frame's assessment paragraph. Suggested wording for this unit: “Allow up to three minutes per group for the skill watch. Use remaining focus time for short private knowledge and reflection turns while the rest of the class reviews.” The plan fits both within the existing 30 minutes.

For the layers below: none.

Checked:

- Scope and sequence are green and the unit layer was open before work. The generated day list matches the starter. The source file uses UTF-8 and LF with no remaining writer or skeleton markers.
- The health rules return on 229, calm steps and the goal cycle on 234, and star and wish on 235. The 64-session route keeps the first teaching days, the last Fluency day and both assessments.
- Both assessment days check a fitted life jacket, the adult-first reach, a pictured rule, a floor swimming model, a hard moment with a helpful step, and the personal meaning of a PE activity. Conduct comes from practice. Growth compares the fastening cue with each child's baseline.
- Every moving day has space and equipment controls. Checked the cited supervision, jacket fit, reach and throw, and floating guidance on the source pages. Anticipated student errors are marked from memory. There are no browser-check sources.
- `python -X utf8 scripts/check_safety.py` passed. The runner handles the course gate.

Not checked: section plans, days, items.

The read found one FIRM. Fixed in field 7 and re-checked: allocated separate skill and private prompt time within each 30-minute assessment, with group and child turn arithmetic.
unitplan.py check: 0 failures on s22.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:22":{"docs/courses/physical-education-grades-k-to-2/s22.md":"b991dad4a64a6fa4"}} -->
