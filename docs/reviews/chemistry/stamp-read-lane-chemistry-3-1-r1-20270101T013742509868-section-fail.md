STATUS: FAIL
Line: section chemistry 3.1

## Reader: clock (its own verdict: pass)

I read the section plan, all nine supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. The section can run in the allotted periods with one adult and six tables of five. The two cycle repairs can share work with the particle and plate corrections as planned. The section leaves enough flexibility to correct the timing faults introduced in the day scripts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/chemistry/u03-1/readiness.md:13 | SOFT | other | The insert says to attach both original drawings. They occupy the reverse of a single response panel, and the day provides neither a fastening supply nor a pocket. The existing folder makes the task possible without either. | Replace the instruction with “Keep the original day 31 sheet beside this insert in your folder. Leave your first marks visible.” Use the same filing instruction on day 32. |
| docs/courses/chemistry/u03-1.md:65,72,90,102 | SOFT | timing | Neither named first cut independently saves five minutes. The day 32 exchange runs concurrently with the repair. Day 33 reserves all five final group minutes for proposals, leaving no separate five-minute alternate cost example. | Specify that the short day 32 moves the intact-water trace into the first independent minutes. Specify that short day 33 replaces the five successive proposals with parallel written proposals and a timed consolidation onto the six table grids. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none.

For the layer above: none.

For the layers below: Day 32 needs a workable two-mark scan and continuous work for all five table members. Day 33 needs longer scans on both classroom paths, including time to consolidate the short-path proposals. See the days report.

Checked / not checked:

- Checked the section's 50-minute allocations, shorter paths, home paths, preparation, marking, repair branches, materials and physical handling.
- Checked the incoming day 31 papers and retry master and the receiving day 34 approval and repair arrangements.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course chemistry` successfully.
- No separate once-a-week schedule is specified. The course's shortened-year schedule folds neither day.
- Mechanical gates, question quality and broader curricular alignment were assigned to the other readers. No outside factual determination was needed for this timing read. Timing estimates are desk calculations, not classroom observations.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all eight non-day pieces, the unit plan, relevant course rules and ledger rows, and the earlier work students retain. Both exit panels present new cases that require students to apply what they learned. Three practice tasks need revision before the section is ready for final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u03-1/sections.md:37`, `items.csv:322` | FIRM | key | **s03-P32-3.** Both the sheet and the question say to mark the **pull**. The first required answer is that opposite regions attract. The direction supplies the decision that the section plan at line 70 calls a prediction. The plate instruction also asks students to label the material without explicitly asking for its physical state, which the key requires. | Replace both directions with “(a) Draw an arrow on each marked region showing the electrical force you predict. (b) Extend the sinking plate. Label the material above it and describe its usual physical state.” Retain the existing scientific criteria. |
| `docs/courses/chemistry/u03-1.md:69-73`, `items.csv:324` | FIRM | content | **s03-P32-5.** Students sketch the two mechanisms, discuss the same drawings, hear the limestone-removal explanation and compare the same routes in pairs immediately before independently comparing those routes again. Day 32 lines 51–59 implement this sequence. The independent case repeats the guided drawings and comparison, contrary to `lessons.txt` rule 46. | Keep the original sketches for subsequent revision. For independent practice supply two fresh views, such as a rain-fed hollow in exposed limestone and a water-filled joint in a cliff that freezes overnight. Ask students to compare the possible routes, label stores and possible changes, and identify an uncertain arrow. Reserve the calcium sample comparison for the exit. |
| `docs/courses/chemistry/u03-1.md:97-102`, `courses/chemistry/u03-1/grid.md:15-36` | FIRM | content | **s03-P33-5.** Groups propose observations and safeguards for every listed comparison, discuss repeats and trade-offs, and correct uncontrolled changes. The first member retains the completed group grid directly above the individual columns. No new case or decision distinguishes the individual's tested conditions, observations or repetitions from those just settled together. This breaks the independent-case requirement in `lessons.txt` rule 46. | Keep the approved quantities and safety limits. Give the individual columns a new constraint for each comparison. For example, the soil test needs an observation when grains travel beyond the marked distance, and the chemical test needs an observation when bubbles cannot reliably be counted. Require each student to select and justify a usable observation, controls, resolution or category, and repeats under those constraints. Keep the confounded slope proposal unseen. |
| `docs/courses/chemistry/u03-1.md:106`, `items.csv:323` | SOFT | key | **s03-P32-4.** “Either explanation” assumes two competing explanations of one feature. Students may have proposed one mechanism for each of two different landscapes. The sample instead compares two explanations of the same gap. | Ask “Choose one visible feature. What are two different ways it might have formed?” Accept any two plausible accounts tied to that feature. |

**Counts: 3 FIRM, 1 SOFT**

**Data fixes for the lead**

- `items.csv`, `s03-P32-3`, replace `stem` with the two-part force and plate prompt above.
- `items.csv`, `s03-P32-5`, revise `stem`, `answer`, `steps` and the passing `samples` entry for the two new landscapes. Retain the comparison, storage, possible change and uncertainty requirements.
- `items.csv`, `s03-P33-5`, revise `stem`, `answer`, `steps` and the passing `samples` entry for the changed observation constraints. List the two controlled contrasts and required decisions explicitly. The present passing sample never identifies what changes in either test.
- `items.csv`, `s03-P32-4`, revise `stem` as suggested if the SOFT is taken.
- Record the new practice cases in the section's `ledger.csv` case rows. Leave the reserved exit cases at lines 521 and 523 unchanged.

**For the layer above:** None.

**For the layers below:** Revise the corresponding classroom, student and home practice directions on days 32 and 33 with the section fixes. The separate day findings follow below.

**Checked / not checked**

- Read the original drawing code, captions, labels, fold instructions, answer criteria and retained work. The hillside diagram supports the proposed transfer without printing its cause. The day 33 exit gives the confounded conditions without supplying the repair.
- Checked geological and molecular claims against [Solution Caves](https://www.nps.gov/subjects/caves/solution-caves.htm), [Weathering](https://www.nps.gov/subjects/erosion/weathering.htm), [Water as a solvent](https://www.usgs.gov/water-science-school/science/water-qa-why-water-universal-solvent), [Water and steam FAQs](https://iapws.org/faqs/faq1), [Covalent bonding](https://openstax.org/books/chemistry-2e/pages/7-2-covalent-bonding) and [Magma and magma formation](https://opentextbc.ca/physicalgeology2ed/chapter/3-2-magma-and-magma-formation/).
- Checked the planning limits against unit field 8 and [secondary-school laboratory safety guidance](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf). Both days are paper-only. No unsafe student procedure found.
- The anticipated errors are identified as from memory in the plan. No finding above depends on an externally unverified scientific claim.
- Mechanical checks, timing, engine compliance and hand-offs were outside this reader's assignment. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining lessons needed to trace the handoffs. The section is not ready for final reading. The principal faults are the investigation order, overlapping repair allocations, a changed repair contrast and contradictory instructions for a sheet students must retain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-1.md:72-73` | FIRM | mechanical | Both day-shape reports flag day 32. Share precedes On your own, contrary to `DEFAULTS.md:6` and the chemistry investigation shape. `d032.md:53-59` repeats the order. | Move the ten-minute On your own block before the five-minute Share block in both files. Preserve the assigned support and the eight-minute exit. |
| `u03-1.md:31-39,94-96` | FIRM | handoff | `s03.md:39,190` reserves ten minutes per readiness gap and places retrieval repairs in the subsequent planning interval. The section assigns A and B ten minutes each, C and D five each inside those same intervals, and E another five inside A. That promises 35 repair minutes in 20. A student with several misses cannot take parallel alternatives. `lessons.txt:18` prohibits sharing repair slots. | Protect the two complete readiness intervals. Move C and D into distinct, timed planning activities as field U6 specifies. Give E its own priority repair and explicitly route students who also need the water repair. Reconcile the day, opener, handback and short path before retaining the allocation. |
| `u03-1.md:40-41` | FIRM | handoff | The promised day 34 M contrast holds the container fixed while contents change. `u03-2.md:44` instead names moisture versus slope. `d034.md:40-42` and `items.csv:330` use airflow and starting water amount. The section also assigns M and O the same five minutes despite `handbacks.csv:85` specifying one priority retry. | Agree on one fresh M contrast across both sections and the receiving item. Use the day 34 airflow example with matched containers and starting amounts. Assign the priority repair at opening and the other to the separately protected follow-up, with an explicit short-day location. |
| `cards.md:13` | FIRM | handoff | “Cut on the gaps” directs students to cut their own copy. `d033.md:14,24,109` backs that copy with Comparison grid and requires the individual pictures to remain attached for numbering. Cutting destroys the reverse-side planning record needed through day 37. | Remove the cutting direction from the student sheet. Put it in teacher preparation for separate reusable sets only. Tell students to number the six attached pictures. |
| `grid.md:13-21` | FIRM | safety | `u03-1.md:102` promises the fixed safety limits from `s03.md:116-122` on the grid. The grid substitutes an unspecified apron and suitable gloves, omits the fixed nonlatex and nitrile requirements, dust prohibition and eyewash condition, and leaves out the separation of vinegar from cleaners. This is the sheet students use to propose safeguards. | Put those fixed limits on the grid. State that the adult verifies facilities, materials and the pilot before practical release, with records used when requirements are unmet. |
| `readiness.md:13` | SOFT | handoff | The insert says to attach both originals. `d032.md:35` says to slip them into the insert, and the materials list supplies no fastener. The two originals are on one reverse sheet from day 31. | Say to file the intact two-sided day 31 sheet with the insert, keeping both drawings visible when opened. |
| `u03-1.md:31` | SOFT | other | “Above ten of thirty” gives the right threshold for thirty students, but the day and opener use the portable more-than-a-third rule. | Use “more than a third of the class, counting nearly and not yet together” throughout. |

Counts: 5 FIRM, 2 SOFT.

**Data fixes for the lead:** In `wrongs.csv`, add the missing C example for `s03-P32-3` alongside the existing D example at line 403. Use `shown` = `Like charge regions attract.`, `error` = `C`, blank `compute` and `value`, and `note` = `Orient opposite partial-charge regions on day 33.` Keep the existing C example for `s03-P33-2`. Retain the one-priority-retry requirement in `handbacks.csv:84-85`.

**For the layer above:** `s03.md:27` says no day 31 lesson or Tomorrow line exists. Replace that obsolete statement with the actual handoff in `d031.md:99-101`, including the one-minute front retry, separate drawing cues and day 33 cycle repairs. The current lesson and `handbacks.csv:68-70` establish that handoff.

**For the layers below:** Restore the day 32 sentence frame, secure the later model revisions, provide second attempts, preserve the short-day grid record and supply the missing home and advance-preparation instructions detailed below. The mechanical fault is counted once above.

**Checked / not checked:**

- Read all nine section pieces, both days, the complete unit plan, relevant frame and scope lines, defaults, engine rules and applicable CSV rows.
- Matched the ten practice references and both exit stems. Both printed exit panels agree with their item rows.
- Both day-shape reports flagged the same day 32 ordering fault. No other section 3.1 shape fault appeared.
- The ordinary lesson check could not create a temporary directory. The browser-disabled check reported zero failures on all nine pieces and both days. The fallback frame check reported zero failures.
- This was the promises and mechanical read. Independent scientific source verification, blind solving, detailed classroom timing and rendered print inspection were outside this assignment. No outside sources or memory-derived factual claims were used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:3.1": {"courses/chemistry/u03-1/cards.md": "43629c2a01ae5d0b", "courses/chemistry/u03-1/family.md": "34046d3de5283cf9", "courses/chemistry/u03-1/grid.md": "efac6ac5eb52f457", "courses/chemistry/u03-1/opener.md": "29dc8eb9d15c608e", "courses/chemistry/u03-1/panel-32.md": "9d65eeaad2a8a6ce", "courses/chemistry/u03-1/panel-33.md": "52454cc2489faf0e", "courses/chemistry/u03-1/readiness.md": "a6e6cde6554b5451", "courses/chemistry/u03-1/record.md": "0d205a055fe40bf3", "courses/chemistry/u03-1/sections.md": "39043e534452078d", "docs/courses/chemistry/u03-1.md": "82896e9c628dd853"}} -->
