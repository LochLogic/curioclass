STATUS: FAIL
Line: section biology 10.2

I read `u10-2.md`, all five section pieces, the unit plan, the relevant course rules and data rows, and the incoming and outgoing hand-offs. The progression from separating mortality causes to testing protections and revising an exposure rule is sound. The field evidence supports the distinctions the section teaches. One timing fault prevents a pass. The final rotation on day 148 and the exit together leave no time for the required feedback and clearing of earlier work.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u10-2.md:134-138`, `opener.md:35,41`, `d148.md:54-62` | FIRM | timing | The opener requires five prediction minutes followed by a two-minute retry, including the switch. On the last turn that is 300 + 60 + 50 + 10 = 420 seconds of 420. The plan requires Loss checks only after everyone saves. The exit then uses 30 + 3 × 50 = 180 seconds of 180. There is no interval left to reveal the completed comparison, let students check it, cover the display and close the practice materials before releasing E148. The 45-minute path removes only earlier timeline work, leaving the same conflict. This breaks the timed-part requirement in `LESSON-DAY.md:125-130` and the closure requirement in the opener. | Move one of the two question-board minutes from Warm-up to the closing block. Make Warm-up six minutes and Exit ticket four. Use the first closing minute to answer a board question using the completed Loss checks, then cover the display and close practice work. Preserve the full three-minute independent exit, all three seven-minute turns and the two-minute cleanup. Change both the plan and day page on both schedules. |
| `u10-2.md:106-107`, `gear.md:11` | SOFT | timing | Day 147 gives 30 seconds to read a 54-word gear account and a 32-token passage question. That requires at least 172 words a minute before expanding the five clock readings into speech. The remaining 10 + 80 + 10 + 20 + 30 seconds are already assigned. This is a demanding pace for students following a new technical account. | Read the retrieval sentences from the gear account and the complete question in the 30 seconds. Keep the full account available and retain the 90-second scan. |
| `u10-2.md:150`, `opener.md:41` | SOFT | other | The section promises at most 280 independently read words, but the distinction between spoken and independently read questions is unclear. For example, the day 146 D route contains 229 student-page words less 26 for the unused E retry, plus 38 for the census, 21 for the paper check and 38 for the exit, totaling 300 before excluding anything read aloud. The course limit is 450. | Identify the paper-check directions and repair prompts that the teacher reads aloud, including on the short path. State the resulting independent reading total or replace the unsupported 280 estimate with the verified maximum within the course limit. |
| `loss.md:24-30`, `key-loss.md:19,23` | SOFT | key | Baseline is listed alongside the protection options with an eligibility cell. Its 28 credits and safe access satisfy the two limits. The key says only speed passes at 37, without restricting that statement to the protections. The judged item itself correctly specifies a choice between protections. | Say that baseline meets both limits as the comparison, speed is the only eligible protection at 37, and both protections qualify at 40. Use the same qualification in the longer trial. |

**Counts:** 1 FIRM, 3 SOFT.

**Data fixes for the lead:** In `data/plans/biology/materials.csv:233`, change `Portfolio index.used_days` from `144 145` to `144 145 148`. Day 148 now explicitly uses the index at `d148.md:26,54,81`. Update the note to record that day 148 adds its row, leaving the future day 150 and 151 instructions in place.

**For the layer above:** None.

**For the layers below:**
- Carry the day 148 timing correction into `d148.md` as specified above.
- Correct the day 146 Launch timing identified in the days report.
- The receiving plan `u10-3.md:95-99` provides the initial F contrast but does not identify the promised dock-charge retry. Add `s10-P148-7` to the first two minutes of the day 149 paper prediction turn for continuing F misses, including one learner. Keep the other six prediction minutes. Day 149 has no written day page yet, so its writer must also receive this instruction.
- Preserve the written Mortality revision feedback on day 152, revision on day 153 and first scoring on day 154.

**Checked / not checked:**
- Read the complete section plan, `gear.md`, `key-loss.md`, `loss.md`, `observer.md` and `opener.md`. Checked the relevant provisions of `s10.md`, the course frame, scope and sequence, defaults, engine rules, lesson-day rules, section-plan requirements and repository reading rules.
- Checked the section's day, item, wrong-answer, standard-part, error, material, handback, ledger, source, source-map and hard-to-see records. All three exit stems match their item rows apart from the separately supplied practice label.
- Verified both dated rows of the Cause table, the serious-injury distinction and the undercount warning against [NOAA Fisheries' right whale mortality record](https://www.fisheries.noaa.gov/national/marine-life-distress/2017-2026-north-atlantic-right-whale-unusual-mortality-event). Verified the coiled-line and retrieval account against [NOAA Fisheries' on-demand gear description](https://www.fisheries.noaa.gov/new-england-mid-atlantic/marine-mammal-protection/developing-viable-demand-gear-systems).
- Checked the equipment precautions against [Safety and School Science Instruction](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction). No specimen, chemical, food or field procedure is involved. The error hypotheses are marked from memory in the plan. Classroom numbers are explicitly invented.
- Both `dayshape.py report` commands returned no finding naming this section or its days. `frame.py check biology` returned zero failures.
- The filtered full `lesson.py check` stopped with `FileNotFoundError` because the sandbox had no usable temporary directory. The scoped `lesson_course.py biology 146 148` check with browser printing disabled returned zero failures across all three days and five pieces. Printed dimensions and physical device operation remain unverified.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.2": {"courses/biology/u10-2/gear.md": "83d6ae617ce8a3da", "courses/biology/u10-2/key-loss.md": "056c21afbe4d8f4f", "courses/biology/u10-2/loss.md": "4c1e9daeb4813660", "courses/biology/u10-2/observer.md": "fc1766e0d3b34ab8", "courses/biology/u10-2/opener.md": "e5eefe6650de6659", "docs/courses/biology/u10-2.md": "c8b900a66ed54280"}} -->
