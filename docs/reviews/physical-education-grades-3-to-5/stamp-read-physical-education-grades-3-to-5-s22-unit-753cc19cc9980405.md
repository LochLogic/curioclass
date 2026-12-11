STATUS: FAIL
Line: unit physical-education-grades-3-to-5 22

I read the merged unit and section 22.1 plan, its generated facts, the assigned PE guidance, and the frame, scope, day rows, progression handoffs and indicator descriptions for this unit. All eight printed day rows matched. As found, the model and passing example omitted a carried motor skill, the knowledge check took place outside the scheduled group visit, and the practice and response instructions missed several requirements. Six hard faults could be fixed in the authored plan. Three generated statements still contradict the assigned sources, so the unit is not ready for its final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s22.md:6, rendered line 19 | FIRM | Generated model | The rendered field says the frame names no model. The cue-words row in frame.md:268 explicitly includes unit 22, and the progression row takes in and passes on cue-words. | Render `cue-words` as the carried model for unit 22. |
| s22.md:20, rendered line 48 | FIRM | Generated readiness | The table reports grade 3 day 72 as the last rope use and prescribes readiness. Scope-and-sequence.md:74 and frame.md:102 place a grade 4 rope station before the day 215 retrieval. | Count the day 149 grade 4 rope retrieval as a use. Display grade 4, day 149 and retrieval on day 215 in the full-schedule table. |
| s22.md:74, rendered lines 112 to 113 | FIRM | Generated supplies | The equipment field says “none named.” Each of the eight day notes specifies inspected and secured school mats, height-matched ropes and a music track or drum. | Read the supplies from the day notes when the course has no supplies columns. List the mats, ropes and beat source, with no digital instrument required. |
| s22.md:8 and :37 | FIRM | Motor skill and key | The model and the passing example could both earn full credit without moving weight from feet onto hands and back. Field 2 claims to check the combination that includes S1.5.2. | Include a controlled shift and return on a secured mat in the eight-part model, the observed sequence and the passing example. Record the practiced standing or seated substitute when applicable. |
| s22.md:66 and :68 | FIRM | Check rotation | The partner rotation collected the knowledge answer at whole-class closure. Frame.md:86 to 89 requires each group to answer in the same visit as its skill task. Two performers also could not serve as each other's observer while both performed. | Use six groups of five. In each visit, give every mover two tries, an observer outside the lane, a conduct handover and a private knowledge response. Budget the full visit. |
| s22.md:27 | FIRM | Retrieval | The task for `g4-in-place-sequence` asked for one finish shape after traveling. A single pose supplied no evidence of recalling an in-place sequence. | After the traveling chain, have children link two movements on one spot and hold a finish. Keep actual hands-down work on a secured mat after warm-up. |
| s22.md:10 and :16 | FIRM | Short schedules | One instruction folded both days 218 and 219 into day 220 on the short path. On the ten-school-day reduction, the scope keeps 219 and folds ten minutes of 218 into 220. On the 64-session path the earlier rope station moves from 149 to 150. | Give each schedule its own fold-in and card timing, and state where grade 4 rope practice survives the 64-session path. |
| s22.md:72 | FIRM | Knowledge response | A child who mistook shape or path for speed could complete the assigned repair by varying a path without ever recognizing what another mover changed. | Have the partner show a change with the tempo held steady. The child names or signs the changed idea, then uses a fresh example for the recheck. |
| s22.md:115 | FIRM | Activity time | The 18-minute target counted movement at any intensity. Slow balances alone could count toward the minimum that STANDARD.md section 4 sets for moderate to vigorous activity. | Allocate at least 18 of 35 minutes at the required intensity for children cleared for it. Use brisk upright phrases during rotations and leave mat transitions controlled. |
| s22.md:8 and :98 | SOFT | Fresh planning evidence | A child could copy their completed practice card into the day 215 exit. | Practice one self-chosen link, then build the eight-symbol plan around it for the first time at closure. Fixed on the model line. |
| s22.md:101 | SOFT | Day 218 exit | A held ending samples only one of the two boundary cues rehearsed that day. | Ask the mover to show the last short phrase between a held start and a held finish for the partner to watch. |
| s22.md:102 | SOFT | Day 219 exit | A clean repaired link shows the result but gives the new observer little evidence of what the child compared. | Ask the child to show the change from the earlier join to the repaired join for the new observer. |

Counts: 9 FIRM, 3 SOFT.

For the layer above: Correct the shared unit-facts output in fields 2, 4 and 8. Show cue-words from the frame, grade 4 day 149 as the rope use leading to retrieval, and the mats, ropes and beat source from the day notes. The frame, scope, progression and unit day rows already supply these facts.

For the layers below: none

Checked:

- Section 22.1, days 215 to 222, school days 430 to 444, kinds, goals, skills, codes, end marker, retrievals, short schedules and unscored year-end carry. All eight day-list rows still match the CSV word for word.
- The five incoming motor rows, the outgoing grade 6 dance row, the movement-concept and conduct rows, the named SHAPE codes, and the boundary with dance. There is no course-band DEFAULTS.md.
- For the skill correction, the day 221 goal says “the routine performed twice, against the first full try.” The scope says “it uses S1.5.1, S1.5.2, S1.5.4, S1.5.5 and S1.5.6 in new settings.” For retrieval, the day 215 note names “chains, sequences and dances” and the scope places `g4-in-place-sequence` on 215.
- All six teaching exits, the three check items and their owner, teacher look-fors and examples, first observed practice, cue withdrawal, the day 216 baseline, the day 221 comparison and the day 222 response. The day 221 knowledge goal is to name the movement idea that changed. Day 222 assigns a new task on the missed cue.
- Thirty pupils in 35 minutes. Six visits at 3½ minutes use 21 of 22 focus minutes. The 25-minute option budgets three five-minute visits. Both keep two performances per child. These are planning estimates.
- Mat and rope clearance, supervision, noncontact feedback, no-mat and rope-free substitutions, wet weather, heat and water breaks, injury and rest, private records, accessible responses, two rooms and the bilingual family note. Water rescues and cultural choreography fall outside this unit. The designated mat safety source remains marked for checking.
- The course checker printed `PASS docs/courses/physical-education-grades-3-to-5/s22.md` before and after the edits. It printed no line for a unit 22 section file. A fresh render still shows the three generated conflicts above.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2, 5 and 8 now model, observe and illustrate the weight shift and identify the no-mat substitution.
2. Fields 5 and 7 give the skill, conduct and knowledge checks a place in each group's visit.
3. Field 4 retrieves an actual in-place sequence on day 215.
4. Fields 2, 3 and 4 distinguish the shorter schedules and their rope handoff.
5. Field 7 now rechecks recognition of a movement idea after error C.
6. U6 now budgets moderate to vigorous activity within the 35-minute lesson.

unitplan.py check: 0 failures on s22.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:22": {"docs/courses/physical-education-grades-3-to-5/s22.md": "753cc19cc9980405"}} -->
