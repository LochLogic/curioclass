STATUS: FAIL
Line: days civics-government-and-civic-life 55-57

I read days 55, 56 and 57 in order, including their home versions, shorter paths, student text, expanded item stems, keys and repairs. All three run the sources engine and meet its independent-work floor. The daily exits are supported and use fresh cases. Day 56 has one FIRM because its error C repair supplies the placement students need to demonstrate in the promised fresh try. Days 55 and 57 pass individually.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d056.md:47; items.csv:546 | FIRM | handoff | `s04.md:97` and `u04-2.md:71` require a contrast followed by a fresh explanation. `u04-2.md:55` specifically routes error C to placing campaign staff on a fresh diagram. P56-5 tells writers to start “from outside the branches.” The teacher then places the campaign outside and draws the path. The only subsequent independent direction asks which step could stop the proposal. A student who still thinks the party is a government branch can complete that direction without ever deciding where the party belongs. The later C retry is conditional on detecting an unresolved error. | Model the contrast on a different organizing action. Present the revised P56-5 below on a blank diagram. Each writer places the staff, explains the placement, draws the required legislative route and identifies a possible stopping point before the teacher reveals the route. Check placement separately for C and enactment for K. Keep the ten-minute slot and the existing separate retries. |
| d055.md:47; items.csv:542 | SOFT | content | P55-5 is the correct judicial appointment and removal repair, but its row identifies `MA.8.T3.5,parties`. `parts.csv:21-22` assigns judicial selection to `MA.8.T3.4,selection`. The task and key themselves correctly address H and I. | Change the item's code and part to `MA.8.T3.4,selection`. Retain day 55, section 4.2, the item ID, stem and answer. |
| d055.md:31,35 | SOFT | other | The branch-placement question and “What do parties do?” appear as free-text questions. `LESSON-DAY.md:54-57,291-294` requires rows for questions students answer. The existing P55-3 covers the invitation, and P55-8 is reserved for a later retry. | Make the first a teacher transition into the branch comparison and the second the shared inquiry heading. If the teacher expects separate student answers, give each its own practice row and key. Preserve P55-8 for the retry. |
| d057.md:53; items.csv:580 | SOFT | timing | The final practice prompt contains 32 prose words. Reading it in 15 seconds requires 128 words per minute, followed by six short decisions in 60 seconds and 45 seconds for comparison and filing. The labels can fit, but the margin for reading unfamiliar wording is small. | Use 20 seconds to read, 65 to label and 35 to compare and file. Keep the same two minutes and all six decisions. |

Counts: 1 FIRM, 3 SOFT.

| Day | Verdict | FIRM | SOFT |
|---|---|---:|---:|
| 55 | PASS | 0 | 2 |
| 56 | FAIL | 1 | 0 |
| 57 | PASS | 0 | 1 |

Data fixes for the lead:

- `items.csv`, `s04-P55-5` — Set `code=MA.8.T3.4` and `part=selection`. Preserve the judicial task and H/I repair.
- `items.csv`, `s04-P56-5` — Retain the ID. Set the stem to “Invented for practice. Campaign staff propose a federal statute. Where do the staff belong on the branch diagram, and why? Trace the bill to the President. Show one point where it could stop.”
- For that same row, set the answer to “Campaign staff advocate outside the three branches. Both houses must pass identical text before presenting the bill to the President. Either house could reject it.”
- Set `steps` to “Needed for has it: Place campaign staff outside the branches and explain their advocacy role. Trace identical passage in both houses and presentment. Identify one valid stopping point. Accept another accurate legislative stop.” Update the meeting sample accordingly and advance the item and day versions.
- `wrongs.csv` — Retain the existing K row for P56-5. Add a C row for that item with `shown=Campaign staff belong in the legislative branch.`, blank `compute` and `value`, `error=C`, and `note=Separate advocating for a bill from exercising legislative power.`

For the layer above: The folded day 56/57 calendar conflict and the day 56 sensitivity flag are reported once in the section report. No additional change to the unit's goals or assessment is needed.

Checked / not checked:

- **Mechanical checks.** `dayshape.py shape` gives the sources engine, a 13-minute independent floor and Together as the required Show part. Both verbose reports returned no finding for these days or their plan. `frame.py check` returned zero failures. The filtered `lesson.py check` emitted zero failures for all ten in-scope files. Its three notes concern kit number 21, present in each day header. The repository-wide process was still running after emitting these results. Print rendering was disabled to honor the read-only boundary.
- **Reading load.** Using `lesson.py`'s `words()` with expanded item stems, the student page, source sheet, exit card and exit question total 82 + 262 + 20 + 24 = 388 words on day 55, 95 + 231 + 21 + 22 = 369 on day 56, and 96 + 230 + 30 + 21 = 377 on day 57. These counts precede the stated read-aloud exclusions. The teacher-led repair prompts fit within the remaining allowance after those exclusions. The sections of source prose read independently stay within the section's 250-word limit.
- **Engine and timing.** Every day totals 5 + 10 + 25 + 5 + 5 = 50 minutes. Dropping Partners gives 45. Each home route totals 35 minutes. Each repair leaves 25 - 10 = 15 minutes for the core task. The day 57 final two minutes still leave 13 minutes of independent chart work. Everyone has named source work while the teacher coaches.
- **One adult.** The opening checks use 30 × 3 = 90 seconds. Day 55's two guided marks allow 60 × 3 = 180 seconds. Day 56 allows 30 × 5 = 150 seconds plus 30 seconds for movement. Day 57 allows 120 ÷ 30 = 4 seconds per mark. Each six-minute circulation allows 30 × 10 = 300 seconds plus 60 seconds for movement. Fifteen pairs work simultaneously. Each exit reserves 30 + 240 + 30 = 300 seconds. Marking is 30 × 20 = 600 seconds. The five-minute retries are separate appointments. These are paper estimates.
- **Day 55, X55.** `d052.md:39`, `sources-55.md:23,43-47` and `d055.md:35,43,53` teach caucuses, campaign organization, national nomination and legislative authority. Fundraising is a fresh application of campaign support. Checked the invitation, platforms, logs, Constitution summary, practice prompts, home wording and `exit-55.md:13`. The complete joint ruling is absent from the material students hold.
- **Day 56, X56.** `d056.md:35-43,51-55` and `sources-56.md:15-25` teach organized requests, media influence, public evidence and the decision maker's limit. Checked the fee model, playground materials, diary, checklist, home wording and `exit-56.md:13`. The library petition and newspaper require a fresh application. Neither actor's complete response is supplied.
- **Day 57, X57.** `d057.md:35-41,49-53` and `sources-57.md:19-31` teach meeting requirements, voluntary commitments, certification and limits on public authority. Checked the museum example, three-setting chart, forecast correction, home wording and `exit-57.md:13`. The club and newsroom case requires a new classification. The preceding forecast explanation teaches the general distinction without answering that club case.
- **Handoffs.** Checked day 54's return and H/I appointments against `d054.md:91-93`, its opener and `handbacks.csv:88`. Day 57 receives D through the observer count. Day 58 receives L/M through `d058.md:31,45` and `sources-58.md:37`. The C/K, D and L/M retry cases are separately identified in the section opener. The day 56 C repair defect is counted once above.
- **Safety and access.** No required personal political, disability, family, financial, voting or citizenship disclosure. Written alternatives, private feedback and neutral assistance are available. No physical hazard or factual picture conflict found. External factual checks are linked in the section report. No finding depends on recalled factual information alone.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:civics-government-and-civic-life:55": {"courses/civics-government-and-civic-life/u04-2/d055.md": "9db3c8a664ae2ab9"}, "day:civics-government-and-civic-life:56": {"courses/civics-government-and-civic-life/u04-2/d056.md": "683c8b1f66580208"}, "day:civics-government-and-civic-life:57": {"courses/civics-government-and-civic-life/u04-2/d057.md": "53b699ff4f7f0f60"}} -->
