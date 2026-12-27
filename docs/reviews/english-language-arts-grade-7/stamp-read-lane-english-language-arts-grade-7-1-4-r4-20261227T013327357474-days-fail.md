STATUS: FAIL  
Line: days english-language-arts-grade-7 11-16

I read all six days in order, the section plan and opener, the full unit plan, the relevant course rules, ledger rows, source passages and receiving hand-offs. The instructional sequence and assessment holds are sound. One FIRM remains. The 40-minute classroom route requires evening reading without providing the in-class alternative promised by the scope and sequence. The days need a timing fix before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d011.md:78-80, d012.md:80-92, d013.md:78 | FIRM | timing | `scope-and-sequence.md:49,63,70,255` requires supported classroom reading without home access, including on the shorter schedule. Day 11 explicitly leaves this unresolved. Day 12 assumes completion through 12.52. Day 13 requires completion through 14.48. The missing stretches contain 1,246 and 2,275 words respectively. Even at 120 words per minute they need 10:23 and 18:58, or 29:21 combined. The short schedules already consume 40 minutes each. Day 11 uses 5+4+4+4+15+8, day 12 uses 5+3+3+6+15+8, and day 13 uses 5+2+7+15+5+6. There is no remaining Share time to recover. | Have the unit lead redistribute the supported first reading across existing classroom periods before these dependencies. Explicitly schedule the equivalent of 11 minutes for 12.1 to 52 and 19 minutes for 13.1 through 14.48 at the stated voice pace, with revised stopping points and actual replacement activities. Preserve the independent-work floors, repairs, held passages, complete chapter 15 reading and day 15 assessment. Replace the unresolved instruction on day 11 with the resulting classroom route. |
| d012.md:42-44,80 | SOFT | timing | The shorter Together route gives two minutes to read A2, A3, the caption and the released B1 sentences and copy the flow clause. Those selections contain about 194 words, taking 97 seconds at 120 words per minute. Copying the entire 18-word final released sentence in the remaining 23 seconds would require about 47 words per minute. The intended shorter clause is unspecified. | Specify that students copy only “The operation of hydroelectric dams and reservoirs” and underline the influence there, or provide the released sentence in print for marking. Keep the separate minute for scanning responses. |
| d013.md:70-73 | SOFT | handoff | The home route begins after 13.61 but directs the parent to try P13-2 “at the calendar.” Its evidence is back at 13.38 to 40. The material is available, but the direction implies the family will encounter it in the remaining reading. | Begin the 21-minute reading part by reopening 13.38 to 45 for P13-2 and the calendar reasoning link, then continue from 13.62. The 1,902 remaining words require about 16 minutes at 120, leaving time for this revisit. |
| d015.md:74 | SOFT | handoff | The teacher's sorting directions send fixed labels to viewpoint but omit reversed voices, error Z. `s01.md:259` assigns both E and Z to viewpoint. Day 16 already supplies the repair at line 42, so the affected student has a slot. | Write “Send fixed labels (error E) or reversed voices (error Z) to viewpoint.” |
| d016.md:88 | SOFT | handoff | Day 17, line 30, expects a cue marked on each returned revision slip. Day 16 specifies sorting and routing but does not explicitly tell the teacher to transfer or update that cue on the slip. The receiving day still supplies the repair. | During the existing 20-second sort, mark the remaining error letter and one brief action on each slip needing repair. For a successful revision, mark the link to retain. |

**Counts: 1 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 11 | 1 | 0 |
| 12 | 0 | 1 |
| 13 | 0 | 1 |
| 14 | 0 | 0 |
| 15 | 0 | 1 |
| 16 | 0 | 1 |

The shared short-route fault is counted once, where it starts.

**Data fixes for the lead:** None. The existing goals, assessment windows and handback rows can remain. The reading schedule needs reconciliation.

**For the layer above:** `u01-4.md:215` needs a timed 40-minute no-home allocation reconciled with `scope-and-sequence.md:49,51,63,70,255` and `s01.md:69`. Its supported-reading calculation for chapters 13 and 14 works at 120 words per minute when the full 26 reading minutes exist. The shorter day pages obtain those minutes partly through mandatory evening reading. Rebalance the unit's existing classroom reading allocations and publish the resulting chapter stops. If that cannot be done while preserving the named assessment boundaries and independent work, refer the conflict to the owner. Do not shorten the novella or quietly require additional home access.

**Checked / not checked:**

- Both requested `dayshape.py report` commands ran. Neither named this section or its six days. The course shape gives Understanding a ten-minute individual-work floor and Respond a thirteen-minute floor.
- The ordinary filtered `lesson.py check` stopped because the sandbox has no usable temporary directory. The non-print rerun reported zero failures for all six days, and the separate opener checks passed. Printed pagination and physical slip fit remain unverified. `frame.py check english-language-arts-grade-7` returned zero failures.
- The day 13 item-order NOTE reflects assignment of the essay before its independent planning. The day 15 NOTES concern assessment numbering and response grouping. The five assessment rows correspond to the section's five prompts, and day 16 supplies the four response groups.
- I checked the 50-minute totals, shorter alternatives, home routes, conference counts, marking allowances, printed dependencies, handbacks and individual reading loads using `lesson.words()`. The specified individual reading limits fit the 400-word ceiling when the named common readings are delivered aloud. The short-route FIRM remains.
- I checked retrieval, each teacher response to `Show:`, individual work and exit hand-offs. The minimum individual work survives the common voice support on the ordinary schedules. Day 11 provides ten minutes, day 12 provides six plus four, day 13 provides two five-minute independent rounds, day 14 provides three plus seven, and day 16 provides six plus seven. Day 15 appropriately uses the Check exception.
- The day 15 assessment windows total 10+12+8+10+10 = 50 minutes. The four common readings contain 290, 375, 237 and 514 words. Their allocated reading windows hold them at 120 words per minute. The five-minute marking allowance gives 150 minutes for thirty packets.
- No forced personal disclosure, unsafe activity, unsupported Tribal attribution or factually contradictory picture found. No rendered-art review performed.

**Question-by-question teaching and answer check**

| Question | Where taught | Where checked for a supplied answer |
|---|---|---|
| E11 | d002.md:34-42, d005.md:36, d011.md:34-50 | Teacher model, student log, earlier whistle passage 2.3-4 and 11.50-69. The model supplies a different hint. The student must explain the later complication. |
| E12 | d001.md:40-46, d012.md:36-52 | A1-A3, released B1, fisheries caption, car notes, A4 and 12.53-64. A4 supplies the reported facts as intended. The bounded inference and distinction from fiction remain the student's work. |
| E13 | d003.md:34-42, d007.md:34-40, d013.md:38-50 | Calendar model, viewpoint chart, essay notes, 13.26-29 and 14.56-71. Len's reasoning example supplies neither sibling's full explanation. |
| E14 | d012.md:52, d014.md:33-49 | Saved rough line, fallback sentence, sign edits, feedback card and 12.48-52. The source supplies the qualification. The student must revise and explain its effect. The key allows an already concise original. |
| 15.1 | d001.md:38-46, d002.md:30,42 | Clean 3.24-33, packet and earlier teaching holds. No supplied explicit-and-inferred evidence sets. |
| 15.2 | d002.md:34-42,52, d010.md:35-47, d011.md:34-50 | Clean chapters 1-14, especially 4.45-47, 6.10-14 and 6.44-49. Earlier summaries and theme models are put away. The three-scene explanation is unworked. |
| 15.3 | d002.md:38-40, d005.md:40-50 | Clean 5.23-30 and preceding packet questions. The earlier setting model uses a different event. No completed condition-choice-consequence chain is supplied. |
| 15.4 | d003.md:34-42, d007.md:34-40, d013.md:38-50 | Clean 13.1-19 and 14.1-13, assessment directions and earlier chapter work. Both kitchen accounts remain outside the worked comparisons. |
| 15.5 | d001.md:36-40, d002.md:42-48, d013.md:44-50, d014.md:49 | Clean book and the student's own preceding responses. No completed river-question synthesis, answer bank or paragraph frame is available. |
| E16 | d015.md:72-74, d016.md:31-48, with the earlier instruction for the assigned component | Private cue, original assessment, group directions and 10.59-73. The earlier reading hold at d010.md:47 protects the new scene. Evidence, reasoning, summary, theme, interaction and viewpoint each have a usable replacement task. No completed replacement is supplied. |

No same-question answer giveaway or key that excludes a defensible correct answer was found in these checks.

**Outside sources checked**

- [NOAA Fisheries, Building a Network of Restored Habitat in the Klamath River Watershed](https://www.fisheries.noaa.gov/feature-story/building-network-restored-habitat-klamath-river-watershed) confirms the dated forecast, fisheries caption and Fort Goff crossing evidence.
- [USGS, Klamath Dam Removal Studies](https://www.usgs.gov/centers/california-water-science-center/science/klamath-dam-removal-studies) confirms the flow passage and distinction between historical conditions and monitoring.
- [Yurok Tribe, 2023 Klamath Salmon Festival announcement](https://www.yuroktribe.org/post/there-will-be-no-salmon-at-the-59th-annual-klamath-salmon-festival) confirms the Tribe's fishing decisions and the restoration partnership with the Hoopa Valley Tribe.
- [Karuk Tribe, Watersheds Branch](https://www.karuk.us/departments/natural-resources-dnr/watersheds) confirms the fisheries and water-quality work.
- [California Department of Fish and Wildlife, 2023 recreational salmon closure](https://wildlife.ca.gov/News/Archive/recreational-ocean-in-river-salmon-fisheries-in-california-to-close-for-remainder-of-2023) supports the fictional setting's recreational closure.

The anticipated classroom errors are the plan's memory-based predictions. Timing judgments use the supplied rates and counted text, without a classroom trial. No outside factual finding rests on memory alone.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:11": {"courses/english-language-arts-grade-7/u01-4/d011.md": "eee04de57b3b7cc9"}, "day:english-language-arts-grade-7:12": {"courses/english-language-arts-grade-7/u01-4/d012.md": "8e804816be6d2868"}, "day:english-language-arts-grade-7:13": {"courses/english-language-arts-grade-7/u01-4/d013.md": "2430e1b0d3462c8e"}, "day:english-language-arts-grade-7:14": {"courses/english-language-arts-grade-7/u01-4/d014.md": "be5ac3590c17f281"}, "day:english-language-arts-grade-7:15": {"courses/english-language-arts-grade-7/u01-4/d015.md": "209d4c0f04b467a7"}, "day:english-language-arts-grade-7:16": {"courses/english-language-arts-grade-7/u01-4/d016.md": "7f286c3fafca79b8"}} -->
