STATUS: FAIL
Line: unit computer-science-grade-10 03

I read docs/courses/computer-science-grade-10/s03.md (Unit 3, Networks and breaches, days 21 to 28) cold, together with its plan_facts view. I judged it against the frame's unit 3 row, Course order, Seams, Safety, Sensitivity and mid-year check lines, the scope and sequence's unit 3 section, course-level checks and shorter path, days.csv rows 20 to 31, and the progression rows g10-network-diagram, g10-network-of-networks, g10-breach-causes, plus their assumes and hands_on one hop out. The day list, kinds, codes, readiness day, retrieval days, the day 29 stand-in assessment, safety and sensitivity controls all match the layers above. As found, the read had 2 FIRM faults: a day 29 key that depended on a fact the stem did not give, and a frame-specified hospital impact that the plan had replaced. Both are fixed, so the verdict is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:84 (B stem), 87 (B2) | FIRM | key not supported by the item | B2's look-fors and Meets sample require "private addresses in this local case" and "globally routable addressing for the public path". The stem said only "private network", and that does not tell a student the address type, so the key asked for a fact the case did not give. | Added to the B stem: "The map labels the observatory's devices with private addresses and the university server with a globally routable one." |
| s03.md:65 | FIRM | contradicts the layer above | Frame lesson 7 sets the hospital case's government impact as "the public health agency diverts staff time to coordinating the response". The plan had replaced it with "reviews whether notice was adequate". | Now reads "a public health agency diverts staff time to coordinating the response and reviews whether notice was adequate". This keeps the frame's fact and the legal kind that C2 later assesses. |
| s03.md:69 | SOFT | timing vs scope | The scope's shorter period says "a check lesson holds its one scored performance of about 25 minutes". The plan's 40-minute day 29 keeps 35 scored minutes (12 + 13 + 10). That still fits 40 (2 + 12 + 13 + 10 + 3 = 40), and day 29 must score three standards. | None in the plan. See For the layer above. |
| s03.md:131 | SOFT | wording | The marking step does not use UNIT-PLAN field 7's standard wording (pen down, five minutes, hands up by item). The 2 + 2 minutes are consistent with line 69. | None. |
| s03.md:36 | SOFT | weak claim | "Unit 6, days 58 to 60, revisits how effects differ by group" stretches it. Those days weigh risks and benefits at decision points, not impacts on four groups. | Optional: "Unit 6, days 58 to 60, weighs risks and benefits for people at each decision point." |
| s03.md:67 | SOFT | shorter-year path | On the day 28 fold, the unit review (6 minutes of network review) is dropped and the independent hospital follow-up comes after the second case, which is an odd order. | Optional: put the 9-minute follow-up before the second case, or give 3 minutes of it to network review. |
| s03.md:97 | SOFT | item | D2 "Individual, money: vendor buys new signs": a market vendor is arguably a small business (industry). The card has only one candidate per group, so the key is defensible. | Optional: the card says "One vendor pays out of pocket to replace signs." |

Counts: 2 FIRM, 5 SOFT.

For the layer above:
- scope-and-sequence.md, Shorter path, "A shorter period": the line "a check lesson holds its one scored performance of about 25 minutes" cannot hold day 29, which scores three standards in full. Suggested change: add "except day 29, which keeps about 35 scored minutes across its three parts (unit 3's end-of-unit assessment)".

For the layers below:
- none found (section plans not opened).

Checked:
- Day list matches days.csv word for word (unitplan.py PASS). Days 21 to 28, kinds, goals, codes and retrieves cells all agree.
- Readiness on day 20, last ten minutes, every student (scope's rule). R1 to R3 keys traced, error letters H, B and I match the register. 1 + 3 + 2 + 3 + 1 = 10.
- Retrieval tasks traced: last([41, 63, 85]) = 85; seven comparisons; double(36) = 72; the Wren, Lark, Kestrel route.
- Day 29 matches the frame and scope mid-year check: a drawing from a description plus a trace, local vs internet with layers and routers, a breach case and a social engineering case. 4 + 12 + 13 + 12 + 4 = 45 and 2 + 12 + 13 + 10 + 3 = 40. Every part has an item, every teacher-judged item has look-fors plus a Meets and a Miss sample, and no story is reused from practice or retrieval.
- A1 counts (four devices, three links) and the B1 four-layer roles match RFC 1122 at a high level.
- Timings: day 23 feedback 10 min, day 28 45 min, shorter-year fold 45 min, day 31 45 min, reteach 3 + 4 + 3 = 10.
- APPROACH unit fields: parts by verb, limits, practices by code, the anchor shown, withdrawn and done alone, eight unplugged days counted, the build task (drawing) with samples, paper path, tools none with a technical staff line, dated sources for the cases.
- Safety and sensitivity: case cards only, no scanning or attack steps, health's steps on days 26 to 29 and 31, no student asked about family, no company named. 5 to 8 words taught.
- Sources (2 of 4 web fetches used): FBI IC3 PSA240411, April 11, 2024, "Cyber Criminals Target Victims Using Social Engineering Techniques", names staff impersonation to help desks to change logins, with risks to data and accounts. The HHS 2024 breach report, p. 16, names a business associate that inadvertently posted PHI on its website. RFC 1122 (October 1989) and FIPS 199 (February 2004, section 3, security objectives) checked from knowledge.
- Generator note (not a FIRM): plan_facts prints "Owned codes on no assessment day of this unit: HS-SYS-NT-34, HS-SYS-NT-35, HS-SYS-SE-32". These codes are assessed on course day 29, the frame's stand-in for the unit's end-of-unit assessment. The generator should count a course-level check that stands for the unit.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s03.md B stem (line 84): added the sentence giving the private and globally routable addresses that B2's key relies on.
2. s03.md feedback paragraph (line 65): restored the frame's government impact for the hospital case (diverts staff time to coordinating the response), keeping the notice review.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-10:3": {"docs/courses/computer-science-grade-10/s03.md": "8eb598f9b632c49d"}} -->
