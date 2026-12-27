STATUS: FAIL  
Line: days science-grade-8 151-156

I read days 151 through 156 in full and in sequence, including their student and home pages, expanded item wording, referenced evidence and receiving handoffs. The six days follow the investigation run, including the explicit explanation day. Every day has a visible prediction or shared response with a teacher action and an individual exit. Two additional FIRM findings remain on days 154 and 155. Section-originating faults are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d154.md:14-15,60,74` | FIRM | lost | The teacher must score the revised P2 using the teacher key, but neither the teacher nor student page names `[[s06-P2]]`. The generated day key consists of the referenced rows under `scripts/lesson.py:2632-2641,2665-2702`. Consequently the day 154 key lacks the numerical answers, graphs and complete scoring criteria for its required six-point product. `LESSON-DAY.md:313-314` requires a teachable standalone page. | Name `[[s06-P2]]` in the teacher's revision or marking paragraph so its complete key prints. Explicitly keep that key private. Direct students to date the original and write the revision on its back, matching `root.md:43`. |
| `d155.md:35`, `items.csv:1064` | FIRM | engine | The retrieval gives away its own answer. The teacher defines inherited as passed on from parents, then the stem identifies an “inherited curl” and asks which feature was passed on. Students can copy the named feature without retrieving the distinction. This is the same-question exception in `AGENTS.md:110-115` and defeats the intended retrieval in `ENGINES.md:52`. | Give the evidence before the definition. For example, “A plant and its young grew leaves with curled edges. A stone tore one leaf yesterday. Which feature could have come from the parent? Give one reason.” Check responses before restoring the definition. Accept the curl as a possible inherited feature because it recurs in the young. Update the plan's corresponding warm-up wording. |
| `d151.md:66,92` | SOFT | timing | The fixed “After 45 minutes” cue ceases to fit when Share is dropped. The preceding short-path parts total 7 + 8 + 13 + 12 = 40 minutes. Waiting until minute 45 would consume the entire remaining exit interval in a 45-minute lesson. | Start the final five-minute sequence immediately after the preceding part. Explicitly give minutes 40 to 45 on the short path and 45 to 50 normally. |
| `d153.md:54-58` | SOFT | engine | Five of the 18 nominal independent minutes include reopening materials, a teacher definition, two sketches and a read-aloud. The first 13-minute comparison protects the explicit floor for the class generally, but the students receiving five minutes of coaching have little margin for a genuinely independent second task. | Prepare the alternative forks on the board under a cover. Limit the reopening and caption to one minute and specify four uninterrupted minutes for individual marking. |
| `d154.md:14-15` | SOFT | other | Generation runs, Changed conditions and the Question board are listed per student, whereas `materials.csv:305,308,322` assigns them to the room. The day actually displays them. | Move these three records to the per-class list. Name the saved individual notebook plots separately. |
| `d155.md:13-14` | SOFT | other | The Question board is again listed per student despite its class-bin record. | Put the Question board in the per-class list. Retain the individual Penguin model and private evidence sheets. |
| `d156.md:14-15,26,64` | SOFT | other | The day calls for the Four species sheet above a detachable half slip. The build produces a separate blank piece and two half slips per exit page under `scripts/lesson.py:2707-2710,3672-3677`. The teacher receives no master-assembly instruction, and the Question board is again listed per student. | Specify how to combine the two print masters before copying, with a center separation line and matching student numbers. Move the Question board to the class list. Verify the combined print at actual size. |

Counts: 2 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 1 |
| 152 | 0 | 0 |
| 153 | 0 | 1 |
| 154 | 1 | 1 |
| 155 | 1 | 1 |
| 156 | 0 | 1 |

**Data fixes for the lead**

- `items.csv`, `s06-P155-1`, replace the stem as specified above. Change `answer`, `steps` and the meeting sample to “The curl could be inherited because the parent and its young developed it. The tear happened later.” Keep the existing error E contrast. Update the matching explanatory note in `wrongs.csv:1472` and advance the item version.
- No change to P2's numbers, score or assessment ownership. Its existing row needs to be referenced on day 154.

**For the layer above**

The day 155 warm-up correction requires matching wording in `u06-5.md:187`. The section report records the other shared corrections and the unresolved unit marking allocation.

**Checked / not checked**

- The full lesson check stopped at the sandbox's temporary-directory restriction. The scoped non-print lesson check returned zero failures. Both verbose shape reports produced no findings in scope. The frame check returned zero failures.
- Checked all six day blocks against the plan, including phase, role order, minutes, `Show:`, teacher action, solo work, small-group work and Tomorrow. Checked the incoming day 150 promise and the receiving pages for days 157 and 158.
- Checked the following timing arithmetic. Numbers in the parts column follow the printed order.

| Day | Parts in minutes | Full | After first cut | At home | Nominal On your own |
|---|---|---:|---:|---:|---:|
| 151 | 7 + 8 + 13 + 12 + 5 + 5 | 50 | 45 | 35 | 12 |
| 152 | 7 + 8 + 13 + 13 + 5 + 4 | 50 | 45 | 35 | 13 |
| 153 | 7 + 8 + 7 + 18 + 6 + 4 | 50 | 44 | 38 | 18 |
| 154 | 7 + 8 + 10 + 16 + 5 + 4 | 50 | 45 | 35 | 16 |
| 155 | 7 + 8 + 16 + 10 + 5 + 4 | 50 | 45 | 35 | 10 |
| 156 | 7 + 6 + 10 + 18 + 5 + 4 | 50 | 45 | 37 | 18 |

- The run schedules 87 of 300 minutes for individual work, or 29%. Even excluding the entire five-minute penguin reopening on day 153 leaves 82 minutes against the 60-minute run floor. The explicit day's 15 minutes of Teach and Together fit its range.
- Thirty simultaneous written responses permit a walk-and-scan. At an illustrative three seconds per response, one scan takes 90 seconds and two take three minutes. The planned three one-minute Share reports leave two minutes for writing and transitions. The day 154 group overrun is counted in the section report.
- Checked handbacks against `handbacks.csv:369-375,384-387,389-392`. Day 157 gives the original P1 its 15-minute revision and the retained P2 its four-minute link. Day 158 gives the held X156 cue one minute and includes the G/H repair.
- Used `lesson.words()` on expanded student pages and referenced sheets. Student pages alone contain 109, 112, 113, 114, 123 and 111 words. Including every word of every referenced sheet before excluding read-aloud and previously completed material gives 284, 174, 412, 515, 451 and 257 respectively, before tickets. The larger totals include material students only inspect or retrieve. The pages do not establish that students independently reread all of it. I found no defensible mandatory-reading overrun, but the exact longest independent path remains unverified.
- Checked paper handling, evidence privacy, nonhuman examples, verbal alternatives, absence provisions and the supplied-data fallback. No additional safety FIRM found.

**Individual check audit**

| Check | Where the required reasoning was taught | Where I looked for its answer |
|---|---|---|
| X151 | `d146.md:51-59`, `d149.md:34-48`, `d151.md:42-58` teach inherited differences, unequal reproductive contributions and shares using current totals. | Checked the colony record, returned pond slip, practice stems and teacher talk. The bark case and its shares are withheld. The fractions reduce to 1/3 and 5/8. |
| X152 | `d151.md:56-66`, `d152.md:41-57` connect repeated selection with dated samples and missing evidence. | Checked the crawler sheet, discussion, dotted paths and practice answers. The seed-coat case is new. The missing initial proportion is reported above. |
| X153 | `d152.md:49-57`, `d153.md:38-54` distinguish observed reproduction from assumptions and changing conditions between samples. | Checked the colony and crawler records, scale strips, penguin evidence and teacher examples. The alternating eye-size case is withheld. |
| X154 | `d140.md:44`, `d146.md:51-59`, `d153.md:56-58`, `d154.md:46-58` teach separate structural histories, selection and uncertainty about descent. | Checked the food trials, penguin grid, Ancient edges, competing forks and returned numerical work. The claw-brace mismatch and reproductive evidence are new. |
| X155 | `d140.md:44,109`, `d155.md:45-57` connect shared structural arrangements and corresponding developmental landmarks with possible ancestry. | Checked the penguin records, teaching embryos, adult outlines, supports and spoken tracing cues. The shoulder loop and newly exposed spur are withheld. |
| X156 | `d155.md:51-57`, `d156.md:36-52` teach matched stages, shared and differing features and limits on ancestral claims. | Checked the teaching views, returned slip, three-species draft, four-species drawings and spoken directions. The drawings contain the evidence students must interpret. Neither grouping is marked as correct. |
| P2 revision | `d148.md:39-61`, `d149.md:42-56`, `d150.md:40-58` teach expected counts, shares, comparative graphs, survival and inheritance. | Checked the original Root record, private feedback directions, food trials and revision instructions. The original provides the data and blank grids. The missing day 154 key is reported above. |
| P1 draft | `d140.md:44,109`, `d155.md:51-57`, `d156.md:42-52` teach structural evidence, developmental comparison and limits. | Checked `phase.md`, all practice prompts, teacher talk, `three.md` and its expanded P1 stem. The assessment requires interpreting early curvature and tails, later limb and fin differences, and the adult contrast. No conclusion is supplied. |

- The source checks and their limitations are recorded in the section report. I did not perform a separate blind key read, a rendered print inspection or a classroom trial. The scan rates are estimates, not measured results.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:science-grade-8:151": {"courses/science-grade-8/u06-5/d151.md": "34c0aaa1e24f4d59"}, "day:science-grade-8:152": {"courses/science-grade-8/u06-5/d152.md": "3b495db039c2ee1c"}, "day:science-grade-8:153": {"courses/science-grade-8/u06-5/d153.md": "f761eec063a0330c"}, "day:science-grade-8:154": {"courses/science-grade-8/u06-5/d154.md": "42d007044170179c"}, "day:science-grade-8:155": {"courses/science-grade-8/u06-5/d155.md": "5f165af57a41f276"}, "day:science-grade-8:156": {"courses/science-grade-8/u06-5/d156.md": "4f30dc97c13cd00e"}} -->
