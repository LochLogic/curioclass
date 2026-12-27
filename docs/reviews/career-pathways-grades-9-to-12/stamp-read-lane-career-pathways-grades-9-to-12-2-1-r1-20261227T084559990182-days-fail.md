STATUS: FAIL  
Line: days career-pathways-grades-9-to-12 22

I read Day 22 in full against the unit and section plans, all 350 non-day pieces, the applicable course rules and the assessment records. I checked all 84 unseen readings, the 87 revised-work scoring rows and the receiving days on both paths. The assessment preserves independent work, the selected cluster and the revised evidence. Two FIRM findings remain. The lesson checker rejects the Day 23 handoff wording, and Day 22 omits required response options. The day is not ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/career-pathways-grades-9-to-12/u02-1/d022.md:103`, `u02-2/d023.md:36` | FIRM | mechanical | `lesson.py check` reports one FAIL covering items 1 through 171. Day 23 says “day 22 results.” The return exists in substance, but `scripts/lesson.py:543-549` requires the receiving page to name the assessment or items. `LESSON-DAY.md:357-360` specifies the same requirement. | In `u02-2/d023.md:36`, replace “day 22 results” with “day 22 assessment results.” Retain the existing return, repair minutes and Day 32 alternative. The replacement matches the checker’s expression. |
| `courses/career-pathways-grades-9-to-12/u02-1/d022.md:97,115` | FIRM | lost | `scope-and-sequence.md:49` requires a read-aloud, scribe, oral or written answer and card option on every Check. `s02.md:163` and `u02-1.md:584` retain those options. The teacher page offers neutral reading, a scribe, large print and extra time, while the student page directs everyone to write on the insert. Neither provides the oral or response-card route. | Add “Accept oral answers or private response cards made from spare paper. Arrange individual access turns separately. Record each response by reading number before revealing keys.” Change the student direction to “Write each result on the insert or use your agreed response method.” |
| `courses/career-pathways-grades-9-to-12/u02-1/d022.md:15,26,34-43` | SOFT | timing | Preparation allows five minutes for copies and three for seating. Public Service & Safety permits three choices at each of four positions, or 3⁴ = 81 reading combinations before choosing the revision label. Thirty distinct packets leave 300 ÷ 30 = 10 seconds each to assemble the correct readings, label and matching key, before allowing for copying. The index helps identify choices, but the page gives no efficient assembly procedure for a highly mixed class. Actual copying speed is untested. | Prepare reusable, numbered replacement masters and matching key sets during the block. Record the four choices and chosen revision on each private index by Day 21. On Day 22 copy by identical set and verify each packet against its index. Keep unused versions closed. |
| `data/plans/career-pathways-grades-9-to-12/items.csv:297-310` | SOFT | key | The shared positive P2 sample for `s02-Q157` through `s02-Q170` compares two training lengths and moves art forward. It never names a specific job or sub-cluster, although the key and `s02.md:154` require both. The scoring criteria themselves are sound. The sample gives a teacher an incomplete example of meeting them. | Replace the positive sample in all 14 rows with the complete P2 Meets anchor from `s02.md:154`. Preserve the negative sample, criteria and item IDs. |
| `courses/career-pathways-grades-9-to-12/u02-1/d022.md:89` | SOFT | content | The home response assumes the learner missed a reading. A learner with all readings correct has no stated task for the ten-minute response. | Add “If every reading is correct, choose one result, trace its source values and explain why the unit and calculation fit.” Keep the original responses unchanged. |

**Counts:** 2 FIRM, 3 SOFT.  
**Day 22:** 2 FIRM, 3 SOFT.

**Data fixes for the lead:** In `items.csv`, rows `s02-Q157` through `s02-Q170`, replace only the positive half of `samples` with the P2 Meets example in `s02.md:154`. Retain the existing negative half. No changes to the assessment goals, assigned codes, questions, answers or handback rows are needed.

**For the layer above:** none.

**Checked / not checked:**

- **Mechanical checks.** Both required `dayshape.py report` runs returned zero days and plans off their engines. The ordinary lesson check stopped because the sandbox had no writable temporary directory. The read-only rerun with printing disabled reported the single Day 22 FAIL above and zero failures for all 350 section pieces. `frame.py check career-pathways-grades-9-to-12` returned zero failures. Printed sides were not checked.
- **Engine and timing.** `ENGINES.md:107` exempts Check days from I1, I2 and a separate exit. The individual assessment supplies the evidence. The five parts match `days.csv` and `u02-1.md:563-567` exactly. Distribution takes 3 minutes, unseen work 18, submission 9, marking 5 and collection 10, totaling 45. Four, five and six readings take 12, 15 and 18 minutes respectively. The three submission steps take 3 × 3 = 9 minutes. The private marking and collection periods provide 300 seconds for simultaneous comparison and tallying, then 300 seconds for recovery and 300 for logging and securing work. After-class marking is explicitly 30 × 3 = 90 minutes. The short path retains the assessment. Home totals 21 + 9 + 5 + 10 = 45 minutes.
- **Reading load.** Using `lesson.py`’s `words()`, the longest selected insert, student directions and matching short-key lines total 308 words. Adding the 69-word packet index and all 66 words of revision headings gives 443 against the 450-word limit. Students locate previously indexed work without rereading every field brief. Kit 21’s teacher-page rule in `voice.txt:1,4` supersedes the older DEFAULTS teacher-prose limit.
- **Records and materials.** Checked the complete Day 22 row, 171 assessment items, 171 associated wrong-answer rows, 87 applicable parts, 171 assessment handbacks, the Day 21 handback, eight error letters, 84 reserved cases, materials and source mapping. The 16 insert masters contain the corresponding records and exact item stems. All 84 short keys match the assessment answers. The handback covers the selected work only.
- **Handoffs.** `d021.md:48-62,90` supplies the revised work, original drafts, comments, comparison and closed notice. `d023.md:34-44,56` and `d032.md:30-44,58` provide the reading repair and unmet-criterion response on their respective paths. `d040.md:28,48-52,62` retrieves the earlier attachments. The Day 23 mechanical failure is counted once.
- **Privacy and safety.** Checked the individual substitutions, adult choice, omitted-code handling, closed folders, private scoring, disclosure directions and paper-only assessment. No student must disclose personal or family circumstances.

**Scored-question teaching and answer check**

The following references apply to each listed item individually. `Q01` to `Q84` denote the corresponding `s02-Q1` through `s02-Q84` rows. The numbered field references identify `field-NN.md` in section 2.1. The common arithmetic foundations are `d002.md:29`, `d013.md:44-58`, `d014.md:42-56`, `d015.md:51-58`, `d016.md:53` and `d020.md:43-47`. The frame identifies percent and unit-rate work as earlier-grade prerequisites at lines 168-169.

| Scored items | Where the work was taught or practiced |
|---|---|
| Q01, Q02, Q03, Q04, Q05, Q06 | Respectively, field 01:36-46 and Day 13’s dated columns, field 02:16-18 and part/whole, field 03:14-16 and percent, field 04:14-16 and rate, field 05:14-16 and Day 20’s percentage points, field 06:14-16 and Day 16’s complete-cost calculation. |
| Q07, Q08, Q09, Q10, Q11 | Field 07:14-18, 08:14-16, 09:14-18, 10:14-37 and 11:14-16. These cover break-even, error share, sequential duration, capacity and updated permit counts. |
| Q12, Q13, Q14, Q15 | Field 12:14-18, 13:14-22, 14:14-16 and 15:14-16. Apply the dated comparison, percent, discount and rate work above. |
| Q16, Q17, Q18, Q19, Q20 | Field 16:14-18, 17:14-20, 18:14-26, 19:14-16 and 20:14-18. Day 15:66 covers cycle means and rejected share. Day 17:60 and Day 20:47 cover relative change and procedure counts. |
| Q21, Q22, Q23, Q24, Q25, Q26 | Field 21:14-18, 22:14-16, 23:14-18, 24:14-16, 25:14-16 and 26:14-16. Apply whole requirements, net amounts, percentage points, unit costs, scaling and remaining allocations. |
| Q27, Q28, Q29, Q30, Q31, Q32 | Field 27:14-18, 28:16-18, 29:14-16, 30:14-16, 31:14-16 and 32:14-16. Day 14:44 and Day 16:53 support gross pay and time-cost conversions. |
| Q33, Q34, Q35, Q36 | Field 33:14-18, 34:14-20, 35:14-16 and 36:14-16. Use the earlier percent, whole-purchase and unit-rate work for waste, average cost, slope and contingency. |
| Q37, Q38, Q39, Q40 | Field 37:14-24, 38:14-16, 39:14-16 and 40:14-16. Day 16:43,55 and Day 17:46 cover comparing checks and attendance denominators. |
| Q41, Q42, Q43, Q44, Q45, Q46 | Field 41:14-18, 42:14-16, 43:14-16, 44:14-16, 45:14-16 and 46:14-16. Day 18:46 explicitly teaches density. Day 19:45 teaches threshold comparison. |
| Q47, Q48, Q49, Q50, Q51 | Field 47:14-18, 48:14-16, 49:14-16, 50:14-16 and 51:14-16. Apply net income, rating units, payment share, comparable price and percentage fees. |
| Q52, Q53, Q54, Q55, Q56, Q57 | Field 52:14-18, 53:14-16, 54:14-20, 55:14-16, 56:14-16 and 57:14-16. Day 16:43,51 covers records and counts. The common percent and rate work supports the new quantities. |
| Q58, Q59, Q60, Q61 | Field 58:14-22, 59:14-16, 60:14-16 and 61:14-16. Day 15:62 and Day 20:47 supply the relative-change model. |
| Q62, Q63, Q64, Q65, Q66 | Field 62:14-18, 63:16-18, 64:16-22, 65:14-16 and 66:14-23. Day 13:44 covers budget headings. Day 15:53-56 supplies share and rate work. Days 19:57 and 20:59 compare obligation periods. |
| Q67, Q68, Q69, Q70, Q71, Q72 | Field 67:14-18, 68:14-16, 69:14-20, 70:14-16, 71:14-16 and 72:14-16. Apply rates, demand over lead time, complementary shares, load differences, segment duration and parts plus labor. |
| Q73, Q74 | `deeper-63.md:14`, `route-63.md:18-20`, `d016.md:51-53`. |
| Q75, Q76 | `deeper-64.md:14`, `route-64.md:18-20`, `d017.md:58`, with the earlier percent work. |
| Q77, Q78 | `deeper-65.md:14`, `route-65.md:18-20`, `d018.md:56`. |
| Q79, Q80 | `deeper-66.md:14`, `route-66.md:18-20`, `d019.md:57` and `d020.md:59`. |
| Q81, Q82 | `deeper-57.md:14`, `route-57.md:18-20`, `d020.md:59`, with the earlier percent work. |
| Q83, Q84 | `deeper-46.md:14-18`, `route-46.md:14-24`, `d020.md:47,59`. |
| Q85-Q156, each selected P1 | The corresponding field brief and its criterion strip, the six field sessions on Days 15-20, `d021.md:42-48,106` and `revision.md:16-18`. The assessment examines the existing marked work and dated revision. |
| Q157-Q170, each selected P2 | The corresponding `compare-01.md` through `compare-14.md`, `d013.md:48-66`, `d014.md:42-60`, `d021.md:52,60,110-112` and `revision.md:20-22`. |
| Q171, P3 | `d020.md:37-39`, `d021.md:42-48,108` and `revision.md:24-26`. |

- **Answer exposure.** For each unseen item I checked its numbered reading, insert, stem, matching short key, earlier field or replacement record, practice material and the Day 22 directions. Q74 repeats the wording of a practice question but uses different inputs and a different answer. No identical scored answer is supplied in advance. The P items score evidence already produced under the unit’s explicit revised-work rule. The teacher’s anchors and short keys remain separate from independent work.
- **Outside sources and limits.** Day 22’s unseen data are expressly invented, and its source-map entry is `ours`. No outside research was required for those calculations. I did not independently revalidate the earlier comparison sheets’ external labor-market sources or observe a live class. Timing feasibility judgments beyond the printed arithmetic are estimates. No finding rests on recalled outside facts.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:career-pathways-grades-9-to-12:22": {"courses/career-pathways-grades-9-to-12/u02-1/d022.md": "06e2e248c75cfcc2"}} -->
