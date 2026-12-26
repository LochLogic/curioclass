STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 68-72

I read days 68 through 72 in order, including each header, teacher page, home version and student page. The teaching days follow the printed people-skill sequence, and the Respond day provides a fresh assigned retry. The named `Show:` checks include teacher actions. Eight FIRM findings remain across the five days, including the day 71 mechanical failure and substantive faults that the engine reports do not detect.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d068.md:29-33 | FIRM | lost | The opening retrieves noticing and strengths and returns E67, but omits the familiar calm routine required by `frame.md:9` and `scope-and-sequence.md:11`. | Use the first few seconds of the existing folder return for the familiar hand pause and balloon breath. Retain the pocket contrast, both exchanges and independent retry. |
| d068.md:81-83 | SOFT | handoff | Tomorrow names the topic without identifying the exit evidence that selects the next small group. Day 69 does receive the slips and teach the contrast. | Replace the generic sentence with a concise direction to revisit praise that names no action or moment, using Kit's test on day 69. Keep the teacher prose within 300 words. |
| d069.md:29-33 | FIRM | lost | The second return session also omits the established calm opening. The tray retrieval alone does not supply it. | Begin the first minute with the stop-and-breathe motion as slips are returned, then show the tray. Preserve both exchanges and the private retry. |
| d069.md:49-53 | SOFT | engine | The four-minute heading includes two minutes for a poster that children may decline. A child who passes has only 120 seconds of specified solo work, 60 seconds below the nominal 180-second floor. This is within the five-percentage-point SOFT allowance. | Use three minutes for private offers, including a second useful solution or revision, and one minute for an optional poster entry, private picture or pass. |
| d070.md:14,39-47 | FIRM | lost | The four deferred trios never sort, propose a placement or answer a placement idea. Their `2 + 3 + 3 = 8 minutes` cover detail work and self-checking only. This loses the group application required by `days.csv:71` and the rehearsal on different cards required by `s07.md:44`. | Provide a separate unscored library sort for these 12 children. Use the first two minutes to inspect the practice covers, three minutes for three one-minute proposal-and-reply exchanges, then three for the private self-check. Keep the day 71 assessment cards unseen. |
| d070.md:45-57 | FIRM | timing | The solo block is full before either prompt is administered. Reconstruction takes 60 seconds, then two responses and feedback take `2 × (45 + 15) = 120 seconds`. Total is 180 seconds, leaving zero for the reveals and spoken prompts. Partner feedback also occupies 30 seconds of the solo allocation. | Use 60 seconds for individual replay, then two cycles of 15 seconds to reveal and read and 45 seconds for independent messages on mats. Immediately afterward allow 30 seconds of partner feedback, 60 seconds for E70 and 90 seconds for collection. Keep the two three-minute headings, revising their descriptions and the section plan together. |
| d071.md:87-111 | FIRM | mechanical | `FAIL courses/social-and-emotional-learning-grades-k-to-2/u07-2/d071.md: student page is 82 words a student reads (frame and questions); the cap is 60`. The adult prompt copy is inside the student page. Calling it an adult copy does not remove its 69 question words from the count. | Remove Side 2 from the student page. Set `path=spoken` for `s07-E4` through `s07-E7`. Keep all four references on the teacher page and revise lines 12 and 68 to use the adult's generated prompt list. This preserves the four assessed tasks and the blank response grid. |
| d071.md:12,41-51 | FIRM | content | The instructions allow attaching three indistinguishable blank spaces in place of drawing the job actions. The teacher marking later cannot recover which action each space represented. Watching every transient demonstration is not a workable fallback. Even the entire 90-second response window divided among 30 children gives three seconds each for all three actions, before recording or moving. | Require a retained drawing or individually chosen action symbol in each space. Have children secure their own arrangements. Privately record a figure sequence for children using that accommodation, with extra time where necessary. Preserve all three actions and workable ordering in the look-fors. |
| d071.md:12,33-37 | FIRM | one-adult | Only the first six trios receive the private self-check today. Among the four observation trios, three are waiting whenever one is answering. Nine children lack named independent work during each observation. Each deferred trio spends approximately four of the five minutes outside its own turn. | Assign these four trios the separate neutral detail-sketch task before and after their watched turn. Supply the familiar parade covers, or have children use their own prior detail sketches. Keep New bins covered until the teacher arrives. |
| d072.md:28-32 | FIRM | lost | The return and sort opening omits the established calm routine. The reference to calm practice under Tomorrow concerns day 73. | Include the familiar hand pause and balloon breath as the first private folders open. Retain the one-minute E69 return, one-minute E70 return and two-minute assessment sort. |
| d072.md:13,48-57 | SOFT | key | The script marks waiting live and checks relevance later from a route display. A child who responds by slowing the figure or signing the pace may leave no durable evidence of that valid response. The teacher key explicitly accepts pace or route. | Record a valid pace-only response live during the same wave as waiting. Check remaining route evidence from the displays. Preserve the option of longer private turns. |

Counts: 8 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 68 | 1 | 1 |
| 69 | 1 | 1 |
| 70 | 2 | 0 |
| 71 | 3 | 0 |
| 72 | 1 | 1 |

Data fixes for the lead:

- `items.csv:303-306`, rows `s07-E4`, `s07-E5`, `s07-E6`, `s07-E7`, change the empty `path` cells to `spoken`. Retain the existing stems, answers, codes, skills and look-fors.
- Make the corresponding ledger and source-note changes identified in the section report. If day 71 reuses Book parade, add `71` to `materials.csv:302` and `sources.csv:231`, and add the material and dependency to day 71's `days.csv` row and header. Reusing children's existing sketches avoids that additional dependency.

For the layer above: Correct `u07-2.md:33,88,103,125-126,146-147,166,180` and the item 5 piece instructions as detailed in the section report. The day 70 goal remains “groups listen and reply and then tell a teammate what they were good at.” The unit's item 5 requires “each action and a workable order.” Neither fix should reduce those expectations.

Checked / not checked:

- Both `dayshape.py` reports returned zero off-engine findings. The course report covered 54 written teaching days and 144 planned teaching days. Check and Respond were also read manually against their exceptions and requirements.
- The standard `lesson.py check` stopped because no writable temporary directory was available. The filtered rerun with print rendering disabled produced the day 71 FAIL above, zero other day failures in scope and two informational day 72 notes. `frame.py check` returned zero failures.
- Tested the proposed day 71 word-count correction in memory. The student count falls to eight words, the day checks return no findings, and all four original prompts remain in the generated adult home view. No file was changed.
- Day totals are 68 `5+3+1+5+3+3`, 69 `5+2+6+4+3`, 70 `4+2+8+3+3`, 71 `3+5+8+4` and 72 `4+3+5+5+3`. Each totals 20 minutes.
- Day 68's partner block fits three 90-second exchanges and 30 seconds to clear. Day 69's four exchanges consume all 360 seconds. Both five-minute returns fit `60+180+60` seconds with materials prepared.
- Day 70's six observations fit `6×70+60=480` seconds. Day 71's four fit `4×60+60=300` seconds. Each 60-second observation comprises `6+3×(6+8+4)` seconds. The four assessment panels fit `4×(20+90+10)=480` seconds.
- Day 72's two rehearsal rounds fit `2×(60+90)=300` seconds. Five waves of six at 20 seconds take 100 of the 120 response seconds. The final scan takes `30×4=120` seconds, leaving 60 seconds for clearing and the note. These calculations assume prepared folders, simultaneous displays and separate extended-access turns.
- Verified the home durations of 16, 16, 15, 20 and 15 minutes. Checked item references, material dependencies, private records, disclosure controls, observation routing, the optional poster, bilingual family note and exit handbacks. Day 73 is unwritten, so its pickup was checked against its planned row only.
- Original course materials support the cases. The anticipated errors are explicitly from memory. No external factual source was required. Rendered print fit, classroom performance and a separate blind key read were not checked.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:68": {"courses/social-and-emotional-learning-grades-k-to-2/u07-2/d068.md": "1a99f65bdb2c88c9"}, "day:social-and-emotional-learning-grades-k-to-2:69": {"courses/social-and-emotional-learning-grades-k-to-2/u07-2/d069.md": "8bf12f37593499ee"}, "day:social-and-emotional-learning-grades-k-to-2:70": {"courses/social-and-emotional-learning-grades-k-to-2/u07-2/d070.md": "5f565fe867c5151f"}, "day:social-and-emotional-learning-grades-k-to-2:71": {"courses/social-and-emotional-learning-grades-k-to-2/u07-2/d071.md": "62bb6cf9ef5396cb"}, "day:social-and-emotional-learning-grades-k-to-2:72": {"courses/social-and-emotional-learning-grades-k-to-2/u07-2/d072.md": "47c46ac427be7fd0"}} -->
