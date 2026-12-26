STATUS: FAIL  
Line: days civics-government-and-civic-life 1-3

I read days 1, 2 and 3 in full and in order, including their teacher, student, home, shortened and alternative-room paths. I traced the exits to their teaching, checked the held materials for answers, and followed the incoming and outgoing repairs through the relevant receiving lines on day 4. All three days use the correct sources engine. Day 2 fails the required fresh eligibility recheck. The section-level omissions reported above also require corresponding day changes and are not counted again here.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d002.md:49`, `participation.md:21` | FIRM | handoff | The proposed fresh try is an adult male resident without citizenship. The participation sheet has just classified a resident from another city without citizenship. Both turn on exactly the same missing qualification. This loses `u01-1.md:57`'s instruction to test a new applicant category and `s01.md:43`'s fresh-example requirement. Covering the labels does not change the classification. | After the four cards, ask whether a twelve-year-old boy from an Athenian citizen family could vote. Require the student to identify the missing adulthood qualification. Use this as the fresh try in the existing five-minute repair and add it to the eligibility practice row. |
| `d001.md:39-45` | SOFT | content | The sourcing demonstration names an ancient account and the purpose of the summary, but gives little help distinguishing the ancient author's purpose from the curriculum writer's purpose. `u01-1.md:149` calls for who, when and why. | Say that the ancient account describes the organization of Athenian government and that the modern summary selects one decision for comparison. Ask students to identify which writer made that selection. |
| `d001.md:39,75` | SOFT | lost | The planned question about who had no say appears explicitly in the home lesson. In the classroom the teacher supplies the exclusions after the earlier eligibility probe. The substance is present, but the planned classroom discussion at `u01-1.md:145` is less visible. | Ask “Who had no say in this decision?” immediately before discussing Cartwright. Let students point to the evidence or answer in writing. |
| `d002.md:35-39` | SOFT | engine | The teacher identifies the tribunes and their blocking action immediately before everyone marks that office. The teacher then checks for reversed arrows, although the required student response is only the office mark. I2 has an actual scan and response, but the evidence for arrow direction is weak. | Model the Senate-to-consul example only. Have everyone mark the office that halts Senate discussion and draw its arrow to the affected body. Scan both ends, then retrace and recheck reversed arrows. |
| `d002.md:15,103-105` | SOFT | other | Students are told to keep the participation cards beside the accounts, although the print line places them on opposite faces of the same sheet. The work can proceed by turning the sheet over. | Replace the instruction with “Finish the cards first. Turn the sheet over for the accounts. Turn back only when you need the cards.” |
| `d003.md:46-52,82` | SOFT | timing | The short two-repair route reaches the solo floor exactly. The independent O route has no explicit place for someone also receiving B and Q. The assigned written comparison still offers a usable place for it. | Put the two O labels in the first part of the final ten-minute independent comparison. State that the teacher checks them while circulating, and preserve the three independent revision minutes within the second repair. |
| `d003.md:88-90` | SOFT | handoff | Tomorrow names the two repair signs and a notebook reminder but omits the explicit next-opening return instruction supplied on days 1 and 2. `handbacks.csv:4` and `d004.md:31` already provide the receiving slot, so no return is lost. | Add “Return all completed slips privately in the first minute of day 4, with the notebook reminder.” |

**Counts: 1 FIRM, 6 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 2 |
| 2 | 1 | 2 |
| 3 | 0 | 2 |

**Data fixes for the lead:**

In the proposed day 2 eligibility practice row `s01-P2-3`, append “A twelve-year-old boy belongs to an Athenian citizen family. May he vote in the assembly? Explain.” Add `No, he is not yet an adult` to the answer and `age requirement` to the look-fors. Include an A wrong answer claiming citizenship alone suffices. This adds a new applicant without changing the goal, exit or published IDs.

**For the layer above:**

Carry the section report's R repair, organizer rows and corrected participation-card schedule into the days. Correct the day 1 origin wording in the higher data as specified there. No additional higher-layer change is needed.

**Checked / not checked:**

- **Engines.** `dayshape.py shape` specifies sources for Understanding and Application, with 13 minutes alone and a Together check. The warm-ups require visible student retrieval at `d001.md:31-33`, `d002.md:31` and `d003.md:32`. The three Together checks use `Show: mark the page` with teacher scans and corrective actions at `d001.md:41-43`, `d002.md:37-39` and `d003.md:38-40`. All end with individual paper exits.
- **Minutes.** Every full day totals 5 + 10 + 25 + 5 + 5 = 50 minutes. The shortened paths total 5 + 10 + 25 + 5 = 45. Day 1's ten-minute group leaves 15 independent minutes. Days 2 and 3 with both repairs leave 25 − 5 − 10 = 10 investigation minutes, plus 5 individual revision minutes on the full path. The short path gives 10 + 3 = 13 independent minutes. A single ten-minute repair leaves 15. Other students have source annotation, diagrams or comparison writing throughout. The ordinary partner round uses 15 simultaneous pairs, two one-minute turns and three minutes to verify and file. Home totals are 8 + 10 + 12 + 5 = 35 and 5 + 10 + 15 + 5 = 35 on each subsequent day.
- **One adult.** The opening returns on days 2 and 3 allow 60 ÷ 30 = 2 seconds per slip while students pass sheets. This is tight and depends on ordered stacks. Collection allows 30 seconds with parallel row passing. The exit leaves 4½ minutes before collection, including distribution and separation. The teacher scans written responses instead of hearing 30 serial explanations. Marking estimates are 30 × 20 seconds = 10 minutes on days 1 and 2 and 30 × 30 seconds = 15 minutes on day 3. No arithmetic establishes an impossible part. These are paper estimates, not observed timings.
- **Hand-offs.** Day 1 A, jury and G routes reach `d002.md:31,47-51`. Day 2 B, Q and O routes reach `d003.md:32,46-50`. Day 3 B and O, the saved comparison and the private return reach `d004.md:25,31,47-49`. The R omission begins in the section plan and is counted there. The five-minute restricted make-up procedure is present.
- **Mechanical checks.** Neither dayshape report names a day or plan in this section. The print-enabled lesson check stopped because the sandbox had no usable temporary directory. The filtered print-disabled run returned zero failures for all three days, with informational notes concerning the kit number 21. Direct `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` calls found no failures in scope. `frame.py check` returned zero failures. Printed fit was not checked.
- **Reading and safety.** Including the source sheets, participation cards where used, student frames, item stems and separate tickets gives approximately 325, 317 and 219 words respectively using the lesson counter. Each is within the 400-word student limit. The teacher counts of 864, 897 and 788 follow kit 21's 24-words-per-minute ceiling in `voice.txt:4` and `lesson.py:602-604`, despite the older course default. No personal immigration, family, money or political disclosure is required. No dangerous equipment or reenactment is assigned.

**Question-by-question teaching and answer check**

| Item | Teaching or permitted retrieval | Where the answer was sought and result |
|---|---|---|
| `s01-P1-1` | `s01.md:34-39`, planned grade 7 eligibility retrieval. Rebuilt at `d001.md:39`. | `d001.md:99-119` and `sources-1.md:14`. The account is on the reverse and held until after recall. |
| `s01-P1-2` | `s01.md:39`, planned jury retrieval. Rebuilt at `d001.md:49-51`. | Day 1 student face and `sources-1.md:10,22`. The initial face does not supply the shared-judgment answer. |
| `s01-P1-3` | `s01.md:34,41,49`, unmarked earlier counterclaim work. Rebuilt at `d001.md:37`. | Day 1 student face and teacher sequence. The alternatives are supplied for selection. The explanation follows the attempt. |
| `s01-P1-4` | `d001.md:39,49-51`, jury selection, shared judgment and constitutional restraint. | `sources-1.md:10,22` supplies evidence for the practice claim. The student must connect the evidence. |
| `s01-X1` | `d001.md:39,45,49-53`, voting, precedent, jury judgment and binding law. | `sources-1.md:10-30`, student practice, teacher statements and `d001.md:61,123-129`. The fresh record supplies facts. Students construct the three parallels after closing practice work. |
| `s01-X1b` | `d001.md:37,39`, challenging the same claim and identifying exclusion. | The X1 front supplies the exclusion. Choosing it as the strongest challenge is the stated skill. The limited explanation demand is the section SOFT above. |
| `s01-P2-1` | `s01.md:40,43`, planned divided-power retrieval. Rebuilt at `d002.md:35-41`. | `participation.md:10-31` gives the tribune's action and asks its significance. The reverse is withheld. |
| `s01-P2-2` | `d002.md:35-43,53`, Roman restraint and the direction of intervention. | `sources-2.md:10,20-31` gives source facts for the drawing. This is supported practice. |
| `s01-X2` | `d002.md:35,41,53-55`, divided responsibility and public service. | `sources-2.md:10-31`, participation sheet, modeled replacement arrow and `d002.md:63,115-121`. No worked funding-approval explanation is given. Students infer how the approving body restrains commanders. |
| `s01-X2b` | `d002.md:43,78`, Madison's reasoning about distance and numbers. | `sources-2.md:14` and the teacher explanation teach the reason directly. The source is closed before the exit. This is ordinary recall of the day's idea within the paired exit. |
| `s01-P3-2` | `d001.md:39`, `d002.md:31,49`, eligibility rule. | `d003.md:26,32,102-104`, saved sheet and `sources-3.md:10`. Earlier work and the current reading stay covered during recall. |
| `s01-P3-1` | `d003.md:36-42,52-54`, comparison of actors and voting decisions. | `sources-3.md:10-24` gives the accounts. Students use two details to write their own contrast. |
| `s01-X3` | Voting and juries at `d001.md:39,49-51`. Legal restraint at `d001.md:51` and `d003.md:42`. Roman restraint and service at `d002.md:35-43`. Representative lawmaking at `d002.md:43,53` and `d003.md:36,50,86`. | Checked all three source sheets, saved diagrams, day 3 practice, teacher models and `d003.md:60-62`. The complete charter and five-feature synthesis are withheld. No completed crosswalk is available to copy. |
| `s01-E1` | `d001.md:39-51`, `d002.md:43,53`, `d003.md:36-42`. | Checked the visitor correction against all three practice paths and source sheets. No complete visitor correction is rehearsed. The assessment itself lies outside the days read. |
| `s01-E2` | `d002.md:35-43,53`, `d003.md:36,48-52,86`. | Checked the four offices, service and comparison against the Roman diagram, funding exit and saved comparison. The anonymous four-office supply grid is withheld. Its eventual assessment delivery is outside scope. |

The constitutional checks used the [Constitution](https://www.archives.gov/founding-docs/constitution-transcript), [Sixth Amendment](https://www.archives.gov/founding-docs/bill-of-rights-transcript), [Twenty-Sixth Amendment](https://www.archives.gov/founding-docs/amendments-11-27) and [federal voter eligibility guidance](https://www.usa.gov/who-can-vote). No key was found to reject a supported correct alternative. The complete blind key read, classroom trial, rendered-page inspection and separate sensitivity read remain outside this contributor read.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**

<!-- read-hashes {"day:civics-government-and-civic-life:1": {"courses/civics-government-and-civic-life/u01-1/d001.md": "4eea03bb4a9d68e0"}, "day:civics-government-and-civic-life:2": {"courses/civics-government-and-civic-life/u01-1/d002.md": "28f67f32c6408ad7"}, "day:civics-government-and-civic-life:3": {"courses/civics-government-and-civic-life/u01-1/d003.md": "898040dc13152cda"}} -->
