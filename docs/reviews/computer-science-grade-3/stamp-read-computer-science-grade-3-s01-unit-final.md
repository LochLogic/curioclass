STATUS: FAIL
Line: unit computer-science-grade-3 1

Read cold: docs/courses/computer-science-grade-3/s01.md in full, with plan_facts.py. Judged against the frame (unit 1 row, seams, models carried, Devices, Safety, Sensitivity reads), the scope and sequence (unit 1 section, retrieval table, course-level checks), days.csv days 1 to 6, the progression rows g3-software, g3-reach-internet, g3-share-online and g3-benefits-risks with their grade 2 assumes, APPROACH.md, UNIT-PLAN.md, STANDARD.md (devices, privacy, real cases), the lens and the five E3 statements. No DEFAULTS.md exists for the course. As found, the plan had one FIRM: field 8 said "Tools: None" even though day 1 is a device day with a drawing tool and day 2 uses a teacher-led browser on one screen. The frame names both tools with their jobs, and APPROACH.md field 8 and UNIT-PLAN rules 8 to 10 require each tool with its mark, job and verdict. Everything else agrees with the layers above. The day list matches days.csv, retrieval runs on days 1 to 4 and 6, the day 5 sitting is 5+25+5+2+3 = 40 minutes, the day 6 response is 3+5+17+12+3 = 40 minutes, every item has look-fors and two samples, and the society sources are dated. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-3/s01.md:112 | FIRM | contradicts frame and itself; tool rule | "Tools: None." The frame names two tools for the unit, each with a job: the device drawing tool on day 1 and the one-screen browser search on day 2. Day 1 is the plan's own device day. No mark, job or verdict is given. | Replaced with: "Tools. Day 1: the school device's drawing app (light), job: show why (one click becomes one circle through software). Verdict: fits; nothing is built. Day 2: the class screen's common browser (light), job: show why (one teacher-led search for a fact, nothing typed by a child). Verdict: fits; nothing is built. No Curio Class tool, so no tool asks in the course's TOOL-ASKS.md." (done) |
| s01.md:56 | SOFT | item giveaway | Item 1 names "music player app" in the stem, which hints at the sort for that card. | Write "music player" (the browser card already tests the idea). |
| s01.md:58 | SOFT | item giveaway | Item 3 calls the post "public" and then asks who could see it "on a public page", which hints at the answer for error H. | Drop "public" from the stem and ask "who could see it if it is posted where anyone can open it". |
| s01.md:60 | SOFT | item giveaway | Item 5's stem supplies the harm ("its times are out of date"), so the community answer is half given. | Keep the item but ask only for "one effect on a rider and one change for the town", and let the child find the stale-times risk from a picture. |
| s01.md:56-60 | SOFT | one ask | Items 1 and 3 hold three or four asks each. days.csv sets one compound prompt per id, so the plan follows it. | None needed; scoring by component already covers it. |
| s01.md:79 | SOFT | exit coverage | Day 4's exit covers only the route map (E3-SYS-IM-15), not the family case (E3-SOC-ET-17). | Add a one-line family benefit and risk to the day 4 exit in section 1.1. |
| s01.md:92 | SOFT | source label | The source for H is written with backticks around Heads Up. | Write "FTC, "Heads Up", field 10". |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: section 1.1 (u01-1) should give day 1's minute plan, including the few-device rotation (hook 3, retrieval 3, worked trace and sort about 10, two device turns of 8, exit 5, close 4), and should consider a family line in day 4's exit. Not opened.

Checked:
- Header, days 1 to 6, kinds (understanding 4, check 1, respond 1), and the day list word for word against days.csv (gate PASS).
- Field 2: limits against the owner-row notes and the frame's Out list; practices CT6, IC3, ESR2, ESR1 and HCD12 against the frame; anchor shown and withdrawn by day; unplugged days counted (4: days 3 to 6).
- Field 3: the handoffs and the "comes back" days (8, 9, 10, 11, 16, 30) against days.csv retrieves.
- Field 4: retrieval only, prompts on days 1 to 4 and 6 matching the frame seams and days.csv. No readiness check, as the scope sets.
- Field 5: five items, one per id, each new against the taught cases; keys, look-fors and two samples; timing 40/40; accommodations.
- Field 6: one mistake per letter, each wrong answer filed under a letter that describes it.
- Field 7: day 6 minutes 40/40, groups by letter, marking time stated.
- Fields 8 to 10: device and one-screen paths; safety lines (two hands, cords, walk, batteries closed); privacy (no accounts, teacher-only search); sources. Web-checked: the ADOT release is dated March 7, 2019 and mentions alternate routes; FTC "Heads Up" covers location settings and a bigger audience than you think, revised November 17, 2026. No link carries tracking parameters.
- APPROACH.md unit fields 2, 5, 6, 8 and 10 present.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md field 8: "Tools: None." replaced with the two light tools, each with its day, job (show why) and verdict, and the TOOL-ASKS line. No minutes changed.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-3:1": {"docs/courses/computer-science-grade-3/s01.md": "cb9a7790f9c3ec95"}} -->
