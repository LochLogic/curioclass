STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 124-128

I read days 124 through 128 in full and in order, including their preparation, home versions, shortened routes and student pages. I traced the incoming work from day 123, the earlier teaching of the assessed skills and the transition to day 129. All five days have the intended overall structure and 20-minute totals. One FIRM remains because the loose-picture answer route can lose evidence before marking. The other findings concern tight timing or clarity. I found no scored question whose answer was supplied to the child.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d126.md:23,64-72; d128.md:21,72-76 | FIRM | lost | `u12-3.md:18` requires loose pictures with extras and blanks and requires each response to be secured. Line 37 explicitly accepts loose-picture retries. Day 126 collects folded slips for marking after day 127, and day 128 returns nonprivate retries after marking. The supplied loose shapes say to reset after each turn (`u12-1/shapes.md:7`). Neither day provides a way to retain a loose arrangement on collected paper. `materials.csv:550,570` provides adhesive sets only on day 127. The adult cannot inspect all the day 126 slips instead during the rotation. Eleven pairs × 45 seconds consume all 495 observation seconds. An answer made with the permitted pieces can therefore disappear before it is judged. | Extend day 127's attachment method to the two collected day 126 slips and the selected nonprivate day 128 retry. Supply two precut self-stick sets per child on 126 and one per applicable child on 128. Have children press the pieces into place as they answer, before covering or folding. Keep the screened plans and private interest responses with their children. Update both print lines, the response directions and the two materials rows together. |
| d124.md:49-53 | SOFT | timing | The 15-second transition combines the game question, an optional repair, the change to the shelf circle, two card meanings and a new question. The 90-second scan and 30-second correction use the remaining allotted time. | Carry through the section's proposed 60/30/30/90/30-second split. |
| d125.md:83-85 | SOFT | content | The home vote says to vote again if tied, but does not specify limiting the second ballot to the tied leaders, as `s12.md:114` requires. With two voters and three options, the omitted instruction matters. | Say “Vote again among the tied jobs. If they tie again, draw one of those jobs.” |
| d127.md:65 | SOFT | one-adult | The last two desk rounds allow 15 × 4 = 60 seconds in each 60-second response window. The page does not say whether moving between desks, lifting the flap and ticking the choice are included. The first two plan rounds likewise use 8 × 7 = 56 seconds apiece. A prepared route can work, but this is the tightest transfer in the lesson. | Prearrange the route and flaps. Specify four seconds per circled choice including movement and recording, for example three seconds to inspect and tick and one to shift. Keep the private follow-up for unclear responses. |
| d128.md:61-76 | SOFT | engine | The five-minute independent part gives one minute to spoken directions, two to drawing and two to an unspecified self-check. The next part asks for a different self-check. Without distinguishing the two, a teacher could spend four minutes on self-ratings and leave only two minutes of substantive solo work. | Use the first self-check for inspecting and completing the actual retry independently. Reserve the square and circle ratings on My next try for the closing part. |

Counts: 1 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 124 | 0 | 1 |
| 125 | 0 | 1 |
| 126 | 1 | 0 |
| 127 | 0 | 1 |
| 128 | 0 | 1 |

The evidence-retention fault also affects day 128 and is counted once at its first occurrence on day 126.

Data fixes for the lead:

- `materials.csv:550`, `Loose shapes for stories`, `note` field. Retain the existing neutral-shape directions. Replace the reset and exception instructions with “Reset rehearsal pieces after each turn. Keep private displays intact until inspection. On day 126 attach pieces to both collected slips, on day 127 attach them to panels 2 and 4 through 8, and on day 128 attach them to collected retry slips. Use the separate self-stick sets from Try and help desk supplies.”
- `materials.csv:570`, `Try and help desk supplies`, `note` field. Replace the day-127-only self-stick provision with “Supply precut self-stick neutral shapes with blanks and extras. Give two sets per child on day 126, six on day 127 and one per child answering a collected retry on day 128. Press each choice directly onto its paper as it is made. Private plans and interest panels stay with the child.”
- No change to goals, item IDs, keys, error letters or handback destinations.

For the layer above: none.

Checked / not checked:

- `dayshape.py shape` confirmed the 20-minute people-skill engine, three-minute teaching-day independent floor, Together check, and four-minute Respond independent floor. Both verbose reports returned no finding for this section.
- The filtered full `lesson.py check` stopped with `FileNotFoundError` because no temporary directory was usable. The read-only course-range check with browser printing disabled returned zero failures. Its two notes concerned the separate Respond grouping and the weekly 315-second observation reference. Both are accounted for in the plan and opener. The fallback frame check returned zero failures.
- Checked every referenced item against its day. The material and safety headers match the five `days.csv` rows. Every listed dependency is present. The embedded assessment pictures match their corresponding view pieces.
- Checked the spoken reading route and access provisions. The nonprinting check counted 34, 31, 50, 10 and 19 student-page words respectively. The teacher reads or signs the prompts and picture labels. The supplemental material requires no additional independent reading.
- Checked teaching, candidate answer exposure and evidence for each scored question below. References to earlier days are to their classroom teaching lines.

| Question | Where taught | Where the answer was checked for exposure |
|---|---|---|
| E124, `s12-X124` | d124:41,45,57,67 | d124:69-73, student page, `votes.md`, `viewx124.md`. The song distribution is new and unmarked. |
| E125, `s12-X125` | d124:47-59; d125:51-55 | d125:67-71, `desk.md`, `shelf.md`, `viewx125.md`. The helper's preference and mixed sets establish the situation. The two gains must be supplied. |
| O1, `s12-EO1` | d124:49-63; d125:51-55 | d126:48-52,113-115, `vieweo1.md`. The basket and empty circle supply no completed people map. |
| O2, `s12-EO2` | d124:53-59; d125:51-55 | d126:48-52,119-123, `vieweo2.md`. Sol's interest is given. The job and linked benefits remain open. |
| O3, `s12-EO3`, both cohorts | d118:45-49; d119:39-41; d120:49-55 | d126:46,64-72; d127:36,48-50; `vieweo3.md`. The four different object problems are revealed privately. No solution is shown. |
| E1, `s12-E1` | d118:45-49; d120:49-55 | d127:56,117-119, `viewe1.md`. The sign has no pictured repair. |
| E2, `s12-E2` | d118:51; d119:55-65; d120:39 | d127:57,133-135, `viewe2.md`. The attempts and demonstrated tip are evidence to interpret. The causal explanation remains open. |
| E3, `s12-E3` | d118:53; d120:61-63 | d127:58,123-127, `viewe3.md`. The four entries are read aloud in order, with no marked selection. |
| E4, `s12-E4` | d121:43,55; d123:39-41 | d127:59,137-139, `viewe4.md`. The tables show 2, 1 and 0. The teacher does not identify the failed location. |
| E5, `s12-E5` | d121:45-57; d123:47-55 | d127:60,141-143, `viewe5.md`. The fictional household and doorway supply no decision or benefit. |
| E6, `s12-E6` | d124:45,57,67; d125:37-51 | d127:61,145-147, `viewe6.md`. Gift counts are unnumbered. Children must select the gift and evidence. |
| E7, `s12-E7` | d124:53-59; d125:51-55 | d127:62,149-151, `viewe7.md`. A preference and audience are supplied, with blank job and reason spaces. |
| E8, `s12-E8` | d124:49-63; d125:51-55 | d127:63,153-155, `viewe8.md`. The pictured hooks and empty circle supply no outside user. |
| R128a, `s12-X128a` | d118:45-49; d128:44-46,57 | d128:63, `fair.md`, `viewx128a.md`. No costume repair is modeled. |
| R128b, `s12-X128b` | d119:55-65; d120:39; d128:47 | d128:64, `fair.md`, `viewx128b.md`. The slower rhythm is supplied as the tip. Its practice record remains open. |
| R128c, `s12-X128c` | d118:53; d120:63; d128:47,57 | d128:65, `fair.md`, `viewx128c.md`. The shell is the existing entry. The addition and purpose are new. |
| R128d, `s12-X128d` | d121:43; d123:41; d128:48 | d128:66, `fair.md`, `viewx128d.md`. The floor-check decision is not marked. |
| R128e, `s12-X128e` | d121:45-51; d123:55; d128:48,57 | d128:67, `fair.md`, `viewx128e.md`. The tracks are separate. No successful joining plan is shown. |
| R128f, `s12-X128f` | d124:45-57; d125:37-51; d128:49 | d128:68, `fair.md`, `viewx128f.md`. The new tally has 8, 10 and 9 marks, without a selected winner. |
| R128g, `s12-X128g` | d124:53-59; d125:51; d128:49,57 | d128:69, `fair.md`, `viewx128g.md`. The garden guide's role is supplied. Children explain both gains. |
| R128h, `s12-X128h` | d124:49-63; d125:51-55; d128:44-49 | d128:70, `fair.md`, `viewx128h.md`. The mat is shown without a completed list of affected people. |

**Timing and handoffs**

| Day | Arithmetic and disposition |
|---|---|
| 124 | 5 + 4 + 4 + 2 + 3 + 2 = 20 minutes. The drawing return and game retrieval share 2 + 3 minutes. The card scan is 30 × 3 = 90 seconds. The required partner block is 15 + 75 + 15 + 75 + 60 = 240 seconds. The exit uses 20 + 60 + 40 = 120 seconds. E123 arrives, including the omitted-122 substitution. E124 goes to day 125. |
| 125 | 5 + 2 + 3 + 2 + 5 + 3 = 20. Six tables × 30 seconds = 180 seconds within the return. Together uses 10 + 90 + 20 = 120 seconds. The no-tie vote uses 60 + 30 + 60 + 150 = 300 seconds. The tie branch replaces the final 150 with 45 + 30 + 60 + 15. The winning job is staged for 126. E125 is held for 128. |
| 126 | 2 + 2 + 2 + 4 + 9 + 1 = 20. The opening uses 15 + 90 + 15 seconds. Together uses 15 + 45 + 15 + 45. Service uses 120 seconds of rehearsal plus 30 + 75 + 15 + 75 + 45 = 240 seconds of actual work. The observed slot is 7 + 22 + 6 + 6 + 4 = 45 seconds. Eleven slots plus 45 seconds to finish use 540 seconds. The remaining four pairs transfer to 127. |
| 127 | 2 + 2 + 3 + 12 + 1 = 20. Four observations × 45 = 180 seconds. Others have named silent work throughout. Eight panels × (20 + 60 + 10) = 720 seconds. Plan inspections use 56, 56, 49 and 49 seconds. Interest choices use 60 seconds twice. Marking is 30 × 2 = 60 minutes over two evenings. All eight panels, both helping slips and O3 ticks transfer to 128. |
| 128 | 4 + 3 + 2 + 3 + 5 + 3 = 20. Returns occupy 120 + 120 seconds. Two repair exchanges use 4 × 40 + 20 = 180 seconds. Fifteen private inspections use 15 × 7 + 15 = 120 seconds, with the remaining inspections scheduled separately. Marking 30 collected responses at 20 seconds takes ten minutes. Individual feedback can require another 30 minutes outside the lesson, plus second-miss practice as specified. Day 129:37 receives the carry-out cue. |

- Each optional cut removes two minutes and leaves the required exit or assessment, return and observation allocations in place. The five home routes total 15, 15, 18, 20 and 16 minutes.
- Verified the bilingual note, private plans, optional participation, indoor jobs, supervision through cleanup and absence provisions. All 15 pairs can receive two batches. The crayon route requires 15 × 2 × 6 = 180 crayons, matching `materials.csv:576`.
- The anticipated errors are identified as from memory in the register. The timing judgments are calculations from the written schedules, without classroom trial evidence.
- Printed page fit and actual handling of the physical materials remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:124": {"courses/social-and-emotional-learning-grades-k-to-2/u12-3/d124.md": "57db64f4715bd595"}, "day:social-and-emotional-learning-grades-k-to-2:125": {"courses/social-and-emotional-learning-grades-k-to-2/u12-3/d125.md": "d07c4daef6500254"}, "day:social-and-emotional-learning-grades-k-to-2:126": {"courses/social-and-emotional-learning-grades-k-to-2/u12-3/d126.md": "60432bbaafa6d75a"}, "day:social-and-emotional-learning-grades-k-to-2:127": {"courses/social-and-emotional-learning-grades-k-to-2/u12-3/d127.md": "acc9937912e57038"}, "day:social-and-emotional-learning-grades-k-to-2:128": {"courses/social-and-emotional-learning-grades-k-to-2/u12-3/d128.md": "25c463ec0ec83058"}} -->
