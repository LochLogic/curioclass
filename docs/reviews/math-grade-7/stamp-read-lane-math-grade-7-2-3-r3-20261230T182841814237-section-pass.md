STATUS: PASS
Line: section math-grade-7 2.3

I read `u02-3.md` in full, all four section pieces, the complete unit plan, the relevant course rules and the associated ledger rows. The section preserves the progression from testing equations to requesting measurements and choosing representations. Its exit questions provide distinct evidence, the heater records support the intended mathematical distinction, and the shorter calendar retains the engineering bridge. I found no FIRM fault in the section as submitted. It is ready for Claude's final read, with a receiving-section handoff to track.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u02-3.md:5-7` | SOFT | other | The header omits the day range, kind counts and planning-status wording requested by `UNIT-PLAN.md:238-239`. The information is recoverable from the day blocks and linked facts. | Add “Math Grade 7, unit 2, days 23 to 25. One understanding, one application and one fluency day. A plan, not a lesson.” |
| `docs/courses/math-grade-7/u02-3.md:85,109,134` | SOFT | content | The three hidden-idea descriptions paraphrase the corresponding `hard-to-see.csv:24-26` entries. Their mathematical meaning agrees, but the copies are not verbatim. | Use the existing CSV wording for each idea. Day 24 should read “A thermometer reading includes the starting temperature.” |
| `courses/math-grade-7/u02-3/heater.md:10-20` | SOFT | other | The first card places Markdown inside a raw HTML division. The in-memory conversion leaves the literal emphasis marks around its heading and collapses the paragraph breaks. The measurements and question remain readable. | Use explicit HTML paragraphs and a bold heading inside the existing division, preserving the card height and concealed information. |

Counts: 0 FIRM, 3 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: The day 24 refinements appear in the days report. Carry the saved pairs and combined-calendar return into day 26 when that page is written. `u02-3.md:17,165` and `opener.md:30-34` promise both. The receiving plan `u02-4.md:95-99` currently names the ordinary site and cart return and a continuous-length comparison without specifying the saved plots or alternate tank repair. Preserve the coordinate opening, use three partner minutes for the two plots and two for explaining the distinction, and on the combined calendar return both slips and select one repair across them. No `d026.md` exists in this checkout yet.

Checked / not checked:

- Read the kit's recurring faults first, followed by the section plan, `opener.md`, `heater.md`, `tank.md`, `site-cart.md`, unit plan, applicable scope and frame lines, defaults, engine rules, lesson-day rules and section-plan requirements.
- Checked the section's days, items, wrong answers, error register, standards parts, materials, handbacks, ledger, hidden ideas, sources and source map against the plan.
- Verified that the three standard schedules total 50 minutes each. The 45-minute route totals 3 + 32 + 5 + 5. The 40-minute route totals 5 + 15 + 15 + 5. The combined calendar retains 40 minutes of day 24 and inserts 4 + 5 + 1 minutes from day 25.
- Checked the two-up ticket masters, answer spaces, concealed tank panel, fifteen heater sets, paper alternatives and combined-day preparation. The stated response spaces accommodate the short keyed reasoning and equations on inspection of the source.
- Verified the cited instructional purposes and CC BY 4.0 credits against [Lesson 8, Comparing Relationships with Equations](https://im.kendallhunt.com/MS/teachers/2/2/8/preparation.html) and [Lesson 9, Solving Problems about Proportional Relationships](https://im.kendallhunt.com/MS/teachers/2/2/9/preparation.html). Day 25 is recorded as original. Error C's anticipated student behavior is explicitly marked as coming from memory in the unit register. No independent empirical claim about its frequency was assumed.
- Both requested day-shape reports returned zero engine mismatches. The structural frame check returned zero failures.
- The filtered `lesson.py check` stopped with `FileNotFoundError` because the read-only sandbox has no usable temporary directory. The in-memory piece checks and additional piece gates returned no failures for all four pieces. Printed page counts and physical fit remain unverified.
- I did not conduct a full read of the adjacent day pages or a blind key read. I inspected their relevant teaching and handoff lines. No rendered-image quality review was attempted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.3": {"courses/math-grade-7/u02-3/heater.md": "6923750cd719c183", "courses/math-grade-7/u02-3/opener.md": "e21625cd5218652a", "courses/math-grade-7/u02-3/site-cart.md": "cc098a9f58278040", "courses/math-grade-7/u02-3/tank.md": "2c390aa40d84cbb5", "docs/courses/math-grade-7/u02-3.md": "290208288ed62611"}} -->
