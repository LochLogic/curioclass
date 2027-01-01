STATUS: FAIL
Line: section biology 10.1

## Reader: clock (its own verdict: fail)

Read the complete section plan, all 12 non-day pieces, the unit plan and the relevant course rules and CSV records. The five planned days each total 50 minutes, but the teacher cannot complete several required checks in their assigned time. The replacement arrangement also leaves a student who missed the fleet investigation short of the promised device time.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-1.md:118,168 | FIRM | timing | Both five-minute openings reserve 60 seconds for the preceding exit, as recorded in handbacks.csv:225,227, and 180 seconds for retrieval. That leaves 60 seconds. Reading 30 written park-access criteria takes at least 150 seconds on day 142. Even a single concentration mark takes 90 seconds to scan on day 144. Neither scan fits before the next task as written. | On day 142, use the second minute to write the criterion and scan it during the first 150 seconds of the fish calculation. Keep 30 seconds for the labeled correction. On day 144, give 15 seconds to mark the concentration, start the 90-second scan immediately and let it continue through the first 45 seconds of plotting. Then allow 30 seconds to draw the points, 90 to scan the outliers and 15 to correct the axes. |
| u10-1.md:192 | FIRM | one-adult | Day 145 gives the teacher 120 seconds to check every prediction for two measures and respond. The corresponding day page at d145.md:43 explicitly requires two marks. At three seconds per mark, 30 × 2 × 3 = 180 seconds before any correction. Both schedules retain this part. | Have each student record the two predicted directions with one large dot on a labeled three-by-three grid, with human outcomes on one axis and species outcomes on the other. Scan 30 dots in 90 seconds and reserve 30 seconds for the missing-measure correction. Keep the written explanation. |
| u10-1.md:75,195,201 | FIRM | timing | Line 75 requires an equal-length supervised replacement turn. Line 201 reserves eight minutes for either missing portfolio entry. Day 145 gives each editor ten minutes. The replacement is 600 − 480 = 120 seconds short, even before the corresponding paper work. All ten stations are occupied for the entire regular rotation. | Specify seven minutes of replacement editing for day 144 and ten for day 145, plus the corresponding paper tasks. Reserve supervised replacement access before feedback, separately from the fully occupied regular rotations. |

**Counts:** 3 FIRM, 0 SOFT.

**Data fixes for the lead:** none. The existing one-minute hand-back rows and device quantities can stand.

**For the layer above:** none. The unit's time allocations and equipment minimum permit corrections within the section.

**For the layers below:** Correct the day-specific opening and proposal scans, short-day repairs, paper rotations, day 143 transition and materials arrangements identified below. Carry the three section corrections into the affected day directions.

**Checked / not checked:**
- Checked the section's daily arithmetic, preparation and marking allowances, repair branches, individual device access, paper substitutes, retained work and supply quantities.
- Checked against s10.md:42,108-116,169-170, the course defaults, the applicable engine rules and the relevant data rows.
- Read the course shape with `dayshape.py shape --course biology`. Mechanical checks were assigned to the other readers.
- No outside factual research or remembered curriculum judgments were used for this timing read. Classroom handling times are estimates, not observations of a taught lesson.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 12 supporting pieces, the unit plan, the relevant course records and the five days. I checked the questions against their teaching, supporting evidence and keys. The numerical records agree with their cited sources. Four FIRM findings remain in the section plan and pieces, including a distinction between biomass and abundance that matters to the investigation.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u10-1.md:170` | FIRM | content | “Check which series estimates abundance” has no correct choice in `cod.md:13-18`. The columns report catch and a biomass index in metric tons. The cited stock update distinguishes abundance in Figure 2 from biomass in Figure 3. Day 145 also defines abundance as a count of individuals. | Replace the check with “Which series estimates the relative mass of fish at sea? What can neither column tell us about the number of individual fish?” Accept the survey biomass index and the absence of an individual count. |
| `docs/courses/biology/u10-1.md:142-143` | FIRM | key | The plan models the same first quota row that every student must subsequently check. `d143.md:42` explicitly supplies the binding quota, catch of 13 and close of 66 before `s10-P143-2` asks for them. Covering the result afterward does not undo the disclosure. This breaks `lessons.txt` rules 1 and 29. | Demonstrate a separate row starting at 68, gaining seven, with demand 15 and quota 12. Model catch 12 and close 63. Preserve the original three-row Quota grid for students. Change the demonstration on the full and short day accordingly. |
| `courses/biology/u10-1/cod.md:18-20` | FIRM | key | The record explicitly states that sampling uncertainty makes the exact size of the change uncertain, then supplies a blank asking what remains uncertain. That sentence supplies the complete answer to this part of `s10-P144-4`. Its key repeats the same limitation. | Retain the sampling caution but replace the final blank with “Could these records establish that increased fishing caused the change in fish biomass? Explain using the two records.” Change the corresponding inquiry prompt and key to require application of the limitation to a causal claim. |
| `courses/biology/u10-1/key-resource.md:15` | FIRM | content | The fallback supplies only one whale season and calls three events “strikes” without saying whether they were deaths. `d141.md:37,77` requires comparing strike and entanglement deaths across two years and distinguishing unknown, unexamined and serious-injury cases. The substitute cannot answer that comparison. | Supply two explicitly invented seasons with the same five headings as `causes.md`. For example, use Season I with 3, 5, 1, 2, 2 and Season II with 2, 3, 2, 1, 4 in that column order. Retain the direction to defer actual trends. |

Counts: 4 FIRM, 0 SOFT.

**Data fixes for the lead**

- `items.csv:1033`, `s10-P144-4`. Replace the stem with “Narrow your recovery question to shared dates in the Cod record. Answer with evidence from both columns. Explain whether these records establish that increased fishing caused the biomass change.”
- In that row, retain the dated numerical comparison in `answer` and `samples`. Replace the final limitation with “Both rose, but the records do not isolate fishing from other influences on biomass.” Set `steps` to “Needed for has it: Use dated evidence from each series and explain why the comparison cannot establish causation.”
- `wrongs.csv:1102`, `s10-P144-4`. Match the revised `steps` criterion in `note`. Use “The higher catch caused the survey increase” as the incorrect example, marked `x` because it does not specifically assert that a successful simulation proves field success.

**For the layer above**

None. The unit plan permits a separate demonstration row, distinguishes population evidence from removals and requires uncertainty to be retained.

**For the layers below**

The days report lists the additional prompt, key and independent-work findings. Carry the revised quota demonstration into `d143.md:42,87` and the revised inquiry into `d144.md:44,52,84-85,91`. These section findings are counted only here.

**Checked / not checked**

- Checked all five exit cases against unit-plan field 5, the practice cases, the student materials, answer keys and the referenced CSV rows.
- Verified source B10-1 against the [2025 northern cod assessment](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/41302710.pdf), especially the historical stock account and Table 2. The reported catches of 4,436 and 10,105 metric tons agree.
- Verified B10-2 against the [2017 northern cod update](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/40626271.pdf), Figures 2 and 3 and page 4. The biomass indices of 447,581 and 481,298 metric tons agree.
- Verified B10-3 against the [right whale mortality and serious-injury record](https://www.fisheries.noaa.gov/national/marine-life-distress/2017-2026-north-atlantic-right-whale-unusual-mortality-event). Both selected years, cause columns, injury definition and undercount caution agree. Checked the rope mechanism against B10-5, [on-demand fishing gear](https://www.fisheries.noaa.gov/new-england-mid-atlantic/marine-mammal-protection/developing-viable-demand-gear-systems).
- The simulation values are invented classroom assumptions. The proposed replacement examples above are also invented. The error hypotheses are marked from memory in the unit plan. No independent classroom evidence was available for those hypotheses.
- Reviewed the supplied tables and map text. No drawing code or item figures occur in this section.
- Mechanical checks, timing and handoffs were left to the other readers under the narrowed brief.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 12 supporting pieces, the unit plan, the relevant course rules and ledger rows, and the receiving plans. The section is not ready for final read. The exit cases and portfolio scoring destinations are consistent, but the plan breaks the investigation order twice, loses promised teaching allocations, and leaves several repair and replacement arrangements unresolved.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u10-1.md:121–122,194–195` | FIRM | mechanical | Both day-shape reports flag days 142 and 145. The investigation engine places Share after On your own. Both plans put Share before it, and both day pages reproduce that order. These five-minute parts actually provide guided repairs before editing. | Incorporate the guided comparisons into Together, giving it eight minutes on day 142 and six on day 145. Update both day pages and their short versions. Reserve Share for genuinely optional discussion after independent work. |
| `u10-1.md:141–144,168–171,191–195` | FIRM | lost | `s10.md:114–116` reserves 12 minutes for procedure and formula instruction on day 143, 16 for inquiry and synthesis on day 144, and eight for comparing human and species outcomes on day 145. Day 143 gives seven minutes to the procedure and five to nesting and returns. Day 144 provides at most 8 + 5 + 1 = 14 inquiry minutes, including the reference repair. Day 145 gives the eight minutes to prediction checks, job assignment and closure repair, with the five-outcome comparison inside the separately promised 30-minute trial block. | Restore the unit allocations explicitly. Integrate the day 143 return and retrieval with reading the actual procedure. Use the two non-scatter minutes on day 144 to begin the dated inquiry. Give the day 145 comparison its own eight-minute allocation, integrating the closure contrast with human supply and species outcomes. Preserve the digital blocks and closing seven minutes. |
| `u10-1.md:57–67,141` | FIRM | handoff | The error E row promises the full-hold versus usable-supply contrast on both days 142 and 143. The day 143 block instead assigns nesting space and pairs. That case addresses missing users but never makes the promised usable-supply distinction. It also leaves the exclusion reasoning in E142 without a specified repair. | Give day 143 its own explicit E contrast using the nesting boundary and an inside versus outside flow, including the reason for excluding it. Retain the day 142 usable-supply contrast. Align the item, receiving instructions and error table. |
| `u10-1.md:57–67,194–195` | FIRM | handoff | The repair plan gives no identified second attempt for a student still making B after day 145 or D after day 146. `lessons.txt` point 44 requires a second place on a named day. The day 145 follow-up checks low starts, and `d146.md:59` checks exposure. Neither checks the remaining misconception about field proof or species richness. | Reserve a distinct follow-up within day 145 independent work for B using a changed field comparison, and within day 146 independent work for D using a fresh equal-total census. Name the minutes, the independent response and the teacher check. Carry both into the receiving pages. |
| `u10-1.md:75,171,195,201` | FIRM | handoff | Line 75 requires replacement of the missed turn at the same length. Line 201 prescribes eight minutes for a missing portfolio entry. The actual turns last seven minutes on day 144 and ten on day 145. The latter loses two minutes of the promised original opportunity. `u10-4.md:84` also requires the original task interval. | Replace the generic eight-minute instruction with seven supervised device minutes for day 144 and ten for day 145, plus the corresponding paper work. Name when these replacements occur before feedback and revision. |
| `u10-1.md:171` and `cod.md:13–18` | FIRM | content | The plan says never to treat an index as metric tons. The supplied survey index is expressly reported in metric tons, as is the dated evidence in `items.csv:1033`. A teacher following the plan could reject the supplied units. | Say that the survey biomass index is expressed in metric tons and tracks relative biomass. It must not be equated with an exact census or spawning-stock estimate. Keep the supplied units. |
| `key-resource.md:15` and `u10-1.md:94,217` | FIRM | lost | The fallback provides only one whale season. Day 141 requires a comparison of strike and entanglement deaths across two years, explicitly carried into `d141.md:37`. The promised comparison cannot be performed with one observation. | Supply two distinct, labeled invented seasons with separate strike, entanglement, unknown, unexamined and serious-injury counts. Give the associated comparison and keep actual-trend claims deferred. |
| `u10-1.md:201` | SOFT | handoff | Written advice is to be given before day 152, while `handbacks.csv:220–221` and the day pages return it on day 152. The intended distinction between preparing advice and releasing it is recoverable. | Specify that teachers write the advice after days 144 and 145 and release it during the day 152 Warm-up, one minute per entry. |
| `u10-1.md:217` and `cod.md:22–24` | SOFT | other | The direction to use the unit field 10 credits points to a different cod report from the two actually credited and recorded in `sources.csv:96–97`. The supplied records themselves support the selected values. | Refer explicitly to B10-1 and B10-2 for the classroom extract and distinguish the unit plan's background report. |

Counts: 7 FIRM, 2 SOFT

Data fixes for the lead: Revise `items.csv` row `s10-P143-1` and its `wrongs.csv` entry together if the nesting case is retained for the boundary repair. Add a justified external-flow decision to the stem, answer, required steps and samples. Add separate practice rows and wrong answers for the repeat B and D attempts. Keep the existing exit IDs and handback destinations.

For the layer above: `s10.md:179` should distinguish the background [2025/048 assessment](https://publications.gc.ca/collections/collection_2025/mpo-dfo/fs70-5/Fs70-5-2025-048-eng.pdf) from the actual classroom data sources. The former was inaccessible during this read. The [2025/043 assessment, Table 2](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/41302710.pdf) supplies the reported catches, and the [2017/034 update, page 4](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/40626271.pdf) supplies the survey indices. No change to the unit goals or evidence requirements is warranted.

For the layers below: Carry the corrected investigation order, teaching allocations, E repair, second attempts, replacement intervals and fallback into the affected day pages. The days report lists additional faults originating there.

Checked / not checked:

- Read all 12 pieces, the five daily blocks, unit 10, applicable frame and scope lines, defaults, engine rules, lesson rules and relevant CSV rows.
- Checked the readiness return against day 140, the exit returns through day 146, and the portfolio destinations through the plans for days 152–155.
- Both verbose day-shape commands completed and flagged the two investigation-order faults.
- The normal lesson check stopped because no writable temporary directory was available. Direct read-only lesson and piece checks found no FAIL in the section. The no-print rerun reported zero failures on all five days but had not completed repository-wide. `frame.py check biology` returned zero failures.
- Verified the dated cod values against the two linked Canadian records and the whale categories and counts against the [NOAA Fisheries annual cause table](https://www.fisheries.noaa.gov/national/marine-life-distress/2017-2026-north-atlantic-right-whale-unusual-mortality-event).
- Error prevalence hypotheses are marked from memory in the supplied plan and register. No finding depends on an assumed prevalence.
- Print rendering, independent key solving and classroom timing trials were outside this handoff read. No safety fault surfaced.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.1": {"courses/biology/u10-1/causes.md": "cf285ae7ba1b2b5c", "courses/biology/u10-1/cod.md": "cace9ff9733e904c", "courses/biology/u10-1/family.md": "9c86087279d0b3bc", "courses/biology/u10-1/fleet.md": "4fd6e2a1df103997", "courses/biology/u10-1/index.md": "8fc5f8b1a278e115", "courses/biology/u10-1/key-resource.md": "1924de2e806c7acf", "courses/biology/u10-1/map.md": "444d7faccb074dfb", "courses/biology/u10-1/opener.md": "f7aaf26795762a2f", "courses/biology/u10-1/quota.md": "883811df6beb388d", "courses/biology/u10-1/readiness.md": "496c67941a23a85a", "courses/biology/u10-1/record.md": "96410d4200371a3e", "courses/biology/u10-1/strips.md": "6c840e24cf5d3a7e", "docs/courses/biology/u10-1.md": "e3128cbc9fe07e0f"}} -->
