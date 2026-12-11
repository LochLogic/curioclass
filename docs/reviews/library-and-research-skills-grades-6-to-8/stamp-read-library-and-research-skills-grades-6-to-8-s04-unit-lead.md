STATUS: PASS
Line: unit library-and-research-skills-grades-6-to-8 4

I read the unit 4 plan, "Search smarter, check the hard cases," in full, with its generated facts. I judged it against frame row 4, the scope's unit 4 section, course-level checks and shorter path, the days.csv rows for days 18 to 22 and 28 to 36, and the two grade 7 progression rows with their grade 6 and grade 8 links. I also read the four AASL phrases and the library approach, lens and unit-plan fields. Before reading, I listed every FIRM in the two contributor reports. The generated field 2 now labels IV.B.1, IV.A.3 and IV.B.3 as owned by another grade and VI.A.3 as owned in unit 2, so the generator's ownership FIRM no longer stands. The other five contributor FIRMs (textile and ELA routes, the source trail, the bus tally, the day 20 key and the repairs) are fixed in the file as it stands. One FIRM was still open. The scope's optional grade 7 trim moves day 21's share and self-check onto day 22, and that day's assessed 35-minute sitting cannot hold them. The shorter-period rule also moves the self-check onto the sitting day, and the plan gave no fit for either case. I fixed this in field 8. As found the read was FAIL; after the fix it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:98 (clock) | FIRM | Time, shorter paths | The scope's optional grade 7 trim moves day 21's share and self-check (10 minutes) to day 22. That makes 10 + 35 sitting + 6 handling = 51 of 45 minutes on an assessed day. In a 35-minute period, the self-check also moves onto the day 22 sitting: 35 + 3 = 38 of 35. The plan gave no fit for either case. | Fixed. A new "Shorter paths" line (s04.md:100) keeps the share and self-check on day 21 and states the 51-of-45 arithmetic. For 35-minute periods it gives day 21 as 5 + 11 + 9 + share 7 = 32. Day 22 opens with the 3-minute self-check, and the sitting drops its 3-minute reread: 3 + 32 = 35. |
| s04.md:72 | SOFT | Exit wording | The day 21 prompt asks "What sharing decision can your group defend?", but the goal map and field 2 say the judgment is individual. | Change "your group" to "you". |
| s04.md:38 | SOFT | Error letter | The retrieval miss "Friday, the flyer looks official" is filed under C (caption or repost taken as the original). It is closer to trusting a page's look. | Widen C to "a caption, flyer or repost", or add a letter for trusting the look. |
| s04.md:38 | SOFT | Retrieval cue | The prompt gives both the flyer and the schedule, so a student can answer without choosing where to check. | Give the flyer alone and put the schedule among other records. |
| s04.md:70 | SOFT | Exit cue | The editor's note "added the grower's two morning entries" all but names P4. | Make the note less direct, such as "added two entries from the morning logs". |
| s04.md:53 | SOFT | Item cue | Item 6 tells the student to use a subject heading, so it tests following a named route rather than choosing one. | Acceptable as written. The route choice is assessed in item 2. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: Two changes to scope-and-sequence.md, "Shorter path." (1) Under "A year about 10 days short," grade 7, delete the sentence "Optional trim, not a fold: day 21's self-check and group share move to day 22's opening (about 10 minutes; the day stays)." Day 22's sitting cannot hold it (51 of 45 minutes). (2) Under "A shorter period," add: "Day 22 drops its 3-minute reread to take day 21's moved self-check; day 35 cuts its earlier-unit sample to fit 35 minutes." Day 35 needs 10 + 25 + 4 = 39 minutes. Also a generator note: none for this unit, since the generated ownership labels now read correctly.

For the layers below: none.

Late leans: none fall in unit 4. The optional ELA host, e7-central-ideas-develop, opens in week 7, after day 21 (week 6), and the stand-alone T-shirt set carries the inquiry.

Checked:
- The day list matches days.csv: unitplan.py PASS, and I checked it by eye. The day span runs 19 to 22 on school days 169 to 196, weeks 2 to 8. Section 4.1 has 2 Understanding days, 1 Application day and 1 Check day. Skills and codes per day match, with only day 22 assessed (`end`). The retrieval on day 20 covers g6-lateral-reading and g6-search-strategy. There is no readiness check, which agrees with the generated table.
- Handoffs: g6-search-strategy and g6-lateral-reading come in, and g8-multiple-views-gather (day 38) and g8-news-lateral (day 48) go out. Day 28 samples a hard case and a filter choice, and day 35 samples a filtered search plan. The leave-out bridges for units 1 and 2 match the scope.
- Research arc: there is a stand-alone T-shirt inquiry with a traced number. Students search by menu and by heading, judge, share and self-check. The card is withdrawn on day 21, and the strip is collected before the sitting.
- Day 22 items: there are seven items under four codes, each part sampled and each one ask. Every case is new, and items 1 to 5 have look-fors and two samples each. I solved the keys: 16/20 = 80% (group H helpers), the photo is from the rehearsal, and file G backs the gate claim. I also solved the day 20 exit (20 + 28 = 48 planted) and the day 21 exit (360/60 = 6 liters, rinse only).
- Time for 30 students at 3 minutes each end: day 19 is 5 + 14 + 15 + 5 = 39, day 20 is 5 + 12 + 18 + 4 = 39 and day 21 is 6 + 13 + 10 + 7 + 3 = 39 (six groups of five sharing at once). Day 22 is 8 + 6 + 15 + 3 + 3 = 35, plus 6, leaving a margin of 4. Marking takes 30 x 3 = 90 minutes.
- APPROACH fields are all present: host and stand-alone, product and audience, card day, field 3, retrieval, the rubric and error register, response groups, the print path, the English and Spanish family note with a leave-out line, voices, and the logic model line.
- Safety: closed set or checked list, stop rule, privacy, no account or tool, the disclosure steps, and machine-made content held to the same check as any source. The ELA host sources are marked to check before use.
- unitplan.py check: PASS for s04.md, before and after the fix. It reported no u04 lines.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Field 8 (s04.md:100): a new "Shorter paths" line keeps day 21's share and self-check on day 21, with the arithmetic, and gives the fit for 35-minute periods. To stay within the 1600-word cap, I cut three lines that repeated other text: "Day 18 leaves each student a strength and a goal for grade 7" (field 3), "Day 22 uses the timing in field 5" (field 8) and "No live site or external quotation is required" (field 10).

unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:library-and-research-skills-grades-6-to-8:4": {"docs/courses/library-and-research-skills-grades-6-to-8/s04.md": "9b82248d6326bff4"}} -->
