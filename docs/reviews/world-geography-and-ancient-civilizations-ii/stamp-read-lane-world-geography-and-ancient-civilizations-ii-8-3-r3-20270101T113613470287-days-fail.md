STATUS: FAIL  
Line: days world-geography-and-ancient-civilizations-ii 95-100

I read days 95 through 100 in full, in order, and checked their expanded questions, source materials, earlier teaching, scoring expectations, repair routes and handoffs. The sources engine is present in substance on all four teaching days. The check and response days retain their appropriate special shapes. One additional FIRM affects days 95 and 97 through the same scheduling error. The separate assessment matching and final feedback findings belong to the section report and are not counted again here.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d095.md:57,119-125 and d097.md:57,119-125 | FIRM | timing | **1. The evidence scan starts before the response being scanned.** On each day, the thirteen independent minutes run 4 + 4 + 5. The evidence line belongs to the final five-minute written response, starting at minute 8. The scan begins at 7½. Thirty papers × 10 seconds takes five minutes, and the final 30 seconds are reserved for confirmation. The first three checks therefore occur before the writing task starts. Waiting until minute 8 leaves 270 seconds before confirmation, enough for only 27 checks. Teaching for 45 minutes cuts Partners and leaves the same conflict. | In the second four-minute task, explicitly require each student to put one supporting detail on the printed Evidence line by minute 7. On 95 use the son's evidence of sales and household need. On 97 use the celebration or readiness detail being contrasted. Begin the scan at 7½ as planned, then use the final five minutes for reasoning and revision. Add the early evidence-writing direction to the student pages and corresponding section-plan blocks. |
| d095.md:33,55,97 | SOFT | handoff | **2. The directions do not explicitly say when to return coached late slips for evening marking.** The previous section's opener and handbacks.csv:173 specify recollection. The current page promises finished marking and return on 96. | At collection on line 69, include completed late Courtyard shade slips for evening marking. Retain the separate twenty seconds per late paper. |
| d096.md:33,109-113 | SOFT | content | **3. The first repair case does not establish where the oil seller works.** s08-P96-1 asks students to challenge a household-only description. Its sales evidence challenges a purely domestic role, but cannot by itself establish leaving the home. The following basket and delivery retries do establish outside activity. | In s08-P96-1 specify that she sells oil at a public market. Keep the political eligibility question and key. |
| d098.md:43,59,121-127 | SOFT | other | **4. The day has two competing writing-location directions.** Work 98 says to use the back, while the student page says to keep its lower half for the argument and permits continuation on blank paper. These can work together on the prescribed duplex sheet, but the available continuation should be unmistakable. | In work-98.md:21 say “Write on the lower half of the student side. Continue on numbered blank paper if needed.” |
| d099.md:36,56,118-120 | SOFT | key | **5. The oral instruction “Assess both acts” is less precise than the planned accountability and justice questions.** The printed cells preserve both concepts, so the item remains answerable. | Replace that phrase in both oral scripts with “How does each act hold the official accountable? Does compliance prove justice?” Keep the two printed response cells and existing key. |
| d100.md:13-16,42 | SOFT | handoff | **6. The action routes depend on an earlier record that the materials line leaves implicit.** The original is retained in individual notebooks under day 94 and the Class Decision Record. Students following J, T or V should know which original entry to revisit when correcting their inference. | Add the saved Class Decision Record and the relevant 93 or 94 entry to the materials and `leans_on` lines. Direct J and T to the dated observation and V to the reasoned choice. Preserve the record through day 120. |

**Counts: 1 FIRM, 5 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 95 | 1 | 1 |
| 96 | 0 | 1 |
| 97 | 0 | 0 |
| 98 | 0 | 1 |
| 99 | 0 | 1 |
| 100 | 0 | 1 |

The shared timing FIRM is counted at day 95, where it first occurs. Day 97 requires the same correction. The two section-level FIRMs also require changes on days 99 and 100.

**Data fixes for the lead:**

- `items.csv`, `item_id=s08-P96-1`, replace `A free Athenian woman sells oil.` with `A free Athenian woman sells oil at a public market.` Retain the remainder of the stem and its answer. Raise the item version from 1 to 2 and the day draft version accordingly.
- `materials.csv`, `material=Class Decision Record`, change `used_days` from `92 93 94 95 120` to `92 93 94 95 100 120`. Append `On day 100 retrieve the relevant entry for an assigned J, T or V repair.` to the note.
- No change to the daily goals, response allocation, marking totals or error letters.

**For the layer above:** The seven-hour marking interval between days 99 and 100 needs the scheduling resolution identified in the section report. No additional change to the layers above is required.

**Checked / not checked:**

- Both engine reports returned zero exceptions. `lesson.py check` stopped because no writable temporary directory was available. The fallback `frame.py check` returned zero failures. Direct read-only calls to `lesson.check_day` returned no FAILs for the six days.
- The lesson checker reported informational notes about kit number 21, the separate response day and the unwritten day 101. The day 101 section plan at `u09-1.md:15,79,82` already provides the opening map check and five-minute priority group. Its eventual lesson page remains unverified.
- Checked the incoming day 94 return, held day 98 correction, assessment makeup, four response routes and the day 120 action record. No personal disclosure, reenactment of enslavement or compulsory public speech is required.
- The independent reading counts for the printed student page and new work sheet are 273, 299, 307 and 240 words on days 95 through 98 respectively. Prior-slip makeup reading and the assigned additional reading fit the 400-word limit on the checked paths. Day 98's selected clean panels are explicitly read aloud. Day 100 requires the assigned route only.
- Actual print-side counts, physical handwriting space, paced classroom trials and independent verification of every unscored practice key were outside the completed checks. Timing judgments below are calculations from the scripts, not classroom observations.

### Engine and minute checks

| Day | Engine and arithmetic | Result |
|---|---|---|
| 95 | Sources. 8 + 9 + 5 + 18 + 5 + 5 = 50. Warm-up 45 + 300 + 15 + 30 + 90 = 480 seconds. Together 120 + 90 + 90 = 300. Coaching 100 + 140 + 60 = 300 seconds, or 180 + 90 + 30. | Retrieval and Show are substantive. Thirteen independent minutes remain. Evidence scan needs finding 1. |
| 96 | Sources. Same 50-minute allocation and opening. Coaching 120 + 120 + 60 = 300 seconds, or 180 + 90 + 30. Solo sequence 3 + 5 + 5. | The evidence response starts at minute 3, so the 7½-minute scan is workable. Resistance and coercion remain distinct. |
| 97 | Sources. Same opening, coaching and 50-minute allocation. Solo sequence 4 + 4 + 5. | Substantive Show and causal explanation. Same evidence-scan fault as day 95. |
| 98 | Sources. 8 + 9 + 5 + 18 + 5 + 5 = 50. Together 30 + 90 + 120 + 60 = 300 seconds. Solo 3 + 5 + 5 after five minutes of coaching. Thirty links × 10 seconds = 300 seconds during paragraph two. | Fits. Students have an earlier paragraph for the teacher to inspect. The separate E98 correction preserves assessment independence. |
| 99 | Check. 5 + 45 = 50. Independent allocation 5 + 4 + 12 + 4 + 6 + 6 + 8 = 45. Marking 30 × 14 = 420 minutes. | Check-day exceptions to retrieval, Show and exit apply. Matching disclosure is counted in the section report. |
| 100 | Respond. 5 + 15 + 15 + 5 + 10 = 50. Opening 60 + 30 + 90 + 120 = 300 seconds. Groups 3 × 5 minutes. Solo 7 + 5 + 3 = 15. | Four routes, largest teacher-led group, independent parallel cases and separate transfer ratings are present. The last feedback record is counted in the section report. |

The 45-minute versions on 95 through 98 remove exactly five minutes of Partners. The substantive solo floor and exit remain. Days 99 and 100 explicitly require a full 50-minute sitting. Ordinary exits allow 60 seconds for distribution and reading, 210 seconds alone and 30 seconds for collection. Thirty ordinary slips × 20 seconds = 10 minutes of marking. Home lessons total 35 minutes on 95 through 98, 50 on 99 and 40 on 100, with the held correction separately identified.

### Scored-question teaching and disclosure audit

| Question | Where the required work was taught | Where the answer was sought and result |
|---|---|---|
| s08-X95 | d089:51,61 and d095:43,47-57. Citizenship, public roles, coercion, work and status. | Checked d095:103-131, work-95:11-21 and case-95:11-17. The decree and combination are fresh. The voting and household inference is absent from the slip. |
| s08-X96 | d096:43,47-57 and work-96:11-21. Forced production, citizen training, property, political rights and resistance. | Checked the teacher explanation, student page and Fields and training. The three biographies are new. Students still have to connect production to training and distinguish citizenship from ownership. |
| s08-X97 | d089:45, d097:43,47-57 and work-97:11-25. Context, selected language, purpose and absent views. | Checked the tribute, training account and invented letter. Neither naval motive is supplied as a worked answer. The letter requires both causal links and a limit. |
| s08-X98 | d089:51, d095:43, d096:43, d098:43-59. Participation, exclusion, evidence and scope of claims. | Checked the clean sources, claim sheet and One workshop. The workshop is new. The distinction between economic authority and political inclusion requires an inference. |
| s08-E1 | d087:41,45,55, d088:47,59 and work-87:20-28. Orientation, city positions, dated reach and limits on control. | Checked sources-99:18-28, oral directions and response cells. **City matching is disclosed**, as recorded in section finding 1. The chronology and control inference remain independently answerable. |
| s08-E2 | d088:43,47,59,65 and work-88:20-34. Ports, inland routes, motives and exchange with existing inhabitants. | Checked P, Q and boxes 2.1-2.5. The new captions give evidence. Students must still explain the mechanisms and connect their examples. |
| s08-E3a | d089:43 and work-89:15. Community, territory and self-government. | Checked the three blank grid cells, R and S. No completed two-city jurisdiction explanation is supplied. |
| s08-E3b | d089:51,55,61 and work-89:15-21. Eligibility, changing membership rules, excluded groups and activities. | Checked R's registration facts and S's population groups. Students must apply the rule and distinguish assembly participation from residence. |
| s08-E3c | d090:46,50,54,60 and work-90:24-30. Council preparation, assembly decisions, selection by lot and the later lawmaking distinction. | Checked R and the four grid cells. The dated factual clue is allowed by unit field 5. Students must connect it to preparation, selection and decision. |
| s08-E3d | d090:46,58 and work-90:16-22. Reform sequence, recorded rules and challenge. | Checked R's reverse chronology and printed cells. Students must order the reforms and infer why records matter. |
| s08-E3e | d090:46 and d091:43,47. Accountability and the distinction between compliance and fair rules. | Checked the treasurer case and oral directions. Both required acts are new together. The accountability explanation and justice judgment are absent from the stimulus. See SOFT 5. |
| s08-E4 | d091:47-57,96, d092:41-55,61, d093:47,94 and work-92:11-27. Speaking, deliberation, agreement, majority decisions and direct eligibility. | Checked T and the comparison grid. The two procedures are supplied as evidence, while the Athenian comparison and similarities and differences remain to be constructed. |
| s08-E5 | d095:43-57, d096:43-61 and work-96:11-21. Work, public life, unequal status, coercion, resistance and report limits. | Checked S and the response spaces. The Attica report is fresh. The Ithome comparison, political exclusions and limits on both reports have to be supplied. |
| s08-E6 | d089:45, d090:58, d097:43-61 and d098:43-59. Historical setting, author selection, motives, recorders and missing perspectives. | Checked both translated extracts, glosses, contextual fragments and cells 6.1-6.10. Author and era are printed, but the key expressly refuses credit for copied credits. The four causal links, preservation effect and evidence limit require interpretation. |
| s08-E3 | d089:45-61, d091:47-57,96 and d098:43-63. Qualified judgment, attributed evidence, direct versus representative government and limits. | Checked R, S, the blank institutional grid and closing cells. Completed arguments and prior comparisons are put away. No solved claim is printed. |
| s08-X100a | d087:41,55, d088:59 and d100:32-50. Route evidence and limits on political inference. | Checked the assigned A/B/K/L practice, mountain-pass case and mule slip. The freight relay is new and does not establish common government. |
| s08-X100b | d090:50-60, d091:51 and d100:40-50. Selection, preparation and final voting. | Checked the institutional repair rows, judge case and mixed panel slip. No previous case supplies this complete sequence. |
| s08-X100c | d091:47-57, d092:51-55, d093:47,94 and d100:40-50. Public objection, agreement, decision authority and voting. | Checked the procedure rows, meeting-site case and visitor slip. The visitors and unanimous delegates are fresh. |
| s08-X100d | d095:47-57, d096:43-57, d097:43-61 and d100:40-50. Coercion, economic interest, selected testimony and absent voices. | Checked the life and perspective rows, workshop case and harvest order. The combination of owner interest and compulsory cultivation is new. |

The institutional and retrieval checks were also compared with [Athenian Democracy](https://www.worldhistory.org/Athenian_Democracy/), [Blackwell's account of lawmaking](https://generales.uprrp.edu/humanidades/wp-content/uploads/sites/5/2018/09/AthenianDemocracy.ABriefOverview.pdf), [the reform chronology](https://www.gresham.ac.uk/sites/default/files/transcript/2024-03-14-1800_Lane-T.pdf#page=7) and the [Metropolitan Museum's Qin account](https://www.metmuseum.org/essays/qin-dynasty-221-206-b-c). The invented modern cases were evaluated as illustrations, without treating them as historical evidence. The projected classroom pace remains untested.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:100": {"courses/world-geography-and-ancient-civilizations-ii/u08-3/d100.md": "6610e9fec06347c8"}, "day:world-geography-and-ancient-civilizations-ii:95": {"courses/world-geography-and-ancient-civilizations-ii/u08-3/d095.md": "66729b0fffa19bd3"}, "day:world-geography-and-ancient-civilizations-ii:96": {"courses/world-geography-and-ancient-civilizations-ii/u08-3/d096.md": "b82f76cf284cd964"}, "day:world-geography-and-ancient-civilizations-ii:97": {"courses/world-geography-and-ancient-civilizations-ii/u08-3/d097.md": "d42427040a002871"}, "day:world-geography-and-ancient-civilizations-ii:98": {"courses/world-geography-and-ancient-civilizations-ii/u08-3/d098.md": "cfae123711efa32b"}, "day:world-geography-and-ancient-civilizations-ii:99": {"courses/world-geography-and-ancient-civilizations-ii/u08-3/d099.md": "9b3d7dd471a4e1db"}} -->
