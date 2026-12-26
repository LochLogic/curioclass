STATUS: FAIL  
Line: days us-history-i 1-4

I read days 1 through 4 in order, including their headers, teacher instructions, home versions, student pages, expanded item stems, relevant materials and source pieces. The ordinary classroom paths run the sources engine, with observable retrieval, an actionable check of every reader, substantial individual work and fresh exit stimuli. The day 3 makeup path loses the time assigned to producing two supporting questions from the historians. The earlier day 2 makeup defect is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d003.md:54–58,72,119–125` | FIRM | timing | The independent sequence requires 5 minutes to develop two questions from the historians, 6 for comparison, 4 for the new branch and 5 for source defense. That totals 20 minutes. Students owing X2 must spend the first 5 minutes answering a different assembly case. They cannot join the contemporaneous repair, and the instructions never tell them to convert their newly written assembly questions into the required historian-based questions. Following both sets of directions takes 5 + 5 + 6 + 4 + 5 = 25 minutes in a 20-minute part. Dropping Partners still leaves this conflict on the 45-minute path. This loses the first task in `days.csv:4` and `u01-1.md:122`. | Give makeup readers a separate 20-minute sequence. Use 5 minutes for X2, then 6 minutes to adapt its two questions explicitly to Fiske and Becker and complete the two comparison rows, 4 minutes for the evidence-driven branch and 5 minutes for source defense. Direct them to keep both historians in view and retain both question links. State this exception on the teacher and student pages. |
| `d001.md:43,47` | SOFT | content | The instruction points to the town in the Massachusetts heading. The heading gives the document, year and provision. The word identifying the town is in the quotation. The preceding paragraph also contains the literal typo `text?s`. | Direct the teacher to draw from “Towne or Towneship” in the quotation to the selected men. Correct `text?s` to `text's`. |
| `d002.md:26,48`, `sources-2.md:17–19` | SOFT | engine | The opening setup explicitly covers only the conclusions. The later instruction to recall the five checks from memory and then open the checklist assumes the checklist was also covered. A reader can otherwise see all five during retrieval. The separate chronicle task still provides real retrieval. | Cover the checklist separately before distribution. Reveal it after the five-check recall, keeping the conclusions concealed until independent work. |
| `d002.md:50–52`, `sources-2.md:24–28` | SOFT | ladder | The Becker summary supplies only one very short assertion. Asking for a detail supporting that assertion gives readers little opportunity to distinguish the author's claim from the evidence for it. | Add a brief attributed narrative detail from the preceding discussion in Becker, or ask readers to mark the specific subject and duration of the controversy and identify what evidence they would need to verify it. Continue withholding both concluding judgments. |
| `d003.md:32`, `d003.md:14–17` | SOFT | other | The opening puts the day 1 sponsor question back in view, but day 3 does not name the readiness sheet in its materials. The teacher can still retrieve the prompt from the private key's associated item data, and the exhibition case supplies independent work. | Add a teacher copy of the day 1 readiness question to the day 3 materials and name `readiness.md` in `leans_on`, or direct the teacher to reuse students' returned copies. |
| `d004.md:46–56` | SOFT | timing | The fallback gives a student receiving the five-minute E3 repair only 4 minutes for six common records. That is 240 ÷ 6 = 40 seconds per record, including finding the text and entering four fields. The short phrases make this possible for some readers, but the page offers little support for slower writers. | Give students a prepared six-row organizer with the common record titles already printed. Keep maker, date, gathered detail and possible use for the student to complete. Preserve the six private-selection minutes and the appraisal task. |
| `d004.md:40–42` | SOFT | ladder | “Recall Revere's account” depends on a grade 5 encounter. A student who does not remember that encounter gets the gallery's explanation immediately alongside the scene description. | Read the first two sentences of the description first, ask what the composition shows, then reveal the gallery's appraisal and conduct the existing evidence check. |

**Counts:** 1 FIRM, 6 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 1 |
| 2 | 0 | 2 |
| 3 | 1 | 1 |
| 4 | 0 | 2 |

**Data fixes for the lead:** If the day 3 readiness sheet is reused, change `materials.csv:74`, material `readiness sheet`, `used_days` from `1 2` to `1 2 3`. No item, key, goal or standard change is needed for the day 3 timing fix.

**For the layer above:** The day 2 late-result exception requires the section-level correction reported above. No additional upstream change is required for the day 3 makeup path.

**Checked / not checked:**

- Both requested verbose day-shape reports ran. Neither identified these four days or their section plan. The frame check returned zero failures.
- The requested full lesson check encountered `FileNotFoundError` because the sandbox had no writable temporary directory. The non-rendering `lesson_course.py us-history-i 1 4` check returned zero failures across the four days and nine pieces. Browser page counts and ticket fit remain unverified.
- Checked all 27 relevant item rows against their wrong-answer rows and references. All IDs were used. The private key's answers and misses agree with the corresponding data. I found no key that excludes a supported correct answer.
- Checked the required safety and disclosure boundaries. The activities use paper, notebooks, private selections and optional written participation. There is no required reenactment or personal disclosure.
- Receiving pages beyond day 4 were outside this read. I checked the promised later returns against the unit plan and handback rows without treating unwritten receiving pages as failures.

**Engine and minutes**

| Day | Ordinary classroom arithmetic | Short path and engine evidence |
|---|---|---|
| 1 | 5 + 5 + 7 + 13 + 5 + 15 = 50. The opening includes distribution. The final 15 divide into 5 for X1 and 10 for readiness and collection. | 45 without Partners. Retrieval at lines 33–37, every reader's office and interval marks checked at 51, independent paragraph and responsive group at 55–57, individual exit and handoff at 65–71 and 102. |
| 2 | 9 + 7 + 7 + 17 + 5 + 5 = 50. The opening divides into 4 + 5, Teach into 3 + 2 + 2. Makeup readers have 4 + 13 independent minutes. | 45 without Partners. Chronicle retrieval at 34–38, all-reader scan and correction at 52, independent comparison at 56–62, exit and return at 70–72 and 99. The late consent repair remains the section finding. |
| 3 | 7 + 6 + 7 + 20 + 5 + 5 = 50. The ordinary opening divides into 2 + 5, Teach into 3 + 2 + 1, independent work into 5 + 6 + 4 + 5. | 45 without Partners. Retrieval at 32–38, every phrase-to-question link checked at 50, independent work at 54–58, exit and return at 66–68 and 97. The makeup exception fails as described above. |
| 4 | 6 + 6 + 6 + 22 + 5 + 5 = 50. Opening is 1 + 2 + 3. Independent work is 9 + 6 + 7, or 5 + 4 + 6 + 7 with the small repair. The D intervention occupies the final five appraisal minutes. | 45 without Partners. Retrieval at 32, every reader's appraisal mark checked at 42, independent source selection and writing at 46–56, exit and return at 64–66 and 95. |

- Each partner block uses 15 simultaneous pairs, two one-minute turns and three remaining minutes. No serial hearing of 30 answers is required. Daily setup allows 4 + 4 = 8 minutes. All four home paths total 35 minutes.
- Thirty exits at 16 seconds take 480 seconds, or eight minutes. Day 1 adds 120 readiness decisions at 15 seconds, or 30 minutes, for the stated 38 minutes. Days 5 through 11 at four folders per evening plus two on day 12 cover 30 folders and 60 minutes of comments. These are planning estimates.

**Individual exit and readiness evidence**

| Item | Where the required thinking was taught or previously established | Where I checked for the answer |
|---|---|---|
| `s01-X1` | `d001.md:41–57,118–122` establishes eligible choosers, differing offices, consent and possible changes in governing authority. | Checked `sources-1.md:10–34`, the opening model, partner directions and the actual ticket. Provision 68 supplies the voters as source evidence. The student must infer the consequence for taxation. No completed inference is supplied. |
| `s01-R1` | Prior-grade diagnostic identified in `s01.md:53–57` and `frame.md:61`. The war-finance link is explicitly reserved for day 6. | Checked the hook, X1 and the reverse-side readiness order. R3 mentions war debt, but `d001.md:69–71` requires later questions to remain concealed. The historical relationship is supported by the [Office of the Historian](https://history.state.gov/milestones/1750-1775/french-indian-war) and [American Revolution overview](https://www.americanyawp.com/text/05-the-american-revolution/). |
| `s01-R2` | Prior civics knowledge in `s01.md:58` and `frame.md:54`. Day 1 reviews consent at `d001.md:41–43`. | Checked the Declaration excerpt, teacher definitions and preceding ticket. The supplied phrase does not state the people's remedy when government violates rights. The [full Declaration](https://www.archives.gov/founding-docs/declaration-transcript) supports the key. |
| `s01-R3` | Prior news-literacy diagnostic in `s01.md:59` and `frame.md:60`. | Checked the readings and preceding diagnostic questions. The item supplies the claim and conflicting information. It leaves the proposed verification procedure to the student. |
| `s01-R4` | Prior significance judgment in `s01.md:60` and `frame.md:49`. | Checked the hook, X1 and earlier readiness items. The timeline gives contrasting observations, leaving the judgment and explanation to the student. |
| `s01-X2` | `d002.md:48–62,117–121` and `sources-2.md:32–44` establish interpretation, conceptual contrast, a narrower application and recurrence. The prior contested-question skill is identified at `frame.md:32–33`. | Checked both historian passages, the merchant retry, charter excerpt, folder directions and partner exchange. The assembly interpretations are fresh. Neither their two supporting questions nor their combined recurrence explanation is supplied. |
| `s01-X3` | `d003.md:44–58,93,119–125` and `sources-3.md:22–46` establish supporting questions, distinct source uses, corroboration and evidence-driven follow-ups. | Checked the returned assembly case, exhibition records, historians, question board and archive list. The voting-rule and petition pairing is new. No finished question trail is supplied. |
| `s01-X4` | `d004.md:32–54,107–115` and `sources-4.md:10–23,40–46` establish independent verification, expert reasoning, intended use and evidentiary limits. | Checked the festival trail, Revere description, gallery appraisal, private menu, register and partner directions. The retrospective battle commission is new. Its verification procedure and bounded historical use must be constructed. |

The four readiness questions diagnose earlier learning. Their lack of complete day 1 instruction is intentional. The historical source checks above were made against linked texts. Predictions about which mistakes students will make and how quickly they will write remain untested judgments.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:us-history-i:1": {"courses/us-history-i/u01-1/d001.md": "ff9290e00f0350c9"}, "day:us-history-i:2": {"courses/us-history-i/u01-1/d002.md": "7545eac50aeeb74b"}, "day:us-history-i:3": {"courses/us-history-i/u01-1/d003.md": "35c14c230feb44de"}, "day:us-history-i:4": {"courses/us-history-i/u01-1/d004.md": "5c73cbeb217dbbdf"}} -->
