STATUS: FAIL
Line: section chemistry 3.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, both days, the unit plan and the relevant course rules and ledger rows. I walked the classroom and home schedules, including the shorter routes, for one adult and 30 students. The section needs one timing correction before final read. The five-minute planning block leaves no movement time for the largest small-group recheck.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/chemistry/u03-1.md:105 | FIRM | timing | The Groups allocation is 30 + 90 + 30 + 105 + 15 + 30 = 300 seconds. On the branch with ten missed links, the recheck alone costs 10 × 3 = 30 seconds, leaving zero seconds to move between papers at six tables. Even allowing the first scan's average half-second of movement per student gives 305 seconds. This affects every classroom route, including 45 minutes. | Give 30 seconds to the model, 85 to reading, 25 to linking, 105 to the first scan and parallel proposals, 15 to correction and 40 to rechecking. Total 300 seconds. Make the same change in d033.md:53-55. |
| docs/courses/chemistry/u03-1.md:98 | SOFT | one-adult | The 195-second walk allows 6.5 seconds per student. Two visible marks cost 30 × 6 = 180 seconds, leaving 15 seconds for movement. Reading the written return driver as well would exceed the allowance. | Specify that the teacher scans the rain arrow and facing signs only. Have everyone check the written driver against the correction in the final 30 seconds. |
| docs/courses/chemistry/u03-1.md:103,113; courses/chemistry/u03-1/readiness.md:19-27 | SOFT | timing | A student needing all five follow-ups must copy five dates and 17 cue words in 60 seconds, then file papers. This is tight for a slow writer, particularly when locating each assigned cue. | Have students circle needed rows on the insert and copy only the five applicable date and letter combinations into the notebook. Keep the insert with the notebook through day 39. |
| docs/courses/chemistry/u03-1.md:113; courses/chemistry/u03-1/cards.md:13 | SOFT | other | The preparation allowance includes separate reusable sets, but the Cycle cards material row describes only attached individual pictures. The attached-sheet fallback makes the lesson runnable. | Name six additional teacher copies of the upper picture block as the optional reusable sets, with one set per table. Keep all 30 student copies intact. |

Counts: 1 FIRM, 3 SOFT.

Data fixes for the lead: In `data/plans/chemistry/materials.csv:110`, append to the `cycle cards` note, “For optional reusable sets, cut six additional copies of the upper six pictures, one set per table. Otherwise point to the attached pictures.” If adopting the shorter cue-copying fix, change `cycle folder insert` at line 108 to `used_days = 32 33 34 35 36 37 38 39` and specify that it stays with the notebook through day 39.

For the layer above: none.

For the layers below: Day 32 needs a workable observation scan during Warm-up. Day 33 inherits the Groups recheck overrun counted here.

Checked / not checked:

- Checked the full 50-minute schedules, day 32 without Share, all three specified 45-minute arrangements on day 33, the protected 50-minute repair combination and both 40-minute home schedules.
- Checked preparation, marking, individual and group materials, the day 31 return papers, and the availability of the day 34 fallback record.
- Checked paper-only classroom safety and the requirement to use records when adult preparation or approval fails.
- Ran the read-only chemistry day-shape description. Mechanical reports, content and key judgments, and independent hand-off review were outside this reader's assignment.
- Timing estimates use the brief's rates and the printed directions. No classroom trial or external factual research was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

Read the section plan, all eight supporting pieces, the unit plan, relevant course rules and question records. The two exit tickets use fresh situations and support defensible answers. One practice key imposes an unstated starting point on a cycle, and one comparison prompt needs clearer agreement with its evidence.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u03-1/cards.md:13-25`, `data/plans/chemistry/items.csv:327` | FIRM | key | `s03-P33-3(a)` asks students to build a rock route from six pictures. The required key specifies a sequence “from breakdown through binding.” Neither the question nor the sheet specifies that starting point. A student can start with moving sediment, show settling, burial, packing and binding, then weathering after exposure, and supply movement as the next change. That is a valid cycle and fails the stated requirement. The [rock-cycle reference from CUNY](https://pressbooks.cuny.edu/gorokhovich/chapter/putting-it-together-rocks-and-the-rock-cycle/) confirms that the cycle has no fixed beginning. The sheet also requests a possible next change absent from the key. | Change the sheet and item (a) to “Start with exposed rock breaking down. Number the six pictures to show how its grains can become sedimentary rock. Name each process and suggest one possible change afterward.” Add a valid subsequent change to the key, accepting alternatives. |
| `courses/chemistry/u03-1/grid.md:23-24`, `data/plans/chemistry/items.csv:328` | SOFT | key | `s03-P33-4` asks which observations students trust. The grid supplies proposed conditions and a common observation time, with no observed results. The required key gives bubble presence as its example even though the teacher asks for a link between conditions and an underlined control. A valid matched link is possible without selecting bubbles. | Ask “Which two chip tests would let you compare liquids? Link them and underline one condition held constant.” Require the two carbonate conditions and one shared control. Keep bubble presence as an optional proposed observation. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s03-P33-3`, replace part (a) with the wording above. Retain part (b). Add “Give one possible later change, such as renewed weathering after exposure” to `answer` and `steps`, and include that change in the meeting sample.
- `items.csv`, `s03-P33-4`, replace `stem` as above. Set `steps` to “Needed for has it: Link carbonate in water with carbonate in vinegar. Identify a matched condition such as chip size, liquid volume or observation time. | Extra, never required: Propose bubble presence as the observation.” Align `answer` and `samples`.
- `ledger.csv:499`, correct the day 32 plate-model teaching pointer to `science-grade-6 u04-3 day 106` for the descending plate. Grade 7 day 145 line 53 describes uplift and transported gold. Grade 6 day 106 line 38 explicitly teaches plate descent.

For the layer above: none.

For the layers below: Day 33 needs a fresh independent water-pair case, detailed in the days report.

Checked / not checked:

- Checked the paired landscapes, partial-charge drawings, cycle pictures, plate sections, measurement scale, comparison grid, both exit panels, family note, opener, folder insert and record.
- Checked source rows C3S0, C3S1, C3S2, C3S7, C3S8, C3S9, C3S13 and C3S21 against [solution caves](https://www.nps.gov/subjects/caves/solution-caves.htm), [weathering](https://www.nps.gov/subjects/erosion/weathering.htm), [water polarity](https://www.usgs.gov/water-science-school/science/water-qa-why-water-universal-solvent), [water structure and hydrogen bonding](https://iapws.org/faqs/faq1), [the water cycle](https://www.usgs.gov/water-science-school/water-cycle), [sedimentary rocks](https://www.nps.gov/subjects/geology/sedimentary.htm), [laboratory safety guidance](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf) and [mantle melting](https://opentextbc.ca/physicalgeology2ed/chapter/3-2-magma-and-magma-formation/).
- The invented records are identified as practice cases. The anticipated student errors are marked from memory in the plan. No factual finding above rests solely on memory.
- Read drawing code directly. Mechanical gates, timing and hand-off review were assigned to the other readers.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the unit plan, the applicable course rules and ledger rows, and the receiving pages for the promised returns and repairs. The two exit panels preserve their intended questions, and the day 31 readiness handoff is intact. The section needs corrections before final reading because its persistent-error schedule conflicts with a later reserved repair, its dissolved-material repair loses a required comparison, and its approval process does not supply the individual approved plans later lessons require.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u03-1/opener.md:27-37`, `readiness.md:19-27` | FIRM | handoff | The opener assigns the persistent A retry to the three-minute missed-link review on day 39. `docs/courses/chemistry/u03-3.md:158` reserves the full opening for E38. `d039.md:35-40` uses the first two minutes for return and retrieval and the remaining three for the principal E38 gap. A student needing both repairs has no separate A attempt. The other dated retries B, E, C and D have corresponding drawing intervals on days 35-38, but the receiving instructions omit their specific checks. | Move A to the existing rain-arrow retrieval in day 39's second minute, using a prepared three-stage route on which the student marks intact water and the energy and gravity arrows. Preserve the three E38 repair minutes. Change the opener and insert together. Add the matching dated notebook checks to `d035.md:68`, `d036.md:69`, `d037.md:64`, `d038.md:64` and `d039.md:35`, including their shorter paths. |
| `docs/courses/chemistry/u03-1.md:39,97`, `courses/chemistry/u03-1/cards.md:27-35` | FIRM | lost | Unit plan `s03.md:87` specifies inlet and outlet particle diagrams for E. The section substitutes four dispersed marks on one water view. The sheet and `d033.md:37` never establish the two sampling positions or require students to account for the material between them. The promised inlet-to-outlet comparison is missing. | Give Cycle cards two labeled water views, inlet and outlet, and four identifiable marks to track. During the existing three-minute E task, have students show where the material goes between the views and check its continued presence in the final minute. Update the opener and day instruction to match. |
| `docs/courses/chemistry/u03-1.md:103,105,113`, `courses/chemistry/u03-1/grid.md:15-21,43` | FIRM | handoff | The plan produces six complete table grids for approval from thirty individual grids. `materials.csv:111` confirms that arrangement. Day 34 checks six grids, but `d036.md:39,45` requires thirty individual marks on approved grids, and `u03-2.md:23` gives each student an approved plan for the account. There is no step transferring the approved decisions or corrections from the six masters to the other 24 individual copies. | Give each table master an identifier and an approval decision. On day 34 return the six masters to their tables and have every student identify the applicable approved master on their own grid, transfer any required correction and retain the individual original alongside it. Require verification against the master before release. State which approved record accompanies each day 37 account. Preserve the records fallback for unresolved decisions. |
| `docs/courses/chemistry/u03-1.md:117` | SOFT | content | The quoted day 33 question ends at “compare?” while `items.csv:328` ends with “compare on your grid?” The intended comparison is unchanged. | Use the complete `s03-P33-4` stem in the section plan. |
| `docs/courses/chemistry/u03-1.md:100,105`, `courses/chemistry/u03-1/grid.md:17-21` | SOFT | handoff | `s03.md:190` expects groups to choose evidence amount and repeats. The upper grid names repeats, but the explicit decision about additional matched rounds appears only in the individual task. A table can finish the upper grid by repeating the minimum already supplied. | Make the fifth proposal explicitly state the group's proposed number of additional matched rounds and its reason. Keep each student's later independent decision separate. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead: Update `materials.csv:111`, retaining `made_day=33`, `used_days=33 34 35 36 37`, `per=student` and `scored=no`. Amend the note to specify six approved table masters, the master identifier and correction recorded on each individual grid, and retention of the original choices. Update `handbacks.csv:85` to name the return of the six masters and confirmation of each student's applicable decision during the five-minute opening.

For the layer above: `docs/courses/chemistry/s03.md:27` says no day 31 lesson or Tomorrow line exists. Replace that obsolete statement with the actual handoff from `courses/chemistry/u02-4/d031.md:99-101`, including the one-minute front retry, two separate drawing cues and day 33 cycle repairs. The current section correctly receives those promises.

For the layers below: Carry the revised E comparison and approved-grid route onto the days. Restore the moving-moisture review, the missing practice question and the short-path repeat check identified in the days report.

Checked / not checked:

- Read the complete section plan and all nine pieces, including both concealed panels, the family note and the assessment record.
- Traced the known A, B, C, D, E, M and O repairs, individual planning records and later unit-assessment selection.
- Both day-shape reports completed. Neither named section 3.1 or its two days.
- The full filtered `lesson.py check` stopped because the read-only sandbox supplied no usable temporary directory. The scoped `lesson_course.py chemistry 32 33` check with rendering disabled reported zero failures for all nine pieces and both days. `frame.py check chemistry` reported zero failures.
- Print rendering was not checked. No separate timing audit, blind key solve or outside factual review was undertaken under this reader's narrowed assignment. Findings rest on the current repository text, with none based on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:3.1": {"courses/chemistry/u03-1/cards.md": "c91107bda93d4ef5", "courses/chemistry/u03-1/family.md": "34046d3de5283cf9", "courses/chemistry/u03-1/grid.md": "49ccbc8318403125", "courses/chemistry/u03-1/opener.md": "b812dd93aa4d649a", "courses/chemistry/u03-1/panel-32.md": "9d65eeaad2a8a6ce", "courses/chemistry/u03-1/panel-33.md": "52454cc2489faf0e", "courses/chemistry/u03-1/readiness.md": "e7af3187853cb547", "courses/chemistry/u03-1/record.md": "0d205a055fe40bf3", "courses/chemistry/u03-1/sections.md": "ae06cdd60dd2c0cf", "docs/courses/chemistry/u03-1.md": "fd7c982fab3af39b"}} -->
