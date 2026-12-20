STATUS: PASS
Line: section social-and-emotional-learning-grades-3-to-5 1.2

I read the complete section plan, its unit plan, the relevant course rules, and the available data for days 4 to 6. No separate section pieces exist in this checkout. The plan preserves both self-management goals, builds toward independent rehearsal, protects the unseen assessment, and provides workable exit handoffs. All three planned sessions meet their engine's minute floors. I found no FIRM fault. The section is ready for Claude's final read, with four SOFT refinements.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u01-2.md:27 | SOFT | key | E5 asks what Kim could have done before asking, but the key requires all four ordered steps. A child could reasonably describe only a pause in response to the printed question. | Change the question to “What four steps could Kim have taken before asking? Tell them in order.” Keep the existing key and error E. |
| u01-2.md:58,93 | SOFT | engine | Day 4's retrieval includes partner replies before Together. The visible gestures satisfy retrieval, but the boundary between teacher-led retrieval and release to pairs is unclear. | Specify “Keep the class together. Everyone gestures first. Cue one brief reply each, then return attention to the teacher.” Reserve independent pair rehearsal for after the Together check. |
| u01-2.md:69,93 | SOFT | content | Day 5 has students point to a clue supporting their rating. The unit's retrieval prompt at s01.md:63 also asks students to explain the rating. The connection could remain implicit. | Add “Give a short reason for the rating using that clue.” Accept a spoken phrase or a marked connection between clue and rating. |
| u01-2.md:83-84 | SOFT | one-adult | Day 6's feedback schedule leaves little margin. Thirty plans at 12 seconds each consume all 360 seconds of rehearsal, and 120 seconds for private returns allows four seconds per student. The prepared slips make this plausible, but sorting and distribution need an explicit method. | Collect plans in seating order, place the selected slip inside each folded plan during inspection, and return folded plans by desk row during the final two minutes. Give any shared feedback without naming students. |

Counts: 0 FIRM, 4 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: none. No day files were present for a separate day verdict.

Checked / not checked:

- Read `u01-2.md` and `s01.md` in full, the applicable frame and scope and sequence lines, `DEFAULTS.md`, the engine and lesson-day rules, the section-plan requirements, and the specified repository read rules.
- Checked all columns of days.csv rows 4 to 6, the 43 section ledger entries, the local CASEL verb wording, and the incoming E3 handoff. The course data directory contains only days.csv and ledger.csv. No item, wrong-answer, part or material CSVs were available for comparison.
- Both verbose `dayshape.py report` commands completed with no finding for section 1.2 or days 4 to 6. Findings elsewhere were excluded. `frame.py check` returned zero failures.
- The filtered `lesson.py check` stopped because the read-only sandbox supplied no usable temporary directory. No section-specific FAIL appeared before termination. This check remains incomplete.
- **Day 4:** 5 + 4 + 3 + 8 + 5 + 5 = 30 minutes. Eight partner minutes and five solo minutes meet the floors. Fifteen simultaneous pairs need 90 seconds for two 45-second turns. Six individual observations cost 270 seconds within the 480-second partner block.
- **Day 5:** 5 + 4 + 11 + 5 + 5 = 30 minutes. Two students rehearsing two scenes twice require 8 × 45 = 360 seconds within the 480-second body rehearsal, leaving 120 seconds for feedback and switches. The remaining three minutes hold the spoken contrasts.
- **Day 6:** 5 + 3 + 9 + 8 + 5 = 30 minutes. The justified solo-first order protects the draft. Eight minutes of drafting and one minute of repair fit the solo block. Three parallel two-minute rounds leave two minutes for feedback return. The teacher's inspection margin is addressed above.
- All three blocks provide observable retrieval, a permitted Together `Show:` with a teacher response, independent work with a named flexible group, and a fresh exit. E4, E5 and E6 feed the subsequent instruction. The day 6 plan remains unscored until revision.
- Checked invented cases, neutral partner roles, private alternatives, disclosure instructions, reach-space controls, seated options, and the separation of practice from watched assessment. No rendered figures or separate student pieces were available.
- The cases are original fiction. The error predictions are explicitly marked from memory in the plan and unit register. Timing estimates are untested. The brief required no additional outside factual source for these cases.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-3-to-5:1.2": {"docs/courses/social-and-emotional-learning-grades-3-to-5/u01-2.md": "9057f5641ec25836"}} -->
