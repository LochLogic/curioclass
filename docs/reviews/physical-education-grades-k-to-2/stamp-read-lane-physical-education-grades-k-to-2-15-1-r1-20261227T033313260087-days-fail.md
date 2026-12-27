STATUS: FAIL  
Line: days physical-education-grades-k-to-2 161-170

I read days 161–170 in full and in order, including headers, classroom instructions, home versions, shorter routes, supports, Tomorrow and student text. All ten full schedules total 30 minutes. Every part heading and minute allocation matches its section block. All 37 item IDs are present. The teaching days have visible retrieval, a signal check with a teacher response, substantial movement practice and an exit attempted by every child. The four section-level faults above affect these pages and are counted only there. One additional FIRM concerns the return of the drawings on 167 or 168.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d167.md:36–42`; `d168.md:36–42` | FIRM | one-adult | On the drawing-return route, the seven-minute opening already uses 6 × 10 = 60 seconds of private reminders, 6 × (45+5) = 300 seconds for the repair and 60 seconds for the older question. Total 420 seconds. Day 168 expressly tells the teacher to explain the class's panel marks during the six private reminders. The teacher cannot explain the symbols to everyone and privately address six different children throughout the same minute. Day 167 has the same allocation. `lessons.txt:27` requires time to understand and act on returned feedback. | Keep folders prepositioned. Give the first minute to the six private reminders. Use the next 30 seconds to explain the common picture marks to everyone while they step. Run six 45-second cycles, each with 40 seconds for the marked-panel retry and five to change. Use the final minute for retrieval and folder collection. Total 60+30+270+60 = 420 seconds. Update both return routes and the corresponding section instructions. |
| `d162.md:62–64` | SOFT | content | The optional group round starts as a standing rock on individual spots, then asks for the same pause with hands taking weight on the mat. The plan also mixes the standing and mat descriptions. Five mats do not provide thirty simultaneous mat places. The required mat practice already occurs earlier. | Keep the optional round standing. Have the teacher demonstrate the matching hand-pressure pause on one mat while everyone else repeats the standing shift. |
| `d164.md:38–42` | SOFT | timing | The opening allocates 120 seconds at rest, 60 seconds of private reminders and 300 seconds of repair, exactly 480 seconds. The short run, repeat pulse or breathing observation and effort choice are listed afterward without saying where they occur. They can fit within the moving repair if embedded deliberately. | Name the brief run and repeat observation within each wave's existing 45 seconds, with the choice made privately as each group returns to stepping. Retain the resting observation and the effort-face bridge. |
| `d165.md:63–69` | SOFT | timing | The final five minutes are allocated as 180 seconds of walking and paired talk, 45 seconds of thought, 45 seconds of simultaneous response and 30 seconds of recording. That totals 300 seconds before the teacher introduces and reads the new tag scene. | End the paired exchange ten seconds earlier within the walking period, by starting it ten seconds earlier. Use those ten seconds to withdraw cues and read the prompt. Keep the full thinking and responding time. |
| `d166.md:38`; `items.csv:599` | SOFT | content | `s15-P166-4` asks about steps slowing during cool-down. Its ledger identifies the part as balance under S1.2.5. The answer demonstrates a pace change and supplies no evidence of a held balance. It is unscored practice, and the actual balance retrieval follows immediately. | Recode the practice row to `SHAPE.S1.2.1`, part `travel`, retaining the stem, answer and unscored status. |
| `d166.md:100–102` | SOFT | handoff | Tomorrow specifies drawing feedback and the return date, but omits the exit's H, A and G signs. The receiving pages do handle them. `LESSON-DAY.md:144–149` asks for the signs on both sides. | Add that a repeated old route needs endpoint comparison, a crossed edge needs a fresh bounded walk and a missing jump needs restoration at the dot. Name 167 or 168 as already provided. |
| `d167.md:78–84`; `d166.md:76–86` | SOFT | handoff | The home opening on 167 asks for the marked part of the previous drawing. The home instructions on 166 never tell the adult to mark or save either paper. | At home on 166, ask the adult to save both drawings and circle one panel to revisit privately. On 167 allow the child to choose a panel if the earlier drawing is unavailable. |
| `d168.md:80–90` | SOFT | handoff | The classroom replacement for an omitted 167 carries the drawing return and unprompted conduct watch. The home version says to trade turns and listen, but gives no instruction to preserve the observation for the home check on 169. | Add a short direction for the adult to observe one independently negotiated exchange and keep that observation for the next meeting when 167 was skipped. |
| `d169.md:97–99` | SOFT | handoff | Tomorrow explains the notes and outstanding oral responses without identifying the movement, reason and conduct error groups. The receiving page supplies the groups, so this is incomplete documentation of a handoff that exists. | Name the route and landing group, the mat-sharing group and the stretch-reason group, with their letters and receiving rounds. Keep unfinished responses free of hints. |

Counts: 1 FIRM, 8 SOFT. The repeated drawing-return fault is counted at its first occurrence.

| Day | FIRM | SOFT |
|---|---:|---:|
| 161 | 0 | 0 |
| 162 | 0 | 1 |
| 163 | 0 | 0 |
| 164 | 0 | 1 |
| 165 | 0 | 1 |
| 166 | 0 | 2 |
| 167 | 1 | 1 |
| 168 | 0 | 1 |
| 169 | 0 | 1 |
| 170 | 0 | 0 |
| **Total** | **1** | **8** |

Data fixes for the lead:

- `items.csv:599`, `s15-P166-4`. Change `code` from `SHAPE.S1.2.5` to `SHAPE.S1.2.1` and `part` from `balance` to `travel`. Retain the existing skill, prompt and answer.
- `handbacks.csv:284`, `166,167`. Retain six minutes for the ordinary return and its 168 alternative. Specify one minute of private reminders, 30 seconds of shared symbol explanation and 270 seconds of panel retries including changes.
- Apply the section report's item and handback corrections once across the affected files.

For the layer above: none beyond the section report. The drawing-return conflict can be resolved within the existing seven-minute opening without changing its goal.

Checked / not checked:

- **Mechanical checks.** Both verbose day-shape reports completed with no in-scope findings. The full lesson check stopped on the sandbox's missing writable temporary directory. The course-range check without print rendering found zero failures. The frame check passed. The assessment and next-day NOTES were examined manually.
- **Engine arithmetic.** The full day allocations and movement practice are below. The practice column counts the engine's eligible On your own and Partners blocks. It does not claim every second is individually observed.

| Day | Parts in order, minutes | Practice | Retrieval and teacher response |
|---|---|---|---|
| 161 | 7+1+6+6+3+7 = 30 | 6 | Lines 37–43 retrieve travel and landing. Lines 51–53 record every initial link and repeat a missed model. |
| 162 | 7+2+2+9+3+7 = 30 | 9 | Lines 38–40 retrieve the previous link and planted-foot pressure. Lines 50–52 scan and repeat the transfer. Mat retrieval timing is addressed above. |
| 163 | 7+2+6+5+3+7 = 30 | 11 | Lines 38–40 retrieve support and pace. Lines 46–48 scan lane boundaries, trace and retry. |
| 164 | 8+5+5+5+3+4 = 30 | 10 | Lines 38–42 retrieve pulse or breathing. Lines 48–50 give 6 × 45 seconds of watched reaches after the 30-second model. |
| 165 | 7+3+6+6+3+5 = 30 | 12 | Lines 37–39 retrieve the stretch reason and held landing. Lines 43–45 scan pace and lead a slower retry. |
| 166 | 7+2+5+6+3+7 = 30 | 11 | Lines 38–40 retrieve cooling and support. Lines 46–48 check each child's endpoint and retrace. The drawing block includes one minute of exchange logistics. |
| 167 | 7+2+5+6+3+7 = 30 | 11 | Lines 38–42 retrieve routes and waiting. Lines 48–50 check stopped feet and repeat the pause. |
| 168 | 7+2+5+6+3+7 = 30 | 11 | Lines 38–42 retrieve sharing or returned routes and balance. Lines 46–48 scan and repeat unaided stops. |
| 169 | 2+5+18+5 = 30 | Assessment | The check engine exempts retrieval, Show and a separate scored exit. Six three-minute visits fit the full rotation. The section finding concerns the distribution within them. |
| 170 | 7+5+3+10+5 = 30 | 10 | Lines 37–45 return the record, retrieve pressure and correct free-limb responses. Lines 59–65 move from guided repair to new movement and reason cases. |

- **One-adult rotations.** Six waves of five at 45 seconds plus five seconds to change take 300 seconds. Six one-minute waves take 360 seconds. Three waves of five pairs at 100 seconds take 300 seconds. Three two-minute paired waves take 360 seconds. Paired talk at 45 seconds each way takes 90 seconds concurrently across fifteen pairs. The conduct watch allows 360 seconds for thirty observations, averaging twelve seconds per child, with staggered approaches and repeat exchanges. Actual classroom success remains untested.
- **Assessment and response arithmetic.** The shortened check gives six groups 60+45+15 seconds each, totaling twelve minutes. The shortened response gives 5+5+2 = 12 minutes for repair, retries and extra turns. The full response's pending-answer allowance is 2 × 45 seconds. Its third round allows 60+45+45+150 = 300 seconds, including at most three 45-second explanations.
- **Marking.** Ordinary days allocate 30 × 10 seconds = five minutes. Day 166 allocates 30 × 20 seconds = ten minutes. Day 169 allocates 30 × 30 seconds = fifteen minutes. These are planned allowances, without a classroom trial.
- **Exit and check trace.** I examined each item against the teaching lines, the spoken directions, student text, available pictures, held materials, partner talk and corresponding key. The following table records the teaching and answer-exposure check individually.

| Item | Where taught | Where the answer was checked |
|---|---|---|
| `s15-X161` | `d161:41–57` | The student definitions and strip teach the link. The strip is hidden at line 65. The side entrance is reserved, and the performance must be produced. |
| `s15-X162` | `d162:40–58` | The support picture and demonstration maintain planted contacts. Lines 68–72 remove the pictures and require a different transfer. No complete exit transfer is supplied. |
| `s15-X163` | `d163:44–58` | Practice uses straight approaches and a live turn signal. Lines 66–72 reveal the continuous curve without the practiced signal. |
| `s15-X164` | `d164:38–50,68` | The teacher explains the benefit. The new dance case is held until closure. `lin.md:10` shows a location and one actor, with no benefit pictured. |
| `s15-X165` | `d164:68`; `d165:37,51,63` | The class practices explaining a real reach. Lines 65–69 remove the demonstration and introduce imagined tag. The new situation meets the daily-transfer rule. |
| `s15-X166` | `d166:44–58,96` | The practice card has three blank panels. The fresh square has two dots. Its corner drawing is exchanged face down, with no jump or balance answer printed. |
| `s15-X167` | `d006:48`, `d162:46–52`, `d167:42–60` | Earlier borrowing and agreement teach requesting. Today's practice emphasizes departure. Lines 68–72 change partners and require the arriving child to initiate. |
| `s15-X168` | `d161:47–57`, `d163:52–58`, `d168:48–58` | The strip is withdrawn before entry. Lines 70–74 introduce the shorter approach only at closure and withhold the count. |
| `s15-E1` | `d163:44–58`, `d165:45–55` | `d169:31–37,53–59` reserves the late bend. No map or directional signal supplies the route choice. |
| `s15-E2` | `d161:43–57`, `d162:38`, `d168:52–58` | `d169:37,53–59` removes the jump icon and teaching cues. The landing is judged from the same independent trip. |
| `s15-E3` | `d161:43–57`, `d163:52–58`, `d168:48–58` | `d169:37,57–59` removes counting gestures. The teacher counts silently and judges stillness separately. |
| `s15-E4` | `d164:46,68`, `d165:37,63`, `d168:68` | `d169:31–47,61–63,109–111` gives a new playground situation with no benefit printed or modeled. The private-answer procedure needs the section correction. |
| `s15-E5` | `d006:48`, `d162:46–52`, `d167:46–56`, or `d168:48–54` | `d167:60` or `d168:60` removes the script and signal before live observation. `d169:39` carries that mark. The key's restriction to offers is addressed in the section report. |
| `s15-X170` | `d170:41–65` | Lines 69–73 remove reminders before the changed spot. The private sign is accepted for recall. The separate stretch-reason retry remains in round three. |

- **Other checks.** The ten student pages contain 15–38 words each by the lesson checker. The pictures and spoken tasks fit the course's reading arrangement. The generated home assessment includes all five end rows through `scripts/lesson.py:2541–2544`. No required disclosure of family finances, home circumstances, body measurements or personal fitness results was found.
- **Handoffs.** Verified the day 160 reminder against its receiving day, the omitted-day alternatives and the 168-to-170 deferred feedback. Day 171 is not yet written. Its section plan at `u16-1.md:136` reserves the first minute for the earlier circuit finish. Its future writer must include the six private reminders in `handbacks.csv:290`.
- **Not checked.** Physical classroom execution, actual space and surface suitability, rendered pagination, and the separate safety and sensitivity reads. The cited external sources were checked as described in the section report. No additional factual judgment rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:physical-education-grades-k-to-2:161": {"courses/physical-education-grades-k-to-2/u15-1/d161.md": "78d91c185e173e87"}, "day:physical-education-grades-k-to-2:162": {"courses/physical-education-grades-k-to-2/u15-1/d162.md": "66df8e7125b555a4"}, "day:physical-education-grades-k-to-2:163": {"courses/physical-education-grades-k-to-2/u15-1/d163.md": "6f900ff2fdd870ee"}, "day:physical-education-grades-k-to-2:164": {"courses/physical-education-grades-k-to-2/u15-1/d164.md": "94f58655fc269d1c"}, "day:physical-education-grades-k-to-2:165": {"courses/physical-education-grades-k-to-2/u15-1/d165.md": "30664ddaa47e116f"}, "day:physical-education-grades-k-to-2:166": {"courses/physical-education-grades-k-to-2/u15-1/d166.md": "4f5bef6b599c5c4d"}, "day:physical-education-grades-k-to-2:167": {"courses/physical-education-grades-k-to-2/u15-1/d167.md": "03fd7d38b7995813"}, "day:physical-education-grades-k-to-2:168": {"courses/physical-education-grades-k-to-2/u15-1/d168.md": "fa0a9fdbc9d12a0e"}, "day:physical-education-grades-k-to-2:169": {"courses/physical-education-grades-k-to-2/u15-1/d169.md": "7ac632fb0ebbf7ce"}, "day:physical-education-grades-k-to-2:170": {"courses/physical-education-grades-k-to-2/u15-1/d170.md": "1fdb3aeb4355420f"}} -->
