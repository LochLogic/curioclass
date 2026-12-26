STATUS: FAIL  
Line: days physical-education-grades-k-to-2 126-135

I read days 126 through 135 in full, in order, including their headers, teacher instructions, home versions, student pages, referenced items and handoffs. All ten days total 30 minutes and agree with their section blocks on timed role headings. The eight movement days contain retrieval, a visible whole-class check with a teacher response, substantial independent movement and an exit for every child. The assessment and response pages use their prescribed special shapes. Three FIRM findings remain across days 132 and 135. The other findings are SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d135.md:13,50–78 | FIRM | one-adult | The teacher must privately deliver the selected prompts to the pairs while also watching six 30-second actions or hearing four 45-second replies. Both alternatives consume the entire remaining interval. Seven minutes less 180 seconds cooling down and 60 seconds storing equipment leaves 180 seconds. Either 6 × 30 or 4 × 45 uses all 180. The pairs cannot start their unrehearsed, differentiated oral tasks without the teacher's prompts. | Use the first 60 seconds after cooling down for the quiet prompts to groups with matching needs. Give the teacher four 30-second watched turns or two 45-second spoken turns with 30 seconds for recording. Partners work concurrently for 90 seconds. Give unmatched children their own prompt and an independent response. Retain the final minute for storage. |
| d132.md:48–54 | FIRM | timing | The exit consumes 120 seconds settling equipment, 270 seconds hearing six children and 30 seconds filing. The total is 420 seconds before reading the playground case and question. The 24 children in pairs need to hear it too. | After the two-minute settling period, reserve 15 seconds to deliver `s12-X132` to everybody. Hear the six 45-second responses with marking included while twelve pairs answer simultaneously. Use the last 15 seconds for storage and filing. |
| d135.md:44–48,62–70,89–90 | FIRM | content | The F and G retry case uses regular brisk marching over weeks, the exact teaching context from days 130 and 131. Calling it another week leaves the original activity, time comparison and benefit rehearsal unchanged. The home version repeats the same case. | Use the reserved chalk-pattern hopping case for the knowledge retry in both rooms. Retain marching for instruction and practice. Revise the linked item rows as specified in the section report. |
| d127.md:13–14,52–64 | SOFT | timing | The watched group uses 5 × 4 = 20 balls before collection. Five 32-second turns plus 20 seconds for collection and change fill all 180 seconds. The number and location of spare balls matter, particularly with the additional stationary-tap station. The rehearsal provision helps, but the ordinary supply list does not demonstrate the arrangement. | Stage ten rolling balls and ten soft kick balls or socks in separate side bins for each five. Use imaginary stationary taps elsewhere if necessary. Time a complete five-child changeover with the actual retrieval route. |
| d129.md:46–52 | SOFT | timing | The return allows 15 seconds for moving five runners to their new spots, hearing the instruction and question, and completing a ten-second interval. Only five seconds remain for everything outside the interval. The adjacent spots make this conceivable, but there is little recovery time for a misunderstood direction. | Give the neutral breathing option before the running station finishes. Indicate the adjacent return spots during the stop and reserve the ten-second interval intact. Keep retrieval separate. |
| d133.md:65,95–97 | SOFT | handoff | The exit correctly saves feedback for 135. Tomorrow merely describes the next check. It omits the conduct entry that must travel to 134 and the observations that drive the later response. Both receiving pages do retrieve them. | Replace Tomorrow with `Carry day 133's one direction and clearance mark into day 134. Hold missed tap, swing, kick and safety cues for the private return on day 135.` |
| d134.md:13,48–60 | SOFT | one-adult | Each knowledge round uses 5 + 45 + 10 = 60 seconds. The two paper rounds can require 15 individually identified slips per half-class. If the adult distributes them one at a time during the ten-second change, that allows at most 10 ÷ 15 = 0.67 seconds per child before collection. Covered collection at each spot helps, but the distribution instruction is ambiguous. | Preposition both identified, separately covered slips and a pencil at each response spot before class. Have children open only the announced number and deposit each refolded slip into the covered collection at their spot. The teacher can then scan signs and manage the switch. |

**Counts: 3 FIRM, 4 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 126 | 0 | 0 |
| 127 | 0 | 1 |
| 128 | 0 | 0 |
| 129 | 0 | 1 |
| 130 | 0 | 0 |
| 131 | 0 | 0 |
| 132 | 1 | 0 |
| 133 | 0 | 1 |
| 134 | 0 | 1 |
| 135 | 2 | 0 |
| **Total** | **3** | **4** |

**Data fixes for the lead:**

- Update `items.csv` rows `s12-X135d`, `s12-X135e`, `s12-X135f` and `s12-X135g` to the reserved hopping case and exact stems specified in the section report. Preserve IDs, keys, error letters and skill links.
- No change is needed to `days.csv` part totals for the day 132 or 135 timing fixes. Both repairs fit the existing exit allocations.
- The error G register discrepancy and day 134 assessment architecture are reported with their owning layers above.

**For the layer above:**

- Revise `u12-1.md:232,286–290` alongside the day 132 and day 135 exit changes so the section and day instructions continue to agree.
- Resolve the day 134 conflict between `frame.md:73–76`, `days.csv:135` and `s12.md:87`. The prescribed motor watch takes ten minutes and the knowledge watch eight. Six two-minute motor visits plus the same knowledge watch would take 20 minutes. The day implements the unit's 18-minute arrangement faithfully.
- Reconcile the E5 shape description in `items.csv:446` and `u12-1.md:104,272` with the required active assessment sequence. Preserve the independent chest-location check.

**Checked / not checked:**

- Both requested `dayshape.py report` commands returned no findings for these days or their plan. The three course-wide day findings concerned days 73, 75 and 76.
- `lesson.py check` initially stopped for lack of a writable temporary directory. The nonprinting rerun reported zero failures for every scoped day and piece. The only scoped NOTE was that day 136 is unwritten. The overall check returned 1 outside this section. The fallback frame check returned zero failures. Print pagination and ticket fit were not checked.
- Compared all ten day headers with `days.csv` for kind, school day, supplies and safety. Each matched. All ten timed role sequences matched the section plan. Teacher prose was 441 to 450 words, student reading 17 to 42 words, and every home version totaled 16 minutes.
- Checked the eight movement days against the five-minute course floor. Their independent blocks are respectively 12, 18, 18, 18, 13, 18, 15 and 18 minutes. Day 135 provides six minutes of actual solo work within its eight-minute independent block, meeting the course-specific Respond floor.
- Checked the active-time arithmetic. The usual station arrangement gives four opening minutes plus 5 × 135 seconds away from the teacher, totaling 15 minutes 15 seconds. Day 134 gives four opening minutes plus 5 × 90 seconds and four minutes during the other half's knowledge round, totaling 15 minutes 30 seconds. Day 135 plans 3 + 4 + 4 + 4 = 15 active minutes. These are planned allocations, not measured activity.
- Checked the unscored baselines, all three closure actions, the single carried conduct entry, the seven day 134 responses, the nine selectable retry items, the shortened paths and the privacy of the day 131 drawing. Checked the incoming day 125 handoff and outgoing `handbacks.csv:249`. The receiving day 136 page remains unavailable.
- Checked the published purposes of the [988 Lifeline](https://988lifeline.org/) and the [National Child Abuse Hotline](https://www.childhelphotline.org/). The home notes distinguish emotional distress from abuse concerns. The movement and health sources are linked in the section report.
- No classroom observation, live timing trial, individual medical review or rendered-art review was conducted. No additional factual conclusion rests solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-k-to-2:126": {"courses/physical-education-grades-k-to-2/u12-1/d126.md": "504d65058f979d2c"}, "day:physical-education-grades-k-to-2:127": {"courses/physical-education-grades-k-to-2/u12-1/d127.md": "0550fafd39ddf0d8"}, "day:physical-education-grades-k-to-2:128": {"courses/physical-education-grades-k-to-2/u12-1/d128.md": "3b199a3e19a30a8c"}, "day:physical-education-grades-k-to-2:129": {"courses/physical-education-grades-k-to-2/u12-1/d129.md": "79ec48e12d653b3c"}, "day:physical-education-grades-k-to-2:130": {"courses/physical-education-grades-k-to-2/u12-1/d130.md": "fab8c4c62ddce5a3"}, "day:physical-education-grades-k-to-2:131": {"courses/physical-education-grades-k-to-2/u12-1/d131.md": "c32c6eefd769fa98"}, "day:physical-education-grades-k-to-2:132": {"courses/physical-education-grades-k-to-2/u12-1/d132.md": "94210535fd325190"}, "day:physical-education-grades-k-to-2:133": {"courses/physical-education-grades-k-to-2/u12-1/d133.md": "e6de8e82486ed375"}, "day:physical-education-grades-k-to-2:134": {"courses/physical-education-grades-k-to-2/u12-1/d134.md": "36fabe5ff885a106"}, "day:physical-education-grades-k-to-2:135": {"courses/physical-education-grades-k-to-2/u12-1/d135.md": "acc05aaea1137c14"}} -->
