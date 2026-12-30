STATUS: FAIL
Line: section biology 9.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all seven pieces, days 124 through 127, the unit plan, applicable course rules and supporting data. The section needs one repair to its allocation of teacher time before the final read. The paper investigation is safe as written. The nominal classroom schedules fit 50 minutes, and their shortened versions fit 45 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u09-1.md:108,132,155 | FIRM | one-adult | Unit plan s09.md:45 requires remaining readiness gaps to be revisited before day 127. Suppose separate groups still need species comparison and sediment monitoring after day 124. Day 125 allocates one five-minute group to the weaker finding. The other receives zero minutes. Day 126 allocates its three coaching minutes to village thresholds. Day 127's five-minute group arrives too late. Running both five-minute groups on day 125 would require 3 + 5 + 5 = 13 minutes, leaving none of the promised final five minutes for returning students. | Divide day 125's existing five-minute readiness interval into two successive 150-second reviews when both gaps remain. Use the saved catches first, then the matched slopes. Allow 100 seconds to revisit each comparison and 50 seconds to check ten responses at five seconds each. Everyone outside the current group continues the map. Give the full five minutes to one group when only one gap remains. Retain day 127 for persistent misses. Mirror the arrangement in d125.md:58. |
| docs/courses/biology/u09-1.md:64,108,176; data/plans/biology/materials.csv:167,179-185 | SOFT | other | The materials ledger records the reusable kit and main displays but does not identify the family note, the private day 123 return set, the saved catch and slope work or the class proposal table. The actual pieces and notebook work exist. The ledger leaves their retention and distribution less clear than the lesson requires. | Add the individual return and family-note rows below. Expand the River kit, River maps and River board notes to identify the remaining supplies and retained work. Specify how the family note reaches homes without using the assessment printing allowance. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead:

- In `materials.csv`, add the following rows in the existing column order.

```csv
River family note,124,124,unit folder,student,"Send both languages home on day 124 using the existing family communication channel.",no
Day 123 returns,123,124,numbered folder,student,"Coast slip with cue, any written task boxes and folded readiness leaf with separate findings. Open the readiness leaf after the hook.",no
```

- Append to the `River kit` row's `note` field, `Include one board marker, numbered half slips and private numbered returns for each day's opening.`
- Append to the `River maps` row's `note` field, `Retain day 124 catch and slope comparisons for days 125 and 127.`
- Append to the `River board` row's `note` field, `Save the unscored day 125 class proposal table for day 126.`

For the layer above: none. The unit plan's two readiness requirements can both be met within the existing schedule.

For the layers below: Correct the daily scan allowances, independent-work transitions, pump-board sequence, day 124 peer workload and day 127 proposal checks described in the days report. Carry the revised readiness allocation into day 125.

Checked / not checked:

- Checked all section pieces, the complete unit plan, applicable frame and scope lines, defaults, lesson rules, engine rules, relevant CSV rows and the day 123 return instructions.
- Checked the class of 30 with one teacher, both classroom lengths, individual home paths, preparation, marking, distribution and paper retention.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course biology` successfully. The narrowed assignment leaves mechanical reports and lesson checks to the other readers.
- No separate once-a-week path applies. The unit's calendar consolidation concerns day 138.
- No outside factual or key review was undertaken under this assignment. Timing judgments use the brief's supplied rates and explicitly stated estimates. No findings rely on external sources recalled from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all seven accompanying pieces, the unit plan, the relevant course rules and ledger rows, and the questions they supply to days 124 through 127. Four FIRM findings prevent this section from advancing. Two pieces disclose answers, the village example permits evidence that does not establish breeding, and the source record needs explicit support for the Tribe’s leadership. The leadership claim itself is corroborated.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/biology/u09-1/mouth.md:26-30 | FIRM | key | The footer says “Outlines illustrate delta growth only.” That discloses the change students must predict in `s09-P124-4`. Covering the 2017 outline as directed in d124.md:84 leaves the footer visible. The section deliberately reserves that prediction in u09-1.md:83. | Delete the growth statement from the student footer. Retain the attribution and unscaled warning. Put the interpretation in the teacher’s instructions after predictions are recorded. |
| courses/biology/u09-1/contrasts.md:41 | FIRM | key | The passage, release and removal sentences supply the results that `s09-P127-5` asks students to trace. In particular, the release and removal sentences state their complete keyed consequences. The teacher reads them before students respond at d127.md:50. This defeats the comparison required without supplying an answer in days.csv:128. | Give an initial diagram showing the blocked route, stored water and lower shallows. Describe the three actions without their outcomes. Have students mark predicted changes to access and storage before revealing the consequences individually from the teacher key. Preserve the invented-record label. |
| docs/courses/biology/u09-1.md:29-31 | FIRM | key | The village needs **breeding fish**. The example accepts persistence of listed species at the next annual survey. Surviving adults could satisfy that condition without any breeding. The actual item key at items.csv:842 correctly requires breeding evidence in its example. | Replace the fish condition with “Require evidence of successful breeding by each listed native fish species during the next spawning season.” Accept equivalent observable breeding tests. Keep the water and electricity conditions. |
| docs/courses/biology/u09-1.md:13,180 and data/plans/biology/sources.csv:74-76 | FIRM | content | The plan requires the leadership claim, but its named sources establish sovereignty, restoration work and sustained joint advocacy. They do not explicitly establish who led the call. The source rule in lessons.txt, point 13, requires the stronger claim to have its own support. [Olympic Park Associates, page 6](https://olympicparkadvocates.org/wp-content/uploads/2019/01/opa-news-v21n2.pdf#page=6) explicitly documents the Tribe’s leadership and petition for removal. | Add the corroborating source row described below and reference it in the section’s teacher background. Keep the Tribe’s own accounts first and retain the leadership wording required by the frame. |
| courses/biology/u09-1/contrasts.md:11-18 | SOFT | key | “Keep the water service equal” and “Nine native fish in each catch” already answer the separate question “What stays equal?” Students still have to count species and distinguish richness from abundance to answer `s09-P124-5`, so the full item remains useful. | Replace the separate question with “Which catch provides stronger evidence of native species diversity? Explain using both tallies.” Keep equal water service as a supplied condition. |

**Counts:** 4 FIRM, 1 SOFT.

**Data fixes for the lead:**

- Add `sources.csv` row `B9-12`, kind `reference`, title `Voice of the Wild Olympics, Vol. 21, No. 2, page 6, Elwha: A River Reborn book review`, author `Olympic Park Associates`, URL [issue PDF](https://olympicparkadvocates.org/wp-content/uploads/2019/01/opa-news-v21n2.pdf#page=6), rights `paraphrase only. No reproduction.`, difficulty `teacher reading`, why `Tribal leadership and petition for removal of both dams`, days `124`, use `background`, status `checked: 2026-12-29`. Cite the issue and page in the citation field.
- Keep `s09-X125`’s existing breeding example. Align the section example to it.

**For the layer above:**

- `docs/courses/biology/s09.md:109` should replace “native-species persistence” with observable successful breeding by native fish species. The stated village need is breeding, and an annual presence count alone cannot establish reproduction.
- `data/plans/biology/days.csv:126` names needs **and wants** in the exit evidence, while `s09.md:109` asks for three needs only. Add one optional preference and a reason it remains subordinate to the requirements to the village specification, then carry that wording into E125 and its key. The present practice does address wants, but the stated exit evidence does not.

**For the layers below:**

The days report identifies the exposed beak retry, reused readiness answers, additional question/key mismatches, the population definition and the repeated independent map case. The two disclosures originating in section pieces are counted above only.

**Checked / not checked:**

- Checked both readiness items, all four planned exits, the matrix, family note, question board, printed route and shoreline drawings, contrast tables, and the teacher-only record.
- Verified sovereignty and restoration against the Tribe’s [government account](https://www.elwha.org/departments/tribal-government/) and [restoration overview](https://www.elwha.org/departments/natural-resources/river-restoration/).
- Verified the access figures and removal dates against [NOAA Fisheries](https://www.fisheries.noaa.gov/west-coast/science-data/dam-removals-elwha-river), and sediment mass, shoreline growth and wave action against [USGS](https://www.usgs.gov/media/images/evolution-shoreline-around-elwha-river-mouth).
- Verified global fragmentation against [Barbarossa and colleagues, 2020](https://www.pnas.org/doi/10.1073/pnas.1912776117).
- The error hypotheses are marked from memory in the unit plan. No external factual finding above rests solely on memory.
- Mechanical checks, timing and general handoffs were outside this reader’s narrowed assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the full section plan, all seven pieces, the unit plan, the applicable course rules and ledger rows, and the handoffs from day 123 through day 128. The section preserves the four main exit cases and the matrix feedback sequence. Two repair routes remain incomplete, and the shared contrasts sheet mislabels a real source. The section needs a fix round before Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u09-1.md:53, 152-155 | FIRM | handoff | Error E from E126 gets the five-minute guard repair on day 127. A student who still lets a preference override a requirement has no second place. The five-minute group on day 127 is expressly assigned to species or comparison evidence. Neither addresses E. This breaks lessons.txt:26 and ENGINES.md:70-71. | Assign the first three minutes of day 127 independent work to persistent E students. Have them screen a fresh option against a required condition before considering a preference. Give the other students their pressure-map work. Keep any readiness follow-up in a separate interval. Carry the assignment into d126 Tomorrow and d127. |
| u09-1.md:108, 155; readiness.md:25 | FIRM | handoff | s09.md:45 requires remaining readiness gaps to be revisited before day 127. Day 125 offers one five-minute interval for equal catches **or** matched slopes. Day 126 has no readiness interval. If both findings remain weak, the second has no allocated revisit before the deadline. Day 127 comes too late. This also breaks lessons.txt:9. | Divide the day 125 readiness interval into two named checks, two minutes for the saved species comparison and three for the saved untreated-slope comparison. Route each remaining finding separately, including students needing both. State the two checks on d125 and retain any later follow-up as additional support. |
| contrasts.md:9, 29-33 | FIRM | content | The sheet’s title labels the entire sheet “Invented for practice,” including the attributed worldwide finding on line 31. u09-1.md:62 and opener.md:25 require real accounts to be labeled separately. The day 125 teacher is told to display that finding from this sheet. | Title the sheet “River contrasts.” Label the worldwide sentence “Research finding, Barbarossa and colleagues, 2020.” Put “Invented for practice” immediately above each hypothetical panel, including the route below that sentence. |
| u09-1.md:17, 168 | SOFT | handoff | The plan says section 8.3 and other earlier biology work are planned only. Day 123 now exists and explicitly provides the coast ticket, both findings and the retry sequence. The operative day 124 directions do receive them. | Replace the obsolete availability statement with the actual day 123 handoff. Keep fresh examples as support if earlier records are unavailable. |
| opener.md:19-21 | SOFT | other | The plain-language error summary covers C, E and B, but omits A, the central error returned on day 126. The full contrast is present in the section plan and item ledger. | Add “A wish such as good service needs an observable test and a cutoff.” |

Counts: 3 FIRM, 2 SOFT.

Data fixes for the lead: Add a day 127 practice row `s09-P127-8` in items.csv for the fresh constraint-screening retry, with a corresponding error E row in wrongs.csv and its case in ledger.csv. Retain the five-minute E126 handback in handbacks.csv:206. The retry belongs in independent work, separately from that return. No change to the matrix handback rows.

For the layer above:

- **s09.md:33** says no preceding lesson or Tomorrow line exists. Replace that statement with the coast, inherited-variation and two readiness handoffs now documented in d123.md:103-107.
- **s09.md:109, 129 and days.csv:126** disagree about what E125 demonstrates. The goal map promises needs and wants, and `shows` assigns the full goal to E125. The specified exit asks for three needs and their tests, with no preference. Have the lead reconcile the exit specification and evidence mapping while preserving the goal. The current day practices preferences in `s09-P125-5` and `s09-P125-6`.
- **frame.md:171 and s09.md:55, 110** specify different conversion work. The frame names kilometers to meters and says to supply habitat areas in square meters. The unit requires hectares to square meters in both retrieval and exit. Resolve that discrepancy at the higher layer before changing either lower task.

For the layers below: Restore the planned classroom questions, printed sentence frames, day 126 teaching order and matrix look-fors, and the home feedback instructions detailed below. Apply the two section-level repair fixes to their affected day pages without counting them again.

Checked / not checked:

- Read the section plan, all seven pieces, s09.md, relevant frame and scope lines, DEFAULTS.md, the specified kit and format rules, and the applicable CSV records.
- Traced all four exit stems against their item rows. The section wording agrees with items.csv:841-844 apart from the separately supplied invention label.
- Confirmed the matrix handback on day 127 for one minute, revision on day 128 for four minutes, and planned first scoring through `s09-E9` on day 139.
- Both dayshape reports returned no section 9.1 fault. The filtered lesson check returned zero failures for all seven pieces. The repository-wide process had not exited after returning those results. Browser print checks were disabled to preserve read-only operation. The biology frame check returned zero failures.
- External scientific verification and the independent question and timing reads were outside this assigned portion. The source-label finding uses the supplied [global fragmentation study](https://www.pnas.org/doi/10.1073/pnas.1912776117) attribution and sources.csv:80. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:9.1": {"courses/biology/u09-1/contrasts.md": "2d4b5a9a37bd8749", "courses/biology/u09-1/family.md": "bb597c2065ad39fb", "courses/biology/u09-1/matrix.md": "cfa36f1d2c467276", "courses/biology/u09-1/mouth.md": "07ee5ecfb269a3f7", "courses/biology/u09-1/opener.md": "9c802c7ca984424e", "courses/biology/u09-1/readiness.md": "e1b1325fc54606dc", "courses/biology/u09-1/record.md": "d8d56b4c6c6ab982", "docs/courses/biology/u09-1.md": "a8b400e091ec938b"}} -->
