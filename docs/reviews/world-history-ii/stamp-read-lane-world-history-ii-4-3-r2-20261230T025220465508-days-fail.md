STATUS: FAIL  
Line: days world-history-ii 48-49

I read days 48 and 49 in order, including their student and home directions, expanded item stems, evidence, practice keys, incoming and outgoing returns, and both period lengths. Both days run the sources engine in substance. Day 48 has one independent FIRM finding in its opening check. Day 49 has no additional FIRM beyond the shortened-route omission counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d048.md:37,109–111; items.csv:357; key-48.md:12 | FIRM | key | `s04-P48w` asks what the clerk did immediately after stating that the clerk copies the account. The teacher reads this aloud, and the private key accepts “copied.” That second answer can be taken directly from the stem, breaking AGENTS.md:114–116 and kit lesson 1. The observer distinction remains a legitimate retrieval task. | Replace the stem with “An invented log in a clerk's handwriting says, ‘The mechanic reports a broken belt.’ Whose observation is recorded? What role did the clerk have?” Accept the mechanic as observer and the clerk as recorder. Retain the two response spaces, scan and correction. |
| d048.md:35; u04-3.md:45,76 | SOFT | content | The K repair asks writers to mark the audience and missing responses to an invented library request. The request itself appears nowhere in the supplied materials. The board and a feasible repair slot are available, so the teacher can supply it. | Supply the exact board text in the teacher directions, “Library notice to borrowers. Please return overdue books Friday.” Ask what evidence would show whether borrowers complied. |
| d048.md:59; items.csv:358 | SOFT | key | The `s04-P48a` steps cell repeats the complete model answer despite kit lesson 57. The model is defensible, and the separate key permits alternatives, but the stored criteria make equivalent answers harder to judge consistently. | Replace the steps with feature-based criteria identifying the witness, publisher, family detail and connection to the broader policy. Keep the complete response in `samples`. |
| d049.md:51–55,93–95 | SOFT | handoff | The exit requires selecting an independent record with wider geographic reach. The available first and second cues address denial, continuity and inherited blame. None explicitly redirects a writer who selects a dependent record. The existing retry prevents a lost-slot FIRM. This is the implementation of the section cue issue, counted there only. | Use the additional independent-record cue proposed in the section report during the same five-minute retry. |
| d049.md:35–37,75 | SOFT | other | The home opening refers to “the cue” without distinguishing the first contrast from the second when a writer received both. The classroom sequence and opener make that distinction. | Say “Use the first cue now. Save a second cue, if marked, for the retry.” |

**Counts: 1 FIRM, 3 SOFT.**

- **Day 48:** 1 FIRM, 2 SOFT.
- **Day 49:** 0 FIRM, 1 SOFT. The shared cue issue and shortened-route omission are counted in the section report.

**Data fixes for the lead:**

- `items.csv:357`, `s04-P48w`: replace `stem` with the wording in the FIRM finding. Change `answer` and the passing sample to “The mechanic observed the broken belt. The clerk recorded the report.” Retain the existing role-based `steps` and wrong answer. Raise `version` from 2 to 3 and advance the day version.
- `items.csv:358`, `s04-P48a`: change `steps` to “Needed for has it: Distinguish Terzian from the publisher, identify her mother's escape from deportation and connect that family experience to the wider policy of forced removal.” Retain the sample and raise `version` from 1 to 2.
- No change to either day's goal, code, exit reservation or assessment ownership.

**For the layer above:** The E48 route attribution, shortened day 49 question revision and incoming E47 graph discrepancy are reported above. No additional change.

**Checked / not checked:**

- **Mechanical checks.** `dayshape.py shape` confirms the sources engine, Together as the required showing part and a 13-minute independent floor. Both verbose reports completed without an in-scope fault.
- **Sandbox limitation.** The filtered `lesson.py check` stopped because no writable temporary directory was available. `frame.py check world-history-ii` returned zero failures. Direct read-only `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks found zero failures and one informational day 48 note about the number 21. Printed page and slip fit remain unverified.
- **Day 48 engine.** I1 at lines 31–37 retrieves observer and recorder, subject to the finding above. I2 at 47–53 requires each writer's marked witness and publisher, a private scan and distinct responses for many or few misses. I3 at 55–59 preserves 4 + 4 + 5 = 13 solo minutes for retry writers after one guided minute. I4 at 65–67 and 93–97 gives everyone E48 and directs its return on day 49.
- **Day 48 arithmetic.** Regular route 8 + 9 + 9 + 14 + 5 + 5 = 50. Short route 8 + 8 + 9 + 15 + 5 = 45. Warm-up uses 300 + 15 + 45 + (30 × 3 + 15) + 15 = 480 seconds. Together uses 120 + 30 × 5 = 270 seconds for marking and scanning, leaving 270 seconds for introduction, correction and rehearsal. The feedback round is 30 × 10 = 300 seconds. Fifteen simultaneous pairs use 1 + 2 + 2 = 5 minutes. Exit distribution, writing and collection take 0.5 + 4 + 0.5 = 5 minutes.
- **Day 49 engine.** I1 at lines 31–37 retrieves perspective through the exhibition case. I2 at 39–47 checks every issuer-position mark and specifies chronology correction. I3 at 49–55 provides 4 + 10 + 5 = 19 solo minutes after guidance for retry writers. I4 at 61–63 and 89–95 carries the ticket, practice and numbered contrasts into day 50.
- **Day 49 arithmetic.** Regular route 9 + 9 + 20 + 5 + 7 = 50. Short route 9 + 8 + 21 + 7 = 45. Warm-up uses 300 + 15 + 45 + (30 × 5 + 30) = 540 seconds. Together reserves 120 + 150 = 270 seconds for marking and scanning, leaving 270 seconds ordinarily and 210 on the short route. Feedback and pairs have the same arithmetic as day 48. Exit distribution, writing and collection take 0.5 + 6 + 0.5 = 7 minutes.
- **Preparation and marking.** Each day gives 2 + 8 = 10 preparation minutes after advance copying and 30 × 20 seconds = 10 marking minutes. Hand-copy allowances calculate to 30 × 360 ÷ 15 = 720 minutes for teaching sets and 30 × 120 ÷ 15 = 240 minutes for exit sets. The additional 90 minutes are explicitly separate. These are planning estimates.
- **Reading load.** Using `lesson.py`'s `words()` with expanded stems, the new front, source back, evidence and exit question total 122 + 169 + 67 + 25 = 383 words on day 48 and 51 + 264 + 58 + 21 = 394 on day 49. Day 48 reads the clerk prompt, mill example, porter case and separate histories aloud. Day 49 reads 71 official-source words aloud, and the opener reserves 56 return-direction words for day 50. Adding the earlier A and B selections and Bahadourian evidence still leaves room under 450 for the assigned returns and cues. Home routes total 36 and 38 minutes.
- **Hand-offs.** Day 47:99–103 matches day 48:27–37,57 and `handbacks.csv:71`. Day 48:95–97 matches day 49:27–35,51 and row 72. Day 49:93–95, its return sheet and row 73 carry the practice and ticket into day 50:33–37,59. The receiving page supplies a retry slot. Missed-practice and separate missing-ticket arrangements are named.
- **Privacy and safety.** Both days provide notice, private handling, neutral reading, spoken participation alternatives and immediate correction of inherited blame. No personal disclosure, graphic image, reenactment or assigned defense of denial is required.

**Question-by-question teaching and answer check**

| Item | Where taught | Where the answer was checked and result |
|---|---|---|
| `s04-P48w` | d020.md:47–51,87 distinguishes a witness from an intermediary. | d048.md:37,109–111 and key-48.md:12. The clerk's action is supplied directly. FIRM above. |
| `s04-W48` | d048.md:43–45 introduces and models corroboration. | Front at line 115 and the stored worked steps. This is an identified worked example. |
| `s04-P48q` | d020.md:35,47–51 and d048.md:45,49 teach independent origin and publication. | Front at line 117, Together at 49–53 and private key:16. Students trace roles before correction. |
| `s04-P48a` | d048.md:41–53 teaches policy, testimony, publication and source agreement. | sources-48.md:16–32, front:119–127 and key-48.md:18. The family detail and policy are supplied separately. Students make the connection. |
| `s04-X48` | d048.md:43–45,49–59 teaches independent support and limits. | Audited the front, teaching back, model, partner comparison, E47 return and e48.md:14–20. The fresh interview and telegram require a new synthesis and uncertainty judgment. No copied synthesis. The geographic attribution requires the section fix. |
| `s04-P49w` | d033.md:41,49 models how position affects emphasis. | sources-49.md:14 and d049.md:37. The report supplies competing details. Students explain the sponsor connection. |
| `s04-P49q` | d048.md:45,53 and d049.md:41–47 distinguish provenance and separate later statements from earlier events. | sources-49.md:16–24 and key-49.md:14. Students must add the evidentiary limit to a dated position. |
| `s04-P49a` | d048.md:57–63 and d049.md:41–47 establish the prior claim and the chronology distinction. | Returned A and B, sources-49.md:16–32, the guided work and key-49.md:16. Revising the prior claim and explaining the position's limit remain student work. |
| `s04-P49b` | d049.md:53–55 and sources-49.md:26–28 supply diaspora context and community activity. | Checked the museum account, front:117–121 and return cues:40–46. The cues identify relevant evidence but leave the continuity explanation to the writer. |
| `s04-X49` | d047.md:59–67 teaches compelled versus voluntary action. d012.md:34 and d035.md:61 teach selection of independent evidence. Day 48's worked comparison and exit establish scope across records. | Checked both teaching sheets, E48, the official summaries, discussion, return contrasts and e49.md:14–18. The guarded departure is fresh evidence. Students must identify its significance and propose a separately made record covering other places. No supplied answer to both demands. |

The daily tickets remain unscored practice. Day 56's reserved Terzian material stays withheld. The historical source checks are linked in the section report. No finding relies on remembered historical facts, and no classroom or physical printing trial was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:48": {"courses/world-history-ii/u04-3/d048.md": "a277ac076b0cf5d7"}, "day:world-history-ii:49": {"courses/world-history-ii/u04-3/d049.md": "5738cfb2f34d5cfc"}} -->
