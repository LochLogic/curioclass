STATUS: FAIL
Line: unit health-grades-k-to-2 4

I read Unit 4, Helpers and choices, with its generated facts, the kindergarten frame and scope, all six day rows, the progression handoffs, the named standards and the health planning guidance. The manuscript gives children a model, paired rehearsal and an unaided check on finding a helper and noticing a safety choice. The read found four hard faults. The two in the manuscript are fixed. The generated facts still give the teacher the wrong assessment time and assign a retrieved skill to this unit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:43 (generated facts, line 68) | FIRM | Assessment time | The generated instruction says to fit the items into five minutes. The day 24 note reserves the **last** five minutes for rehearsal. Field 7 gives the items 7 + 11 = 18 minutes. | Generate “Reserve the last five minutes for rehearsal” for this response note. Keep the assessment budget in field 7. |
| s04.md:27 (generated facts, lines 21 and 72) | FIRM | Ownership | The generated list includes `k-meh-feeling-words` under “Progression skills owned.” The frame places it in Unit 3, and the day 20 row retrieves it. Its code also appears in the generated warning about owned codes missing from assessment. | List the five Unit 4 skills as owned. List `k-meh-feeling-words` as retrieved from Unit 3 on day 20. Use the frame's Unit 4 owned codes, NHES.S3.2.1 and NHES.S5.2.1, for the assessment comparison. |
| s04.md:56 | FIRM | Item 3 response and key | A child could match the harness-seat picture to the seat already shown. The key credited fastening the harness, which the match did not establish. | Keep all three riders. For each, have the child mark a ready-to-ride picture from two views of the same rider. The pictures show how the gear is worn or fastened. |
| s04.md:17 | FIRM | Behavior outcome | Day 23 claimed practice following a motor-vehicle safety rule (S.HBO1). Its picnic sort and move to clear air gave the children no ride or restraint to act on. | Add a parked-car scene to the rehearsal. The child waits in clear air with a grown-up, then rides buckled. |
| s04.md:69 | SOFT | Day 19 exit | With just a listening adult and a timetable reader, a child has little opportunity to distinguish a sign of trust from another helpful action. The helper-sign link still gives usable evidence. | At the section read, consider showing the timetable reader helping someone else find a bus. Keep the one helper-sign link for the child with the stuck bag. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: Correct the generated unit facts in fields 2 and 5 as specified in the first two findings. The frame and day rows already identify the owner, the retrieval and the response minutes correctly.

For the layers below: none.

Checked:

- All six day-list rows matched the CSV word for word and in order. Section 4.1 owns days 19 to 24. It has four Understanding days, one Fluency day and one Check day. Day 20 retrieves the I-statement. Day 24 assesses the two owned indicators.
- Traced the five placed skills, the Unit 3 retrieval, the SEL seam and the grade 1 handoffs. Checked both step cards, their withdrawal on day 23, the two self-checks, the short path and the day 27 check with day 28 response.
- Solved the exits and check from the prompts and compared each with its teacher look-for, samples and error letters. The day 24 goal calls for “facts-in-use items on gear, medicine and smoke and a valuing item.” The frame requires “one facts-in-use item per fact the unit lists.” Item 3 still covers the harness, belt and helmet.
- Checked child privacy, the fictional helper option, helmet use on a doll, picture-only hazards and nonblaming language. The bilingual home task goes out on day 19. Unit 5 notice goes out two weeks ahead on either schedule. The whole-class leave-out path keeps the helper work and moves the Unit 4 check to day 26.
- Day 22 allows 18 minutes for 30 helmet turns, or 36 seconds each. Its full budget is 3 + 4 + 18 + 4 + 1 = 30 minutes. Day 24 uses 2 + 7 + 1 + 11 + 4 + 5 = 30 minutes, including 4 minutes to tally 30 strips at 8 seconds each. These are planning estimates.
- Checked health fields 2, 5, 7, 8, 9 and 10, the named NHES and HECAT codes, and the dated references. The teacher figure is 19.8% of US adults reporting current use of any tobacco product in 2022. The children's norm uses words only. The car-seat and Poison Help pages retain the scope's browser-check status. [CDC adult tobacco survey summary](https://www.cdc.gov/tobacco/php/data-statistics/adult-data-cigarettes/index.html)
- The course check printed `PASS docs/courses/health-grades-k-to-2/s04.md` and no Unit 4 section-file lines. The two contradictory generated statements remained present after the edits.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, item 3 (line 56) now records each rider's use of the gear the key judges.
2. Field 2, day 23 (line 17) now practices riding buckled alongside the clear-air decision and the unaided hazard sort.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-k-to-2:4": {"docs/courses/health-grades-k-to-2/s04.md": "40930362756b271c"}} -->
