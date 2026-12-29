STATUS: FAIL
Line: days chemistry 6-10

## Reader: clock (its own verdict: fail)

I read all five days in order, the section plan and its ten supporting pieces, the unit plan, relevant course rules, earlier materials and matching ledger rows. I walked the full and shortened lessons for one teacher and 30 students, including repairs, retries, paper distribution and collection. All five days total 50 minutes on paper and both shortened routes total 45. Three FIRM findings remain. Day 8 undercounts the work of checking two answers per board. Day 10 repeats that problem on its shortened route and leaves a substantial gap in the individual feedback activity.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/chemistry/u01-2/d008.md:47-49 | FIRM | timing | The second four-minute round requires checking two separately labeled numbers on every board and both numbers again on corrected boards. At three seconds per mark, the first scan costs 30 × 2 × 3 = 180 seconds. Ten corrections cost another 60. Adding the specified 30 seconds to answer gives 270 seconds before explanation or correction, already 30 over the 240 available. If everyone revises, the minimum becomes 390 seconds. Both shortened routes retain this round. | Keep both written numbers and explanations. During the existing first minute, have students prepare a small response grid on their model sheets with shared-pair count on one axis and electrons per chlorine on the other. Have each show one large mark at the intersection representing both answers. Scan that mark for 90 seconds and recheck corrected marks for 30 or 90 seconds. Keep the remaining 90 or 30 seconds for explanation and correction. |
| courses/chemistry/u01-2/d010.md:42,62,96 | FIRM | timing | The shortened Teach route combines two checks that the full lesson correctly counts separately. The ratio and arrow require 30 × 2 × 3 = 180 seconds. Ten corrected forecasts require 60 seconds. The specified sequence therefore takes 75 + 180 + 15 + 60 + 30 + 60 = 420 seconds against 300. The later check repeats the same undercount. Minutes four and five offer 120 seconds for 180 seconds of initial checking plus 60 seconds of rechecking. This is the route required when the five-minute repair stays. | Keep both forecast components. In shortened Teach, scan the electron arrow as the visible reason before revealing the record, allowing 90 seconds and 30 seconds for ten corrected arrows. Have students retain their written ratios. During independent work, reserve minutes four through eight for the complete forecast review, with 180 seconds to inspect both marks, 60 for students to correct and 60 to recheck ten forecasts. Students continue their atom accounts throughout. Keep the first three minutes for outstanding links and all twelve minutes of individual work. |
| courses/chemistry/u01-2/d010.md:48-52 | FIRM | one-adult | The eight-minute return of R reserves one minute for distribution and seven for identifying one revision site and noting one next step. The teacher's complete scan takes 30 × 3 = 90 seconds. Even allowing a student two minutes to read the cue and locate the site, two minutes to describe the next step, and 30 seconds to file, that accounts for 270 of 420 seconds. A student with a clear cue has at least 150 seconds without further named work. The original cannot be revised yet. This breaks the requirement for work lasting through the teacher's group or individual checks on both paths. | Keep the one-minute return and all seven feedback minutes. Give one minute to read and flag the site, two to describe the intended change while the teacher scans, two to identify the supporting evidence elsewhere in the model or notebook, and two to write how the student will check the revision on day 13 and file the original. Keep all planning in the notebook and the original intact. |
| courses/chemistry/u01-2/d006.md:41-45 | SOFT | timing | Launch uses 10 + 90 + 20 = 120 seconds before the eight-minute oxygen sequence. The latter uses 180 + 90 + 30 + 180 = 480 seconds. That consumes all 600 seconds. The card contrast and product explanation fit only if embedded in the stated intervals. | State that the card comparison occurs during the 20-second contrast and that the three-minute prediction interval includes the product definition and table demonstration. |
| courses/chemistry/u01-2/d007.md:42 | SOFT | timing | The initial arrow scan allows two seconds per student. The stipulated glance rate needs 30 × 3 = 90 seconds instead of 60. Ten corrected arrows need another 30 seconds. The ten-minute Teach block can absorb the difference. | Specify 90 seconds for the first scan and 30 seconds for ten corrections. Use the remaining seven minutes after the first minute and both scans for the contrast and instruction. |
| courses/chemistry/u01-2/d009.md:40-44 | SOFT | timing | Three seconds per paper is tight when the teacher must distinguish a testable written property from a vague resemblance. Reading 30 short answers at five seconds takes 150 seconds, with another 50 for ten revisions. The ten-minute block still has room. | Allow 150 seconds for the first reading and 50 for ten revisions. Following the two-minute prediction, this leaves 280 seconds for the introduction, correction, forecast reveal and discussion. |
| courses/chemistry/u01-2/d009.md:56-58 | SOFT | one-adult | Other pairs have two specified speaking minutes in a five-minute repair. Checking the measurable feature and posting the question can fill the remaining three minutes, but the page leaves the division between teacher and pair work unclear. | Have each partner propose a comparison for one minute, then give pairs two minutes to write the measured quantity and conditions and one minute to check their proposal against the posted question. The teacher can finish the shielding group during that work. |
| courses/chemistry/u01-2/d006.md:13-14,75; d007.md:12-13,76; d008.md:13-14,75; d009.md:12-13,78; d010.md:12-13,78 | SOFT | other | The materials ledger does not explicitly account for the class record, teacher keys, marker and tape or the loose exit paper on the printer-free route. Day 8 names its loose papers in the header, but the other four days leave that alternative in the teaching directions. The underlying record, ticket questions and notebook paper exist, so this does not establish an impossible lesson. Counted once across the five days. | Add the class supplies and alternative paper quantities to the materials ledger. Name one separate half sheet per student on the printer-free route in the other four headers. Day 10 should specify that the half sheet is prepared with the reaction fold. |

**Counts: 3 FIRM, 5 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 6 | 0 | 2 |
| 7 | 0 | 1 |
| 8 | 1 | 0 |
| 9 | 0 | 2 |
| 10 | 2 | 0 |

The recurring materials finding is counted on day 6 only.

**Data fixes for the lead:** In `data/plans/chemistry/materials.csv`, add the following rows in existing column order, or incorporate their quantities into the corresponding existing supply notes.

```csv
class record,1,6 7 8 9 10,class file,room,One Unit 1 class record from section 1.1.,no
teacher keys,6,6 7 8 9 10,class file,room,One daily key and the separate sealed comparison key on day 8.,no
board supplies,1,6 7 8 9 10,question board,room,One marker and tape.,no
printer-free exit paper,6,6 7 8 9 10,folder,student,One separate half sheet each day. Prepare the reaction fold on day 10.,no
printer-free model record,8,8 10 13 14 15 16,folder,student,One named loose full sheet instead of the printed sulfur record.,yes 15
```

No changes to `days.csv`, `items.csv` or `handbacks.csv` are needed for the proposed timing fixes.

**For the layer above:** None. The section's allocated minutes can accommodate the recommended changes without reducing the required checks or the individual record work.

**Checked / not checked:**

- Checked every classroom part on the full route, the shortened route without the optional exchange and the shortened route retaining the repair. No once-a-week route is specified for this course.
- Checked the fifteen simultaneous pairs, individual scans, small-group repairs, persistent-miss retries, folder returns, folded evidence, separate collection of R and the comparison, and the no-printer alternatives.
- Checked the five home paths, totaling 35, 35, 38, 36 and 38 minutes respectively.
- Checked marking arithmetic. Thirty tickets at 16 seconds take eight minutes. Day 8's additional thirty records at 30 seconds take fifteen minutes, divided into two seven-and-a-half-minute batches as stated.
- Checked the paper-only handling arrangements. No live chemical work or unsafe handling was found.
- Ran the read-only course shape command. Mechanical reports and lesson gates were left to the other readers as the narrowed brief directs. Question validity, keys and cross-page promises were outside this assignment.
- Timing judgments use the supplied inspection rates and walkthrough estimates. No classroom trial was conducted. No outside factual claim or memory-based chemistry judgment was needed for these findings.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read days 6 through 10 in order, the section plan and all its pieces, the unit plan, the relevant earlier teaching and materials, and the supporting data. I independently solved all 38 item rows and checked the additional home and oral questions. Six FIRM findings remain. The principal problems are answers available during retrieval, a repeated scored drawing, and keys that require evidence or conclusions beyond what the student was asked to supply. The five days need a fix round before Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d006.md:35`, `items.csv:61` | FIRM | key | P6-1 asks students to mark sodium’s nuclear pull and label what reduces it. The returned Force sheet explicitly names the inward pull, distance and shielding at `u01-1/force.md:13-17`. Day 5 modeled that exact sodium drawing at `d005.md:41`. Day 6 returns the sheet and reviews the drawings before asking. Both required labels are available to copy, contrary to `lessons.txt:42`. | Have everyone draw and label the pull on a fresh, unmarked potassium sketch before opening the returned Force sheet. Then use the original sodium drawing for the planned repair. Change P6-1 accordingly. |
| `d007.md:34`, `items.csv:67` | FIRM | key | P7-1 asks for the nuclei in two batches of lithium oxide. P6-5 already required that exact doubled drawing, retained in the notebook at `d006.md:59-61`. The student can copy four lithium and two oxygen nuclei from yesterday’s work. The new charge check does not make the nucleus count fresh. This breaks `lessons.txt:44`. | Keep the doubled drawing for review. Start with a fresh reconstruction showing four lithium nuclei and one oxygen nucleus, with one site hidden. Ask which nucleus is missing, how the student knows and what the completed charge totals are. Reveal yesterday’s drawing after commitment. |
| `d007.md:84-85` | FIRM | key | The parent says “Both atoms count both electrons. Hydrogen fills at two, carbon at eight.” The very next question asks how many electrons one hydrogen counts. Its entire expected answer has just been spoken. This breaks `lessons.txt:37,41`. | After drawing methane and explaining that each line represents a shared pair, ask the hydrogen-count question. Give the two-electron explanation after the response. |
| `d008.md:41,59,65,93`, `sulfur.md:11` | FIRM | key | The contact component of R earns its own point under `s01.md:56`. The teacher models two pressed pages, marks the interacting outer regions and keeps nuclei apart. R then requests that same close-up and explanation. Day 5 also had students copy this exact inset at `d005.md:51`. The sulfur atom is fresh, but the separately scored contact component repeats the modeled case, contrary to `lessons.txt:43`. | Retain the page-contact teaching example. Give R a fresh contact situation, such as a raised ridge pressed against a flat surface. Require the student to locate the resisting region and show the nuclei and outer regions there. Update the record and P8 together. |
| `d008.md:57,117-119`, `items.csv:76` | FIRM | key | P8-5 requires that all three metals bubble. The assigned observation cards at `u01-1/observations.md:13` explicitly report bubbling for lithium and sodium, but describe potassium only as having the most vigorous reaction. The claim that all three bubble is scientifically supported by [C1S1, University of Washington](https://chem.washington.edu/lecture-demos/activity-series-alkali-metals-water). The student’s supplied evidence does not establish it. A student correctly explaining the common outer count and recorded order can miss a required key condition. | Before independent work, supply the additional sourced observation that potassium also bubbles. Alternatively, accept the common outer count and increasing recorded vigor as sufficient, with all three bubbling as optional supporting detail. |
| `d010.md:34-36`, `items.csv:82` | FIRM | key | P10-1 asks for **a** claim, observation and link from the gap record. Its required key accepts only the placement claim. An equally correct response is that the forecast was slightly low, the measured density was 5.91 against 5.90, and the difference is 0.01 g/cm³. That supplies all three requested parts. The unit plan at `s01.md:45` requires evidence-based argument, with no restriction to one claim. | Keep the open prompt. Require a defensible claim, an accurately reported observation and an explicit link. Retain the placement argument as one example and add the numerical comparison as another acceptable response. |
| `d006.md:45,49`, `oxygen.md:19` | SOFT | key | P6-4 follows the reveal of Li₂O and the explanation of its subscript. The physical charge construction still requires work, but the simplest composition is already visible. | Ask partners to justify neutrality by tallying positive and negative units before comparing their construction with the formula. |
| `d008.md:35`, `items.csv:72` | SOFT | key | P8-1 returns to the board’s sodium drawing after students have already marked shielding on that atom. The page does not specify whether those marks remain. | Specify a clean sodium outline with unmarked levels for the opening response. |
| `d009.md:52-62`, `items.csv:81` | SOFT | key | P9-5 includes filling the gap after the discovery panel, teacher explanation and public posting have supplied the placement. The independent melting-temperature inference remains genuinely new. | Treat filling the gap as the model update. Make the independent evidence the explanation of why the density match cannot settle the melting-temperature claim and what measurement would. |
| `d010.md:50,90`, `items.csv:84` | SOFT | key | P10-3 requires a relevant next step in addition to identifying the revision location. The classroom directions supply that demand, but the item itself and the home direction ask only for the location. | Add “Name one thing you will check there” to the stem and home instruction. Keep the actual revision for day 13. |

**Counts: 6 FIRM, 4 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 6 | 1 | 1 |
| 7 | 2 | 0 |
| 8 | 2 | 1 |
| 9 | 0 | 1 |
| 10 | 1 | 1 |

**Data fixes for the lead**

All item references below are in `data/plans/chemistry/items.csv`. Preserve the existing IDs.

- `s01-P6-1` — Change `stem` to “On the unmarked potassium sketch, draw the nuclear pull on the outer electron. Label what reduces that pull.” Retain the inward direction, distance and inner-electron shielding in the key.
- `s01-P7-1` — Change `stem` to “A drawing of two batches of lithium oxide shows four lithium nuclei and one oxygen nucleus. One more nucleus is hidden. Which kind is missing? Explain and check the completed charge totals.” Require one additional oxygen nucleus, the two-to-one ratio, four positive and four negative charge units and zero net charge in `answer`, `steps` and the meeting sample.
- `s01-P8` — Replace the last two sentences of `stem` with “A raised ridge presses against a flat surface. Draw a close-up where they meet. Label what resists further compression there.” Update the contact component of `answer`, `steps` and the meeting sample to locate the interaction at the ridge, retaining the electrical explanation and separated nuclei.
- `s01-P8-5` — If the observation remains unchanged, revise `steps` to “Needed for has it: All three metals have one outer electron. Recorded vigor increases from lithium to sodium to potassium, so the order does not establish different outer counts. | Extra, never required: All three bubble.” Align `answer` and the meeting sample.
- `s01-P10-1` — Replace `steps` with “Needed for has it: A defensible claim about the gap record, an accurate supporting observation and an explanation of how the observation supports the claim.” Keep the existing example and accept other supported claims in `answer`.
- `s01-P10-3` — Add “Name one thing you will check there.” to `stem`.

**For the layer above**

None. The unit’s scientific goals and scoring relationships can be preserved. The suggested changes concern how the days elicit evidence.

**Checked / not checked**

- Checked all 38 item rows, their answers, required look-fors, samples, associated wrong-answer rows, home questions and relevant earlier teaching. Checked the printed diagram descriptions and charge symbols directly in the source files.
- Checked the six exit prompts individually. E6a, E6b, E7, E8, E9 and E10 have defensible answers and prior teaching. The folded magnesium reaction record supplies the ion evidence and the three requested revision fields. The sulfur record has the separate contact-component finding above.
- Verified water behavior and the oxygen example against [C1S1, University of Washington](https://chem.washington.edu/lecture-demos/activity-series-alkali-metals-water) and [C1S11, Purdue University](https://chemed.chem.purdue.edu/genchem/topicreview/bp/ch9/active.php). Verified the historical prediction of 5.9 and listed density of 5.91 g/cm³ against [C1S2, Royal Society of Chemistry](https://periodic-table.rsc.org/element/31/gallium).
- Checked atomic structure and periodic reasoning against [C1S3](https://openstax.org/books/chemistry-2e/pages/2-3-atomic-structure-and-symbolism), [C1S4](https://openstax.org/books/chemistry-2e/pages/6-4-electronic-structure-of-atoms-electron-configurations), [C1S5](https://openstax.org/books/chemistry-2e/pages/6-5-periodic-variations-in-element-properties), [C1S7](https://openstax.org/books/chemistry-2e/pages/18-1-periodicity), [C1S8](https://openstax.org/books/chemistry-2e/pages/18-12-occurrence-preparation-and-properties-of-the-noble-gases) and [C1S17](https://openstax.org/books/chemistry-2e/pages/2-5-the-periodic-table). Independently confirmed the sulfur and selenium removal ranking with [NIST ionization energies](https://physics.nist.gov/cgi-bin/ASD/ie.pl?at_num_out=on&e_out=0&el_name_out=on&format=0&order=0&spectra=H-Ds+i&submit=Retrieve+Data&units=1).
- Checked bonding, formulas, conservation and contact-force reasoning against [C1S6](https://openstax.org/books/chemistry-2e/pages/7-2-covalent-bonding), [C1S9](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations), [C1S10](https://openstax.org/books/chemistry-2e/pages/20-1-hydrocarbons), [C1S13](https://openstax.org/books/chemistry-2e/pages/7-1-ionic-bonding), [C1S14](https://openstax.org/books/chemistry-2e/pages/7-3-lewis-symbols-and-structures) and [C1S15, PS2.B](https://www.nextgenscience.org/topic-arrangement/hsstructure-and-properties-matter). The constructed records are identified as invented. No scientific finding rests solely on memory.
- Ran `dayshape.py shape --course chemistry` for context. Mechanical checks, timing and handoff review were excluded by the narrowed assignment. No rendered pages, earlier reviews or git history were opened. No files changed.
- No unsafe student activity found. Classroom and home chemistry work uses paper records.

**Fixed and re-checked:** none (a contributor read; the lane’s fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 6 through 10 in full against the section plan, all ten section pieces, the unit plan, the applicable course rules and the chemistry ledgers. I traced incoming work from day 5 and outgoing work into the section 1.3 plan. The ordinary sequence preserves the main investigations, all six exit questions and the private sulfur record. The days are not ready for final read. The principal faults concern promised repairs, the shortened calendar, discrepancies between the evidence claimed and collected, and the mechanical disagreement between the section plan and its days.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-2.md:81,87-88,107,113-114,159,165-166,184,191` | FIRM | mechanical | Both requested shape reports flag days 6, 7, 9 and 10 in the section plan. The plan places Share before On your own. The actual days use Partners there, and the first three also replace the preceding Groups with Partners. The four `drop_first` instructions consequently name different parts. Day 5's `Tomorrow` at `d005.md:103` still directs the teacher to Share. This is one repeated disagreement. | Have the lead reconcile those four plan blocks with the permitted investigation order. Name the actual paired work and the five-minute Partners repair separately, preserve the existing repair minutes, and synchronize `drop_first` and the incoming day 5 direction. Do not move the repairs past the work they prepare students to do. |
| `days.csv:7,11` | FIRM | lost | The goal-to-item claims exceed what the named exits collect. Day 6 assigns metal reactivity to `s01-X6a`, which asks only about first removal, and oxygen reactions using outer electrons to `s01-X6b`, which supplies charges and asks only for a ratio. The section explicitly distinguishes removal from reactivity at `u01-2.md:11`. Day 10 assigns the sodium-chlorine prediction and comparison to `s01-X10`, which instead asks about magnesium. The actual sodium comparison is `s01-P10-2,4,5`. `data/plans/README.md:76` makes naming an item a claim that it asks for that goal piece. | Preserve the prescribed transfer exits. Have the lead reconcile the evidence trace with the actual prediction and comparison records, including the relevant unit assessment evidence. Where the trace requires exit evidence, provide an independently judged exit component for the missing relationship rather than claiming it from a different question. |
| `s01.md:88`, `u01-2.md:44`, `d006.md:35,55`, `d007.md:34,56`, `d008.md:35,53`, `d010.md:34-36,56` | FIRM | handoff | The unit and section promise the most common error affecting more than a third of the class the opening repair. The pages fix the opening to a particular error regardless of prevalence. For example, if 18 students show E and none show M on day 7, day 8 still assigns E to Partners and opens with the M repair. The same problem applies to L on day 6, D on day 7 and H on day 10. | Give each preceding Tomorrow a selection rule based on the largest pile. On each receiving page specify the corresponding opening contrast and the alternate five-minute Partners contrast, with the two groups kept distinct. Reflect that conditional routing in `handbacks.csv` and preserve it on the short path. |
| `d006.md:102`, `d007.md:60` | FIRM | handoff | Day 6 promises persistent misses a retry in minutes three and four of day 7 independent work. Day 7 reserves those minutes exclusively for D. The earlier check for the ratio group merely counts three positive and three negative sites already supplied in a crystal crop. It never asks that group to balance unequal charge magnitudes again. `wrongs.csv:104` identifies the reversed aluminum-to-oxide ratio specifically. | Use minutes one and two for a fresh unequal-charge construction by students still missing the ratio. Require them to provide both counts and verify zero net charge. Keep minutes three and four for the D retry, route a student with both misses to one priority retry, and correct day 6's Tomorrow accordingly. Give the new retry an item row and a handback row. |
| `u01-2.md:48-50`, `d008.md:35-41,47-59` | FIRM | lost | The section promises day 8 contrasts for A, B and C. The day reviews shielding, bonding, contact and the crystal boundary. It never puts two nuclei with equal proton counts and different neutron counts at one address, and it does not explicitly establish the promised particle-location and column-total contrasts before R. The first integrated atom task is the independently collected sulfur record. | Use the existing non-sulfur drawings in Teach for the location and column contrasts. Include two versions of one non-sulfur nucleus with the same proton count and different neutron counts, and have students identify their common address. Preserve the separate contact example and keep sulfur out of the review. |
| `scope-and-sequence.md:265-271`, `d007.md:91-93`, `d008.md:91-93` | FIRM | handoff | The shorter-year route folds day 8 into day 7 and expressly retains unfamiliar-element justification. Neither page gives that route. Both short versions save five minutes individually. Following the calendar as printed removes the separate comparison exit, the creation of R, its feedback chain and the day 8 repair of day 7's exit. R is subsequently scored under `s01.md:56`. | Have the lead supply a coordinated shorter-year route naming the retained comparison, R, comparison folds, plain table, observation cards, separate exit and subsequent handbacks. If those obligations cannot fit the retained meeting, replace this calendar fold with a genuinely unassessed consolidation day. Keep the canonical day numbering. |
| `u01-2.md:214`, `d009.md:82-89` | FIRM | handoff | The home routine requires the learner to record a reason before the parent opens a fold. Day 9 directs the parent to obtain a property prediction and uncover the density forecast. Neither that direction nor the prediction space at `gap.md:17` requires the reason first. The later challenge question comes after the forecast. | In the nine-minute Forecast part, require a written property prediction and a reason from the column position before either disclosure. Have the parent check both before opening the forecast. |
| `d009.md:105`, `u01-2.md:56,191`, `d010.md:56,62` | FIRM | handoff | Day 9 promises students showing H a comparison of the earlier prediction with what the later report actually tested. Day 10 checks the density link on a successful prediction. A student can complete that link while still maintaining that a trusted but contradicted arrangement must stand. The subsequent check revisits the same links. There is no second attempt at revising a contradicted claim, as required by `lessons.txt:26`. | In Partners, give the H group an earlier trusted claim and a later result that conflicts with it. Require students to mark the tested condition and revise the affected claim. Reserve a named independent minute for a fresh H retry for persistent misses, replacing part of the existing link recheck. Record both routes and their item IDs. |
| `u01-2.md:31,33,35`, `items.csv:9-11`, `sulfur.md:11` | SOFT | content | The three quoted prompts have drifted. E7 now specifies one nitrogen atom and only nitrogen-hydrogen bonds. R adds the symbol S in the ledger. E8 explicitly asks for both outer counts in the ledger. The intended relationships and keys remain recognizable, and the day pages use the ledger versions. | Synchronize the section quotations and the sulfur sheet with the complete ledger stems, retaining the additional conditions and the explicit outer-count demand. |
| `d006.md:102`, `u01-1/record.md:9,15`, `scripts/lesson.py:3773-3783` | SOFT | handoff | The teacher must record the two day 6 decisions separately. The record generator sees one teacher-judged exit and one keyed exit, so its separate-item heading rule does not apply. Two available look-for cells under E6 do not identify which is the ratio decision. | Explicitly label the two day 6 record cells as the trend explanation and the neutral ratio, or add that mapping to the record instructions. |
| `d008.md:79-89`, `key-comparison.md:11-15` | SOFT | handoff | The home adult is asked to write a private cue on R. The named comparison key covers the three comparisons only. The home block does not reference `s01-P8`, so the generated home answers do not supply its look-fors. | Supply a parent-only reference for the sulfur record's four relationships, with directions to give one private cue after the independent record is complete. |

Counts: **8 FIRM, 3 SOFT.** Repeated findings are counted once at their first affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 6 | 4 | 1 |
| 7 | 1 | 1 |
| 8 | 1 | 1 |
| 9 | 2 | 0 |
| 10 | 0 | 0 |
| **Total** | **8** | **3** |

Day 10 is also affected by the shared mechanical, evidence-trace and repair-routing findings, and receives the failed H handoff from day 9.

**Data fixes for the lead**

- `handbacks.csv:6-9,13,34` should identify the largest qualifying error as the opening repair and the other assigned contrast as Partners, with five minutes per occupied repair slot. Preserve the existing separate D and E retries at rows 33 and 35.
- Add a day 6 to 7 handback for `s01-X6b retry`, On your own, two minutes, minutes one and two, checking a fresh unequal-charge ratio. Add the matching practice item and wrong-answer row.
- Add a day 9 to 10 H repair and independent retry with distinct item IDs and named minutes. Keep the returned gap record and layouts together.
- `days.csv:7,11` require the evidence-trace decision above. The existing `shows` format accepts exits and end-of-unit items only. Simply substituting the practice IDs would fail `scripts/plan.py:519-524`.
- No change to the sulfur record's canonical `used_days` or its day 10 distribution and review rows. `handbacks.csv:29,10` correctly allocates one minute plus seven minutes.

**For the layer above**

- Correct the four section-plan role sequences and their `drop_first` entries identified in the mechanical finding. The day files themselves produce zero engine findings.
- Resolve the day 8 calendar fold against `s01.md:52,56,185` and `scope-and-sequence.md:267-271`. The current fold removes the meeting that creates a four-point assessment record and receives day 7 feedback.
- Reconcile the day 6 and day 10 goal-to-item claims without reducing the required relationships or disclosing the reserved assessment cases.
- In the receiving section, retain distinct E and G work on day 11 and specify the subsequent retry for each persistent miss. `u01-3.md:106,109-110` provides the initial contrasts, but the day pages do not yet exist to verify their implementation.

**Checked / not checked**

- Read the requested kit, section plan and pieces, five complete days, unit plan, applicable frame and sequence lines, defaults, engine and lesson rules, and relevant CSV rows. Checked the day 5 handoff and the receiving provisions in section 1.3.
- Matched all 38 day-specific item IDs to page references. All five home versions retain their prescribed exit questions. Checked paper, no-printer, short-period and shorter-year routes.
- Traced R from collection on day 8 through private feedback on day 10, conference and revision on day 13, finalization on day 14, selection and scoring on day 15, and planned return on day 16. Days 11 through 16 are unwritten, so their implementation remains unverified.
- Both `dayshape.py report` commands completed. Four in-scope plan findings, zero day-page findings.
- Full `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. `lesson_course.py chemistry 6 10` with printing disabled reported zero failures across the five days and ten pieces. `frame.py check chemistry` reported zero failures. Printed fit was not verified.
- This was the promises and mechanical read. Independent timing and blind question solving belong to the other readers. No outside factual claims required verification for these findings. No finding rests on memory. No unsafe physical activity was identified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:chemistry:10": {"courses/chemistry/u01-2/d010.md": "ee86f184891b4b99"}, "day:chemistry:6": {"courses/chemistry/u01-2/d006.md": "5f566331303a8506"}, "day:chemistry:7": {"courses/chemistry/u01-2/d007.md": "f67bfaee100dd16c"}, "day:chemistry:8": {"courses/chemistry/u01-2/d008.md": "198876b334fe3add"}, "day:chemistry:9": {"courses/chemistry/u01-2/d009.md": "6090240323c73ea8"}} -->
