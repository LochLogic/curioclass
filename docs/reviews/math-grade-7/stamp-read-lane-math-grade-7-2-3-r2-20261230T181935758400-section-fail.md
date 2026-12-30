STATUS: FAIL  
Line: section math-grade-7 2.3

I read `u02-3.md`, all four section pieces, the complete unit plan, the relevant course rules and CSV records, and the three resulting days. The mathematical sequence is sound, including the distinction between a measured rise and a total reading. One FIRM remains. Day 24 releases students to exchange information before the teacher has checked their requests. The mechanical engine check passes because it checks the placement of the `Show:` line within Together, while the actual instructions put the check too late.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-3.md:70,113` | FIRM | engine | `ENGINES.md:53` requires every student to show an answer before release to pair or individual work. The section's own line 70 requires scanning every response before continuing. On day 24 the pairs exchange facts in minute 5 while the teacher begins the scan. Reading 30 students × 2 requests × 5 seconds takes 300 seconds, through minute 9. The teacher cannot act on missing requests until after the students have received the information they were supposed to elicit. `d024.md:53-57` repeats this sequence. | Keep Together at ten minutes. In minutes 1 and 2 have everyone independently write the two requests and reasons, one per minute, with the other card concealed. In minutes 3 through 7 scan all 60 requests while students identify missing quantities, prepare their three-column tables and plan how to use each requested measurement. In minute 8 cue individual misses or model and revise a request after a common miss. In minutes 9 and 10 allow one minute each way to exchange, record and confirm the information. Make the same change on day 24 and preserve it on both short paths. |
| `u02-3.md:17,165`; `opener.md:30-34` | SOFT | handoff | The exact saved-pair plotting routine and the combined calendar's tank-priority repair are specified here. The receiving plan at `u02-4.md:95-99` specifies the ordinary scale and rate repair and a general continuous-length comparison, without either detailed handoff. Day 26 has no day file yet, so its reception cannot be judged as a finished page. | Carry the two notebook pairs, separate axes, three-minute plotting and two-minute comparison into day 26's Partners instructions. Add the combined-calendar branch to its return and repair directions, including the tank retry and tie-breaking rule. |
| `u02-3.md:157`; `opener.md:16-18` | SOFT | other | Field 9 describes the independently read material as a short card and slip. Students also independently read the displayed practice problems and, on the combined calendar, two tickets. This understates the reading load teachers need to plan for. | Name the displayed practice questions, assigned card, exchange readings and applicable tickets. Retain the direction to read the combined day's first pair and model prompts aloud. |
| `tank.md:12,32,43`; `site-cart.md:12,30,39` | SOFT | other | Both custom masters hide the generated footer and substitute credits that omit the course, day and version. `LESSON-DAY.md:28-30` calls for these identifiers so a copied ticket can be matched to its key. The mathematical content and credits remain identifiable. | Add the course, day, version and Curio Class site address to each ticket's compact byline. Retain the adaptation credit on the tank ticket and check the two-up fit. |

**Counts: 1 FIRM, 3 SOFT.**

**Data fixes for the lead:** none. The day 24 correction changes the sequence inside the existing ten-minute Together allocation. It requires no change to the goal, item, minutes or error rows.

**For the layer above:** none.

**For the layers below:** Apply the FIRM at `d024.md:53-57` once with the section correction. Preserve individual requests and reasons before the information exchange. Carry the pending calendar and notebook instructions into day 26 when written.

**Checked / not checked:**

- Read the section plan and `heater.md`, `opener.md`, `site-cart.md` and `tank.md` in full. Compared the goals, worked values, reserved cases, error letters, material quantities and returns against the unit plan and relevant data.
- The section owns no unit assessment items. Its five exit rows support the stated goals. The opening scale examples, heater changes, counterexamples and exit calculations agree mathematically.
- Verified the open preparation narratives and their license statements for [Grade 7 Unit 2 Lesson 8](https://im.kendallhunt.com/MS/teachers/2/2/8/preparation.html) and [Grade 7 Unit 2 Lesson 9](https://im.kendallhunt.com/MS/teachers/2/2/9/preparation.html). They support the equation comparison and missing-information structures. Day 25 is recorded as original. No gated assessment material was used.
- The plan identifies skipping a row as an error suggested from memory. The error register likewise marks C and H as memory-based hypotheses. Their frequency among students was not verified.
- Both requested `dayshape.py report` commands reported zero engine mismatches. The earlier-unit practice message is informational. The actual final scale tasks are present.
- `lesson.py check` stopped because the read-only sandbox has no usable temporary directory. The scoped `lesson_course.py math-grade-7 23 25` check with browser printing disabled returned zero failures for the three days and four pieces. `frame.py check math-grade-7` returned zero failures.
- Checked the stated response-box dimensions, fold order and paper quantities from source. Printed page fit and physical folding were not verified.
- The 150-day route retains the five-minute bridge and totals 50 minutes. The receiving day 26 file is unwritten.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.3": {"courses/math-grade-7/u02-3/heater.md": "6923750cd719c183", "courses/math-grade-7/u02-3/opener.md": "e21625cd5218652a", "courses/math-grade-7/u02-3/site-cart.md": "cc098a9f58278040", "courses/math-grade-7/u02-3/tank.md": "2c390aa40d84cbb5", "docs/courses/math-grade-7/u02-3.md": "0d06bcda5ebad481"}} -->
