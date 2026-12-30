STATUS: FAIL
Line: section biology 7.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the four day pages, the unit plan and the relevant course rules and ledger rows. For one teacher and 30 students, the full schedule is feasible at the planning level. The short schedule fails when a repair is due. The plan reserves the entire five-minute exchange block for that repair and supplies no alternative way to save those minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u07-1.md:51,76,84-85,99,107-108,120,128-129,143,151-152` | FIRM | timing | All four short paths say to skip only the optional exchange. When a repair is needed, that exchange already disappears. Day 95 still takes 8 + 10 + 9 + 5 + 13 + 5 = 50 minutes. Day 96 takes 8 + 8 + 10 + 5 + 14 + 5 = 50. Day 97 takes 8 + 7 + 13 + 5 + 12 + 5 = 50. Day 98 takes 8 + 8 + 8 + 5 + 16 + 5 = 50. Each saves zero minutes against the intended five-minute reduction. Lessons 24, 33 and 60 require the saving with a repair still due. | Specify a 45-minute repair path for each day. On days 95 and 96 move the guided repair into the first five minutes of On your own, replacing that group's initial annotation, as the day pages already direct. On days 97 and 98 put the follow-up check in a separately timed portion of independent work, retaining the fresh retry and accounting for both checks. Remove the unconditional promises of all 13 and 14 minutes of annotation on the first two days. Keep all four exits at five minutes. |
| `docs/courses/biology/u07-1.md:65,118,141` | SOFT | timing | The section budgets ten minutes for marking on days 97 and 98. The day pages provide up to ten additional minutes for individual corrections. Sorting alone costs 30 × 20 = 600 seconds. Even one additional 20-second correction exceeds the plan's estimate. The day pages have provided sufficient time. | Set `mark_min: 20` for days 97 and 98 and distinguish the ten-minute sort from up to ten minutes of written corrections in the section introduction. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: In `data/plans/biology/handbacks.csv`, append to the notes of the 94→95 row at line 131 and the 95→96 guided contrast C row at line 133 that the five-minute Share repair moves into the first five minutes of On your own on the short schedule, replacing that group's annotation. Retain the five-minute Warm-up returns.

For the layer above: none

For the layers below: The day pages need the independent work during repairs and the timed individual checks corrected as detailed in the days report.

Checked / not checked:
- Checked the four full and shortened schedules, preparation, marking, ten trios, fifteen pairs, returns, supplies, paper alternatives and individual access.
- Checked the unit's 50-minute allocation, two-minute records collection allowance, displayed materials and 60-side printing allowance.
- The course specifies five meetings a week. No separate once-a-week path applies.
- Ran `python -X utf8 scripts/dayshape.py shape --course biology`. Mechanical gates and question-quality checks were assigned to the other readers.
- No outside source was needed for this timing assignment. Timing estimates below are desk estimates, untested in a classroom.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the unit plan, the relevant course rules and data rows, and the four days in order. The four exit cases are answerable, and their principal scientific conclusions hold. The section needs revisions before the final read because some practice records supply the answers students are supposed to produce, and the planned independent work repeats guided cases.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u07-1/runners.md:19-21`, `docs/courses/biology/u07-1.md:89` | FIRM | lost | The unit plan at `s07.md:46` requires retrieval of the numerical change from 20% to 50% through unequal reproduction. The card supplies the reproductive explanation, then asks only to explain the change in shares. `s07-P95-4` can earn full credit without calculating either percentage. The teacher supplies both percentages afterward. That loses the independent evidence for `s8-selection-math`. | Retain the observed counts and reproductive difference. Ask students to calculate both percentages and explain how unequal reproduction connects them. Require both percentages and the causal link in the practice key. |
| `courses/biology/u07-1/fish.md:33-36` | FIRM | key | The plate-pattern table supplies “Complete row” and “Few near the front.” Those are the comparison `s07-P97-4` asks students to obtain from the outlines. The marks themselves make a usable picture-reading question. The accompanying answer table defeats it. This breaks kit lessons 1, 29 and 38. | Remove the two interpreted plate-pattern entries from the student display. Retain the population labels, coverage-only legend, drawings, research finding and credit. Give the interpretation to the teacher for use after students compare. |
| `docs/courses/biology/u07-1.md:105-108`, `courses/biology/u07-1/d096.md:49-59` | FIRM | key | The plan directs the class to verify all three comparisons and then use that same table for independent work. The day additionally gives the closer fork and the dependence of the translated chain at line 51. Those are the required conclusions of `s07-P96-5`. The independent case repeats the model, contrary to kit lesson 46 and `s07.md:115`. | Keep P, Q and R as the guided comparison and retained class record. Give independent work a fresh alignment and a claim about its two scales. Ask explicitly for the supported fork and whether the evidence is independent. Retain the separate exit case. |
| `docs/courses/biology/u07-1.md:127-129`, `courses/biology/u07-1/d097.md:42,58-68` | FIRM | key | The proposed independent comparison uses the same P, Q and R sequences, joints, fish and developmental views the class has just interpreted. The teacher identifies the closest pair, posts the three observations and asks which comparisons involve P before `s07-P97-7`. The new caption changes the wording while leaving the records and required conclusions available from the guided work. Kit lessons 29 and 46 require an independent case. | Keep the original table for the carried model. For the independent caption audit, supply a second, short invented set with a different closest pair, a corresponding joint history and two records involving other subjects. Require the same four evidence judgments. |
| `docs/courses/biology/u07-1.md:149-152`, `courses/biology/u07-1/d098.md:43-67` | FIRM | key | Teach identifies P and Q, the shortest molecular distance, the dependent translation, the distinctive joint and the limit on identifying an ancestor. Together then asks which records test that fork. The first independent tree, `s07-P98-4`, asks for the conclusions just modeled, on the same tree. This breaks kit lessons 29 and 46. The later D, F and H task is genuinely new. | Model theory testing on a separate example. Have students sort the P, Q and R evidence before supplying its interpretation. Keep revision of their carried tree as guided work, then use fresh evidence for the independent revision and explanation. Preserve the D, F and H case. |
| `docs/courses/biology/u07-1.md:37-39` | SOFT | content | “Younger fossils lack shoulders” can describe anatomical absence or failure of preservation. The intended inference depends on the second reading. The key properly leaves the split undated, but the wording allows an avoidable alternative interpretation. | Write “The younger fossils preserve no shoulder region.” Keep the existing conclusion about the timing being unresolved. |

**Counts: 5 FIRM, 1 SOFT.**

**Data fixes for the lead:**

All rows below are in `data/plans/biology/`. Update corresponding `wrongs.csv` notes wherever the required evidence changes.

- `items.csv:645`, `s07-P95-4`. Replace the stem with “Sketch a fork using all three clues. What percentage of the population had the inherited difference at first and later? Explain why its share changed.” Require the three branching clues, 20%, 50% and the connection to unequal reproduction.
- `items.csv:651`, `s07-P96-5`. Replace the repeated case with a separate invented alignment. One workable set is J `TCT GTT` / Ser-Val, K `AAA GAT` / Lys-Asp, L `TCC GTC` / Ser-Val. Ask which pair the two scales favor and whether they constitute independent tests. The J-L comparison is 2/0, J-K is 4/2 and K-L is 5/2. Require the J-L fork, supporting comparisons and dependence of the translation. Update `answer`, `steps`, `samples` and `wrongs.csv:705`.
- `items.csv:819`, `s07-P97-7`. Replace the original records in the independent task with a new set. For example, give molecular differences A-B 5, A-C 5, B-C 2, a younger distinctive joint shared by B and C, and separate observations of two unnamed fish and two developmental series. Require the B-C inference, corresponding joint and layer, and the limits of the two unrelated comparisons. Update `answer`, `steps`, `samples` and `wrongs.csv:880`.
- `items.csv:824-825`, `s07-P98-3` and `s07-P98-4`. Preserve the P, Q and R evidence sort and carried-tree revision as guided questions. Remove their dependence on a preceding worked interpretation of that same fork. If the first revision remains independent, supply a fresh case and update its key and `wrongs.csv:886`.
- `items.csv:598`, `s07-X97`. Replace “Younger fossils lack shoulders” with “The younger fossils preserve no shoulder region.”
- Add corresponding invented-case entries to `ledger.csv` and identify any new separate classroom records in `materials.csv` and `sources.csv`.

**For the layer above:** none. The unit plan already calls for fresh independent cases, quantitative retrieval and distinct evidence comparisons.

**For the layers below:** The day report identifies additional answer disclosures, a retry that states its answer, missing evidence for returned questions and prompt/key mismatches. The repeated independent cases reported here are counted once.

**Checked / not checked:**

- Checked the full section plan, supporting pieces, unit plan, relevant course rules, standards, progression, items, wrong answers, materials, source map, source rows and ledger entries.
- Read the drawing code for the fish, developmental series and fossil layers. Amber middle matches Blue earlier. Both next views show a bend. The older layer contains single joints, and the younger layer contains the first preserved double joint. Those drawings support their keys.
- Verified the marine and Paxton Lake comparison and the more-than-twofold finding for the specified descendants against [Colosimo and colleagues, 2004, figures 1 and 3 and results](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109). The source supports those claims.
- Checked the molecular examples against the [standard genetic code](https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi?chapter=tgencodes#SG1), and the evidence and theory claims against [HS-LS4-1](https://www.nextgenscience.org/pe/hs-ls4-1-biological-evolution-unity-and-diversity) and its [evidence statements](https://www.nextgenscience.org/sites/default/files/HS%20LS4_Evidence%20Statements%20Jan%202015.pdf#page=1).
- The [National Academies evolution resource](https://www.nationalacademies.org/evolution-resources) opened partially. Its adaptation definition was available. Further targeted reads failed, so I used the standards source above to verify theory testing and consistent natural laws.
- The named animal panels in `B7-2` remain unverified. The actual days use the explicitly invented `B7-2a` fallback, as the unit plan permits. No finding depends on the appearance of the unavailable panels.
- From memory in the curriculum records are the proposed misconceptions A, C, D, F, G and H. I did not treat their prevalence as independently established. No scientific correction above rests solely on memory.
- Mechanical checks, timing, handoffs, visual quality and a separate sensitivity review were outside this reader's assigned part.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the full section plan, all nine pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The section preserves the four exit goals and the progression from fish observations to branching evidence. It needs another round before Claude’s final read. The investigation order, repair schedule and release of the fish evidence have conflicting instructions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-1.md:84-86,107-109,128-130` | FIRM | mechanical | Both `dayshape.py` reports flag days 95, 96 and 97. Share precedes On your own in the investigation engine. The same fault appears on all three day pages. `DEFAULTS.md:6` puts Share afterward. | Move Share after On your own in all three plan blocks and day pages. Keep day 95’s transmission recheck in Share. Put day 96’s C repair in the first five minutes of On your own, replacing that group’s annotation, and synchronize its handback. Preserve day 97’s independent retries. |
| `u07-1.md:51-57,104-108` | FIRM | handoff | E95 can show A and C (`wrongs.csv:646-647`). The plan gives each an initial contrast, but provides no separate second attempt for a student who still misses C. If both groups exist, the A group also loses the guided retry. Day 96’s general instruction to recheck the group supplies neither a fresh contrast nor a named retry interval. This breaks `lessons.txt:26`. | Reserve separate independent retry intervals for A and C on day 96, after the first repair opportunities. Supply a new branching case and a new prior-variation case. Assign at most one retry per student and record both routes in the plan and ledger. |
| `opener.md:27`, `fish.md:38`, `materials.csv:133` | FIRM | handoff | The opener and materials row reserve the cross until day 101. The fish sheet already reports a result from descendants selected by their inherited versions. Day 95 expressly reads that result. [Colosimo and colleagues, results and Figure 3](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109) identify the more-than-twofold comparison as a Cross 1 result. | Keep the parental outlines and published coverage patterns on the opening display. Move the descendant comparison to the day 101 cross sheet, with its attribution. Remove the instruction to read it on day 95, including on the home path. |
| `alignment.md:26`, `layers.md:22` | FIRM | lost | These student sheets ask what each scale reveals and which groups can be compared with the sequences. Neither question has its own matching item row. `s07-P96-5` asks about independence and `s07-P97-6` asks about preserved joints. Those are different tasks. `LESSON-DAY.md:54-56` requires a row for every answered question. | Give each additional question a practice row with its own answer and reference it on the corresponding sheet and day. Alternatively, incorporate the exact requests into the existing practice items and use those same items on the sheets. |
| `u07-1.md:174` | SOFT | other | The instruction to use the named human, deer and lizard panels precedes the missing-view fallback. `s07.md:188` and `sources.csv:47,49` already establish that the invented series is the current route. The pieces and days use it correctly. | State that Amber and Blue are the current records for days 97 and 98. Reserve the named panels for a later verified adaptation. |

Counts: 4 FIRM, 1 SOFT

Data fixes for the lead:

- `handbacks.csv:133` — change `where` from `Share` to `On your own`, retain five minutes and specify that C replaces the first annotation on either schedule.
- Add day 95 to 96 independent retry records for A and C with distinct intervals and corresponding new practice IDs. Keep the existing five-minute Warm-up return.
- Add the missing practice requests from `alignment.md:26` and `layers.md:22` to `items.csv` and their corresponding `wrongs.csv` rows if they remain separate questions.
- Retain the day 101 reservation in `materials.csv:133` and distinguish the parental comparison from the separate cross results in its note.

For the layer above:

- `s07.md:32` says no last-day lesson or Tomorrow line exists. Replace that statement with the actual handoff from `u06-4/d094.md:96-98`, including the assigned slip, corrected model, five-minute return and transmission recheck. The earlier lesson now exists.

For the layers below:

- Apply the investigation-order correction to days 95 through 97.
- Carry the revised day 96 repair schedule into day 95’s Tomorrow and day 96’s regular and short routes.
- Remove the premature cross result from day 95.
- Address the additional day-level findings below.

Checked / not checked:

- Checked all nine pieces, the four plan blocks, assigned standards and goals, intervening questions, retained records, supply rows, return routes and adjoining section plans.
- Both verbose shape reports named days 95, 96 and 97. The frame check reported zero failures.
- The filtered full lesson check stopped because the sandbox had no writable temporary directory. The scoped lesson check with printing disabled reported zero failures across all four days and nine pieces.
- Verified the cross-result provenance against [Colosimo and colleagues](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109). The plan identifies the ladder and need misconceptions as from memory. I made no independent prevalence claim.
- Did not assess visual quality, independently solve every key or conduct the separate timing read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:7.1": {"courses/biology/u07-1/alignment.md": "ed098d5f744737a2", "courses/biology/u07-1/family.md": "c771f55bb606d716", "courses/biology/u07-1/fish.md": "731a6f4bd73965d1", "courses/biology/u07-1/layers.md": "060da8818e37ffe7", "courses/biology/u07-1/opener.md": "08a015411cdb7839", "courses/biology/u07-1/record.md": "a025d0997f321d75", "courses/biology/u07-1/runners.md": "759e30fae8d7336d", "courses/biology/u07-1/stages.md": "092e8fe9e8c74434", "courses/biology/u07-1/substitute.md": "059513931108d4da", "docs/courses/biology/u07-1.md": "fc09e1bef7f3100a"}} -->
