STATUS: FAIL
Line: section biology 8.1

## Reader: clock (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan, the relevant course rules and data rows, and days 113 through 116. I walked the full and shortened schedules for one teacher and 30 students. Two timing and supervision faults prevent the section from passing. Both occur on day 113 and survive the five-minute cut.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u08-1.md:86,93 | FIRM | timing | The five motion minutes require 120 seconds for ages or replacement flags, 20 for prediction, 30 × 3 = 90 for the minimum glance at each direction, 40 for correction, 45 for the private explanation and 15 to switch. That is 330 seconds in 300. Launch therefore needs at least 630 seconds in 600 on both routes. The preceding alignment scan also spends its entire 90 seconds looking at 30 fits, leaving no separate time to write missing flags. This breaks the five-plus-five allocation in s08.md:42 and handbacks.csv:161. | Keep the two five-minute halves. For alignment use 30 seconds to predict, 90 to scan and 180 to demonstrate. Preserve numbered unaided attempts for later recording. For motion use 90 seconds for reading ages or making and collecting the unaided marks, 20 for prediction, 90 to scan, 40 to correct, 45 to hear the explanation and 15 to switch. Record missing flags from the preserved attempts during the eight-minute independent model, before returning the attempts. Match d113.md:51-57 and both short directions. |
| docs/courses/biology/u08-1.md:89 | FIRM | one-adult | Secure students have only the heading comparison throughout the five-minute retry. The supplied table in bands.md:26-28 has one set of headings. Even allowing a minute to compare observation and proposal, a minute to explain the distinction and a minute to compare wording leaves 300 − 180 = 120 seconds without further work. The five-minute retry stays on both routes. This breaks lessons.txt point 25. | Keep the protected retry. Give secure students one minute to compare headings, two to classify two statements from their own initial model as observation or proposal, and two to exchange and justify classifications or revise uncertain labels. Use the existing notebook and model. Add the same directions to d113.md:75. |
| docs/courses/biology/u08-1.md:165; courses/biology/u08-1/opener.md:29 | SOFT | other | Preparation accounts for one enlarged display, while materials.csv:156-158 specifies records per group and day 115 explicitly requires ten sets. Day 113 also assumes 30 bilingual notes already in folders. All 60 new printed sides are reserved for day 122. The supplied masters exist, but the first-use preparation for the physical sets and notes is unclear. | State which ten reusable sets are already stocked and how the family notes reach the folders. Where sets are unavailable, specify the shared display and individual notebook-strip route, including first-use preparation time. Preserve the assessment printing allowance. |

**Counts:** 2 FIRM, 1 SOFT.

**Data fixes for the lead:** None. The five-minute retry and ten-minute map response allocations can remain unchanged.

**For the layer above:** None. The unit's ten-minute readiness response, five-minute retry and two-minute closing collection can be preserved.

**For the layers below:** Apply the two day 113 fixes above. Day 115 has a separate timeline-check overrun detailed in the days report.

**Checked / not checked:**
- Checked the section's timed parts, advance preparation, marking, missing-sitting provision, paper quantities, return routes and repair branches against the relevant ledger rows.
- Checked the supplied record masters, including the earlier map, observation sheet and retry prompts. No physical mineral test, culture, chemical handling or other hazardous procedure appears.
- Checked the Biology day shape with `python -B -X utf8 scripts/dayshape.py shape --course biology`.
- External safety reference was limited to the indexed excerpt from [California Department of Education science safety guidance](https://www.cde.ca.gov/ci/pl/sciencesafety.asp). Full page access remains a browser check. The paper-only finding follows directly from the lesson instructions.
- Mechanical reports, answer leakage, key accuracy and general instructional alignment were left to the other readers as assigned. No classroom trial was conducted.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine pieces, the unit plan, the relevant course rules and data rows, and the questions against their teaching and source records. Three FIRM findings concern independent work on day 115 and the oxygen model on day 116. The mineral, shell, map, soil and shore drawings support their intended comparisons. The section needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u08-1.md:57,136` | FIRM | key | The G repair demonstrates the correct order of oxygen release, sustained buildup and animal fossils, then immediately asks students to reproduce that identical order independently. `d115.md:57,84` repeats this on both routes. Closing the strip removes the printed answer but leaves the answer just given orally. This breaks lessons 29 and 46. | Keep the guided sequence. For the independent minute give a fresh invented record with three labeled samples in scrambled order. One contains clear animal fossils, one records oxygen-producing microbes in very low oxygen and one records the beginning of sustained buildup. Ask students to order the sample letters and identify which evidence rules out immediate animal appearance. Check both decisions before reopening the original strip. |
| `docs/courses/biology/u08-1.md:133-137`; `courses/biology/u08-1/accounts.md:13-38` | FIRM | key | `s08-P115-4` asks for independent revisions of both models and an explanation of how **one** diagram fits its account. Teach supplies the soil feedback. Together supplies the reef mechanism, prediction, judgment and both losses. Partners records that complete shore comparison. A student can reproduce those two models and select the already answered shore comparison for full credit under `items.csv:740`. The independent requirement in lesson 46 is lost. | Preserve the first shore record for Together and the unexpected land record for `s08-P115-3`. Add a separately concealed second shore comparison for `s08-P115-4`, with equal waves and invented losses of four meters behind the intact reef and two behind the broken reef. Require revision of both models using the newly available records and a judgment supported by the second shore comparison. Accept explanations that preserve the possible protective mechanism while acknowledging the conflicting evidence. Update the home route too. |
| `docs/courses/biology/u08-1.md:14,42-46`; `data/plans/biology/items.csv:717` | FIRM | content | E116 asks for an oxygen **loop**. The section defines feedback as an effect returning to change an earlier part of the system. Its key ends with animals experiencing oxygen stress. Neither the supplied pond record nor the required answer connects that result back to an earlier variable. The numerical comparison is correct, but the keyed model is an open causal chain. The same problem originates in `s08.md:91`. | Correct the unit item first. Preserve the population contrast and nighttime balance. Supply a possible return mechanism, for example an observation that oxygen-consuming animals can leave these connected ponds when oxygen falls. Require the model to show how their departure could reduce local oxygen consumption and slow further depletion. Keep the animal response conditional. Update the section, item, key and repair together. |
| `courses/biology/u08-1/accounts.md:13`; `docs/courses/biology/u08-1.md:133` | SOFT | content | The account compresses soil formation, colonization and subsequent diversification into one causal statement. B8-3 describes nutrient release and support for larger plants. B8-7 supports the role of soils in land-plant evolution. The more specific contribution of nutrients to diversification is less clearly distinguished from the broader mechanism. | Use “Microbes helped form soils that supported the evolution of land plants. Over time, many different kinds of land plants evolved.” Retain the separate prediction about root retention. |
| `data/plans/biology/sources.csv:50`; `docs/courses/biology/s08.md:144` | SOFT | other | The source row names Catling and Zahnle as the replacement mineral reference, while the unit still directs the reader to Goto and colleagues. Both support the mineral reasoning, but the provenance is ambiguous. | Identify Catling and Zahnle as the current primary mineral reference in unit field 10 and retain Goto and colleagues as supplementary evidence for the limits of the inference. |

**Counts:** 3 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s08-P115-4`, and `wrongs.csv`, corresponding row. Require the new shore comparison, both revised mechanisms and evidence for the judgment. Replace the sample with the new losses and their conflict with predicted protection.
- `ledger.csv`, day 115, add the second invented shore comparison and the new oxygen sample-ordering case. Add a practice item and corresponding wrong-answer row for the independent G retry.
- `items.csv`, `s08-X116`, and `wrongs.csv`, both E and F rows. Following the unit correction, include the return mechanism in the stem, answer, required steps and samples. Update the matching day 116 case in `ledger.csv`.
- `ledger.csv:1152`, align the soil explanation with the revised account.

**For the layer above:** `docs/courses/biology/s08.md:91` needs the E116 correction described above. The stated reciprocal direction between life and water does not by itself close the requested oxygen loop. Section line 14 and `d115.md:45` establish the distinction. Preserve `days.csv:117`'s population-comparison goal and `s08.md:104`'s fresh disturbance requirement. Reconcile the mineral reference in field 10 as noted.

**For the layers below:** Carry the three section findings into `d115.md:43-65,82-84` and `d116.md:67,83,95`. The separate day-level findings follow.

**Checked / not checked:**

- Read the section plan, every non-day piece, the four days, unit plan, relevant frame and scope lines, defaults, question-writing rules, item and wrong-answer rows, ledger, source and materials records. Checked the drawing code, including the earlier Separated coasts maps.
- Verified the mineral reasoning against B8-1, [Catling and Zahnle](https://faculty.washington.edu/dcatling/Catling2020_and_Zahnle_Archean_Atmosphere_Review.pdf), and the unit's [Goto and colleagues](https://eprints.whiterose.ac.uk/id/eprint/232288/9/s43247-025-02841-w.pdf). B8-8's [USGS meteorite dating reference](https://www.usgs.gov/observatories/yvo/news/when-earths-history-did-yellowstones-volcanism-begin-lets-look-calendar-find) supports the approximate Earth age in its indexed passage. The direct page did not open. The [USGS geological time reference](https://pubs.usgs.gov/gip/geotime/editors.html) independently supports the value.
- Checked B8-3 [soil formation](https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/the-nature-of-soil/how-is-soil-formed/en/), B8-4 [reef protection](https://oceanservice.noaa.gov/facts/coral_protect.html), B8-5 [coral symbiosis](https://oceanservice.noaa.gov/education/tutorial_corals/coral02_zooxanthellae.html) and B8-7 [Earth-life interactions](https://www.nextgenscience.org/pe/hs-ess2-7-earths-systems). The invented measurements are classroom records.
- The need-driven inheritance misconception is marked from memory in the plan and error register. I made no finding about its frequency.
- Mechanical checks, timing and handoff audits were excluded by the narrowed reader assignment. No unsafe activity emerged from the question review.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine pieces, the unit plan, the applicable course rules and ledger rows, and the receiving pages for promised work. The section preserves the main instructional sequence and the four exit cases. Two FIRM findings remain concerning the second opportunity after an unsuccessful repair and the recorded lifespan of the class record.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-1.md:50,55-56,109-112,133-137,157-160` | FIRM | handoff | The plan promises each student one retry. For E113 error E, E114 error F and E115 error E, it schedules guided correction followed by inspection of the repaired work. It gives a learner who still misses the repair no independent second attempt. The receiving pages repeat this omission. The G repair at line 57 and pond repairs at line 59 demonstrate the distinction between guidance, retry and checking. | Divide each existing five-minute opening repair into two minutes of guidance, one minute of independent reconstruction on the returned slip if needed and two minutes of checking. For E113 redraw trapping through attachment habitat. For E114 cancel matched flows and show the balance after burial. For E115 redraw the thread-to-surface-to-rooting path while retaining the loose-ash branch. Keep the later inspections and the separate G repair. Carry these directions into days 114-116 and the three handback notes. |
| `record.md:8-15`, `materials.csv:174` | FIRM | handoff | The class record names exits through day 123 and scoring on day 122. Its material row ends on day 116. Days 117-123 all name this same record in `leans_on`, including `d122.md:18` and `d123.md:18`. A materials list generated from `used_days` drops the record before its scoring day. | Extend the existing Life and Earth class record row through day 123. Keep the separate Map observations sheet and its day 117 endpoint. |
| `u08-1.md:42`, `s08.md:91`, `items.csv:717` | SOFT | other | The pond question and numerical evidence agree, but the explanatory sentences in the unit plan differ from the section and item wording. Both versions support the same response. | Use the unit plan's three oxygen and animal relationships in the same wording in the section and item, retaining the existing question, counts and error letters. |
| `u08-1.md:187`, `s08.md:15,144`, `sources.csv:50` | SOFT | other | The section directs the writer to the unit's mineral reference. The unit names [Goto and colleagues](https://eprints.whiterose.ac.uk/id/eprint/232288/9/s43247-025-02841-w.pdf), while B8-1 explicitly identifies [Catling and Zahnle](https://faculty.washington.edu/dcatling/Catling2020_and_Zahnle_Archean_Atmosphere_Review.pdf) as its replacement. The reference trail is ambiguous. | Identify B8-1 by name and ID in the section's drawing instructions and reconcile the replacement reference with the unit's source entry. |

**Counts:** 2 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `materials.csv:174`, Life and Earth class record, change `used_days` to `113 114 115 116 117 118 119 120 121 122 123`.
- `handbacks.csv:162-164`, preserve the existing days, parts, minutes and letters. Add the respective independent reconstruction and the two-minute guidance, one-minute retry, two-minute check sequence described above.
- `items.csv:717`, `s08-X116`, for wording consistency only, replace the three explanatory sentences after the reference counts with the wording at `s08.md:91`. Retain the invented-case label and existing final question.

**For the layer above:** Reconcile the source attribution at `s08.md:15,144` with the replacement mineral reference in `sources.csv:50`. The discrepancy concerns which reference the record uses. I did not establish a scientific error in either source.

**For the layers below:** Carry the three independent retries into the receiving openings on days 114-116. Restore the missing student sentence frames and the home retry materials described in the days report. Day 117 also needs the two promised pond retries.

**Checked / not checked:**

- Checked the section's day blocks, questions, contrasts, retained models, paper routes, repair letters, shortened routes and evidence transfers against the unit plan and applicable CSV rows.
- Checked the readiness piece against the actual day 112 maps and separate observation sheet. The two findings remain separate through day 117.
- Checked the day 113 argument frame against its reuse in `u08-2/argument.md:11` and `d120.md:43`. The wording agrees.
- Both verbose day-shape reports produced no finding for this section or its four days. `frame.py check biology` reported zero failures.
- The full lesson check stopped because the sandbox had no writable temporary directory. Direct read-only lesson checks on all nine pieces and four days returned no failures. Printed page fit remains unchecked.
- This was the assigned handoff read. I did not independently adjudicate scientific sources, question quality or classroom timing. The source links above identify the conflicting repository citations. No finding rests on outside factual recall. The plan itself marks the need-driven inheritance misconception as from memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:biology:8.1": {"courses/biology/u08-1/accounts.md": "83eb07dc93a5ee0f", "courses/biology/u08-1/bands.md": "71beafb898cd7bf6", "courses/biology/u08-1/disturbances.md": "a85ddcc0ea41d51e", "courses/biology/u08-1/family.md": "6e9a0f73df045374", "courses/biology/u08-1/minerals.md": "ce8cb69bd9b98d2a", "courses/biology/u08-1/opener.md": "894c663cb06a224e", "courses/biology/u08-1/oxygen.md": "e2ef81efc8d7c576", "courses/biology/u08-1/readiness.md": "19242ff63394ecf5", "courses/biology/u08-1/record.md": "f83885b1ac5385a6", "docs/courses/biology/u08-1.md": "ab9ac681e95073cd"}} -->
