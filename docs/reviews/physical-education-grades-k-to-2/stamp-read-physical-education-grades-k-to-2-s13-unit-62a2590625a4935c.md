STATUS: FAIL
Line: unit physical-education-grades-k-to-2 13

I read unit 13, Dance to the beat, in full with its rendered facts, then checked its 12 days against the frame, scope and sequence, day ledger, progression, standards and PE guidance. The dance sequence and time budget fit grade 1. As found, the rendered plan misstated two curriculum facts, the conduct rubric required evidence the teacher was told to collect only once, two exits required heel movement, and the outdoor plan omitted the scheduled water break. The three classroom issues are fixed. The two generated statements still contradict the parent records.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:6, rendered line 15 | FIRM | Indicator ownership | The rendered field says kindness is begun here and owned later. The frame assigns SHAPE.S3.2.5 to unit 10, and day 145 explicitly carries a review mark from practice. | Render the tilde on this code as “review of SHAPE.S3.2.5, owned in unit 10.” Keep the day 142 code and the practice mark. |
| s13.md:6, rendered line 20 | FIRM | Carried model | The rendered field says the frame names no model for this unit. Frame line 217 carries cue-words into every later unit. Both grade 1 dance rows name it. | Render cue-words as carried from unit 1. The picture card supports the two dance cues until day 143. |
| s13.md:53 | FIRM | Conduct scoring | The scale distinguished sustained from intermittent performance across repetitions. The single exchange prescribed for each child cannot establish that distinction. | In that one exchange, mark met for inviting and yielding the turn, partly for doing one, and not yet for doing neither. |
| s13.md:66, 67 | FIRM | Access to the exit | Both exits required the heel figure. The available wheeling and seated-shape options did not let a child who cannot move either heel demonstrate the alternating beat. | Model alternating taps on two reachable spots alongside the heel figure. Accept that version on both exits, keeping the beat and the partner handoff. |
| s13.md:95 | FIRM | Outdoor safety | Offering water and shade in heat left out the break the frame requires on warm outdoor days. | Pause for water in the shade during the scheduled focus time on warm outdoor days. |
| s13.md:61 | SOFT | Day 136 exit | A child can meet the exit at one steady tempo. The day also introduces following a change from fast to slow. | Use a fresh pulse that changes speed once during the step-and-clap phrase. |
| s13.md:89 | SOFT | Respond group | The teacher assigns groups by the first missed cue. The plan gives no group assignment to a child who met every cue. | Let that child choose one of the new phrases and keep the beat through an unfamiliar transition. |

Counts: 5 FIRM, 2 SOFT.

For the layer above: Correct the two shared field 2 facts shown by plan_facts.py as specified in the first two findings. The ownership and model entries in the frame and progression already give the correct answers. In frame.md:242, replace “so the check samples it” with “so the dance record can be carried into the year-end check unscored,” matching frame.md:271 and scope-and-sequence.md:293. In the outdoor safety notes for days 136 to 147, add “On warm outdoor days, pause for water in the shade,” as scope-and-sequence.md:40 requires.

For the layers below: none.

Checked:

- All 12 printed day rows matched days.csv word for word. Section 13.1 owns days 136 to 147 and all three end items. The ledger gives four Understanding, four Fluency, one Application, two Check and one Respond day. The nine teaching days each have a movement exit. The two shorter-path practices move to days 140 and 144.
- Checked the kindergarten movement handoffs, dance unit 5 retrieval, unscored day 136 baseline, removal of the cue card on day 143, and unit 21's grade 2 handoff. The grade 1 year-end check carries the dance record unscored.
- Checked the two owned indicators and the reviewed conduct indicator against their named standards. The two-source skill task preserves traveling, in-place and object-handling movement. Fresh tempo changes and high and low shapes give separate concept evidence. The check includes observable criteria and meeting and missing examples.
- Each check day fits 30 minutes: 3 + 4 + 16 + 4 + 3. Three groups of five at 3 minutes each use 9 of the 16 focus minutes and leave 7 for active review and transitions. Two days cover 30 children. Day 147 has its own response time.
- Checked partner spacing, scarf clearance, weather, dry-land limits, access during injury, privacy, paper supplies, cultural swaps, bilingual family notes and PE unit fields. The course has no DEFAULTS.md.
- The Dutch archive records Seven Jumps in both places named. The teaching guide describes the circle figure and first upright balance. [Dutch song archive, example 2](https://www.liederenbank.nl/genre_detail.php?lan=nl&zoek=danslied) and [Seven Jumps teaching guide, p. 11](https://folkways-media.si.edu/docs/folkways/artwork/EA00050.pdf#page=11).
- The indexed Mexican family sheet describes the alternating feet and partner figure. Its full PDF did not open in this read. A second Mexican education guide confirms use of alternating legs to La Raspa in preschool. The separate sensitivity read remains due before classroom use. [Family activity sheet, activity 18](https://www.imss.gob.mx/sites/all/statics/pdf/guarderias/kit-acvtividades-socioemocionales.pdf#page=108) and [preschool PE guide, p. 64](https://www.gob.mx/cms/uploads/attachment/file/106811/guia-edu-preescolar.pdf#page=64).

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now scores one observed invitation and handoff on day 142, or day 144 on the short path.
2. Fields 2 and 5 teach and accept an accessible version of the alternating figure on days 141 and 142. Day 141 calls for “Show La Raspa, a traditional Mexican children's dance, with teacher-set partners.” Day 142 calls for “Practice La Raspa with a partner, kind to a partner in the circle.” Both exits keep those demands.
3. Field 8 now schedules the shaded water break. The final facts render still contains the two field 2 errors listed above.

unitplan.py check: 0 failures on s13.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:13":{"docs/courses/physical-education-grades-k-to-2/s13.md":"62a2590625a4935c"}} -->
