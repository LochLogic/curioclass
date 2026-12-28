STATUS: FAIL
Line: days civics-government-and-civic-life 36-39

I read days 36 through 39 in order, the section plan and all nine supporting pieces, the unit plan, the relevant course and data records, and the incoming and outgoing handoffs. All four days run the sources engine in substance. The independent work, repair arrangements and fresh exit cases are generally sound. One day 37 practice key requires reasoning beyond its printed question. Correct that before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:217`, `d037.md:50`, `sources-37.md:42` | FIRM | key | `s03-P37` asks students to “link funding to a power and limit.” Its required look-fors additionally demand that anyone using attainder explain the targeted punishment and absence of judicial trial. A student who correctly writes “Congress can fund the seed vault for general welfare but cannot put a bill of attainder in the funding bill” has supplied both requested links and can still miss the required definition. This breaks lessons 41 and 57. The section plan at `u03-2.md:118` requires a funding connection to a power and limit. | Append “If you use the attainder ban, explain what it forbids.” to the stem. Give the boundary its own full writing line and a continuation line on the trace sheet. Retain the existing substantive look-fors and the alternative valid limits. Update the corresponding teacher-key entry at `u03-4/key.md:64` to include the same conditional requirement. |
| `d036.md:14-15,25`, `materials.csv:87,89,91,93` | SOFT | other | The four half-slip records direct the teacher to give the evidence separately. The day pages, section plan and evidence records specify the reverse of the slip. The correct printing instructions are available, but following the materials notes literally produces a different packet. A double-sided slip lying face down also leaves the case visible. Counted once at the first occurrence. | Align the four half-slip notes with the evidence records. Keep each slip inside the closed folder until the exit, then have students turn it over to read the evidence. Apply the same handling direction on all four days. |
| `d037.md:40,50,86` | SOFT | handoff | The teacher is to flag testimony-as-enactment separately for day 38. The collected seed-vault trace expressly excludes a hearing. The lighthouse check can reveal this error, but the page never explicitly tells the teacher to retain that observation. The shorter path also drops the lighthouse partner question. The repair itself has a slot. | At line 40 add “Record error D now for anyone treating the hearing as passage.” At line 86 combine that record with any D evidence from the trace when selecting the harbor group. |
| `d039.md:14,31`, `materials.csv:90` | SOFT | other | The warm-up asks students to mark the request and choice in day 38's notes. The day 38 chart has those two labeled spaces. Its source-sheet record ends on day 38, and day 39 does not list it. Notebook explanations provide a workable alternative. | Specify that students reopen their day 38 notebook explanation, or have the teacher reproduce the request and choice on the board. If the chart is intended, add source sheet 38 to the day 39 materials and its use record. |

**Counts: 1 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 36 | 0 | 1 |
| 37 | 1 | 1 |
| 38 | 0 | 0 |
| 39 | 0 | 1 |

**Data fixes for the lead**

- `items.csv`, `s03-P37`, `stem` becomes “Rebuild the seed vault route on the trace sheet. Mark a possible stop. Explain one stage and link funding to a power and limit. If you use the attainder ban, explain what it forbids.” Raise `version` from 2 to 3 and advance the day draft version. Keep the existing answer, wrong answer and look-fors. The `days.csv` goal is “Congress's powers and limits, and a bill traced through committees, hearings and floor votes in both houses.” The section plan requires students to “Write why one stage mattered and connect funding to a power and limit.” The added direction makes the existing key explicit.
- `materials.csv`, `half slip 36`, `half slip 37`, `half slip 38`, `half slip 39`, replace `note` with “Keep inside the closed folder until the exit. The matching evidence is on the reverse.”
- No change to the day 38 source-sheet record is needed if the day 39 notebook option is used.

**For the layer above:** none. The unit and section goals can be met within their allocations.

**Checked / not checked**

- Both requested `dayshape.py report` runs found zero faults in the four days or their section plan. The sole reported plan exception was day 151 in section 10.1. `frame.py check civics-government-and-civic-life` returned zero failures.
- The browser-enabled lesson check stopped because the sandbox has no writable temporary directory. The text-only rerun reported zero failures on all four days, with informational kit-number notes. The repository-wide rerun was still running at reporting time. Direct calls to the same day and piece checks returned no failures on any of the thirteen files. Printed page and slip fit remain unverified.
- I1 through I4 hold on all four days. Each opening produces visible retrieval. Each Together block has `Show: mark the page`, an individual scan and a corrective teacher move. Each student has at least 15 minutes of independent work against the 13-minute floor. Each exit is individual and leads to a named response.
- Timing for thirty students works on paper. Each ordinary day totals 5 + 10 + 25 + 5 + 5 = 50 minutes. Dropping Partners leaves 45. Opening returns and recall take 60 + 30 + 165 + 45 = 300 seconds. The scan allows 30 × 5 = 150 seconds plus 15 seconds of movement. Together reserves 60 + 30 × 3 = 150 seconds for marking and scanning, leaving 450 seconds for teaching, transitions and correction. Two five-minute repairs leave 15 independent minutes. Partners work concurrently in fifteen pairs for 1 + 1 + 3 minutes. Each exit uses 60 + 60 + 150 + 30 = 300 seconds. Marking is 30 × 20 seconds = 10 minutes, doubled on day 37. These are feasibility calculations, not classroom trials.
- Using `lesson.words()`, the student page, new source sheet, evidence and exit prompt together total 313, 387, 376 and 362 words respectively, before deducting teacher-read text. Each new source sheet is below 300 words. The proposed day 37 stem addition stays within the 400-word limit.
- Verified the day 35 comparison and separate C/L checks into day 36, X into day 37, D/M into day 38, N into day 39 and P into day 40. Day 40 retrieves both the bill path and the executive diagram. Checked earlier retrieval teaching in `d002.md:35`, `d007.md:37-41`, `d018.md:39` and `d022.md:39-49`.
- No unsafe handling, required personal political disclosure or family disclosure found. The historical House examples cover both parties. No rendered-art judgment was made.

**Exit and check audit**

| Item | Teaching located | Answer exposure and result |
|---|---|---|
| `s03-X36` | `d031.md:39`, `d032.md:81`, `d036.md:35,49,81`, `sources-36.md:13-33` | The branch diagram, inspection notice and office panels teach legislative and judicial work. Evidence 36 supplies the new contract dispute. It does not identify the branch or explain the enactment distinction. Pass. |
| `s03-P37` | `d037.md:36-48,82`, `sources-37.md:13-27` | The lighthouse example teaches procedural alternatives and Article I limits. The new seed-vault notices at lines 29-36 permit the independent order C, F, B, E, A, D. No completed route is supplied. The conditional key requirement is the FIRM above. |
| `s03-X37` | `d037.md:40-42,50`, `sources-37.md:21,29-36` | The model teaches identical passage and optional reconciliation. Neither practice route supplies the monthly-versus-weekly verdict. Evidence 37 requires applying the rule to incompatible versions. Pass. |
| `s03-X38` | `d038.md:31,35-49,81`, `sources-38.md:13-25` | Veto, presiding, party leadership, counting and persuasion are taught. The trail debate uses undecided members. Evidence 38 introduces an adverse tally and asks whether it confers veto power. The chart supplies general duties, with no answer to that particular inference. Pass. |
| `s03-X39` | `d036.md:35,49,81`, `d039.md:31,35,45,77`, `sources-39.md:13-23` | Earlier work establishes enactment versus execution. The new lesson supplies the secretary's position, legal duties and executive limits. Evidence 39 introduces the unilateral statutory rewrite. Neither the organization sheet nor the practice diagram answers that directive. Pass. |

**Outside source verification**

- Day 36's constitutional assignments and federal trial-court description agree with the [National Archives Constitution transcription](https://www.archives.gov/founding-docs/constitution-transcript) and [Northern District of New York court guide](https://www.nynd.uscourts.gov/about-court). The Roman comparison is supported by [Polybius, Histories VI](https://sourcebooks.web.fordham.edu/ancient/polybius6.asp).
- Day 37's committee choices, identical passage, alternative reconciliation routes, delivery and attainder definition agree with the [House legislative guide](https://www.house.gov/the-house-explained/the-legislative-process), [Senate committee account](https://www.senate.gov/about/origins-foundations/committee-system/committee-functions.htm), [Congressional Research Service procedural report](https://www.everycrsreport.com/reports/R41003.html), [House Practice, chapter 44](https://www.govinfo.gov/content/pkg/GPO-HPRACTICE-115/html/GPO-HPRACTICE-115-45.htm) and [Legal Information Institute glossary](https://www.law.cornell.edu/wex/bill_of_attainder).
- Day 38's named officeholders, dates, parties and responsibilities agree with the House Historian's [Speakers](https://history.house.gov/People/Office/Speakers-List/), [majority leaders](https://history.house.gov/People/Office/Majority-Leaders/) and [minority leaders](https://history.house.gov/People/Office/Minority-Leaders/) lists, the [historical party leadership record](https://www.everycrsreport.com/reports/RL30567.html) and the [2018 leadership duties report](https://www.everycrsreport.com/reports/RS20881.html).
- Day 39's organization and military qualifications agree with the [archived executive branch guide](https://obamawhitehouse.archives.gov/1600/executive-branch), [10 USC 101](https://www.law.cornell.edu/uscode/text/10/101), [10 USC 111](https://www.law.cornell.edu/uscode/text/10/111), [10 USC 113](https://www.law.cornell.edu/uscode/text/10/113) and [14 USC 103](https://www.law.cornell.edu/uscode/text/14/103). Both Coast Guard conditions are accurate.
- No factual finding rests on memory. The anticipated student errors are the plan's stated memory-based predictions, not measured frequencies. I did not conduct a separate sensitivity study or blind key read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:civics-government-and-civic-life:36": {"courses/civics-government-and-civic-life/u03-2/d036.md": "37d7621dad4032ed"}, "day:civics-government-and-civic-life:37": {"courses/civics-government-and-civic-life/u03-2/d037.md": "e3530a6611089601"}, "day:civics-government-and-civic-life:38": {"courses/civics-government-and-civic-life/u03-2/d038.md": "48597cfc1ca696ba"}, "day:civics-government-and-civic-life:39": {"courses/civics-government-and-civic-life/u03-2/d039.md": "7553dfc82eb93bf4"}} -->
