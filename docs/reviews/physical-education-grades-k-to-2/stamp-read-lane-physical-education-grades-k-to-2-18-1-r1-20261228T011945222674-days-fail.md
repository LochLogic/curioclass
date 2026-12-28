STATUS: FAIL
Line: days physical-education-grades-k-to-2 191-200

## Reader: clock (its own verdict: fail)

I read days 191 through 200 in full and in order. Every school-day heading totals 30 minutes, every home version totals 15 minutes and all listed dependency paths exist. The individual actions expose additional faults in picture checks, exit timing and shortened meetings. The following counts exclude faults already counted at their origin in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d193.md:46-50,58-64,112` | FIRM | one-adult | Both the chalk retrieval and Mara practice require inspecting every child's point. Thirty points × 3 seconds plus ten retries × 3 seconds = 120 seconds, consuming each full two-minute block before naming pictures, asking the question or explaining the correction. The 25-minute version reduces Together to 60 seconds, below the initial 90-second scan alone. `materials.csv:208-209` supplies only one room copy of each picture. | Give every child a matching picture or an unambiguous individual response card. Allow 150 seconds for each check, including directions and retries. On the 25-minute path use the second-meeting version instead of cutting Together to one minute. |
| `d193.md:76-90` | FIRM | timing | The exit assigns 45 + 45 + 6 × 45 = 360 seconds of 360 to placements and individual responses. Slowing down, hiding the teaching tray, naming five pictures, reading the three directions, closing bags and revealing the bench have no separate time. The split version repeats the same six-minute exit. | Make the exit seven minutes. Reserve 30 seconds for the garden introduction, 90 for placements, 30 for closing bags and introducing the bench, and 270 for the six response groups. Take the extra minute from the optional walk or add it to the second meeting. |
| `d193.md:112`, `d194.md:106`, `d195.md:102`, `d196.md:112`, `d197.md:98`, `d200.md:97` | FIRM | safety | The split schedules omit the required water break from one meeting. Day 193's first meeting is 13 minutes without water. The second meetings on 194, 195, 196 and 197 contain respectively 13, 12, 14 and 13 minutes without water. Day 200's first meeting contains 14 minutes without water. `s18.md:91` requires a break each session. | Add two minutes of water to every affected meeting, naming the stop and restart. The resulting meetings are respectively 15, 15, 14, 16, 15 and 16 minutes before other timing repairs. Preserve this break on folded paths too. |
| `d198.md:80-82,112` | FIRM | timing | The split path adds water during an away visit without reallocating the existing work. In the first three visits, group two has partner practice, its watch and ribbon revision. Group three has ribbon revision, partner practice and its watch. Each already occupies 3 × 180 = 540 seconds. Neither has the additional 120 seconds for water in those visits. | On the split path give the class a separate two-minute water stop after the three visits. The printed 7 + 9 + 2 = 18 minutes then becomes 20. Retain the assigned practice and ribbon visits. |
| `d199.md:73,97` | FIRM | timing | The shortened assessment reduces closure to four minutes. Combining the 15-second folder collection with cleanup still leaves 120 seconds for water + 60 for slower marching + 45 for an extended answer + 60 for equipment and records = 285 seconds in 240. | Keep the five-minute close. For a 20-minute meeting use two minutes of setup, four minutes of warm-up, nine minutes of assessment and five minutes of closure. Keep the full opening in a 25-minute meeting. |
| `d193.md:90` | SOFT | one-adult | The first five can finish their responses with 225 seconds remaining. Securing a bag is brief, and the direction to trace the walk quietly supplies no repeated route or change of movement for that interval. | Give the other groups a repeating quiet sequence of marching, heel touches and tracing the pretend walk until the final signal, with bags closed. |
| `d197.md:68-76` | SOFT | timing | The six 60-second visits and two closing minutes fill the eight-minute exit. Reversing signs, checking private destinations and accommodating a child arriving at a different station must all occur inside the visits. A wrong destination can use much of the ten-second change allowance. | Stage reversible signs beforehand. Have station groups turn them over together on a signal and include the private destination point explicitly within each observation. Reserve extra travel time when a destination is occupied. |
| `d199.md:57-69` | SOFT | timing | The two picture arrays, spoken prompts and two concealed selections share 30 seconds. The remaining 45 seconds provide nine seconds per child for the halfway response, travel between private positions and separate marks. This leaves little tolerance for a slow folder exchange. | Specify the first and second array timing separately. Record the halfway response immediately and state that the two secured selections are verified and entered during the existing after-class folder review. |

Counts: 5 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 191 | 0 | 0 |
| 192 | 0 | 0 |
| 193 | 3 | 1 |
| 194 | 0 | 0 |
| 195 | 0 | 0 |
| 196 | 0 | 0 |
| 197 | 0 | 1 |
| 198 | 1 | 0 |
| 199 | 1 | 1 |
| 200 | 0 | 0 |

The repeated split-meeting water fault is counted once on 193 and also affects 194, 195, 196, 197 and 200. Zero additional findings on a day does not clear its section-level faults.

Data fixes for the lead: In `materials.csv:208-209`, provide individual copies for the Day 193 pointing checks alongside the teacher copies. Retain the teacher's Mara tray for 194 and folded 195. Add those quantities to `d193.md:21`. Retain the full-length assessment allocation in `days.csv:200`.

For the layer above: The section report identifies the required scheduling changes and the shorter-period conflict.

Checked / not checked:
- Walked all ten full schedules, optional cuts, 20-minute and 25-minute versions, the 64-session calendar, the shortened school year, one-lane operation and no-helper alternatives. No separate once-a-week schedule was specified.
- Checked the six groups of five, partner and trio work, first attempts, pending responses, repair branches, changeovers, water, equipment return, preparation, marking and paper availability.
- Checked the home schedules for one adult and one child. No physical classroom trial was conducted.
- Ran the read-only `dayshape.py shape` query. Left mechanical reports, keys and unrelated content checks to the assigned readers. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all ten day files in order, including their teacher and student text, practice, partner responses, independent attempts, exits and home versions. I compared each prompt with the available pictures, preceding instruction and key. One additional day-level answer giveaway stands on day 193. The shared question faults are counted in the section report only. The day 199 assessment itself has no independently established question fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d193.md:62-64`, `items.csv:703` | FIRM | key | After a miss on `s18-P193-2`, the teacher explicitly identifies the orange as the energy-giving food and directs everyone to try the same tray again. A child can point to the just-named answer without distinguishing food from water. The first attempt is viable. The prescribed repeat breaks `lessons.txt:36,39` because it asks for the identical answer immediately after revealing it. | Keep the first attempt and the explanation. For the retry, replace the orange with the toast already pictured in `mara.md`, alongside water, and ask which picture supplies energy on the changed tray. Record it as a separate practice case. |
| `d193.md:54-64,101-104`, `mara.md:10` | SOFT | key | The sheet contains orange and water above milk, soda and toast. The original tray is specified in class, but the home direction simply says to show Mara's tray. Milk and toast also supply energy. If the whole sheet is shown, the orange-only answer is ambiguous. | Specify the two-picture tray for the first question in both rooms. Separate the lower pictures before showing it. Use the toast for the changed retry. |
| `d198.md:82`, `ribbon.md:10` | SOFT | key | The direction to fix the ribbon walk is followed immediately by the complete correction. The page does not distinguish the teacher's expected answer from what should be said before the child acts. There is no explicit direction to read that correction to the child, so an actual giveaway is not established. | Ask privately, “What would you change for this walk?” Label the existing correction as the teacher's look-for after each response. Accept either suitable starting drink when water is placed at the break. |

Counts: 1 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 191 | 0 | 0 |
| 192 | 0 | 0 |
| 193 | 1 | 1 |
| 194 | 0 | 0 |
| 195 | 0 | 0 |
| 196 | 0 | 0 |
| 197 | 0 | 0 |
| 198 | 0 | 1 |
| 199 | 0 | 0 |
| 200 | 0 | 0 |

Data fixes for the lead:

- Add `s18-P193-3` to `items.csv`, day 193, practice 3, `SHAPE.S2.2.11`, `fuel`, teacher-judged, spoken, immediate feedback only. Stem “Which picture gives Mara energy on this changed tray?” Answer “Toast.” Steps “Show only toast and water. Needed for has it: Points to or names toast.” Samples “Points to toast. | Points only to water.” Skill `g2-foods-energy`.
- Add `s18-P193-3` to `wrongs.csv` with “Points only to water.”, error `x`, and feedback distinguishing food energy from fluid replacement. Add the ID to `handbacks.csv:313` alongside the other day 193 practice items.
- In `items.csv:703`, specify that only orange sections and water are visible for the original question.

For the layer above: none beyond the section findings already reported.

Checked / not checked:

- Checked the earlier teaching of effort, landing, planted turns, rhythm, sequences, route reading and cue matching against days 60, 94–96, 136, 161, 166, 181, 185 and 190. Health day 60, lines 42–46, teaches food energy and suitable alternative snacks.
- Checked all movement exits as performances. The live jump, controlled landing, linked turns, uncounted pass and equipment return require the child to perform the skill. A prior demonstration alone does not give away that performance.
- Checked day 199's two alternative movement tasks and all three knowledge questions. Day 191 lines 54–56, day 194 lines 56–74 and day 195 lines 54–64 teach the motor features. Day 193 lines 46–56 and 116 and day 196 lines 54–66 teach the food and drink decisions. The sidewalk and drinks arrays are unmarked, and day 199 line 65 removes the pictures before the halfway response.
- Checked the home question references against the home-view generation logic in `scripts/lesson.py`. Assessment questions are automatically included for the adult. No rendered files were opened.
- External source verification and its limits are recorded in the section report. No additional factual finding rests on memory.
- Mechanical checks, minutes and promises between pages were left to the other readers as instructed. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read all ten days in order, including their home, other-room and shorter-period versions, day 190's exit and Tomorrow, and the available records for days 201 and 202. The day headings, minutes, `Show:` lines, `drop_first` entries and classroom item IDs agree with their corresponding section blocks. The following independent day-level faults remain. The section-level findings above are counted only there.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d193.md:54-64; d197.md:54,68-76 | FIRM | lost | Section field 4, u18-1.md:118-125, promises the food contrasts on day 193. The page shows appropriate choices and sets aside soda, but does not show saving all drinking for home, waiting until play ends or using milk at the break beside their corrections. Those contrasts first appear on 194. Likewise, u18-1.md:126 promises the old-arrow versus changed-arrow contrast on 197. The page practices forward changes and judges the reversal without showing the promised contrast afterward. | On 193 use the existing tray and walk to contrast F, G and L explicitly, with the appropriate before and during choices. On 197 show the two arrow choices side by side after all independent responses, during the sign recall. Preserve the unseen reversal until everyone has answered. |
| d198.md:42,54-58 | FIRM | handoff | Day 197's Tomorrow names M. Section field 4 at u18-1.md:126 and errors.csv:241 promise tracing the arrow and walking the indicated change with ropes down when many miss. Day 198 gives only a trace. Its subsequent work checks stopping inside a space and the two rope skills. No directed walking retry receives the promised action. | In the five-minute return, have the affected children trace and walk a changed arrow with all ropes down. Check the actual destination. Give anyone still following the old direction another changed arrow during the first practice visit, with its own stated time. |
| d196.md:70; d197.md:21-23,42; d198.md:21-23,42 | FIRM | handoff | The original route drawing is clipped into the folder on 196 and returned for inspection on 197. `materials.csv:213` lists the original route only on 196, and the receiving page omits `route.md` from `leans_on`. When 197 is folded, u18-1.md:293 promises the same return on 198, but that page names only the pinwheel and never asks the child to revisit the drawn coil. | List the original route alongside the pinwheel in both receiving headers and add `route.md` to both dependency lists. On folded 198 return the original drawing and check the coil placement during the existing strip return. Update the materials row. |
| d193.md:44 | FIRM | lost | The page asks every child which face fits the march and scans the answer. The section promises this question at u18-1.md:197. The two day 193 practice rows, items.csv:702-703, cover the chalk sort and Mara's tray only. The face question has no row, contrary to LESSON-DAY.md:54-56,212. | Add a spoken, unscored practice row for the private effort-face question. Reference it on the page. Accept any personal effort level and keep the response private. |
| d193.md:98-104; d194.md:92-98; d196.md:98-104; d197.md:84-90; d199.md:83-89; d200.md:83-89 | FIRM | handoff | The home versions depend on materials or earlier work the parent is never fully told to prepare or retain. Day 193 uses an effort face and Mara's tray without identifying their contents, and 194 expects the previous picture work. Day 196 tells the parent to draw both strips without giving the original station order and set, and 197 expects yesterday's strip. Day 200 tells the parent to read a reminder that 199 never instructs the parent to make. The home view supplies the referenced item rows, but does not reproduce the teacher's print directions. | Name the effort faces, Mara tray and bag to retain on 193 and retrieve them on 194. On 196 name the original route, its three signs in order, its practice pictures and the separate pinwheel. Retain both strips for 197. On 199 have the parent privately mark one reminder from the child's attempt and save it for 200. Name the folded reminder and clean lantern strip in the 200 home directions. Give a substitute when the preceding home day was skipped. |
| d191.md:106,122-124; d192.md:106; d193.md:116; d194.md:110; d195.md:108; d196.md:116; d197.md:102; d200.md:101 | FIRM | lost | LESSON-DAY.md:207-208 requires the sentence frames under Words and supports to appear on the student page too. Eight days supply frames to the teacher but omit them from the student side. This includes the two section-promised frames at u18-1.md:362-363. | Put each existing incomplete sentence on its corresponding student side, read it aloud and keep it available for supported rehearsal. Hide or put away the frames before independent evidence where the plan requires that. |
| d191.md:38,42 | SOFT | handoff | The day receives the personal reminder and the priority list from 190 correctly. The additional practice cue in handbacks.csv:310, putting the paddle down before a change, is only implicit in the equipment routine. | During the existing reminder minute, briefly mime putting the paddle down before changing and connect it to the stopped rope. |
| d195.md:104 | SOFT | handoff | “On the short calendar” is ambiguous. The 64-session path folds 192 and 194, while the year ten school days short folds only 197 in this unit. The day 195 direction could cause unnecessary changes on the latter path. | Begin the paragraph with “On the 64-session path, when days 192 and 194 were folded.” |

Counts: 6 FIRM, 2 SOFT. Repeated findings are counted once at their first affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 191 | 1 | 1 |
| 192 | 0 | 0 |
| 193 | 3 | 0 |
| 194 | 0 | 0 |
| 195 | 0 | 1 |
| 196 | 1 | 0 |
| 197 | 0 | 0 |
| 198 | 1 | 0 |
| 199 | 0 | 0 |
| 200 | 0 | 0 |
| **Total** | **6** | **2** |

Data fixes for the lead:
- `materials.csv:213`, `rope route`, change `used_days` from `196` to `196 197 198`. Add that the original drawing returns on 197 or on 198 when folded.
- `materials.csv:203,219-220`, add `201` to `used_days` for the numbered folder, returned reminder if reused, and corrected lantern strips. The return is already scheduled in handbacks.csv:320.
- Add `s18-P193-3` to `items.csv` as a day 193 spoken practice item, `SHAPE.S2.2.10`, part `change`, skill `k-body-notices`, stem “Which face fits that march?”, accepting easy, medium or hard as a private personal response. Add the corresponding `wrongs.csv` row with error `x` for comparing classmates instead of indicating personal effort. Give immediate private feedback without judging intensity.
- Record the additional M retry and any other newly allocated repair minutes in `handbacks.csv` when the section repair schedule is revised.

For the layer above: The section report identifies the return-slot collision, missing additional repairs, day 192 return-minute conflict, day 191 cool-down and missing lantern comparison. The shorter-period calendar also needs the lead's decision described there.

Checked / not checked:
- Checked all ten classroom and home versions, the room alternatives, both calendar folds, the preceding exit and Tomorrow, and every section item against its handback entry.
- Verified 17 exit rows, six end rows and 14 practice rows. Day 199's home assessment items are supplied automatically by `lesson.py:2541-2543`.
- Both day-shape checks were clear for days 191 to 200. The three reported movement-engine findings belong to days 73, 75 and 76.
- The full lesson check could not create temporary print files. The read-only targeted check without print rendering returned zero failures, and `frame.py check` returned zero failures. Printed page fit was not checked.
- Days 201 and 202 are unwritten. The day 200 outgoing return and unscored carry are recorded, but receipt on those pages cannot yet be verified. The mechanical check reports both as notes.
- No files were changed. No external factual or memory-based finding was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-k-to-2:191": {"courses/physical-education-grades-k-to-2/u18-1/d191.md": "97de1a4b41d32334"}, "day:physical-education-grades-k-to-2:192": {"courses/physical-education-grades-k-to-2/u18-1/d192.md": "2ecff8e776e4aee5"}, "day:physical-education-grades-k-to-2:193": {"courses/physical-education-grades-k-to-2/u18-1/d193.md": "e24769fe297a17b9"}, "day:physical-education-grades-k-to-2:194": {"courses/physical-education-grades-k-to-2/u18-1/d194.md": "0d970bbf19df8960"}, "day:physical-education-grades-k-to-2:195": {"courses/physical-education-grades-k-to-2/u18-1/d195.md": "41a898b227a2173f"}, "day:physical-education-grades-k-to-2:196": {"courses/physical-education-grades-k-to-2/u18-1/d196.md": "05f2eb423530935c"}, "day:physical-education-grades-k-to-2:197": {"courses/physical-education-grades-k-to-2/u18-1/d197.md": "1899da587727618e"}, "day:physical-education-grades-k-to-2:198": {"courses/physical-education-grades-k-to-2/u18-1/d198.md": "36571608cacdf4e4"}, "day:physical-education-grades-k-to-2:199": {"courses/physical-education-grades-k-to-2/u18-1/d199.md": "c0d858dfd8698f91"}, "day:physical-education-grades-k-to-2:200": {"courses/physical-education-grades-k-to-2/u18-1/d200.md": "1d9032b9cc7886e4"}} -->
