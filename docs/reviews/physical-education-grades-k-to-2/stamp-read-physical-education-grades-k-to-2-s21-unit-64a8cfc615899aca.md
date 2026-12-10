STATUS: FAIL
Line: unit physical-education-grades-k-to-2 21

I read the written and rendered unit plan against the frame, scope and sequence, seven day rows, progression handoffs, named standards and PE planning guidance. The read found four FIRM faults. Two were in the teaching and scoring directions and are fixed. The rendered plan still gives teachers the wrong owner for the dance standard and says the frame supplies no model. Both source rows and the authored plan identify the owner and model correctly.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s21.md:13 (rendered field 2) | FIRM | Standard ownership | The generated note says the full expectation for SHAPE.S1.2.15 is owned and assessed later. Grade 1 unit 13 already owns it. Unit 21 applies it in two new settings. | Generate “Used in a new setting here. Grade 1 unit 13 owns and assesses this indicator.” from the placement of the owning progression row. |
| s21.md:19 (rendered field 2) | FIRM | Carried model | The generated text says the frame names no model. The frame's cue-words row applies to every later motor unit, and both grade 2 rows placed here carry cue-words. | Render cue-words for unit 21 from the frame's all-later-units entry and the placed rows. |
| s21.md:99 | FIRM | Two-style sequence | While source checks were pending, the plan offered two original formations. One invented phrase performed facing a partner and then in lines could complete those directions while children experienced only one dance style. | Keep the invented phrases for rehearsal. Complete the style lessons with a figure from each of two distinct, documented dances open to teach. |
| s21.md:41 | FIRM | Knowledge-task scoring | “I wave my scarf, bend low and travel in a curve” could earn full credit under the original look-fors. The child names two movement ideas, but only an action for the scarf. | Require the child to show and name the scarf's path or level and an idea for each of the other two movements. Keep the single moving sentence. |
| s21.md:60 (rendered field 5) | SOFT | Timing label | The generated three-minute allowance omits its unit. The day row and written schedule make clear it is per group. | Display “3 minutes per group of five, 18 minutes for six groups.” |
| s21.md:71 | SOFT | Error example | Error C illustrates feet getting ahead of the beat. The explanation also applies to a seated dancer or a movement that falls behind. | Give “The movement drifts ahead of or behind the beat” as the example. |

Counts: 4 FIRM, 2 SOFT.

For the layer above: In frame.md, “The course in brief,” revise the general tilde rule to say a tilde marks preparation before ownership or use in a new setting afterward. The unit 21 row already identifies grade 1 unit 13 as the owner. For the lead maintaining the facts renderer, use that owning row to select the direction of the handoff and honor “Every later unit” in frame.md:217 when displaying cue-words. The progression, schedule and day rows support the existing unit goals.
For the layers below: none.

Checked:

- Compared the seven printed day rows word for word with days.csv. Section 21.1 spans days 219 to 225, with three Understanding days and one each of Fluency, Application, Check and Respond. The shorter path keeps all seven.
- Traced unit 20's missed tactic into day 219, dance retrieval on 219, vocabulary retrieval on 220, the two owned skill rows and their grade 3 handoffs. Conduct comes from partner practice. The year-end check carries the dance record unscored on days 226 and 227, with response on 228.
- Checked all five teaching exits, both day 224 tasks, their section owner, examples and error responses. The first try is teacher-watched on 219, partners teach on 223, and the card leaves before the last try on 222. The day 224 skill task returns to the baseline cues.
- Checked the 30-child schedule. Five turns at 28 seconds use 140 of each group's 180 seconds. Six visits take 18 minutes. Setup and instant movement take 3 minutes, warm-up 4, and cool-down, put-away and closure 5, totaling 30 minutes.
- Checked partner assignment, scarf reach, stop signals, room and field options, weather, water breaks, access, injury roles, private feedback and the two family notes. The unit uses dry-land movement throughout. The named versions still need the planned sensitivity read. The Kinderpolka source returned a scan. The Paw Paw Patch collection record needs a browser check. [Kinderpolka teaching sheet](https://socalfolkdance.org/dances/K/Kinderpolka_A_German.pdf) and [Paw Paw Patch collection record](https://kodalycollection.org/song.cfm?id=949).
- Ran unitplan.py check before and after editing. Both runs printed `PASS docs/courses/physical-education-grades-k-to-2/s21.md`. Neither printed a u21 section line. Re-rendering after the edits reproduced both field 2 errors.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 10, line 99, now explains when source checks permit the two style lessons and which part children may rehearse while waiting.
2. Field 5, line 41, now requires a movement idea for each of the three actions. The day 224 goal still asks for “one traveling move, one in-place move and one scarf movement.” The frame's more specific scarf requirement is “moved along a path or at a level in the dance.”

unitplan.py check: 0 failures on s21.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:21": {"docs/courses/physical-education-grades-k-to-2/s21.md": "64a8cfc615899aca"}} -->
