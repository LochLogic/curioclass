STATUS: FAIL
Line: unit physical-education-grades-k-to-2 13

Unit 13 was a starter with an accurate 12-day list and blank instructional fields. I read the entire plan with its rendered facts against the frame, scope and sequence, unit day records, progression, named standards and PE planning requirements. The unit-plan edits supply the missing instruction and evidence. Two hard faults remain in generated field 2 after rendering the edited file. Locations below refer to the original file. Rendered locations are labeled separately.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:17 (rendered, now 15) | FIRM | Standard ownership | The generated text says SHAPE.S3.2.5 begins here and is owned later. The frame assigns it to unit 10, and day 145 calls it review. | Render “review from grade 1 unit 10, observed during partner practice.” The written plan now says this. The generated claim remains. |
| s13.md:22 (rendered, now 20) | FIRM | Carried model | The generated text says the frame names no model. Frame line 217 carries cue-words into every later unit, and both owned progression rows carry it in and out. | Render cue-words as the carried model for unit 13. The written plan now gives its teaching and withdrawal days. The generated claim remains. |
| s13.md:10 | FIRM | Skill sequence and handoffs | No teacher-watched first try, cue-card withdrawal, short-path practice or runnable handoff was supplied. | Model and watch each new figure, move from individual work to changing conditions to the three dances, and withdraw the card on day 143. Place earlier and later uses in field 3. |
| s13.md:35 | FIRM | Retrieval and baseline | The retrieval prompt and response to a miss were empty. A teacher had no way to obtain a comparable individual baseline. | Retrieve a curved path and an in-place move to a pulse. Model the missed cue, then watch six groups of five at the first step-and-clap pattern. |
| s13.md:44 | FIRM | End-of-unit assessment | Both check days had blank items and keys. The teacher could not observe either owned outcome or carry a defined conduct mark. | Give groups 1 to 3 and 4 to 6 the two-dance pattern, tempo changes and high/low shapes. Supply separate look-fors, examples, access routes and one practice conduct mark. |
| s13.md:57 | FIRM | Teaching-day evidence | All nine exits were missing. There was no day 144 closure watch before the check. | Give each day a movement exit with a new condition, an observable success and miss, and a distinct practice task. Watch the unaided pattern on day 144. |
| s13.md:63 | FIRM | Marking and response | An empty error register and no minutes or response tasks left day 147 unusable. | Map seven observable misses to fresh practice. Budget three groups of five at three minutes each per check day and response on day 147. |
| s13.md:75 | FIRM | Access in class and at home | The plan omitted a safe crowded-room arrangement, an equivalent object for the check, injury adaptations and the required family note. | Rotate traveling and seated movement within safe space, use a paper scarf for the object check, follow the child's movement guidance and give the active-break note in English and Spanish. |
| s13.md:83 | FIRM | Cultural content and sources | The day list named dances, but the source, rights and sensitivity fields were blank. The teacher lacked a sourced version of the partner step or standing balance. | Identify the classroom excerpts and sources, use original cards, and require the community-source sensitivity read or the frame's permitted swap before naming the dances to children. |
| s13.md:1 | SOFT | Header | The starter repeated the unit number as its title. Its school-day span also lacked the grade 1 calendar label. | Use the frame title “Dance to the beat” and label both the grade and band school-day counts. |

Counts: 9 FIRM, 1 SOFT.

For the layer above: Correct the shared unit-facts output to label SHAPE.S3.2.5 as review from unit 10 and to include cue-words from the frame's “Every later unit” row. The progression and frame already supply these facts. In frame.md:242, clarify “so the check samples it” as “so the dance record can be carried unscored into the year-end check,” consistent with frame.md:271, the scope and day 148.
For the layers below: none.

Checked:

- All six printed cells in all 12 rows match days.csv word for word. Verified section 13.1, the 4/4/1/2/1 kind counts, skills and codes, grade and band dates, short path, checks 145 and 146, and response 147.
- Checked both grade 1 dance rows, their kindergarten inputs, unit 10's conduct ownership and the handoff to unit 21. Dance unit 5 supplies paths and steady beat. Days 148 and 149 carry the unit record unscored.
- Checked named standards, cue withdrawal, source-labeled check card, skill and knowledge samples, baseline, conduct, and an unaided exit for each teaching day. The PE lens and subject approach were present. The band has no DEFAULTS.md.
- Checked the time for 30 children. Fifteen are observed per day across three groups in 9 of the 16 focus minutes. The whole session totals 30 minutes. Checked the active stations, scarf clearance, weather, dry-land setting, partner choice, injury roles, body talk and low-equipment alternatives.
- Checked the teaching-guide figures and Mexican family activity, dance attribution, and limits on reuse. The separate community-source sensitivity read is still required before classroom naming.
- Initial checker lines for s13.md reported remaining writer prompts, a missing Spanish note and a missing goal map. Final checker line: PASS docs/courses/physical-education-grades-k-to-2/s13.md. No u13 section-file line was emitted.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2 and 3 now place the modeled first tries, changing conditions, unprompted dance and grade handoffs.
2. Field 4 supplies the retrieval, immediate reteach and individual baseline.
3. Field 5 supplies the check tasks, samples, conduct evidence and accommodations.
4. Field 5 supplies nine distinct teaching-day exits, including the final closure watch.
5. Fields 6 and 7 link observable errors to marked cues, minutes and day 147 practice.
6. Fields 8 and 9 supply workable space, materials, medical alternatives and the bilingual family note.
7. Field 10 supplies dance credits, rights limits and the sensitivity conditions.

unitplan.py check: 0 failures on s13.md. Result after fixes: FAIL. The two generated field 2 statements still contradict their sources.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:13": {"docs/courses/physical-education-grades-k-to-2/s13.md": "4933a3749d7a8c74"}} -->
