STATUS: FAIL
Line: days math-grade-5 146-149

I read days 146 through 149 in order, including teacher, home and student text, their assessment and practice rows, wrong answers, materials, handbacks and the earlier teaching needed for the checks. The explicit lessons have real retrieval and teacher responses to every student's guided attempt. The check and response days follow their distinct engines. Day 147 loses part of the required repair on its short path. The separate synthesis fault is already counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d147.md:94–98` | FIRM | handoff | `d146.md:98` and `handbacks.csv:171` promise five independent minutes for the tank-reading repair and area retry. The short path explicitly uses one of those five minutes solely to read the multiplication decision. That leaves one minute tracing the tank and three retrying the area graph, 1 + 3 = 4 minutes. The five-minute opening is already fully occupied by the transferred shadow practice. | Return the scored multiplication record privately before the short lesson, with one supervised minute to read its decision. Keep both opening area minutes for tracing the tank and transferred dimensions, followed by three minutes for the independent drawing, plot and comparison. Update the corresponding short-path instruction in the section plan. |
| `d148.md:31,43–49,109` | SOFT | content | The student page requires plotting to finish before the lower question opens. The teacher schedule gives a common reveal after 5½ plotting minutes, although students can still use the finishing window. The second prompt names one of the required points. The individual release condition should be explicit for a slower plotter. | Check that each graph is complete before releasing its lower prompt. If any graph is unfinished, keep the prompt silent and folded for that student, use the finishing or separate access time, and read it privately after completion. |
| `d149.md:14–16,70` | SOFT | other | The day header selects `exit: master`, while `days.csv:150` says `half`. The actual procedure is understandable because most students answer on half a notebook sheet and question 4 uses a separate grid. The two records nevertheless describe the print arrangement differently. | Retain the single displayed menu and question 4 grid. Synchronize the day-row exit field with the master arrangement or explicitly distinguish response-paper size from the generated exit format in the data convention. |

Counts: 1 FIRM, 2 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 146 | 0 | 0 |
| 147 | 1 | 0 |
| 148 | 0 | 1 |
| 149 | 0 | 1 |

Data fixes for the lead: In `days.csv:150`, reconcile the `exit` value `half` with the day header's `master` format. Preserve all thirteen item IDs, the private assignment and the separate Crossing grid. In the same row, change `Use unit evidence to reteach one identified gap = s10-M1` to `Use unit evidence to reteach one identified gap = none`. M1 supplies evidence for the multiplication group alone and does not ask students to perform the teacher's grouping action. Keep the thirteen fresh exit IDs attached to checking changed reasoning.

For the layer above: Resolve the day 147 short-period conflict described in the section report. The receiving work on day 149 currently occupies application minutes instead of the source map's named opening. No change to the mathematical goals or assessment coverage is warranted.

Checked / not checked:

- **Day 146.** Retrieval at lines 30–34, guided display and retry at 44–48, independent revision and graph work at 50–58, exit and handoff at 64–68 and 96–98. Full schedule 6 + 10 + 9 + 23 + 7 + 5 = 60. Short schedule 6 + 6 + 5 + 23 + 5 = 45. Fifteen concurrent pairs use 1 + 2 + 2 + 2 = 7 minutes. The day 145 return, triangle revision and separate multiplication decision are present.
- **Day 147.** Retrieval at lines 30–34, guided display and retry at 42–48, area work and independent P1 at 50–60, exit and handoff at 66–72 and 104–106. Full schedule 5 + 8 + 7 + 29 + 6 + 5 = 60. The independent block is 5 + 4 + 16 + 4 = 29. The short schedule totals 45, with the two issues identified above and in the section report.
- **Day 148.** Check-day exceptions to retrieval, guided display and exit apply. Full schedule 5 + 6 + 22 + 16 + 6 + 5 = 60. Short schedule 2 + 6 + 22 + 10 + 5 = 45. The ten cart minutes divide into ½ + ½ + 5½ + ½ + 2½ + ½ = 10. Original work, feedback, saved decisions and component scoring remain separate.
- **Day 149.** Retrieval and the teacher's scan at lines 32–36, private revision at 38–40, grouped repair at 42–54, independent application at 60–66 and individual exit at 68–76. Full schedule 5 + 8 + 10 + 6 + 21 + 10 = 60. Short schedule 5 + 8 + 10 + 12 + 10 = 45. The full missed-check route supplies 8 + 10 + 6 + 8 = 32 minutes. Separate supervised time is named on the short route.
- **One adult and marking.** The guided responses are simultaneous paper displays. The independent records avoid thirty sequential interviews. Thirty exits at 18 seconds take nine minutes. The stated after-class totals of 24, 99, 180 and 99 minutes reconcile with the component calculations. These are planning estimates, not observed marking times.
- **Reading and materials.** `lesson.words()` counts for the four student pages including their referenced questions were 143, 155, 82 and 199. I checked the additional sheets and assigned-question paths against the 350-word independent-reading limit. Day 149 directs each student to one practice route and one response question. No excess was established. The supplied grids accommodate the requested correct locations. No outdoor observation, sharp-tool activity, food handling or personal disclosure is required.
- **Mechanical checks.** Both verbose shape reports had no finding in scope. `frame.py check math-grade-5` returned zero failures. The full filtered lesson check stopped at its temporary-directory requirement. Direct read-only `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks returned no failures. Day 149 had informational notes about unwritten receiving pages. Print fit was not checked.
- **Later handoffs.** The records for days 150, 154 and 156 agree with the outgoing instructions. Their receiving lesson pages are unwritten, so execution on those pages remains unverified.

**Question-by-question teaching and answer exposure**

| Question | Teaching located | Where the answer was checked |
|---|---|---|
| E146 | `d146.md:38–48,54–58` teaches the two scales, point location and contextual reading. | Shadow readings, modeled dots, student frame, Tank grid and slip. The tank observations and lower-point selection are fresh. |
| P1a | `d143.md:35–43`, `d144.md:35–37` teach starts and repeated changes, including subtraction. | Day 147 practice, Pattern graph front and covered reverse. Neither completed list is supplied. |
| P1b | `d143.md:37–43`, `d145.md:36–38` teach correspondence and first-column order. | The front supplies rules only. The student must form the pairs. |
| P1c | `d135.md:35–45`, `d145.md:36–44,50–56` teach regular axes and plotting table rows. | The Pattern graph ruling is blank. The frame examples stay covered until completion. |
| P1d | `d144.md:35–37,47`, `d145.md:44,62` teach why a relationship persists. | The earlier transfer model totals 19. The new total and its explanation are absent from the front. The reverse is withheld. |
| F1, unscored | `d147.md:38–48,52–54` teaches dimension order and repeated opposite sides. | The frame story gives the target perimeter and dimensions. Students still interpret and calculate. The numerical front remains unchanged. |
| E147 | `d071.md:34,56–60`, `d141.md:37`, `d147.md:34,40–52` teach missing sides, square membership and dimension graphs. | The practice uses perimeter 28 and area 40. The blank Rectangle grid does not give the widths or the equal-coordinate conclusion. |
| C1a | `d135.md:35–45`, `d136.md:37–45`, `d137.md:35–49` teach perpendicular axes, common zero, ordered travel, boundary points and fractional steps. | Axes and points, student directions, returned P1 and cleared displays. The ruling has no marked answer. |
| C1b | `d135.md:31,39`, `d136.md:39,55`, `d137.md:47` teach parallel lines, guide crossings and distances from the opposite axes. | The two supplied line conditions require students to find their crossing and explain both distances. The answer is absent. |
| C2a | `d145.md:36–44,50–56`, `d146.md:38–58` teach graph construction and plotting contextual readings. | Cart readings, blank grid, covered lower prompt and finishing instructions. See the release clarification above. |
| C2b | `d146.md:42–48,54–58` teaches tracing both quantities and expressing their units. | Cart data are covered before interpretation, leaving the student's graph visible. The requested sentence is absent. |
| E149-1 | `d136.md:37–39`, `d149.md:46` teach coordinate order and travel. | The repair uses different coordinates. The menu gives no route. |
| E149-2 | `d135.md:35–45`, `d149.md:46` teach constructing axes with coincident zeros. | The repair uses movable edges. Students construct their own axes after supports are cleared. |
| E149-3 | `d135.md:35,45`, `d137.md:35–41`, `d149.md:46` teach equal intervals and fractional scale steps. | The new six-space scale has no printed internal readings. |
| E149-4 | `d135.md:39`, `d149.md:46,62` teach a single crossing rather than a cell. | The application uses `(10,6)`. The Crossing grid is unmarked at the requested new location. |
| E149-5 | `d136.md:37–45`, `d137.md:41`, `d149.md:46` teach zero travel on a boundary. | Repair uses a horizontal stop. The new vertical location requires inferring the first coordinate. |
| E149-6 | `d138.md:43`, `d141.md:35–43`, `d149.md:48,62` teach equal sides, right angles and counterexamples. | Both application claims differ from the exit claim. No completed rhombus sketch remains visible. |
| E149-7 | `d139.md:35–43`, `d149.md:48` teach inclusive trapezoid membership. | The repair uses a slanted figure. The square case requires applying the inclusion rule. |
| E149-8 | `d142.md:36–44`, `d149.md:48` teach inclusive side classification. | The repair uses equal strips. The fresh numerical side lengths require classification and justification. |
| E149-9 | `d143.md:37–43`, `d149.md:50` teach corresponding positions. | The menu has fresh lists. The middle pair is not supplied. |
| E149-10 | `d143.md:35`, `d144.md:37`, `d149.md:50` teach recording the start and applying a decreasing rule. | Repair uses an increasing rule. The new descending terms are absent. |
| E149-11 | `d144.md:43`, `d145.md:48`, `d149.md:50` teach comparing changes in the lead. | Repair and application use different starts and additions. The new growth and reason are absent. |
| E149-12 | `d146.md:42–48`, `d149.md:52,62` teach contextual quantities and units. | The repair uses shadow lengths. The printing interpretation is a new setting. |
| E149-13 | `d136.md:31,53`, `d145.md:32,50`, `d149.md:54,64` teach standard multiplication and the tens partial product. | The previous products and repair examples have different factors. The new product and tens-row value are absent. |

The saved H1Q work is supported by `d138.md:35–43`, `d139.md:35–43`, `d140.md:35–43` and `d141.md:35–43`. H1T is supported by `d142.md:36–44`. The section returns these original records for revision and judgment without another collection. I found no key that excludes a mathematically correct response and no established same-question answer disclosure. This was a contributor page read, not a blind unit key pass.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-5:146": {"courses/math-grade-5/u10-4/d146.md": "31585ad1ebd75d89"}, "day:math-grade-5:147": {"courses/math-grade-5/u10-4/d147.md": "da7e7dea81e0c8e9"}, "day:math-grade-5:148": {"courses/math-grade-5/u10-4/d148.md": "c99aa271f1812b3a"}, "day:math-grade-5:149": {"courses/math-grade-5/u10-4/d149.md": "abbaf93171a1c11a"}} -->
