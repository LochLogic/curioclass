STATUS: FAIL
Line: days library-and-research-skills-grade-4 21

## Reader: clock (its own verdict: pass)

I read Day 21 in full and walked the classroom, shorter, private listening and home paths. The classroom parts total 35 minutes and the shorter version totals 30. The two blocking timing faults originate in the section plan and are counted there once. This day has two additional SOFT findings. Its independent verdict does not clear the shared faults for teaching.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d021.md:15-18,28` | SOFT | other | The teacher must put the inquiry planner into each folder. The existing planner and its return are documented in `materials.csv:48`, but the day omits it from the materials and dependency lists. | Add `inquiry planner` to the materials line and `courses/library-and-research-skills-grade-4/u03-1/plan.md` to `leans_on`. |
| `d021.md:28,63-71` | SOFT | timing | The six independent minutes and three exit minutes are fully allocated. The page does not specify when the hidden assigned slips reach students or how matched listeners reach separate quiet spots. With 15 matched pairs, even three seconds per pair to issue the protected materials uses 45 of the first 60 seconds. The deferral option makes this possible but tight. | Preseat matched pairs at suitable locations. Distribute covered a through g slips by seated rows during the three-minute improvement period. Keep h and its reader strip concealed until the exit, with the teacher's copies already sorted in seat order. Defer any pair without sufficient privacy. |

Counts: 0 FIRM, 2 SOFT  
Day 21: 0 FIRM, 2 SOFT

Data fixes for the lead: Add `inquiry planner` to the `supplies` cell of `days.csv`, day 21. Add `21` to the `used_days` cell of `materials.csv`, material `inquiry planner`, making it `16 18 19 21`. Its existing note already specifies the day 21 return.

For the layer above: The two section-origin FIRMs at `u03-1.md:231,235-236` require corresponding changes on this day. They are counted in the section report only.

### Late leans

None falls on day 21.

### Checked / not checked

- Checked full timing of 4 + 10 + 5 + 4 + 9 + 3 = 35 minutes and short timing of 4 + 10 + 4 + 9 + 3 = 30 minutes.
- Checked both five-minute repair rounds, all eight retry routes, the no-miss route, private practice and the three waiting transcripts.
- Checked the 30-minute home path, the separate allowance of up to 30 × 60 seconds for private listening turns and the 30 × 20 seconds of marking.
- Checked the assessment versions, planner, repair sheet, teacher records, eight fresh slips and reader strip. No independent safety fault found.
- Did not run mechanical checks or review questions and handoffs outside the assigned timing and materials scope. No outside sources or memory-derived facts were needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read Day 21 in full and solved its retrieval, repair, rehearsal, independent, exit and home tasks, including all eight assigned retries and the alternate listening turn. Two additional faults stand in the required scoring criteria. The first-action practice excludes valid preparation steps, and the poem retry requires a mathematical explanation that its question does not request.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:169`, `repair.md:21-24`, `d021.md:48` | FIRM | key | `s03-P21-2` asks “What would you do first to get that evidence?” Its required key accepts only an action that collects evidence. Preparing anonymous choice slips or setting up dated rows for the same spots are valid first actions. `d016.md:47-49` teaches those preparations, and `u03-1.md:23` explicitly accepts setting up a dated comparison for the corresponding assessment skill. The current key excludes these correct responses. | Change the required criterion to “Give a first action that sets up or collects the selected evidence for the question. Accept preparing anonymous choice slips or setting up dated rows for the same spots.” Retain the existing collection examples. |
| `items.csv:149`, `retryb.md:14`, `d021.md:65,86` | FIRM | key | `s03-X21b` asks whether most voters chose poems and asks for an explanation of why the vote cannot speak for everyone. Its `Needed for has it` additionally requires that seven is more than half of eleven. “Yes. Four voters chose something else” answers both printed requests correctly without explicitly explaining the majority. The required criterion exceeds the prompt under `lessons.txt:55,57`. | Print “Seven of eleven voters chose poems. Someone says all readers want poems. Did most voters choose poems? Explain how you know. Why can't the vote speak for everyone?” Keep the majority reasoning and either accepted explanation in the key. Synchronize `u03-1.md:56`. |

Counts: 2 FIRM, 0 SOFT  
Day 21: 2 FIRM, 0 SOFT

Data fixes for the lead:
- `items.csv`, `s03-P21-2`, `answer` and `steps`: use the inclusive first-action criterion above, retaining the `Needed for has it:` prefix in `steps`.
- `items.csv`, `s03-X21b`, `stem`: use the revised poem prompt above.
- The two section-level corrections are counted only in the section report.

For the layer above: `u03-1.md:56` needs the additional majority explanation request so the printed retry and its existing required key agree. No change to the unit goal or `days.csv` is needed.

### Late leans

None of the supplied flags applies to Day 21.

### Checked / not checked

- Traced maker credit to `d009.md:43-47` and `d017.md:37-45`, evidence selection and counts to `d016.md:47-49`, `d018.md:39-43` and `d019.md:52-78`, and interview moves to `d017.md:45-66` and `d018.md:70-82`.
- Checked the fair-comparison model, both voting rounds, both opening and listening examples, three waiting transcripts, all eight fresh slips, the private reader strip and the home directions.
- Verified both drum totals are nine. Four votes lead without a majority, six constitute a majority, and seven of eleven constitute a majority.
- Treated the faithful say-back on slip e as the retelling skill allowed by `AGENTS.md:115`. The new follow-up and credited record require additional student work.
- Checked invented cases against `ledger.csv:363-370,578-579` and `sources.csv:65`. No outside factual claim required verification. No finding rests on memory.
- Mechanical checks, timing and hand-offs were left to the assigned readers. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read day 21 in full, checked the preceding assessment and the receiving section plan, and traced the class, home, shorter-session and deferred-listener paths. The six timed parts, first drop, existing retry prompts and promised return minutes agree. The section-level faults above are counted at their origin. I found no additional day-level FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d021.md:15-18,28; materials.csv:48 | SOFT | handoff | Day 20 holds the inquiry planner for day 21 (`d020.md:28`), and day 21 places it in the returned folder. The materials row explicitly promises that return but lists only days 16, 18 and 19 in `used_days`. The day header also omits the planner's full material name and piece reference. The actual return remains runnable. | Add day 21 to the inquiry planner's `used_days`, name the saved inquiry planner in the materials line and add `plan.md` to `leans_on`. |
| d021.md:71,98; materials.csv:49 | SOFT | handoff | The day collects assigned practice for return with the retry on day 22. `handbacks.csv:116,119` confirms that return, but the interview repair material lists only day 21. The receiving section plan names the retry at `u04-1.md:110` without explicitly naming the accompanying practice. | Add day 22 to the interview repair row and specify that the marked route travels with the assigned retry. Name both when the day 22 page is written. |
| d021.md:98 | SOFT | handoff | Tomorrow promises repeat-miss coaching but leaves the error signs and corresponding actions earlier on the page. `LESSON-DAY.md:145-148` asks Tomorrow to name the signs. The two-minute correction and five-minute coaching slots are present in the receiving plan. | Add a compact reference to the day 21 letter-to-slip mapping and direct the teacher to use the matching evidence, opening, meaning, detail, role or waiting cue on day 22. Preserve one repair per child. |

Counts: 0 FIRM, 3 SOFT.
Day 21: 0 FIRM, 3 SOFT.

Data fixes for the lead:

- `materials.csv:48`, `inquiry planner`, change `used_days` from `16 18 19` to `16 18 19 21`.
- `materials.csv:49`, `interview repair`, change `used_days` from `21` to `21 22`. Append “Return the assigned practice with the retry on day 22.” to `note`.

For the layer above: none beyond the section findings already counted.

### Late leans

None in scope.

Checked / not checked:

- Verified the day 20 packet, private feedback, pending turns, planner return and separate recording of original and retry results.
- Verified all seven assessment stems against their applicable printed versions and all eight existing retry stems against their slips. All matched word for word.
- Traced A through F, the no-miss route, private follow-up clearance, the waiting reader strip, the unseen alternate line and deferred listening turns.
- The regular path totals 35 minutes. The shorter path retains the four-minute partner check and moves the private revision into independent correction, leaving 30 minutes. The home path totals 30 minutes and retains the assigned exit.
- Day 22 has no written lesson page yet. Its section plan reserves two minutes for the private cue and five minutes for retry coaching at `u04-1.md:110,113`. The receiving page and actual handback remain unverified.
- The frame and both day-shape reports were clear. The lesson check with printing disabled returned zero day 21 failures. Its day 22 handback notices are informational. Printed fit was not checked.
- Independent timing and question-quality reads were outside this assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:library-and-research-skills-grade-4:21": {"courses/library-and-research-skills-grade-4/u03-1/d021.md": "9db79343a2f9a013"}} -->
