STATUS: FAIL  
Line: days world-history-i 61-63

I read days 61 to 63 in order, the complete section plan and its 18 supporting pieces, the unit plan, the relevant course rules and data, and the earlier teaching and handoffs needed to check the questions. Three FIRM findings stand. The day 60 source-purpose repair is incomplete, the assessment reuses two expressly reserved teaching grids, and one independent repair supplies its own answer. The three days otherwise follow their intended engines, and the historical teaching supports the assessment. The days need a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d061.md:31-33,45-47` | FIRM | handoff | `u04-3.md:60` assigns error AD to day 61 and specifies attaching the intended reader to a claim. `u04-4.md:81` carries those last contrasts forward. `wrongs.csv:242` explicitly registers this error for X60a. The opening discusses audience generally, but the actual correction choices cover period, compulsion and missing voice only. A student who used the date alone to establish purpose never has to correct that reasoning on the returned account. | In the opening pair turn, have each student identify one E60 maker and intended reader and explain how addressing that reader could shape a claim. Add AD to the parallel correction choices at line 47. For a widespread miss, connect Guaman Poma's appeal to the king with his choice of burdens to describe, then require a corrected attribution. Use the existing five-minute repair slot. |
| `d062.md:14-17,25,105,129` | FIRM | content | The booklet calls for `coast-3.md:10` and `coast-6.md:10`. All 13 coastline and grid paths in A3 match the first 13 paths in `d057.md:129`. All 21 in A6 match the first 21 in `d053.md:132`. The labels, dots and scale bars have been removed, but the grids themselves are identical. This breaks `u04-4.md:43,53-55`, which reserves the A3 grid and calls for a fresh A6 coast and grid, and `s04.md:104,122`, which separates teaching and assessment forms. This is one repeated assessment-form fault. | Supply two independently prepared assessment inserts with different geographic extents, grid intervals or origins, and independently generalized coasts. Preserve the coordinate system, all required locations, historical date, rotated label order and existing scoring tolerances. Check every anchor against the replacement grids. Leave the earlier teaching pages unchanged. |
| `d063.md:38,50-54`, `retry-63-6.md:23` | FIRM | key | Strip 31 states both that merchants could enter and leave England and that merchants from enemy lands faced a wartime exception. P63g asks how far merchants could rely on the protection. Both required answer elements in `items.csv:514` are already stated together in the student's case. Copying those two sentences earns the complete practice answer and supplies the intended correction for X63. This breaks `AGENTS.md:110-115` and the independent retry requirement in `u04-4.md:67-69`. | Keep the clause information available. Add two new travelers, one from a country at peace with England and one from a country at war with it. Ask which traveler can invoke the ordinary guarantee, what remains uncertain for the other, and why. Require application to both travelers in the key. Keep the right column concealed until independent work. |
| `d061.md:49-59,119-129` | SOFT | other | The printed student page, card and ticket use 304 + 17 + 19 = 340 words. The partner must also read another student's draft and the writer must read feedback. No draft length is given. A 120-word draft alone takes that reader to 460 words before feedback, above `DEFAULTS.md:7`. An overrun is possible, although the directions do not require a draft that long. | Request a compact paragraph of about 80 to 90 words, with brief written feedback marks and one short question. Retain all three credited links, Parliament, the supported counterclaim and the limit. |
| `d062.md:39-41,57-59,67` | SOFT | timing | The five-minute collection block also carries 30 × 6 = 180 comparison-score transfers. Even at one second per entry, that leaves 120 seconds, four seconds per student, for closing, collection, name checks and counting. The short path moves the count after class without explicitly moving the transfers. The estimate is tight, but the pace of transcription is untested. | State that the teacher transfers the six existing entries once during after-class marking on both paths. Reserve the classroom minutes for securing the packets and checking the roster. Update the matching handback instruction. |
| `d063.md:50-54,58-62` | SOFT | handoff | Strips 11 and 25 require marks on returned grids. X63's key requires checking those marks against the new reference point. The teacher circulates during the first attempt, but the later sort collects only the revision strips. A missed grid check cannot be recovered from a strip carrying only a written explanation. | During the eleven-minute independent period, have students on strips 11 and 25 leave the grid visible beside the strip. Check each plotted position then and initial the strip before the final revision. Keep the grids in the folders. |

**Counts: 3 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 61 | 1 | 1 |
| 62 | 1 | 1 |
| 63 | 1 | 1 |

### Data fixes for the lead

- `data/plans/world-history-i/days.csv:63`, day 62, `note`. Replace the instruction to score the earlier comparison and closing claim with `unseen source (bar item 7); E50 and the day 61 claim are unscored practice; score the earlier day 56 comparison only after written feedback and revision`. This resolves the upstream conflict described below.
- `items.csv:514`, `s04-P63g`. Preserve its ID and code. For the revised merchant case, use the stem `Which merchant can rely on the ordinary travel guarantee? Explain why the other merchant cannot claim the same guarantee.` Set the look-fors to `application to the merchant from a country at peace | application of the wartime exception to the other merchant`. Revise the answer and samples accordingly. Accept a distinction between losing the ordinary guarantee and having no protection whatsoever. Retain error L in `wrongs.csv:367`.
- `handbacks.csv:150`, from day 56 to day 62. If the collection recommendation is adopted, retain the six item IDs and zero instructional minutes. Change the note to `Transfer revised chart scores once during marking after collection, including on the short path.`

### For the layer above

- **Resolve the day 62 scoring contradiction.** The actual `days.csv:63` note requires scoring the closing claim after revision. The assessment blueprint in `scope-and-sequence.md:71`, `s04.md:24,102,120,284`, `u04-4.md:19`, `ledger.csv:294` and the individual record support scoring only the revised day 56 comparison. Day 62 follows that consistent assessment design. Correct the CSV note as specified above and regenerate the plan table through its script. Do not add a score to day 61. Count this upstream discrepancy once, outside the day findings.
- The replacement assessment grids and revised strip 31 require coordinated changes to the supporting masters. The section's existing requirements for fresh assessment forms and independent evidence should stand.

### Checked / not checked

- **Mechanical checks.** `frame.py check world-history-i` returned zero failures. Both requested `dayshape.py report` commands completed with no finding naming section 4.4 or its days. The reported engine issues concern earlier sections.
- **Sandbox limitation.** The full filtered `lesson.py check` stopped because no writable temporary directory was available. Its nonprinting retry had not completed at reporting time. The equivalent scoped `lesson_course.py world-history-i 61 63` check with printing disabled returned zero failures across all three days and their pieces. Printed sides and physical slip fit remain unverified.
- **Engine and timing.** Day 61 totals 5 + 5 + 25 + 5 + 5 + 5 = 50 minutes, or 45 without Partners. The objection is visible retrieval, the marked timeline has a teacher scan and correction, and even the repair group receives 20 uninterrupted drafting minutes. Fifteen pairs can give each student one minute concurrently. Day 62 totals 4 + 7 + 4 + 4 + 4 + 6 + 8 + 8 = 45 working minutes, with five for collection. The Check engine exempts retrieval, `Show:` and exit. Day 63 totals 5 + 16 + 5 + 14 + 10 = 50, or 45 without the second example. Each guided round uses 2 + 2 + 3 + 1 = 8 minutes. The Respond engine uses the displayed sort, followed by 14 individual minutes against a 13-minute floor. The final strip sort takes 15 × 12 = 180 seconds during each 270-second readiness work period. No hard one-adult impossibility established.
- **Reading and marking.** Day 62's 331 question-page words plus 17 + 20 + 24 + 53 insert words total 445. Day 63's longest calculated route totals at most 445 with the stated 100-word allowance for earlier readings, feedback and the original response. Day 61's variable partner reading is flagged above. The ticket sorts each take ten minutes as stated. Day 62's 90-minute estimate permits 180 seconds per booklet for 52 new component judgments, about 3.5 seconds per judgment before handling. This is an untested marking estimate, explicitly identified as such.
- **Handoffs.** Checked the day 56 comparison, written feedback on day 57, revision and scoring on day 58, day 60's paired ticket, delayed E61 feedback, assessment returns, 42 repair routes and the separate unit 5 diagnostic record. `s05.md:39-46` and `u05-1.md:63-66,79,95` carry the readiness results into days 64 to 66. Those day pages do not yet exist, so their actual returns and repairs remain unverified. The checker notes about unnamed assessment groups are covered in substance by the numbered repair key.
- **Safety and access.** Checked the opener, classroom and home paths, collection privacy, source concealment, accessible alternatives and sensitive-history directions. No required disclosure, devotional enactment, graphic image or unsafe student handling found. Reviewed map and timeline content without judging drawing quality. No classroom trial, physical printing or separate blind key read was performed.

#### Question-by-question teaching and answer check

The locations below are day files in `courses/world-history-i/`. For day 62 I checked every printed assessment stem against the other stems, directions, time axes, grids and covered source S. The teacher removes earlier work, notes, displays and keys at `d062.md:25-31`. The two reused assessment forms are reported above. Neither insert retains the plotted answer marks.

| Question | Teaching located | Answer exposure checked |
|---|---|---|
| X61 | `d058.md:38-46,113-117`, `d060.md:37-47,55`, `d061.md:31-49` | The new court praise and tribute demand appear together only on `card-61.md:10`. The student must infer the challenge and limit after closing the folder. |
| A1a, 1 | `d050.md:42,125`, `d051.md:31-33` | No examination route or access barrier supplied in the booklet. |
| A1b, 2 | `d051.md:39,45,106-108` | No artistic interpretation supplied. |
| A1c, 3 | `d051.md:41,110` | The question names the traditions. Students supply the borrowing and disagreement. |
| A2a, 4 | `d052.md:39,123`, `d056.md:150` | No completed authority relationship supplied. |
| A2b, 5 | `d052.md:39,125` | A2's axis is blank. Both dates and outcomes must be recalled. |
| A2c, 6 | `d052.md:41-43` | No statue purpose supplied. |
| A2d, 7 | `d052.md:43,57,137-139` | The student must explain the function of the writing. |
| A2e, 8 | `d052.md:41,47-51,129-131` | The stem names the two effects to explain. The mechanism still has to be supplied. |
| A3a, 9 | `d057.md:35,121,129-131` | No city dots or names remain on the insert. The reserved-grid fault stands. |
| A3b, 10 | `d057.md:37,121-123` | The later bands are supplied as intended. The Classic interval is absent. |
| A3c, 11 | `d057.md:37,41-51,121,135` | The goods are named. Their connection to urban provision and organized building is required. |
| A4a, 12 | `d058.md:38-46,113-117` | The causal relationship is absent from the question and other inserts. |
| A4b, 13 | `d058.md:38,113` | Students supply a specific loss. |
| A4c, 14 | `d058.md:40,46,115`, `d060.md:37-47` | No image caption or completed interpretation is visible. |
| A5a, 15 | `d059.md:39-41,53,110-114,126` | The stem names the components without supplying their administrative relationship. |
| A5b, 16 | `d059.md:41,110` | Neither the capital nor estate designation is supplied. |
| A6a, 17 | `d053.md:37-43,116-118,130-134` | The locations are independently placed. The reserved-grid fault stands. |
| A6b, 18 | `d053.md:37-39,57,116-118` | No historical example of divided or changing jurisdiction is supplied. |
| A7a, 19 | `d054.md:39` | Students supply the source of wealth and its mechanism. |
| A7b, 20 | `d054.md:39,110-114`, `d056.md:38` | The royal dispute is named as the comparison. The internal dispute and distinction must be explained. |
| A7c, 21 | `d053.md:39,114`, `d056.md:40` | No protection explanation supplied. |
| A7d, 22 | `d054.md:104` | Neither definition is printed on the assessment. |
| A7e, 23 | `d055.md:104-108`, `d061.md:115` | No charter clause remains visible. |
| A7f, 24 | `d055.md:110`, `d061.md:115` | Students must identify a particular restriction on participation. |
| A8a, 25 | `d060.md:37-47,115-119` | `source-s.md:10-14` supplies the evidence and vocabulary needed to trace the two authorities. Locating those parties in an unseen source is the intended reading task. |
| A8b, 26 | `d050.md:34-36`, `d060.md:37-47,55-59` | The petition supplies two actions. The writer's purpose and limits on generalization are not stated. |
| A8c, 27 | `d050.md:58,133-139`, `d060.md:55,129` | No independent corroborating record is supplied. |
| A9, transferred comparison | `d056.md:38-54,107-152`, `d057.md:31,49`, `d058.md:54,66` | The earlier product is revised before scoring. The assessment directs students to write nothing further. |
| X63 | `d063.md:32-54,106-124`, all seven numbered retry masters | Checked each assigned case against the corresponding guided contrast and teacher key. The right side is withheld through both rounds. Strip 31 supplies the complete intermediate answer as reported above. |
| R1 | `d023.md:37-44,48`, `d050.md:40`, `frame.md:47` | The invented manuscript record supplies evidence of movement. No adoption barrier is printed. |
| R2 | `d023.md:37-48`, `d050.md:40,58`, `d060.md:55` | The dated maps establish distribution. They supply neither a connecting record nor a conclusion about unchanged belief. |

#### External source checks

- The day 61 loan summaries agree with [Wang Anshi's memorial](https://afe.easia.columbia.edu/main_pop/ps/ps_china-wang-anshi-crop-loans.htm) and [Cheng Hao's remonstrance](https://afe.easia.columbia.edu/main_pop/ps/ps_china-chenghao-remonstrance.htm). The grain-payment rule and merchant exception agree with [Magna Carta, clauses 28 and 41](https://sourcebooks.fordham.edu/source/magnacarta.asp). County representation is supported by [Knights of the shire](https://www.parliament.uk/about/living-heritage/evolutionofparliament/originsofparliament/birthofparliament/overview/knights/).
- For Mendoza 37r, [Claudia Brittenham's study of tribute representation](https://www.academia.edu/91288199/_La_representaci%C3%B3n_de_la_tributaci%C3%B3n_en_el_C%C3%B3dice_Mendocino_In_El_C%C3%B3dice_Mendocino_Nuevas_perspectivas_ed_Jorge_G%C3%B3mez_Tejada_125_43_Quito_Universidad_San_Francisco_de_Quito_2022) identifies the provincial goods owed. [Fernández Peychaux's study of Guaman Poma](https://revistas.uncu.edu.ar/ojs3/index.php/anuariocuyo/article/download/7131/5838/32483#page=26) supports the three-way land allocation at 336 [338]. I could not independently inspect both registered facsimile or transcription pages. The precise stores reference remains checked against the repository's source record.
- For A8, [the Japanese transcription, question 3, PDF page 21](https://toin.ac.jp/univ/wp-content/uploads/sites/10/2026/04/0207_chireki_ippan_R8.pdf#page=21) supports the labor demands, lack of time and recall of the timber workers. [The historical account of the estate dispute](https://emily-warren-b4bw.squarespace.com/s/edmurakami4.pdf#page=3) supports the date and appeal to the proprietor. The classroom excerpt stops before the threats.
- The factual retry details agree with [Song examination competition](https://afe.easia.columbia.edu/songdynasty-module/confucian-scholar.html), [Todai-ji's Great Buddha Hall history](https://www.todaiji.or.jp/en/information/daibutsuden/), [Copan's archaeological account](https://whc.unesco.org/en/list/129/) and [the Andean road system account](https://whc.unesco.org/en/list/1459/). The readiness map dates are supported by [Ashoka's Buddhist inscriptions](https://www.metmuseum.org/essays/mauryan-empire-ca-323-185-b-c) and [second-century Buddhist translation in China](https://docent.asia.si.edu/wp-content/uploads/2014-11-04-Keith-Wilson-Ancient-Chinese-Buddhism-and-the-Silk-Road.pdf#page=12).
- No historical finding rests solely on memory. The possible classroom pacing difficulties are reader estimates, not observed results. I did not independently reopen every background work cited for earlier teaching.

**Fixed and re-checked: none** (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:world-history-i:61": {"courses/world-history-i/u04-4/d061.md": "3abe5fa41c4ce891"}, "day:world-history-i:62": {"courses/world-history-i/u04-4/d062.md": "f620ec9e202299a6"}, "day:world-history-i:63": {"courses/world-history-i/u04-4/d063.md": "2d00e27bcc780a19"}} -->
