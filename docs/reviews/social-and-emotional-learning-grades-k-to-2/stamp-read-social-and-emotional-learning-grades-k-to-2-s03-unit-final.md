STATUS: FAIL
Line: unit social-and-emotional-learning-grades-k-to-2 03

Read cold: docs/courses/social-and-emotional-learning-grades-k-to-2/s03.md in full, with its plan_facts output, against the frame's unit 3 row and every frame line naming unit 3 (Seams, Models carried, year-end check, cross-subject social studies lean, Leave-out, Evidence, Sensitivity), the scope's unit 3 section and course-level checks, days.csv days 23 to 30 (and days 51, 55, 68, 108 and 118 for the return and handoff claims), the five K rows in data/progressions/sel.csv and their grade 1 hands_on, CASEL codes SA2, SA4, SA7, SA8 and SA9 in casel-5.txt, SEL APPROACH, the lens, the STANDARD headings, UNIT-PLAN fields and health APPROACH's disclosure steps. As found the plan was sound on content, safety and alignment, but the watched rehearsal (item 1) could not run in its minutes on day 28, day 29 or the short path, the goal map's day 28 exit named a task the day's minutes never hold, and the disclosure line carried a malformed crisis-line link. All three were fixed in s03.md; verdict after fixes PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:53, 59, 103 | FIRM | cannot run in its minutes | Item 1 gave each pair 30 seconds ("ten per child and ten to mark and move") with no time to read the unseen card aloud: card read about 10 s + two kindergarten turns + mark is about 40 to 45 s, so 9 pairs need about 6½ minutes against 4½ (day 28), 6 pairs about 4½ against 3 (day 29), and 15 pairs about 11 against 7½ (short path session 3). | Day 28: 4 open, 4 independent rehearsal, 9 to watch twelve pairs (45 s each, others keep practicing), 3 self-check and cleanup = 20. Day 29: last three pairs in its 3 minutes. Short path: first two clap tries in session 2, third in session 3; session 3 is 4 + 1¾ launch + 11¼ watching 15 pairs at 45 s + 3 = 20. Done. |
| s03.md:80 | FIRM | plan contradicts itself | Goal map day 28 exit was "a new character's stuck paper chain", a task that appears nowhere in day 28's timed plan, whose exit is item 1's watched turn. | Exit shape: "Show one step and say one helper for an unseen character card in a watched pair turn (item 1; the last pairs on day 29)". Done. |
| s03.md:113, 131 | FIRM | unsafe (disclosure route) | The crisis line was linked as `tel:988?oai_link_source=model_response_hotline`, a malformed tel link carrying another product's tracking tag; field 10 had the same tag on the 988 link. Health's steps name the line by purpose for a parent at home. | Line 113: "At home, never handle a disclosure alone: the national child abuse hotline (link) advises on abuse or neglect; the U.S. 988 crisis line is for an emotional crisis." Line 131: link to https://988lifeline.org/. Done. |
| s03.md:64 | SOFT | weak item | Item 3 is a two-choice recognize item (50 percent by guessing), and caption A's "I'll find out" echoes the prompt's "something to learn about". | Add a third page (Ren picks the bird picture because a friend has the same one) and reword A without "find out". |
| s03.md:53, 57 | SOFT | item | Partners take turns on the same unseen card, so the second child hears the first answer. | Give the second partner the other card face (as unit 4 does with "a different game on the reverse"). |
| s03.md:67 | SOFT | item | Item 6 asks two things in one prompt and reuses Sol from the day 26 story (days.csv names "the hopping character", so the reuse is the layer above's call). | Read the two parts as two pictured prompts, or keep and list Sol's new tip and outcome as the new case. |
| s03.md:59 | SOFT | time | Eight minutes for five read-aloud prompts with sketching is about 1½ minutes each for kindergarten; tight. | Allow nine and take one from the clap observation if trials run long. |
| s03.md:99 | SOFT | time | Fifteen minutes to mark 30 pages of five teacher-judged prompts is about 30 seconds a page. | State 20 to 25 minutes. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none
For the layers below: u03-1 and u03-2 (if written) should carry the 45-second watched turns (twelve pairs on day 28, three on day 29) and the short path's clap tries two in session 2, one in session 3.

Checked:
- Header, sections and days, kinds by count, weeks 12 to 15, two 20-minute sessions; day list (gate) against days.csv.
- Codes and skills per day; limits per code against the K progression notes and casel-5.txt.
- Field 4 `Retrieval only:` rows against days.csv retrieves (k-sm-calm-down days 23 to 28, k-sm-stay-on-task day 26); leave-out bridge against frame and scope.
- Field 5 items: one item per sub-skill on day 29's page (five), SA7 watched on days 28 and 29; look-fors and two samples on every teacher-judged item; taught before assessed; new cases.
- Model withdrawn on days 25 and 28 (Application), self-check page (C8), private pages unrecorded, SA4 on invented cases only.
- Field 3 returns (days 51, 55) and grade 1 handoffs (days 68, 108, 118) against days.csv.
- Safety, disclosure (health's steps), family note in English and Spanish with leave-out ids, tools and cost, fidelity checklist, sources and logic-model line.
- Time arithmetic on days 28, 29, 30 and the short path; unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s03.md lines 53, 59 and 103: watched turns at 45 seconds a pair, twelve pairs on day 28, three on day 29, all 15 in short path session 3, with each session's minutes summing to 20.
2. s03.md line 80: goal map day 28 exit is item 1's watched turn.
3. s03.md lines 113 and 131: disclosure line rewritten without the malformed tel link; 988 link cleaned.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:3": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s03.md": "6c7d82f3b492817d"}} -->
