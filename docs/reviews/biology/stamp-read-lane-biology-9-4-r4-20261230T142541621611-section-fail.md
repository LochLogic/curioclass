STATUS: FAIL
Line: section biology 9.4

## Reader: clock (its own verdict: fail)

I read the section plan, all nine non-day pieces, the unit plan and the relevant course and data records. I traced the classroom schedules for 30 students with one adult, including the shortened versions, repair branches and available home instructions. Day 139 has a workable 50-minute schedule with staged materials. Day 140 has a substantial gap in the independent repair work. The unit's marking allowance also needs a decision from the layer above. The section is not ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u09-4.md:150,172`, `courses/biology/u09-4/changed.md:11-21` | FIRM | timing | Day 140 reserves nine uninterrupted minutes for one assigned Changed case on both classroom calendars and at home. The fastest routes have no work for several minutes. For A, allow 60 seconds to read and locate 18, 14 and 9, 60 to choose and write a dated threshold, 60 for each of the two comparisons and 60 to verify them. That is 300 of 540 seconds, leaving **240 seconds**. B similarly requires two counts of named species and an explanation of the increase in J. Even allowing 60 seconds to read, 60 per count, 120 to explain and 60 to check gives 360 seconds, leaving **180 seconds**. The answers in `key-mill.md:35-37` confirm the extent of the work. The instruction to work on one letter prevents taking another row. This exceeds the brief's two-minute limit for an unoccupied interval. Removing minutes would also lose the stated 13 minutes of independent work on new cases. | Keep the nine minutes. Add a second independent condition to each letter, visible on the existing panel. Give three minutes for the first decision, four to test the changed condition and two to check both decisions. For A, supply a second deadline and a stricter threshold and require both results to be reassessed. For B, supply a third survey in which abundance falls while richness rises and require a comparison with both earlier surveys. Give C a changed comparison record, D a second failure point and E a changed eligibility condition. Add corresponding answers to the private master. Carry the same work onto the short and home paths. |
| `docs/courses/biology/u09-4.md:127-132` | SOFT | timing | The shortened assessment requires a specially arranged sitting. Transfer takes 7 + 9 + 7 + 7 = 30 minutes, shorts take 4 + 4 + 4 + 3 = 15, and collection takes two. The minimum is **47 minutes**, two beyond a strict 45-minute period. The plan explicitly recognizes this and protects a longer sitting, so it does not falsely promise a 45-minute administration. There is no spare time for a delayed release or unreadable panel in that minimum sitting. | Put the 47-minute minimum and the need to reserve it in the opener's administration directions. State that all covers, displays, detachable leaves and private returns must be ready before the sitting begins. Retain the full 50-minute sitting wherever available. |
| `docs/courses/biology/u09-4.md:120,132`, `courses/biology/u09-4/grid.md:24-26` | SOFT | one-adult | The revised marking estimate is internally consistent but tight. The four allowances consume 300 + 100 + 20 + 60 = 480 seconds per student, exactly 240 minutes for 30. The 20-second allowance includes totals and a written priority cue with a letter. The return also requires assembling numbered folders and separating the literacy materials. Even five additional seconds per folder would add 150 seconds. The instruction to time actual folders and extend the estimate makes this recoverable. | Specify that the teacher scores directly into the numbered folder, inserts the cue and separates the literacy materials during the timed pass. Include those actions when timing the first folders. Allow an additional five minutes for final sorting and checking if they cannot be completed during scoring. |
| `docs/courses/biology/u09-4.md:148-149` | SOFT | timing | The opening consumes 15 + 45 + 45 + (30 × 5) + 45 = **300 seconds**. The final 45 seconds must cover the comparison model or confirmation and release by letter. This is possible with the displays ready and students remaining near their seats. A separate room-wide regrouping would consume time from the next minute, which already requires answering the River board question. | Stage the letter locations with the covered panels. Specify that students form nearby groups during the final 15 seconds of the opening, following 30 seconds for the model or confirmation. Keep the 150-second scan intact. |

Counts: 1 FIRM, 3 SOFT.

**Data fixes for the lead:** Extend the `stem`, `answer`, `steps` and `samples` cells of `items.csv` rows `s09-P140-12` through `s09-P140-16` to include the additional independent conditions and their checks. Retain the existing first decisions, identifiers and assigned letters. No change to `days.csv` minutes or `handbacks.csv` is needed for that repair.

**For the layer above:** `docs/courses/biology/s09.md:162` allows 90 teacher minutes after day 139. Replace that allowance with 240 minutes, subject to timing the first completed folders, split into two 120-minute blocks before day 140. The existing allowance gives 90 × 60 ÷ 30 = 180 seconds per student. The section's 16 transfer components and four short responses alone require 300 seconds per student under its stated marking method. The 20 saved checks, totals, individual cue and literacy feedback bring the total to 480 seconds per student. The discrepancy is 150 teacher minutes. Preserve every scored component and the separate literacy feedback. This is an upstream timing correction, counted separately from the section findings.

**For the layers below:** `courses/biology/u09-4/d140.md:58,87` repeats the nine-minute single-case allocation. Carry the expanded independent cases and revised timing onto both lines. Day 139 has no day file in this checkout, so its eventual teacher-page administration and home schedule remain to be checked.

**Checked / not checked:**

- Checked day 139's full 50-minute path, protected 47-minute path, packet release sequence, folder deposit, private checking, row collection and separate absence arrangements. The complete missing Version log sequence requires 15 + 15 + 10 + 15 = 55 supervised minutes when all stages are missing.
- Checked day 140's 50-minute schedule and its 45-minute version without Share. The five-minute opening, ten-minute contrasts, fifteen-minute revision, five-minute Mill work and ten-minute readiness block remain on the shortened path.
- Checked the five lettered repairs, direct cues, secure-student route, simultaneous pairs, Mill comparison and retry, private returns, readiness collection and subsequent two five-minute response slots. The available home schedule totals 4 + 7 + 14 + 15 = 40 minutes.
- Checked the relevant materials records, existing masters, carried portfolio papers and notebook-paper routes. The section uses paper records only. No physical investigation or stream visit is scheduled.
- No once-a-week path is specified. The shorter annual calendar combines days 137 and 138 and preserves the assessment sequence.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course biology`. Mechanical reports and lesson checks were assigned to the other readers and were not run.
- Timing estimates are desk calculations, untested in a classroom. No outside factual claim or memory-derived factual judgment was needed for this assigned read. Question validity, answer exposure and general handoff review were outside this assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read the section plan, all nine non-day pieces, the associated question and scoring rows, and the earlier teaching and portfolio materials. I also checked the available day 140 page for what students see before answering. The assessment calculations and design comparisons hold. Four question faults remain, including two opportunities to reproduce supplied answers and two mismatches between questions and their scoring requirements. The section needs a fix round before Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u09-4.md:149,160` and `courses/biology/u09-4/repair.md:36-44` | FIRM | key | The discussion questions precede application of the fresh cases. For `s09-P140-4`, the bridge correction already tells students to reject the bridge over its required sidewalk. For `s09-P140-5`, the vent correction supplies the complete temperature return. These are the answers keyed in `items.csv:983-984`. A student can repeat them directly. The second question also expects a return path that the other four assigned contrasts do not contain. This breaks lessons 1, 29 and 41. | Ask the questions after students attempt their fresh group applications. Direct the evidence question to the assigned application and the return question to D. Key the former with the 76-credit proposal against the 73-credit cap, and the latter with the return through prey, survival and fish supplying nutrients again. Keep the worked bridge and vent examples as instruction. |
| `courses/biology/u09-4/repair.md:22-25` and `data/plans/biology/items.csv:979` | FIRM | key | The B application supplies both catches’ sizes and species counts. Its preceding correction supplies the conclusion about equal totals hiding different richness. The complete keyed B answer repeats the supplied numbers. The key never requires the student’s drawings to establish the two different mixtures, although the strip asks for them. This breaks lessons 1, 4 and 6. | Retain the required catches of twelve with two and five species. Require two actual groupings totaling twelve each, with distinct kinds marked, and an explanation tied to those groupings. Give a worked key of six and six versus three, three, two, two and two. Accept every other valid grouping. |
| `courses/biology/u09-4/short.md:13` and `data/plans/biology/items.csv:862` | FIRM | key | `s09-E6` asks what comparison would test predator control. A student can fully specify matched reaches, control status, native species richness and before-and-after measurements. The scoring rule in `grid.md:20` and `wrongs.csv:926` still distinguishes an explained answer worth two from a correct answer alone worth one. The question never asks why the comparison works. This breaks lesson 41. | Ask “What comparison would test whether controlling it protects native species? Explain how the comparison helps separate the effect of control from other changes.” Preserve the two-point rule and the existing matched-comparison answer. |
| `courses/biology/u09-4/mill.md:27` and `data/plans/biology/items.csv:986` | FIRM | key | `s09-P140-7` asks what count would test for greater richness. “The number of different frog species” answers that question correctly. The key requires a comparison **over time**, although “twice as many frogs” supplies neither an earlier survey nor a comparison date. A correct count alone can therefore fail the stated look-for. | Ask “A pond has twice as many frogs as last spring. Which counts from the two springs would you compare to test whether species richness rose?” Retain the requirement to compare distinct frog species across the two surveys. |
| `courses/biology/u09-4/front.md:32` | SOFT | content | The phrase “mandatory flood setbacks and documented fishing-place access” leaves some doubt about whether mandatory applies to both. The distinction matters to `s09-E8`. Unit plan line 73 explicitly makes both non-negotiable. | Write “Flood setbacks and documented fishing-place access are both required. All three designs preserve both.” Keep the contractor’s proposal and the decision for students. |

Counts: 4 FIRM, 1 SOFT.

### Data fixes for the lead

In `data/plans/biology/items.csv`, retain the existing IDs and change these cells.

| Item | Cell | Replacement |
|---|---|---|
| `s09-P140-4` | stem | Which measurement or requirement in your new case changed or confirmed your decision? Explain how. |
| `s09-P140-4` | answer, samples | The 76-credit design exceeds the 73-credit cap. Its higher fish score cannot qualify it. |
| `s09-P140-5` | stem | In your new fish explanation, how does the change return to the starting population? |
| `s09-P140-5` | answer, samples | More algae could support more prey, improving survival and increasing later fish numbers. Those fish could supply nutrients again. |
| `s09-P140-2` | answer, samples, B portion | One catch has six fish of each of two species. The other has three, three, two, two and two fish of five species. Both total twelve, but the second has three more species. |
| `s09-P140-2` | steps | Needed for has it: Check only the assigned application. For B require two marked mixtures totaling twelve each, with two and five kinds respectively, and explain what the equal totals hide. Accept other valid mixtures. For the other letters accept a supported test, comparison, return or feasible order. |
| `s09-E6` | stem | An invasive predator arrives. What comparison would test whether controlling it protects native species? Explain how the comparison helps separate the effect of control from other changes. |
| `s09-P140-7` | stem | A pond has twice as many frogs as last spring. Which counts from the two springs would you compare to test whether species richness rose? |

Mirror the revised `s09-P140-2` look-for in `wrongs.csv:1044`. Preserve the existing error example. The remaining scoring rules can stand.

### For the layer above

`docs/courses/biology/s09.md:89` should explicitly require an explanation of why the predator-control comparison is informative. The same line awards two points for explained work and one for an unsupported correct answer. Preserve that distinction and the existing comparison requirement.

### For the layers below

- `courses/biology/u09-4/d140.md:46-52,85-86` needs the discussion sequence and question routing from finding 1 on both classroom and home paths.
- The day 139 page was absent from the checkout. Its eventual assessment page must expose `s09-E2` through `s09-E4` in the specified order, since the River packet pieces contain the evidence but only embed `s09-E1`. I could not verify that presentation.

### Checked / not checked

- Solved all sixteen transfer components, four short responses, four saved-product scoring routes, sixteen day 140 practice rows, all five Mill corrections and the resident readiness question. Checked the classroom and home sequences.
- Traced teaching through days 124 to 138, including global fragmentation and criteria on day 125, screening on day 126, matched comparisons on day 128, feedback on day 130, and the forecast, testing and revision sequence on days 131 to 135. Grade 7 day 144 supplies the population-times-use prerequisite.
- Recomputed the dry failures, revised thresholds and costs, species comparisons, feedback directions, changed-case results and readiness totals. The revised design costs 88 credits. Water and electricity both pass exactly at their minimums. Readiness totals are 80 and 180 water units.
- Checked the earlier portfolio records against the five scoring requirements. Their original worksheets provide places for the required evidence and revisions. Checked the clean-diagram instructions and earlier cases for assessment answers.
- Checked the substantive background against the [global freshwater connectivity study](https://www.pnas.org/doi/10.1073/pnas.1912776117), [NOAA fisheries account](https://www.fisheries.noaa.gov/west-coast/science-data/dam-removals-elwha-river), [Tribe’s restoration overview](https://www.elwha.org/departments/natural-resources/river-restoration/), [USGS turbidity explanation](https://www.usgs.gov/water-science-school/science/turbidity-and-water) and [vegetated filter strip reference](https://www.epa.gov/system/files/documents/2021-11/bmp-vegetated-filter-strip.pdf). Additional checks support the qualified claims about [stream shading](https://www.epa.gov/system/files/documents/2024-10/umpqua-temperature-tmdls-appendix-c-2024.pdf#page=4) and [water withdrawals reducing available habitat](https://pubs.usgs.gov/sir/2012/5081/).
- The fictional measurements are supplied practice records. The error hypotheses are marked **from memory** in the unit and section plans. No factual finding above rests solely on memory.
- No supplied question figure required opening drawing code. The student constructs the feedback diagram. No unsafe task identified.
- Ran `dayshape.py shape --course biology` for the applicable course rules. Mechanical gates, timing and handoff review were excluded by the assigned question-reader scope.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the unit plan, relevant course rules and ledger rows, and the adjoining pages needed to trace the handoffs. Five FIRM findings remain. The principal gaps concern the assessment packet, advance preparation, marking allocation and the return of evidence for revision. All five error letters have distinct repair tasks and independent retries. The section needs corrections before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u09-4/front.md:17-34`, `reverse.md:9-24` | FIRM | lost | `u09-4.md:23,35,45,55,127` promises four staged transfer questions. The duplex packet prints `s09-E1` but contains no prompt for `s09-E2`, `s09-E3` or `s09-E4`. The reverse supplies observations only. The other assessment panel contains the four short prompts. A teacher following the specified packet sequence has no student-facing instructions for 23 of the 30 transfer minutes. | Insert `[[s09-E2]]` after the ordinary-year data on the front. Insert `[[s09-E3]]` and `[[s09-E4]]` on the reverse after the plant observations. Mark the forecast closure, delayed observation release and successive question boundaries explicitly. The resulting front and reverse contain approximately 201 and 123 prose words respectively, within the plan's 205 and 155 limits. |
| `docs/courses/biology/u09-4.md:119-120,132`, `courses/biology/u09-4/grid.md:26` | FIRM | handoff | `s09.md:162` allocates 90 teacher minutes after day 139. The section and grid require 240 before the day 140 return. Their own arithmetic gives `(300 + 100 + 20 + 60) × 30 ÷ 60 = 240` minutes. Even excluding literacy advice, science marking takes 210 minutes, exceeding the unit allocation by 120. The teacher receives incompatible preparation instructions for the same return. | Refer the 90-minute allocation to the lead for correction in unit field 7. Preserve the section's complete scoring requirements and two 120-minute blocks pending that decision. |
| `docs/courses/biology/u09-4.md:132,168`, `courses/biology/u09-4/opener.md:25-29` | FIRM | handoff | `s09.md:176` explicitly requires enlarged tables prepared the day before. The section promises large tables and accessible copies, but neither its preparation directions nor the preceding regular or combined day assigns the enlargement. The earlier instruction to enlarge Reach plots concerns day 128's teaching record. | Assign enlargement and confidential covering of the River packet tables to the preceding school day, day 138 or combined day 137. Name the accessible master in the opener and preceding day's advance preparation. Account for this work in the preparation estimate without releasing assessment data early. |
| `docs/courses/biology/u09-4.md:150`, `data/plans/biology/materials.csv:204` | FIRM | lost | The individual revision requires students to locate their original evidence and correct their weakest component. Day 139 presents `s09-E5` through `s09-E8` on a separate board panel, with answers on detachable paper (`u09-4.md:23,65,128,132`). The Short panel is available only on day 139. Day 140 returns answers and the River packet, which do not supply the changed circumstances of those four prompts. A student assigned a short-response miss can lack the original question needed for revision. | Retain the Short panel for day 140. Reopen the relevant prompt alongside the marked answer during the original-evidence revision, then cover it before Changed cases. Include it in the classroom and home return lists and the materials ledger. |
| `data/plans/biology/handbacks.csv:202`, `docs/courses/biology/u09-4.md:110,120,148` | FIRM | handoff | The Report and Search trace are collected on entry and receive separate literacy advice. `grid.md:26` budgets that advice, and `d140.md:24` directs their separate return. The only day 139 to 140 handback row names the twelve science items. Neither the row nor the timed return instruction accounts for the two literacy papers. | Include the Report and Search trace in the existing five-minute Groups return, in a separate labeled compartment with their literacy advice. Name both in the timed return instruction and the handback row. Preserve the science score and the five-minute total. |
| `docs/courses/biology/u09-4.md:45,67` | SOFT | content | The quoted item 3 omits “For the revision,” which appears in `items.csv:864`. Short prompt 1 asks “Which constraint needs retesting, and why?” while `items.csv:859` and `short.md:11` use “Justify retesting one affected constraint.” The intended decisions remain substantially the same, but the copies have drifted. | Use the exact existing ledger stems in both plan quotations. Retain the original scoring requirements. |
| `courses/biology/u09-4/opener.md:19-25` | SOFT | handoff | The opener's error section gives the priority rule without identifying the five errors. Its supply list also stops before Mill and Mill comparison. The actual strips, comparison key and day 140 directions supply these details elsewhere. | Give a compact A through E error list in the opener and name Mill and Mill comparison, including the instruction to keep the latter private until answers close. |

Counts: 5 FIRM, 2 SOFT

Data fixes for the lead:
- `materials.csv:204`, Short panel. Change `used_days` from `139` to `139 140`. Amend the note to read “Keep covered until transfer closes. Reopen for original short-response revision on day 140 and cover before Changed cases.”
- `days.csv:141`, day 140. Add `Short panel` to `supplies` alongside `River packet`.
- `handbacks.csv:202`, day 139 to 140. Append `Report` and `Search trace` to `what`. Retain `Groups` and `5`. Amend the note to specify private return of the science items and separate literacy advice with both literacy records, followed by selection of one priority.
- No changes to item scores, error letters or readiness data.

For the layer above:
- `docs/courses/biology/s09.md:162`. Replace the 90-minute marking allocation with 240 minutes, split into two 120-minute blocks before day 140, subject to the lead's decision. The section's component-by-component estimate supports that total. Reducing the assessment to meet 90 minutes would lose promised evidence.

For the layers below:
- `courses/biology/u09-4/d140.md:12,16,56,80-87`. Add the Short panel to materials and dependencies, and specify its controlled return for revision. The home materials also need the marked transfer and short responses, the priority cue and an open River board question for the comparison task.
- `courses/biology/u09-4/d140.md:36`. Identify the separate Report and Search trace return during the opening five minutes.
- `courses/biology/u09-3/d137.md:86` and `d138.md:23-25`. Carry the advance enlargement instruction on the applicable calendar.
- `docs/courses/biology/u10-1.md:94`. Replace “more than ten missed” with “more than a third of the class missed, counting nearly and not yet together.” The fixed count disagrees with `d140.md:100` and `s10.md:42` in smaller classes. The receiving plan otherwise protects both five-minute readiness repairs.

Checked / not checked:
- Checked the assessment sequence, portfolio provenance, written feedback and revisions, scoring-grid correspondence, materials, returns, error letters A through E, repeat attempts, home route, shortened route and combined-calendar handoff.
- Both verbose day-shape reports returned no finding for section 9.4 or days 139 and 140.
- The ordinary lesson check encountered a sandbox temporary-directory error. Its nonprinting rerun completed with zero failures for all ten files in `courses/biology/u09-4/`, although the repository-wide command exited 1. `frame.py check biology` returned zero failures.
- Day 139 has no day file yet. The lane explicitly defers unwritten Check pages (`scripts/codex_lane.py:2505-2511`). Its absence was not counted as a finding. Day 141 was checked against its receiving plan.
- Printed pagination was not verified. Independent timing and question-quality judgments belong to the other readers. No outside source was needed for this continuity read. The error hypotheses are marked from memory in the supplied unit and section plans.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:9.4": {"courses/biology/u09-4/changed.md": "23e4562e80e7a9e5", "courses/biology/u09-4/front.md": "166dd91f75f817c0", "courses/biology/u09-4/grid.md": "9c90395dc676aa25", "courses/biology/u09-4/key-mill.md": "e8ec91467796cab9", "courses/biology/u09-4/mill.md": "b50269f3f03c6b55", "courses/biology/u09-4/opener.md": "dd985313c6dffd82", "courses/biology/u09-4/repair.md": "764595449eecef18", "courses/biology/u09-4/reverse.md": "ed2ce8d5c1850979", "courses/biology/u09-4/short.md": "14471203869ea07e", "docs/courses/biology/u09-4.md": "1fdfba660026e247"}} -->
