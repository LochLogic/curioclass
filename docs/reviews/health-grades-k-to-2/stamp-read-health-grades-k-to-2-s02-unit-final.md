STATUS: PASS
Line: unit health-grades-k-to-2 02

I read docs/courses/health-grades-k-to-2/s02.md in full, along with its plan_facts output. I judged it against the frame (unit 2 row, Seams, Models carried for influence-check and goal-plan, the PE and SEL cross-subject rows, course-level checks), the scope and sequence (unit 2 section, readiness and retrieval lines, the leans table, course-level checks), days.csv rows 6 to 13, 27, 41 to 49, and the progression rows k-fn-foods-for-growing, k-fn-water-first, k-pa-move-every-day, k-phw-things-that-help and k-phw-pick-a-habit with their hands_on rows. I also read APPROACH.md, the health lens and UNIT-PLAN.md. The plan agrees with the layers above:
- The day list matches days.csv word for word.
- The retrievals on day 7 (sleep) and day 9 (washing and sleep) match the retrieves column.
- The influence card is modeled on day 9, held on day 10 and turned over in day 10's last rehearsal.
- Goal step 1 uses the safe list, and a character's goal is always an option.
- Self-checks fall on days 9 and 10.
- The PE bridge (day 8) and the SEL goal card match the frame's leans.
- The food limits (color in the rainbow sense, no good or bad foods, no amounts, weight or calories, never asking about home) are kept.
- The later uses (days 12, 13, 27, 41, 43, 44, 46, 48, 49) match days.csv.

The day 11 check fits its minutes. The verdict as found is PASS, with no FIRM faults.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:43 | SOFT | placement | The day 10 minute plan sits in field 5 (end-of-unit assessment). | Move that sentence to field 2's "Goal step" paragraph. |
| s02.md:50 | SOFT | item | Item 4 asks four things: pick two colors, name them, give a reason and place the cookie. That is a lot for a kindergartner in 3 minutes, and it is not one ask. | Split the cookie placement into its own item or drop it, since item 3 already tests "sometimes". |
| s02.md:52 | SOFT | item | Item 6 joins two asks (a habit for the group, then the valuing choice). | Keep the valuing question alone and move the group-habit question to item 1's scene or a separate prompt. |
| s02.md:47 | SOFT | item | The item 1 stem says "a long time in direct sun", which leans toward "hurts". | Say "plays all afternoon in the sun with no hat or shade" and keep the look-fors. |
| s02.md:43, 81 | SOFT | time | Day 11 runs 3 + 19 + 3 + 5 = 30. Nineteen minutes of independent work is long for kindergarten in week 11, though it fits the day. | Give a 2-minute stand-and-stretch between items 3 and 4 by trimming setup and collection to 2 minutes each. |
| s02.md:21 (generated) | SOFT | tooling | plan_facts prints "~NHES.S1.2.4 (begun here; owned and assessed later)". S1.2.4 and S7.2.1 are in fact owned in unit 1 and practiced here. The plan's own prose ("Revisit") is right. | No plan change. The script note is for the lead. |
| s02.md:17 | SOFT | sources | The AHA "normal ranges for children" page is cited for heartbeat in motion. The heart-rate fact is true, but that page's support for "beats faster with activity" was not opened. | Mark it "source to check" at the expert read, or lean on the CDC activity page cited in the same line. |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: none (no section plan u02-*.md exists yet; unitplan.py check names none). A note for the lead: plan_facts.py reads a "~" practice code as "begun here, owned later" even when the code is owned in an earlier unit.

Checked:
- The day list against days.csv, by script: all 6 rows match.
- The header's kinds and days; the codes and skills on each day; the retrieves column; the self-check days; when the card is withdrawn.
- The PE unit 6 bridge and the SEL unit 6 goal card.
- The mid-year (day 12), respond (day 13) and year-end (day 27) samples.
- Handoffs to grade 1 units 8 and 9, against the days.csv retrieves.
- Food, tasting, water and active-play safety controls against the frame's safety cell.
- Six check items: new cases, look-fors, two samples each, a valuing item scored on the reason, and facts-in-use items on water, growing foods and the heart. Item budget: 4 + 3 + 3 + 3 + 3 + 3 = 19 minutes; day 11 is 3 + 19 + 3 + 5 = 30.
- Day 10's plan: 4 + 6 + 6 + 5 + 5 + 4 = 30.
- The fields APPROACH.md requires: outcomes, three objectives, the influence-check steps and goal step 1, dated facts, scenarios, family note in English and Spanish, sources with years, health words, and where to find help.
- Standards and HECAT codes, by grep.
- No em dashes and no UK spellings.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-k-to-2:2": {"docs/courses/health-grades-k-to-2/s02.md": "9f1ea9fa859f457f"}} -->
