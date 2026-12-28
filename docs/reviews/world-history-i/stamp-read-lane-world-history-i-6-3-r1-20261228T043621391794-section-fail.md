STATUS: FAIL
Line: section world-history-i 6.3

## Reader: clock (its own verdict: fail)

I read the section plan, all eight supporting pieces, the unit plan and the relevant course rules and ledger rows. The four regular schedules each total 50 minutes. The shorter route, opening checks, allocation of the day 83 repairs and work for students outside the guided group need changes before the final read. Timing estimates below assume one adult and 30 students.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-3.md:61,70-75,88-93,106-111 | FIRM | timing | The 45-minute route in scope-and-sequence.md:189 cannot run as written. Dropping Partners leaves day 83 at 49 minutes, day 84 at 48 and day 85 at 48. The overruns are four, three and three minutes respectively. Day 86 reaches 45. | Give explicit 45-minute schedules. For days 83, 84 and 85 use Warm-up/Teach/Together/On your own/Exit totals of 7/7/7/18/6, 7/6/8/18/6 and 7/7/7/18/6. On 83 keep four minutes for percent retrieval and use three for one combined route comparison and the definitions. On 84 combine the two date demonstrations into one four-minute timeline and spend two minutes on recurrence and coverage. On 85 use four minutes for labor and unrest and three for religious responses and persecution. Preserve the readings in Together. Put these cuts on the three day pages too. |
| u06-3.md:70,88 | FIRM | timing | The opening checks cost more than their two minutes. On 83, checking two marked intervals per student individually costs 30 × 2 × 3 = 180 seconds before the strip work and symbol identification. On 84, reading 30 written questions for access costs at least 30 × 5 = 150 seconds before anyone writes. Both openings already reserve the remaining 300 seconds for repair. | On 83 have students align the two marked strips themselves and show one matching endpoint for the teacher to scan. On 84 have each writer underline the access word in the question and show that one mark. Allow 30 seconds to prepare and 90 seconds for 30 glances, with the teacher reviewing the remaining writing during independent work. State the moves on both day pages. |
| u06-3.md:44,48-49,70,73 | FIRM | timing | The second day 83 repair slot is already fully allocated. Handbacks.csv:214-215 requires 120 seconds on the military rule and 180 on a new petition and grant. That is all 300 seconds. The section instead assigns the five minutes to the reach of evidence, and d083.md:47 gives a report-to-population exercise. There are zero spare seconds for an additional exercise. | Use the recorded 2+3 split in both openings and guided work. In the guided five, use the military rule to test coverage for two minutes, then read a new petition notice and a separate grant for three. Print both short notices on the teacher page. Move the population comparison into the existing thirteen-minute mapping task. |
| u06-3.md:73,109,127 | FIRM | one-adult | On the small-group branch, the other students have five minutes with too little assigned work. On 83 the network gives a first-wave interval and one specifically dated local report. On 85 the historical accounts give two explicitly dated events. On 86 the day page adds one date to the two causes. Even allowing a minute per date or selection gives 120, 120 and 180 seconds respectively, leaving 180, 180 and 120 seconds without a next task. The same gaps remain on the short route. | Give the other students a timed sequence on their existing paper. On 83 use two minutes to mark dates and places and three to explain which connection is inferred and what evidence is missing. On 85 use two minutes to locate the dated events and three to compare the evidence for a restriction and actual flight. On 86 use two minutes to select causes and three to cite a supporting report for each and identify a missing link. Keep all thirteen minutes of independent construction afterward. |
| u06-3.md:61 | SOFT | timing | Nine minutes of preparation is tight. The day pages allow three minutes to match 30 returns, conceal 30 new slips, assemble the relevant sheets and place folders by row. That permits six seconds per student for all those operations combined. | Keep folders and returns in identical number order, batch-cut and number the new slips during the copying allowance, and specify that folders go into row stacks before class. Allow additional preparation if the folders arrive unsorted. |

Counts: 4 FIRM, 1 SOFT.

Data fixes for the lead: Keep handbacks.csv:212-215 unchanged. The section and day need to use those existing allocations. In materials.csv, change the `used_days` of `Unit 6 panel-82` to `82 83`, `Unit 6 panel-83` to `83 84` and `Unit 6 panel-84` to `84 85`. Add the return and repair use to each note.

For the layer above: In s06.md:52 replace “the next day's warm-up and first five teaching minutes” with “the next day's warm-up and first five minutes of guided work during On your own.” UNIT-PLAN.md:111-113 and LESSON-DAY.md:156-158 expressly protect the next social studies worked example. The actual course has two five-minute repair slots.

For the layers below: Carry the four section findings into the affected days. The days report identifies additional problems with the no-copy route, work during scans, the day 85 correction window and day 86 timing.

Checked / not checked:
- Checked all regular and 45-minute schedules, both repair branches, paper availability, the 153-day alternative and the one-learner routes. The 153-day alternative removes none of these four days. No once-a-week route is specified.
- Confirmed the 50-minute block and thirteen-minute independent floor with `dayshape.py shape`.
- Reviewed safety and handling of sensitive material. No additional safety finding.
- This was the assigned clock-and-hands read. Mechanical gates, historical source verification, question quality and independent key solving were left to the other readers. No outside factual claims or memory-based evidence were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all eight pieces, the unit plan, the relevant course rules and data rows, and days 83 to 86. The section needs another round before final read. The principal problems are missing dated evidence on E83, an unsupported inference about the Cairo register, and a practice sheet that supplies the answer it asks students to identify.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `panel-83.md:10-22`, `u06-3.md:26,57` | FIRM | content | The plan requires dated reports and links consistent with their dates. The panel expressly gives only the regional interval. No student can distinguish chronologically plausible connections using the four ports' reports. `items.csv:616` nevertheless requires plausible dated links. | Add independently attributed outbreak dates or defensible date ranges beside the four ports. Retain blank connections. Ask students to draw links consistent with those dates and accept alternative networks that fit. Record the additional source below. |
| `panel-83.md:22`, `u06-3.md:26` | FIRM | content | The panel credits its range of European estimates to World History and Sorensen. [World History, section 16.3](https://openstax.org/books/world-history-volume-1/pages/16-3-the-black-death-from-east-to-west) gives roughly 30 percent and [Sorensen, p. 8](https://www.uh.edu/honors/resources-for-teachers/houston-teachers-institute/other-resources/pdfs/2005/the-medieval-world-life-thought-action/sorensen.05.medieval.pdf) gives about one third. Neither cited passage establishes the higher estimates. The plan's “at least one death per three residents” also makes an approximate estimate a strict lower bound. | Credit `U6-crisis` alongside the other sources for the higher estimates. Use “about one third, with some estimates higher” in the plan and accept equivalent approximate wording. |
| `u06-3.md:30`, `panel-84.md:12`, `items.csv:617` | FIRM | key | The plan and key assert that the 196 deaths include deaths from other causes. The [published register table, p. 145](https://knowledge.uchicago.edu/record/757/files/MamlukStudiesReview_XIX_2016.pdf#page=150) establishes all-cause registration and the day's total. It supplies no cause breakdown for that day. The key goes beyond the evidence students receive. | Replace “includes other causes” with “covers deaths from all causes, so the number attributable to plague cannot be recovered from this entry.” Keep the date, 196, interval and denominator requirements. Accept a student who says the entry cannot establish how many died of plague. |
| `responses.md:14`, `u06-3.md:108`, `items.csv:669` | FIRM | key | P85-2 asks who chose violence. The sheet finishes with “The attackers chose violence.” This supplies the entire required judgment in the same words. The teacher's preceding explanation and home question repeat it. This breaks kit lessons 1 and 29. | Keep the explicit statement that the accusations were false and Jewish people were innocent. Remove the concluding answer sentence. Ask students to select an action from each account and explain how the evidence distinguishes a human decision from infection. Require the action and explanation in P85-2. |
| `network.md:23-25`, `u06-3.md:73` | SOFT | content | The practice reading already summarizes the European estimate and the absence of comparable totals for both other regions. The independent market inference remains genuine, but the regional comparison requires little interpretation. | Present the regional observations separately and ask students to explain why a report of severe losses does or does not establish a population share. Keep the market inference. |

Counts: 4 FIRM, 1 SOFT

Data fixes for the lead:

- `sources.csv` add `U6-ports`, reference, Wael M. Lotfy, *Plague in Egypt: Disease biology, history and contemporary analysis: A minireview*, [historical discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4506964/), `paraphrase only`, day `83`, use `exit`, status `checked: 2026-12-27`. Record Alexandria in 1347 and the eastern coastal spread including Acre. Use an approximate interval for disputed arrival dates. Pair with `U6-pla` for Caffa and Messina.
- `sources.csv:478` retain `U6-crisis` and credit it explicitly on the European estimate.
- `items.csv:616` amend `s06-X83` stem to require links consistent with the dated reports and synchronize its answer and samples with the revised panel.
- `items.csv:617` amend `s06-X84` answer and passing sample to distinguish all-cause registration from a known cause breakdown.
- `items.csv:669` amend `s06-P85-2` stem, answer, steps and passing sample to require the evidence-based distinction above.

For the layer above: none. The unit plan permits approximate estimates, requires dated route evidence and calls for a distinction between reported deaths and mortality rates.

For the layers below: Days 84 to 86 have additional question and key faults listed in the days report. Apply the section corrections to the corresponding student, teacher and home versions. The counts below exclude these shared findings.

Checked / not checked:

- Checked report dates, ports, map symbols, spatial relationships, source captions, supplied evidence, required judgments and all four exit cases.
- Checked [Central Asian genetic evidence](https://www.mpg.de/18778852/origins-of-the-black-death-identified), [higher European estimates](https://pressbooks.palomar.edu/europeaconcisehistory/chapter/the-crises-of-the-middle-ages/), [Ibn Battuta's journey](https://orias.berkeley.edu/resources-teachers/travels-ibn-battuta/journey/return-home-1346-1349) and [Caffa chronology](https://wwwnc.cdc.gov/eid/article/8/9/01-0536_article).
- Checked [Broadberry and colleagues, p. 9](https://warwick.ac.uk/fac/soc/economics/seminars/seminars/conferences/venice3/programme/english_medieval_population.pdf#page=9) for 1369, 1375 and the 1377 comparison. The registered standalone Cairo PDF did not open. The published journal volume confirmed 1416, the 1419 register and the day-47 figure.
- Checked [Milone on wages, taxes and revolt](https://cas.loyno.edu/sites/chn.loyno.edu/files/The%20English%20Peasant%27s%20Revolt%20of%201381.pdf) and the [Jewish community account](https://www.jewishhistory.org/the-black-death/) for the attacks in Erfurt. The latter was used only for persecution.
- No historical finding rests on memory. The other readers own mechanical checks, timing and handoffs.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the full section plan, all eight pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining sections' handoffs. The four-day sequence preserves the major learning goals and reserves the assessment evidence. The repair schedule, dated exit evidence and shorter calendar need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-3.md:44-49,70-73 | FIRM | handoff | `u06-2.md:102`, `d082.md:89` and `handbacks.csv:212-215` promise two minutes for C and three for J twice on day 83. The receiving plan gives a general opening repair and a second five minutes on evidence coverage. It loses the military inheritance retry and the new petition versus grant retry. | Specify two minutes bounding the household rule and three distinguishing requester from signer in Warm-up. In the guided five, give two minutes to the military birth rule and three to a fresh permission to petition versus an actual grant. Carry these instructions into d083. |
| u06-3.md:44-53,88-91,124-127 | FIRM | handoff | The plan promises a second five-minute repair and lists distinct moves for E and G, then F and H. Day 84's second slot addresses coverage only. Day 86's second slot addresses a conditional link only. A student still treating a route as proof or blaming victims has no distinct retry. The corresponding outgoing handback rows also omit all lettered repair minutes. | On day 84 split each repair block into three minutes for E and two for G. Retry G on a different link, distinguishing position from evidence of movement. On day 86 give three minutes to F and two to H in each block. Retry H by distinguishing a fresh infection observation from an official decision to harm people. Preserve immediate correction. Record the routes below. |
| u06-3.md:26-28,159; panel-83.md:10-22 | FIRM | lost | The plan promises dated reports against which students can test possible routes. The panel explicitly says its dates describe the regional wave rather than individual arrivals. There is no chronology among the four ports to test. `items.csv:616` and `wrongs.csv:514-515` still call for dated links. | Supply attributed, verified dated reports for the selected ports, with dates or defensible intervals beside the locations. Keep links blank and accept branching routes consistent with the records. Update the source rows for the reports actually used. |
| u06-3.md:61,67-75,85-93,103-111 | FIRM | lost | `scope-and-sequence.md:187-189` promises a 45-minute route preserving source work, product and exit. Dropping Partners leaves day 83 at 50 − 1 = 49 minutes, day 84 at 50 − 2 = 48 and day 85 at 50 − 2 = 48. The plan and corresponding shorter-day instructions supply no remaining cuts. | Write explicit 45-minute routes. One possible allocation is 7 + 7 + 7 + 18 + 6 on day 83, 7 + 6 + 8 + 18 + 6 on day 84, and 7 + 7 + 7 + 18 + 6 on day 85. Identify the shortened modeling or discussion inside Teach, protecting the percent retrieval, source contrasts, repairs and exits. Day 86 already reaches 45. |
| responses.md:10-14; u06-3.md:108 | FIRM | content | The plan calls for comparison of the Jewish community account with the plague history. The standalone reading merges their attribution into one paragraph. The corresponding student page at `d085.md:110-112` separates them and includes the Erfurt evidence. A teacher using the named piece cannot carry out the same source comparison. | Replace the merged paragraph with the separately attributed accounts from d085 lines 110-112. Keep the same distinctions in both printable versions. |
| u06-3.md:26,30; items.csv:616-617 | SOFT | other | The quoted E83 and E84 prompts differ from their item rows. The rows specify all four ports and particular regional evidence for E83, and explicitly require coverage and denominator for E84. The broader plan descriptions and keys preserve those goals. | Put the exact current item stems in section field 3. Keep the supporting evidence directions outside the quoted stems. |

**Counts:** 5 FIRM, 1 SOFT.

**Data fixes for the lead:**

- Retain `handbacks.csv:188,212-215` for E82. They already contain the promised schedule.
- Retain rows 189-192 as zero-minute private preplacement records. Add the following repair rows, with each named move in `note`.

| from_day | to_day | what | where | minutes | error | note |
|---|---|---|---|---:|---|---|
| 83 | 84 | s06-X83 | Warm-up | 3 | E | Compare place, interval and population. |
| 83 | 84 | s06-X83 | Warm-up | 2 | G | Separate a mapped location from movement evidence. |
| 83 | 84 | s06-X83 | On your own | 3 | E | Retry coverage on a different report. |
| 83 | 84 | s06-X83 | On your own | 2 | G | Test a different possible route against a report. |
| 84 | 85 | s06-X84 | Warm-up | 5 | E | Identify cause, interval, coverage and missing denominator. |
| 84 | 85 | s06-X84 | On your own | 5 | E | Retry the distinction between a local report and a rate. |
| 85 | 86 | s06-X85 | Warm-up | 3 | F | Change enforcement while holding the shortage fixed. |
| 85 | 86 | s06-X85 | Warm-up | 2 | H | Reject false blame and distinguish infection from attackers' decisions. |
| 85 | 86 | s06-X85 | On your own | 3 | F | Retry a conditional link with a changed decision. |
| 85 | 86 | s06-X85 | On your own | 2 | H | Identify responsibility in a fresh infection observation and official decision. |
| 86 | 87 | s06-X86 | Warm-up | 5 | F | Integrate the conditional explanation into the opening map comparison. |
| 86 | 87 | s06-X86 | On your own | 5 | F | Retry a weak link during the guided opening of drafting. |

- Add checked source records for the actual E83 port chronology before issuing the revised panel. No unverified dates are proposed here.

**For the layer above:** `s06.md:52` assigns daily repairs to the next Warm-up and first five teaching minutes. Replace that instruction with Warm-up and the guided five minutes of On your own, preserving the worked example. `UNIT-PLAN.md:109-113`, `LESSON-DAY.md:156-159` and `DEFAULTS.md:11` establish the social studies repair arrangement.

**For the layers below:** Carry the corrected repair schedules and 45-minute routes into the corresponding days. Restore the omitted questions, support frames and alternative-room materials described in the days report.

**Checked / not checked:**

- Checked section promises against unit fields, day rows, all eight pieces, daily item and error rows, materials, handbacks, source assignments, ledger entries and adjacent plans.
- Both verbose dayshape reports identified no fault in section 6.3 or days 83-86.
- The ordinary lesson check stopped because the sandbox lacked a writable temporary directory. The rerun without browser printing completed with zero failures in all twelve scoped files and a nonzero repository-wide exit. The course frame check passed.
- Checked documented source assignments and reserved evidence. Historical source verification, independent key solving and detailed classroom timing belong to the other reads. No outside factual finding rests on memory.
- No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:6.3": {"courses/world-history-i/u06-3/chain.md": "1c5a934693fe7160", "courses/world-history-i/u06-3/network.md": "3a9167af0158b27a", "courses/world-history-i/u06-3/opener.md": "a3ef524dced72161", "courses/world-history-i/u06-3/panel-83.md": "02929ea46f60e9c4", "courses/world-history-i/u06-3/panel-84.md": "91a56e7bb024cb36", "courses/world-history-i/u06-3/responses.md": "8d78a9f0d25f3880", "courses/world-history-i/u06-3/scale.md": "a4df0d4984292311", "courses/world-history-i/u06-3/waves.md": "121431eb397c4fb8", "docs/courses/world-history-i/u06-3.md": "330848589804d0fa"}} -->
