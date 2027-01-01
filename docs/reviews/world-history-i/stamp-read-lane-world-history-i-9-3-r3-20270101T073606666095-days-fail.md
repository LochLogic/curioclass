STATUS: FAIL  
Line: days world-history-i 134,136

I read days 134 and 136 in full, in order, with their student-facing questions, referenced pieces, scoring criteria, previous instruction and receiving-day handoffs. Day 134 meets the sources engine in substance. Day 136 preserves the assessment’s independent work, scoring structure and feedback sequence, but its mechanical handback check fails. The section-level scheduling deficit and print-size problem also affect these days and are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d136.md:86; d137.md:31 | FIRM | mechanical | `lesson.check_day` reports that items 1 through 8 are judged after class but day 137 never hands back “day 136's assessment”. The return actually appears at d137.md:31. The curly apostrophe in `day 136’s assessment` prevents the expression at scripts/lesson.py:547 from matching it. The brief makes every scoped FAIL a fault. | Change the opening of d137.md:31 to `Return day 136's assessment and the day 135 report privately with Repair rounds.` Use the straight apostrophe. Retain all existing handback IDs and minutes. |
| d134.md:34,108; items.csv:1150 | SOFT | content | Students are told to trace the road, but the hill comparison supplies only a verbal description of shading, a triangle and a road. There is no drawn road on the student page. The boundary change and human decision can still be identified from the text. | Replace “trace the road” with “underline the road reference, circle the council’s decision and explain why the road alone cannot account for the two languages.” Retain the dated boundary mark. |
| d134.md:54–56 | SOFT | timing | The instruction to review claim, evidence and reasoning **before** five minutes of planning leaves that review outside the stated allocation. Planning and writing already use 5 + 10 = 15 minutes. The review can fit during planning without losing the 13-minute individual floor. | Give the reminder in the transition from discussion, or explicitly include it in the first planning minute while writers begin matching evidence. |
| d136.md:43,108; items.csv:1056; responses-7.md:10 | SOFT | key | The report key separates bounded source reliability from the limit on whom the account represents. The stem expressly asks for representation and mediation, while the response heading provides one general limit cue. A writer can reasonably interpret these as one limitation. | Make both requirements explicit in the report prompt, using the replacement below. Keep the seven existing report and source-analysis criteria. |

Counts: 1 FIRM, 3 SOFT

- Day 134: 0 FIRM, 2 SOFT. PASS on its own day-level findings.
- Day 136: 1 FIRM, 1 SOFT. FAIL.

Data fixes for the lead: In `items.csv:1056`, retain `s09-A3d` and its seven criteria. Suggested replacement stem, within the existing word budget: “Write an 80 to 100 word report citing U. Give maker, dates, audience, purpose and mediation. How does purpose shape testimony? Use two details to explain Qing authority. Explain limits on reliability and representation.” No handback ID or score changes.

For the layer above: The additional instructional allocation and the six-empire geographic explanation requirement are recorded in the section report. Preserve all current day goals while resolving them.

Checked / not checked:

- **Day 134 engine.** Retrieval at lines 32–34 recalls a fair counterclaim and the dated map key. The teacher inspects every reason. Together at lines 38–44 checks the private retry, then every writer’s sourced timeline labels before discussion. Correction and rechecking are named. Lines 54–56 provide 15 independent minutes against the 13-minute floor and start with the day 133 group. Lines 64 and 94 close the evidence, collect each exit and route D, J and I to day 135.
- **Day 134 timing.** Opening is 60 + 60 + 30 × 5 + 30 + 300 = 600 seconds. Together is 120 + 60 + 30 × 3 + 30 + 120 + 30 × 2 × 3 + 30 + 30 = 660 seconds. Discussion uses six 30-second turns and 60 seconds for recording. The individual counterclaim scan costs 30 × 10 = 300 seconds during writing. Partners uses 60 + 120 + 90 + 30 = 300 seconds. Exit uses 15 + 210 + 15 + 60 = 300 seconds. The full day totals 50 minutes, the short day 45 with private sharing during collection, and home 40. Marking takes 30 × 20 seconds = 10 minutes.
- **Day 136 engine and timing.** ENGINES.md:107 exempts Check days from retrieval, a Show line and an exit. The sitting uses 8 + 12 + 17 + 8 = 45 minutes independently, followed by five minutes without answer changes. A3 divides into 5 + 2 + 10 minutes. The feedback block adds five separately, as reported above. Marking is 30 × 8 = 240 minutes, with 2 + 3 + 2 + 1 minutes per booklet. The distinct criteria total 4 + 6 + 8 + 5 + 4 + 4 = 31.
- **Reading load.** Using `lesson.words`, the day 136 student questions, numbered response headings and source-piece content total 437 words before any generated running furniture. The A3 allocation is 165 words. Day 134’s main page, source sheet, inset and exit total 383 before excluding teacher-read passages. The assigned saved lines and map labels fit when the stated read-aloud directions are followed.
- **Mechanical checks.** Neither dayshape report names either assigned day. The full filtered lesson check stopped at temporary-directory creation. Read-only calls to its day and piece checking functions reproduced the single failure above. Day 134’s number note and day 136’s response-group note are informational. The receiving page actually names the four repair groups at d137.md:39–42. The structural frame check passed.

**Question-by-question teaching and answer checks**

| Question | Where the work was taught | Where I looked for an answer |
|---|---|---|
| E134, common measure and evidence for both changes | d134.md:42–56 teaches comparison, sourced reasons and competing criteria. d127.md:46,56 and d129.md:41–43 teach seeking purchase evidence and independent scientific checks. | The hill and valley prompts, Two kinds of change, saved accounts, maps, class timeline, discussion and Strait. The new merchant ledger and maker’s notebook remain reserved. No completed evidence search is supplied. |
| E134, geographic limitation | d133.md:44,54 and d134.md:34–40 distinguish location, authority and human decisions. | The strait drawing and exit stem show access but supply no conclusion about effects. |
| 1, A1 | d126.md:42–54, sources-126.md:18–20, d127.md:38–56, sources-127.md:14–18 and d128.md:43–57 teach the causal chain, risk, material support, coercion and survival. | L, response headings, morning feedback and withdrawn organizers. L supplies the new numerical result and historical evidence. The scored causal connections still require explanation. |
| 2, A2 | d129.md:41–57, sources-129.md:10–22, d130.md:42–56 and d131.md:40–56 teach checking, inference, phases, resolution and different scientific contributions. | S, its three arrangements, the cork observation and the investigator notes. The changed explanation and two surviving models are not printed as conclusions. |
| 3, A2b | d132.md:34–50 and sources-132.md:26–40 teach capacity, maneuvering, navigation and the longitude limitation. | S’s hull, sails and equipment labels. Students must supply their effects and limitation. |
| 4, A3 | d133.md:38–54 and sources-133.md:18–28 teach the holdings, dates, placements and symbol distinctions. | Both blank assessment layers, the false caption, U and G. The completed practice maps are withdrawn. Students must make their own placements. |
| 5, A3b | d133.md:42,52 and d134.md:34–40 teach separate dates and changing territorial extent. | Exhibit claim, the unmarked layers and other booklet evidence. The false assertion requires correction. |
| 6, A3c | d133.md:44,54 and d134.md:38–40 distinguish a local base from territorial authority. | Exhibit claim and the neutral symbol key. The key identifies symbols without giving the requested inland judgment. |
| 7, A3d | d021.md:38, d128.md:49, d135.md:39–55 and sources-135.md:10–26 teach purpose, position, evidence, mediation, qualification and citation. | U, the report response headings and the dawn and interpreter retries. U supplies evidence and metadata. No worked embassy report or interpretation is visible. The wording issue is recorded above. |
| 8, A4 | d133.md:44–54, sources-133.md:24–38 and d134.md:34–40 teach combining representations, historical evidence and limits on geographic inference. | G’s two networks, captions, satellite view, harbor photograph and response headings. Students must explain the relationships and distinguish later visual evidence from earlier authority. |

- The assessment checklist is read only after answers close. I found no copyable complete answer to the same scored question in the examined materials.
- Checked care warnings, individual participation alternatives, privacy, source reservations and the return of practice separately from scores. No forced disclosure or unsafe physical activity was identified.
- Physical pagination, handwriting fit on actual printed copies and classroom throughput were not tested. Source verification and its limits are listed in the section report. No finding depends on an unmarked claim from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:134": {"courses/world-history-i/u09-3/d134.md": "3fcac0f2c664ed6c"}, "day:world-history-i:136": {"courses/world-history-i/u09-3/d136.md": "9e2d20b569b80251"}} -->
