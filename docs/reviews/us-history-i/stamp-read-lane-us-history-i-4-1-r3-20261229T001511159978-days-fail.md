STATUS: FAIL  
Line: days us-history-i 51-54

I read days 51 through 54 in order, including the teacher, home and student pages, the associated practice and exit rows, each source and ticket, and the incoming and outgoing hand-offs. All four days follow the sources engine in their stated order and contain genuine retrieval, visible individual checks and independent exits. Two FIRM findings remain, one shared preparation failure counted at its first occurrence and one missing operational hand-off on day 51.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d051.md:9,75`, repeated at `d052.md:74`, `d053.md:66`, `d054.md:72` | FIRM | timing | Each day promises eight minutes of preparation and directs the teacher without copies to supply individual hand-copied readings. Kit 21 rule 4 counts copying for the whole class and limits ordinary preparation to ten minutes. On day 53 the Bagley passage alone is 120 words × 30 = 3,600 handwritten words, requiring 450 words per minute in eight minutes. On day 54 the three histories alone total 127 × 30 = 3,810 words, or 476 words per minute. Both exclude every other paper, preparation and distribution task. Dropping Partners saves no preparation time. | Replace the daily hand-copy instruction with an explicitly provisioned, reusable set of 30 source packets for the unit. Keep clean evidence backs separate until the exit. Give students numbered loose paper for every response and display or read the question when due. State how the reusable set is obtained before the unit, and account for its preparation separately. Where no set can be supplied, write and time a genuine alternative that preserves individual source access. Apply the change to all four days and the opener. |
| `d051.md:15–18,100` | FIRM | handoff | `handbacks.csv:133` requires the charter revision with C1-P50-10. Day 50 prints that prompt in Tomorrow, but day 51 names only its bare ID, omits the earlier teacher page from materials and dependencies, and supplies no question to give the group. The student side of day 50 ends its numbered practice at P50-9. The five-minute revision therefore depends on a missing prompt. `LESSON-DAY.md:108–110,313–314` requires the necessary outside pieces and a usable standalone teacher page. | List the retained day 50 teacher prompt in materials and its source page in `leans_on`. Replace the bare ID in Tomorrow with `[[C1-P50-10]]` so the teacher receives the actual question and can read it without exposing the answer. Retain the same prompt for the persistent group after day 52. |
| `d051.md:12,15–16,27` | SOFT | other | The reading and ticket already consume the two new printed items. The bilingual family note is listed for every student in `materials.csv:213` and is to be sent today, but its production and distribution are unspecified. | State that the family note is already supplied in the unit's family materials, or specify another existing distribution route. Count it if it is newly printed today. |
| `d052.md:40–42,58–60` | SOFT | content | New England is the named regional focus in `days.csv:53`. The lesson uses Boston and Lowell but leaves the regional identification implicit, especially for students working on the alternative shortage task. | Begin Teach by locating Lowell and Boston in Massachusetts, New England, and identify the mill and port functions. Keep the three-minute total by combining this with the scale demonstration. |
| `d053.md:34,50` | SOFT | one-adult | The three repair intervals account for all five minutes. The teacher must also decide which individual links remain unresolved. The page gives no scanning arrangement for that decision. A second complete inspection at three seconds per mark would require another 30 × 3 × 3 = 270 seconds. A second inspection is avoidable, so this is not a demonstrated overrun. | Have readers mark three fixed positions on the same diagram. During each interval scan its single position and record a small M, Z or AC beside unresolved responses. State that this scan supplies the retry list. |
| `d054.md:54–58` | SOFT | timing | Five retry minutes, five table minutes and at least six paragraph minutes consume all 16 minutes. The labor-supply explanation and the instruction about documented versus possible employment have no explicit place inside those intervals. | Give both directions before starting the five-minute table interval, during the end of Teach, or explicitly include them in the first table minute. Preserve six writing minutes. |

**Counts:** 2 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 51 | 2 | 1 |
| 52 | 0 | 1 |
| 53 | 0 | 1 |
| 54 | 0 | 1 |

The shared no-printer failure affects all four days and is counted once on day 51.

**Data fixes for the lead:** Add a teacher material for the retained charter prompt, made on day 50 and used on days 51 and 52, kept with the private course-check materials. Its note should identify C1-P50-10 and the source `courses/us-history-i/u03-2/d050.md`. Register the reusable packet provision if adopted. The three practice rows are counted in the section report only.

**For the layer above:** None beyond the section findings. The required goals and the 50-minute teaching blocks can be preserved.

**Checked / not checked:**

- `dayshape.py shape` gives the sources engine, a 13-minute independent floor and `Show:` in Together. The verbose day and plan reports contain no finding for these days.
- The browser-backed lesson check could not create temporary print files. `frame.py check us-history-i` returned zero failures. Direct calls to the read-only day checks returned zero failures on all four days. Notes about 21 and 25 on days 51–53 refer to kit and marking metadata, with no contradictory teaching minutes.
- Checked all four `days.csv` rows, 33 practice rows, four exit rows, associated wrong answers, standards parts, materials, source and ledger entries, hard-to-see rows and handbacks. Checked the relevant day 50 and day 55 receiving or sending instructions.
- The following arithmetic assumes 30 students and simultaneous partner work. Classroom performance remains untested.

| Day | Parts in order, minutes | Independent work and one-adult checks | Short path |
|---|---|---|---|
| 51 | 9 + 6 + 8 + 15 + 5 + 7 = 50 | Warm-up scan 30 × 3 seconds = 90 seconds. Together 1 + 2 + 3 + 1 + 1 = 8, including 60 × 3 seconds. Two private returns leave 3 + 10 = 13 solo minutes. Writing scan 90 seconds. Exit 1 + 5 + 1. | 45, dropping Partners. |
| 52 | 9 + 3 + 7 + 20 + 5 + 6 = 50 | Warm-up 1 + 1 + 2 + 5. Together 0.5 + 2 + 3 + 0.5 + 1 = 7. With both readiness gaps and A, solo time is 5 + 4 + 3 + 2 = 14 minutes after excluding the contrast and supply model. A 30-second mark followed by 30 × 3 seconds fits a two-minute retry. Exit 1 + 4 + 1. | 45, retaining both readiness repairs and A. |
| 53 | 8 + 8 + 6 + 16 + 5 + 7 = 50 | Opening 1 + 0.5 + 1.5 + 5. Together has two minutes to mark and 90 seconds to inspect 30 actions, leaving 150 seconds for reading, correction and recheck. Solo 5 + 3 + 8. Writing scan 30 × 6 seconds = 3 minutes. Exit 1 + 5 + 1. | 45, retaining the belt retries. The strike history remains available for day 54. |
| 54 | 8 + 8 + 6 + 16 + 5 + 7 = 50 | Opening 1 + 2 + 3 + 0.5 + 1.5. Together 2 + 3 + 1, including 60 × 3 seconds. Solo 5 + 5 + 6. Writing scan 90 seconds. Exit 1 + 5 + 1. | 45, retaining R and W retries and the migration table. |

- The 15 partner pairs work simultaneously. Each five-minute exchange holds two one-minute turns and three minutes of private work or correction. All four days permit passing or silent participation.
- Marking is 30 × 20 seconds = 10 minutes daily. Day 51 adds up to 30 × 30 seconds = 15 minutes of charter verification, correctly declared as 25 minutes total. The separate five-minute supervised revision sessions are named.
- Reading counts using `lesson.words()` for the student page, current source and both ticket portions before read-aloud exclusions are 469, 448, 544 and 471. Day 51's Bagley line and trips, day 53's glossed Bagley passage and February account, and day 54's German account have explicit read-aloud directions. Day 52 also reads the shop note aloud and uses alternative practice paths. I found no demonstrated breach of the 450-word limit on the required independent paths.
- The following checks include both the teaching evidence and the search for a copyable answer.

| Scored question | Where taught | Answer exposure and verdict |
|---|---|---|
| `s04-X51` | `d051.md:47–55,61–63`, `sources-51.md:12–34` | Checked the route panels, transfer log, storage note, student frame and `ticket-51.md:10–17`. The pottery junction supplies route evidence. Students still have to connect both markets and infer a service. No complete answer appears in the teaching materials. |
| `s04-X52` | `d052.md:40–48,54–62`, `sources-52.md:20–30` | Checked the shaft bill, gear delay, capital definition, cotton map and `ticket-52.md:10–13`. The two transactions identify the decision makers. The effect of replacement on weaving and cargo must be inferred. The teaching case uses a different transaction. |
| `s04-X53` | `d053.md:38–46,52–54`, `sources-53.md:12–24` | Checked the workforce statement, magazine passage, strike history, timeline correction, sentence frame and `ticket-53.md:10–12`. Young women are explicitly taught. The new magazine selection and ten-hour petition require a fresh comparison. Practice is put away at line 62. |
| `s04-X54` | `d054.md:40–50,54–60`, `sources-54.md:14–25` | Checked both histories, the exclusion campaign, the completed-table directions and `ticket-54.md:10–14`. The new arrival and vacancy records require distinguishing actual arrivals from potential applicants and applying the evidentiary limit to a new advocate's statement. The teacher's earlier explanation supplies the principle. |

- Checked the labeled A, M, Z, AC, R, W, E and P repairs, including the day 55 reception of the migration evidence. The day 52 field and supply repairs have separate modeling, practice and changed-case intervals. Day 57's exit returns to both cotton relationships.
- No compelled personal disclosure, historical reenactment or unsafe student activity found. The paper cutter is used in teacher preparation.
- Historical source verification is listed in the section report. No additional historical conclusion rests solely on memory. Print fit, actual classroom execution and a blind scoring pass remain unverified.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:us-history-i:51": {"courses/us-history-i/u04-1/d051.md": "ae1dd363e61b41f4"}, "day:us-history-i:52": {"courses/us-history-i/u04-1/d052.md": "7597fefe04db73fa"}, "day:us-history-i:53": {"courses/us-history-i/u04-1/d053.md": "04b5df89fd433d3d"}, "day:us-history-i:54": {"courses/us-history-i/u04-1/d054.md": "bc2a83124698453b"}} -->
