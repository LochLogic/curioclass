STATUS: FAIL
Line: unit computer-science-grade-10 4

I read Unit 4 in full with its rendered facts, the course frame and scope, the ten day rows, the named progression rows and handoffs, the standards and the unit-plan guidance. The garden data support a trace, a cleaning sequence, a comparison of verification methods and a three-variable chart. As found, six faults in the authored plan affected instruction, evidence or response. Two further faults in the rendered facts still prevent a pass.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:59 (rendered field 5) | FIRM | Assessment time | The inserted instruction gives the assessed items three minutes. Day 40 reserves those three minutes to open devices. After opening and closing, 45 − 3 − 4 leaves 38 minutes for directions, rotations, switching and collection. | Render three minutes to open and four to close as device handling. Use the authored sitting schedule for the two tasks. This needs a shared facts correction. |
| s04.md:8 (rendered field 2) | FIRM | Standards text | All three inserted action statements reproduce the local CSTA statements word for word. UNIT-PLAN.md rule 15 and the course frame require the ID and an action in our own words. | Render the three paraphrases under “For the layer above,” retaining the contributing mark on the chart standard. |
| s04.md:23 | FIRM | Cleaning operation | The instruction targeted FNE before the name was split. The supplied exact-match replacement cannot find a volunteer cell equal to FNE. Applying it leaves two distinct G1 rows after deduplication. | After sorting, use slip G1 to replace the entire normalized cell REI/FNE with REI/FEN. Then deduplicate complete rows. Fixed. |
| s04.md:92 | FIRM | Underdetermined key | The Day 34 exit required one complete P row after merging. Neither P count was supplied, so the student could neither report its count nor check that both records agreed. | Supply counts for both P rows and their slip. Keep Q's out-of-range count as the student's decision. Fixed. |
| s04.md:95, 99 | FIRM | Incorrect passing sample | Field 2 requires a Day 37 recommendation with a cost and a specific miss. The passing sample only named the two grades caught. | Supply the original grades and require the check's cost, catch and miss. The revised sample identifies the in-range copying error the scan misses. Fixed. |
| s04.md:134 | FIRM | Response gap | A student could miss only the required pattern on assessment item 2. Day 41 previously accepted a corrected pair of rows with no evidence that the student could locate repeated cases. | Give a fresh pattern retry with different cells having leading or trailing spaces. Add error J for naming a single address and check the rule against both matches. Fixed. |
| s04.md:45 | FIRM | Readiness routing | The plan sent the rest of the class to its own cards regardless of the number of misses. Rule 6 calls for whole-class teaching when more than a third miss the item. | Use the same ten-minute repair with all 30 when at least 11 miss, and with the small group otherwise. Keep the frame's worked examples on Days 32 and 36. Fixed. |
| s04.md:90 | FIRM | Evidence kind | The Day 32 row labeled marking one of two fields as producing a comparison. A field name alone gave the key. | Keep the slip and dictionary. Have the student write the discrepancy between the recorded grade and its allowed range. Fixed. |
| s04.md:23 | SOFT | Disposition | The frame places disposition names in the unit plan. The repeated tests already provided an occasion to teach persistence, but the plan did not name it. | Name persistence alongside the Day 34 check and revision. Fixed on the cleaning-instruction line. |
| s04.md:99 | SOFT | Day 35 examples | The exit had a split and date key, but its sample log and description of a missed split did not show two complete responses. | Show the two name cells, date and test in the meeting sample, and the one-cell result and attempted delimiter in the other. Fixed on the scoring line. |
| s04.md:53 | SOFT | Retrieval cue | The Day 33 empty-list prompt tells students that the search returns “missing” before asking for that return value. | Give the empty list and target, then ask for the outcome before revealing the key. |
| s04.md:94 | SOFT | Exit coverage | Day 36 practice compares all three methods. The exit samples only one method against one risk. | Ask which of two checks could catch an allowed but miscopied value and what it costs to run that check. |
| s04.md:140 | SOFT | Tool verdict | The editor's verdict describes its future fit. The scope already says the print path operates until the functions and table view exist. | State the current verdict directly and point to the existing tool request in frame item 5. |

Counts: 8 FIRM, 5 SOFT.

For the layer above: In the shared facts rendered beside s04.md, label the first three and last four minutes of Day 40 as device handling. Remove the instruction to fit the scored items into three minutes. In field 2, render HS-DAT-DC-23 as “Run cleaning functions to turn inconsistent labels into usable records,” HS-DAT-DC-24 as “Weigh checks by the errors they find or miss in field types, allowed entries and bounds,” and ~HS-DAT-DI-25 as “Plot three fields together and describe the pattern visible in these rows.” The last is a grade 10 contribution toward grade 11 ownership. The parent course rows already supply the correct timing and depth.

For the layers below: none.

Checked:

- The day list matches days.csv word for word on all ten rows. Section 4.1 owns Days 32 to 41 and all three assessment items. Six understanding days, two application days, one check and one respond day account for the span.
- Readiness on Days 31 and 41, retrieval on teaching days, the grade 8 chart bridge, the year-end sample on Day 63 and the grade 11 handoffs agree with the parent layers. No course DEFAULTS.md is present.
- Both cleaning forms retain three distinct station/crop pairs. The bin dictionary flags K1, K2 and K3. Slip comparison flags K1 and K4. The normalized garden has three distinct sign-ups, and its plotted pairs agree with the source rows.
- The check serves 30 students on 15 devices. Its rotations and handling total 3 + 2 + 16 + 2 + 16 + 2 + 4 = 45 minutes, or 3 + 2 + 14 + 1 + 14 + 2 + 4 = 40. Day 41 totals 5 + 10 + 12 + 8 + 10 = 45. These are plan budgets.
- The plan counts four unplugged teaching days and five days away from a device overall. It uses invented records, redundant chart encodings, offline tools, the four device paths and individual execution for full cleaning credit. This data unit uses no society case. The course check printed no Unit 4 section-file lines.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 gives the complete exact-match replacement. The three G1 variants now reduce to one row.
2. Field 5 supplies the dispatch counts and their source for Day 34.
3. Field 5 gives the Day 37 recommendation enough evidence to demonstrate both the benefit and the limit of a check.
4. Fields 6 and 7 route a missed pattern to an independent retry keyed to two matching cells.
5. Field 4 routes a readiness miss by the number of students affected.
6. Field 5 makes the Day 32 response a written comparison with the dictionary.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL. The facts re-render still includes both the three-minute item limit and the verbatim standards.
<!-- read-hashes {"unit:computer-science-grade-10:4": {"docs/courses/computer-science-grade-10/s04.md": "84b4b98b6d1e0a9c"}} -->
