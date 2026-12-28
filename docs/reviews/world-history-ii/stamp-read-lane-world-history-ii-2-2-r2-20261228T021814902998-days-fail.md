STATUS: FAIL
Line: days world-history-ii 19-21

I read days 19, 20 and 21 in order, including teacher, student and home directions, their referenced questions, keys, source pieces and handbacks. All three run the sources engine with visible retrieval, an inspected response before the main independent task, individual work and fresh exit evidence. The blocking fault is at the outgoing day 21 boundary. Its specifically promised supervised retry does not reach the receiving day. The correction belongs on day 22 and does not require weakening day 21.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d021.md:96` → `u02-3/d022.md:33-35,55,67-69,93` | FIRM | handoff | `u02-2.md:79` and day 21's Tomorrow promise eight minutes at day 22 supervised support for unfinished E21 tickets and a separate five-minute fresh response for persistent errors. Day 22 receives the regular ticket, repairs G, J and K, and returns the organizer cue. Its own support directions omit the separate retry. `u02-3.md:233` covers unfinished work generally, but does not restore that retry. This breaks the explicitly named two-sided handoff in `LESSON-DAY.md:145-149` and the brief's lost-handoff rule. | In day 22's Other rooms block add “At day 22 supervised support, give unfinished E21 writers eight minutes before examples. Separately allow five minutes for a fresh farm-to-buyer link (error G), a business choice beside a public allocation (error J), or a rival contamination test (error K). Record the revised inference before related scoring.” Preserve the existing classroom repair. |
| `d019.md:17,27` and `sources-19.md:12-67` | SOFT | other | The directions assume the entire source sheet fits on one face with the student page behind it. The source contains 26 preformatted graph lines, four subheadings and eleven prose paragraphs. The default print geometry leaves little room for wrapping and spacing. Published print fit could not be established in the sandbox. | Proof the actual duplex sheet. If it overflows, move the Manchester and historical wage notes to the student-page side alongside the written prompt, retaining both graphs, credits and historical qualifications. |
| `d019.md:41-43,93` | SOFT | content | The page teaches the contrast between the payment and buying power, but never explicitly names the ledger's student term “money wages” (`ledger.csv:220`). | Replace “Real wages measure what pay buys” with “Money wages are the amount paid. Real wages measure what that amount buys.” Trim equivalent prose to retain the teacher cap. |
| `d020.md:75-83` | SOFT | ladder | The classroom path explicitly reads the longer evidence aloud. The home path says to read Bentley and Rochester without specifying who reads aloud. A student reading the entire current packet and saved Rochester passage independently could exceed the unit's 350-word target. | Change the home direction to “Read Rochester and Bentley aloud to the student. Have the student mark who supplied each account.” |
| `d021.md:48,58` and `items.csv:127` | SOFT | content | The practice stem asks students to distinguish freight demand from rules. The supplied map establishes freight savings as the incentive for warehouse location. It gives no change in demand for freight. The model answer itself uses savings. | In `s02-P21`, replace “Distinguish freight demand from rules” with “Distinguish freight savings from the hours rule.” Retain the existing evidence and independent judgment. |

Counts: 1 FIRM, 4 SOFT

- Day 19: 0 FIRM, 2 SOFT.
- Day 20: 0 FIRM, 1 SOFT.
- Day 21: 1 FIRM, 1 SOFT. The FIRM is counted once at the outgoing boundary.

Data fixes for the lead: For `items.csv`, row `s02-P21`, change the final stem sentence as specified above and increment `version` from `1` to `2` if adopted. Preserve the item ID, skill, standard and scoring demand. No handbacks.csv change is needed for the existing classroom returns.

For the layer above: none beyond the unit-plan wording identified in the section report.

Checked / not checked:

- **Day 19 engine and minutes.** `d019.md:31-67` gives 10 + 5 + 10 + 13 + 5 + 7 = 50 minutes. Dropping Partners leaves 45. Warm-up uses 5 minutes for distribution and return, 1 for bread, 1 for graph reading, 30 × 5 seconds for inspection and 30 seconds for recording. Together uses 5 minutes of guidance plus 60 + 150 + 30 + 60 seconds. Independent work uses 1 + 4 + 8 minutes, with the previous exit group named and the other students tracing and comparing. Partners uses 2 + 3 minutes. Exit uses 6 minutes including distribution and 1 for collection. Marking is 30 × 20 seconds = 10 minutes.
- **Day 20 engine and minutes.** `d020.md:31-65` gives 9 + 6 + 8 + 16 + 5 + 6 = 50 minutes, or 45 without Partners. Warm-up uses 5 minutes plus 60 + 150 + 30 seconds. Together allows 3 minutes for reading and marking, 30 × 2 × 3 seconds for inspection, 1 minute for correction and 1 for up to ten rechecks. Independent work uses 1 + 4 + 11 minutes. The remaining students have named evidence-chart work during coaching. Partners uses 2 + 3 minutes. Exit uses 5 + 1 minutes. Marking is 10 minutes.
- **Day 21 engine and minutes.** `d021.md:32-66` gives 10 + 4 + 10 + 13 + 5 + 8 = 50 minutes, or 45 without Partners. Warm-up uses 5 minutes plus 90 + 150 + 60 seconds. Together uses 5 minutes plus 60 + 90 + 30 + 30 + 90 seconds. Independent work uses 1 + 4 + 8 minutes with parallel regional annotation. Partners uses 2 + 3 minutes. Exit uses 7 + 1 minutes. Marking is 30 × 30 seconds plus 30 × 6 seconds = 18 minutes, explicitly disclosed.
- All three Together blocks use `Show: mark the page`, inspect every student's mark and specify a response to misses. All three independent blocks meet the 13-minute floor with flexible coaching inside the block. The home totals are 37, 36 and 39 minutes. No required paper, safety precaution or personal disclosure fault found.
- **Reading load.** Using `lesson.py`'s `words()` convention, the current student page, current evidence sheet, exit evidence and exit stem total approximately 336, 315 and 373 words respectively before read-aloud deductions. Day 20 explicitly reads the saved Rochester passage aloud. Day 21 reads its 26-word key and 47-word decision passage aloud, bringing the remaining current packet to approximately 300 words before its brief oral question. The classroom paths fit the unit's tighter target. Home reading depends on the adult's use of the directions.
- **Mechanical checks.** Both day-shape reports and the structural frame check passed for the assigned scope. The full lesson check encountered the temporary-directory limitation reported above. `lesson_course.py world-history-ii 19 21` with printing disabled returned zero failures. The two NOTE lines concern numbers in the day 19 and day 21 plan blocks. The historical counts and graph values are present in the source piece, and the 18-minute marking allowance is present in the day 21 header.

**Question-by-question teaching and answer check**

| Item | Where taught or retrieved | Answer exposure and key check |
|---|---|---|
| `s02-P19-a` | `d004.md:46`, `d017.md:39`, `d019.md:35` | Earlier bread-price pressure supports the invented fixed-pay case. The effect on purchases remains for the student. |
| `s02-P19-b` | `d017.md:45`, `sources-17.md:28-41`, `d019.md:35` | The retained axes teach comparison at one price. The rental-market consequence is new. |
| `s02-P19-c` | `d019.md:39` | The teacher asks before drawing the enlarged boundary. The home sequence likewise asks before the cue. |
| `s02-P19` | `d016.md:43,61`, `d019.md:35-59`, `sources-19.md:12-67` | Checked both graph intervals, the Manchester and occupation notes, and the wage account. The teacher supplies the limitation of average gains as a discussion cue, but students must provide reasons and a testing record. |
| `s02-X19(a)` | `d019.md:43` | The loaf calculation teaches division. The held-back evidence gives new quantities. The correct results are 10/8 and 12/11 baskets, approximately 1.25 and 1.09. |
| `s02-X19(b)` | `d019.md:39-43,57-59,93` | Checked the student page, both historical accounts, graph examples, retained materials and exit table. The table requires fresh judgments about professional jobs, population change, one wage and missing ownership evidence. No complete answer is supplied. |
| `s02-P20-a` | `d001.md:42`, `d020.md:35` | Earlier corroboration instruction supports the shared-origin test. The student must also distinguish a notice from proof of payment. |
| `s02-P20-b` | `d016.md:39`, `d020.md:39,47-51` | Checked the clerk example, Rochester passage and Bentley testimony. Identifying the speaker from each account is the source-reading task. Students still explain what the mediation permits. |
| `s02-P20` | `d020.md:39-57`, `sources-20.md:12-37` | Checked testimony, the reported Saturday offense, machinery hazards, housing and pollution. The comparison and missing perspective remain open. |
| `s02-X20(a)` | `d020.md:41-43,55-57` | Checked the practice entry against `exit-20.md:10`. The teaching entry withholds outcomes. The new entry supplies the reported work and court outcomes, from which students infer enforcement. One supported outcome suffices under the key. |
| `s02-X20(b)` | `d020.md:41,51,55-57` | Practice identifies limits of records. No particular unanswered question about the September case is supplied. |
| `s02-P21-a` | `s02.md:44`, `d005.md:38,48`, `d021.md:36` | This is the specified Biology retrieval, with prior practice distinguishing a public decision from evidence of its effects. It precedes the map and worked comparison. |
| `s02-P21-b` | `d019.md:39,59`, `d021.md:48` | The teacher models the observed decrease. The alternate explanation remains open. |
| `s02-P21-c` | `d020.md:43`, `d021.md:40-42` | The map identifies the unserved street. Students identify who could bear a cost before the teacher discusses removal. |
| `s02-P21` | `d021.md:42,48-58`, `sources-21.md:12-42` | Verified decreases of seven and two bags, journeys of 10 and 20 minutes and required arrivals of 9 a.m. and 8 a.m. With the specified uninterrupted shift, departures move from 8:50 to 7:40 a.m. The key's route reasoning holds. |
| `s02-X21(a)` | `d021.md:40-42,48-58` | Checked the retained maps, decision notes, home cues and `exit-21.md:10-18`. The port and water allocation are fresh. Students must evaluate unequal effects and distinguish the decisions. The diagram supplies no pollutant-source answer. |
| `s02-X21(b)` | `d016.md:43`, `d018.md:41`, `d020.md:41-43`, `d021.md:42,56-58` | Enclosure, hours rules and rail incentives are taught through the earlier cases. The student must project their possible effects in the newly supplied district. The earlier map provides an analogous model. |

- Verified the day 19 sponsorship contrast against the [Waltham industrial history](https://home.nps.gov/lowe/learn/photosmultimedia/waltham_lowell.htm) and [Tomioka industrial history](https://www.mlit.go.jp/tagengo-db/en/H30-00385.html). Other external evidence is identified by link in the section report.
- Checked the day 18 incoming promise, the intermediate handbacks, the day 22 receiving page and later reuse of the saved evidence. The ordinary five-minute returns and one-minute organizer cues are accounted for.
- No classroom trial, rendered-page review, sensitivity read or separate blind key pass was performed. The timing judgments are estimates. Anticipated errors remain memory-based predictions rather than observed student results.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:19": {"courses/world-history-ii/u02-2/d019.md": "c982bb3eb3d7a28c"}, "day:world-history-ii:20": {"courses/world-history-ii/u02-2/d020.md": "2a98a2787e0a1c99"}, "day:world-history-ii:21": {"courses/world-history-ii/u02-2/d021.md": "5f0b09bf8b57ab61"}} -->
