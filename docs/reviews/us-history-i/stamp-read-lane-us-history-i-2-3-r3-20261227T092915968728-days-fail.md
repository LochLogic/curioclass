STATUS: FAIL
Line: days us-history-i 29-34

I read d029 through d034 in order, expanded their questions from the item rows, followed the materials and handbacks, and checked earlier instruction for the scored work. Three day-level FIRMs remain. The 1797 comparison depends on an unstated historical fact, the day 32 activity drops a promised reasoning step, and the day 33 teacher must consult a separate planning document to assign corrections. The two faults originating in the section plan and pieces are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d030.md:70–84`, `sources-30.md:22–24` | FIRM | ladder | `days.csv:31` requires explaining why 1801 was the first peaceful transfer between rival parties. The sources identify Adams and Jefferson by party, but the retirement record gives only Washington's departure and Adams's arrival. No teaching line establishes Washington's relationship to the parties. Peaceful retirement alone cannot establish whether rival parties exchanged control. X30 and E5 require this distinction. | Add to the separate retirement record that Washington held office without representing a political party and Adams was a Federalist. Have students identify the outgoing and incoming officeholders' affiliations independently. Keep the comparative conclusion for X30. [Mount Vernon's account](https://www.mountvernon.org/george-washington/the-first-president/political-parties) supports the missing fact. |
| `d032.md:53–59,67–69` | FIRM | lost | `u02-3.md:10` requires students to describe the political bargain behind a provision and connect its consequences to a presidential choice. The day says to recall a disagreement. P32-4 asks for four independent details and uses. X32 permits four separate details without either describing the settlement or connecting its consequences to a policy. The demonstration promised in field 1 can disappear completely. | In the independent citation work, require a brief note naming the competing demands, the settlement and one consequence for a presidential choice. Have students connect their clause and policy notes with a reason. Check that connection while circulating. Preserve the four sources and reserve the judgment and objection for X32. Add the same step at home. |
| `d033.md:67–69`, `opener.md:20`, `key.md:33` | FIRM | handoff | LESSON-DAY.md:313–314 requires the teacher page and opener to stand alone. Both direct the teacher to the section plan for the group and case assignment. The key explains numerical suffixes but omits the component-to-case assignments. The record lists components without routes. The teacher cannot reliably complete the required priority comment from the supplied teaching materials, particularly for the unlettered components. | Put the complete group and printed-case lookup from section field 3 on the private teacher key or opener. Include every letter, unlettered component, outstanding T priority and no-gap fallback. Change both directions to reference that lookup. Keep the existing case numbers. |
| `d029.md:33–41` | SOFT | timing | The opening three minutes contain folder return, two prompts, a written judicial distinction, three ordered names, a debt link and a scan. At the six seconds per sheet used for comparable scans on d026:41 and d028:46, 30 × 6 = 180 seconds, consuming the entire interval before return or writing. The page might run with a faster simultaneous display, but it does not specify one. | Have students hold up the numbered cards and debt mark together. Scan those first, then spot-check the two court labels while circulating. State the division of the three minutes and use the recorded day 19 and day 22 flags to prepare the two groups. |
| `d030.md:58–74` | SOFT | engine | The election portion of On your own calls for a review and separate reading without saying who reads. The block has only five minutes above the 13-minute floor. Interpreting this as extended teacher reading risks reducing independent work. | Specify that students read both office records independently. Give the contest versus inauguration reminder before this interval and have each writer trace the sequence individually. |
| `d030.md:23–116` | SOFT | other | The teacher prose measures 841 words, 91 above DEFAULTS.md:5. The kit 21 implementation permits it. | Reduce repeated setup and repair explanations by 91 words if the published course ceiling remains binding. Preserve every check, source distinction and repair. |
| `d031.md:46` | SOFT | ladder | The page calls McCulloch an introduction. The day goal and `s02.md:221` call for recall, and `frame.md:56` identifies the earlier grade 8 bank and implied-powers work. The substantive reminder is present. | Say “Recall the grade 8 bank case using the printed reminder.” Keep the explanation of implied powers and the comparison with Marbury. |
| `d034.md:57–61` | SOFT | timing | Three minutes of the 13-minute independent block are assigned solely to reading a 20–42-word case. That allows approximately 7–14 words per minute. The work is individual, but the shortest branch leaves a substantial interval without a named thinking task. | Use the three minutes to read, underline the claim or evidence being tested and plan a reason privately. Keep the ten minutes for writing and the full ten-minute readiness interval. |
| `d034.md:22–98` | SOFT | other | Teacher prose measures 851 words, 101 above DEFAULTS.md:5. The kit 21 implementation permits it. | If the published ceiling stands, shorten repeated directions already on the response and teacher lookup sheets by 101 words. Preserve the private sorting instructions and all three repair rounds. |

**Counts: 3 FIRM, 6 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 29 | 0 | 1 |
| 30 | 1 | 2 |
| 31 | 0 | 1 |
| 32 | 1 | 0 |
| 33 | 1 | 0 |
| 34 | 0 | 2 |
| **Total** | **3** | **6** |

**Data fixes for the lead:**

- `sources.csv`, add `30-WASH`, kind `account`, title `Political Parties`, author `George Washington’s Mount Vernon`, URL [Political Parties](https://www.mountvernon.org/george-washington/the-first-president/political-parties), rights `paraphrase only. Reference page, no text copied.`, difficulty `grade 11 with glosses`, why `Washington’s relationship to the emerging parties`, days `30 31 33 34`, use `teach`, status `checked: 2026-12-27`. Add the attribution to the retirement record.
- `items.csv:338`, `s02-P32-4`, retain the existing requirements and add to `stem` “Describe the competing demands behind your clause and the settlement. Connect one consequence to your chosen presidential policy.” Add that connection to `answer`, `steps` and the meeting sample. Preserve the existing item ID and the independent ticket.
- No change to `days.csv`, `handbacks.csv` or readiness item IDs.

**For the layer above:**

- Correct the contradictory day 40 versus day 41 repair instruction in `s03.md:51–53` as specified in the section report.
- Resolve the kit 21 teacher-prose ceiling against DEFAULTS.md:5. The reported word counts are measured. The two excesses are not mechanical FAIL lines.

**Checked / not checked:**

- `dayshape.py shape` specifies 50 minutes and at least 13 minutes alone for this course's sources and respond engines. Both verbose reports were clear for this section. The frame check returned zero failures.
- The normal lesson check could not create a temporary directory. `lesson_course.py us-history-i 29 34` with browser printing disabled returned zero failures, including all pieces. The broader text retry remained unfinished. Physical print fit, clipping and handwriting space were not tested.
- All named `leans_on` files exist. The relevant material, item, wrong-answer, error, handback, hard-to-see, ledger, source, source-map and standards-part rows were checked. The two source inserts contain the day 28 quotations unchanged.
- The teaching-day calculations below preserve the full independent interval on the short path. Fifteen simultaneous pairs take two speaking minutes plus three checking minutes. No thirty-person sequence of oral answers is required.

| Day | Full minutes | Short path | Engine and handoff check |
|---|---|---|---|
| 29 | 8 + 11 + 5 + 15 + 5 + 6 = 50 | 45 | Retrieval at 33–41, all-student check at 59, independent work at 63–77, ticket at 83–87, return at 114. E28 flexible-group fault counted above in the section report. Both readiness retries have separate two-minute intervals. |
| 30 | 8 + 7 + 6 + 18 + 5 + 6 = 50 | 45 | Retrieval at 32–38, check at 52, independent work at 58–74, exit at 80–84, return at 112. Order 2 + Court 2 + judgment 7 + election 7 = 18. The E29 group fits inside the judgment interval. |
| 31 | 8 + 9 + 8 + 14 + 5 + 6 = 50 | 45 | Retrieval at 32–38, check at 56, independent chart at 62–68, exit at 74–78, return at 106. Five-minute succession group while others chart. |
| 32 | 8 + 6 + 15 + 5 + 16 = 50 | 45 | Retrieval at 33–39, check at 47, individual citations at 49–59, exit at 65–69, return at 96. Five-minute authority group while others gather evidence. |
| 33 | 5 + 7 + 12 + 4 + 9 + 8 + 5 = 50 | Drop optional rereading only | Check exception applies. Private E32 feedback precedes closure of notes. Both routes receive 40 task minutes and five finishing minutes. The scoring and case assignment are at 67–69. |
| 34 | 5 + 17 + 5 + 13 + 10 = 50 | 45 | Retrieval and private sorting at 32–38, three concurrent five-minute rounds plus two minutes of revision at 42–49, solo case at 59–61, readiness at 65, returns at 92–94. Readiness uses 1 + 4 × 2 + 1 = 10. |

- Marking arithmetic checks out as stated. Day 29 uses 30 × 3 × 20 seconds = 30 minutes. Days 30 and 31 use 30 × 20 seconds = 10 minutes each. Day 32 uses 30 × 60 seconds = 30 minutes. Day 33 uses 30 × 4 minutes = 120 minutes. Day 34 uses 30 × 80 seconds = 40 minutes. These are untested estimates, particularly the 23-component assessment.
- Checked combined student reading with `lesson.words()`, treating explicitly read-aloud passages separately. The day 33 booklet totals 238 words before the insert, giving 391 words on route A and 387 on route B. The longer day 34 combination of selected group evidence, a single case, the assigned group directions and readiness fits the 450-word ceiling under its stated reading limits. No over-limit independent path was established.
- No required personal disclosure, unsafe student handling or reassignment of historical roles was found. The paper cutter is used in adult preparation. The constitutional slavery and Osage Nation instructions preserve the relevant care boundaries.

**Scored-question teaching and answer-exposure audit**

| Question | Where taught | Where the answer was checked |
|---|---|---|
| E29, both parts | d029:47,55–61,71–77. Finance, Enforcement, Neutrality and Jay Treaty on `sources-29.md:16–26`. | Checked the opener reminders, cards, chart, teacher model, partner work and published stem. No complete answer to the invented clubs case was supplied. |
| Court and Order retries | d022:45–49, d029:33–47,71–75. | Checked opener:12–14, card front, source reverse and retry prompts. The records and first attempts are covered for the changed applications. |
| E30a | d030:42–52,64–68 and `sources-30.md:10–14`. | Checked the act, protests, chart, oral question and museum stem. The security and expression judgment remains the student's. |
| E30b | d030:70–78 and `sources-30.md:22–24`. | Checked both records, the partner prompt and earlier presidential instruction. Missing evidence about Washington's party status is the ladder FIRM above. |
| E31a | d031:42–46,52–56,64–68. | Checked the diagram, court account, acquisition, embargo and leaflet. Students must apply effects to a new pledge. |
| E31b | d031:52–56 and `sources-31.md:14–20`. | Checked the purchase and Osage accounts. The map inference is withheld. |
| E32 | d017:55, d022:55–75, d023:44–68, d024:51–71, d028:54–62, d029–31 policy work and d032:33–59. | Checked the four permitted raw selections, covered source notes, citations, board and objection. No assembled tax-office answer appears. The missing bargain-to-policy requirement is reported above. |
| E1 | d020:47–73, d021:53–73 and d022:43,55. | Checked the closed-folder conditions, all five assessment stems and both inserts. No combined response is visible. |
| E2 | d022:55–79, d023:44–68, d024:41–71 and `sources-22.md:12–16`. | Checked the student-drawn table, booklet and inserts. Conflict categories are supplied, settlements and judgments remain independent. |
| E3 | d026:45–75, `sources-26.md:22–26`, d027:40,60. | Checked the scrambled list and all booklet material. Neither the complete sequence nor the two requested mechanisms are provided. |
| E4, both routes | d027:44–68 and d028:42–66. | Checked both clean inserts, captions, glosses, day 28 sheets and assessment wording. Attributions supply source identity. Students must establish audience, purpose, comparison and limits from evidence. The reserved editorial remains unseen until this task. |
| E5 | d029:47–77, d030:42–78 and d031:42–68. | Checked every policy option, the two clean inserts and the other prompts. No combined policy and party answer is supplied. The transfer evidence gap is counted under day 30. |

**Day 34 individual corrections**

Each row below was checked against its particular stem, the group reminders at d034:108–114, the assigned response row, saved records, returned work and the closure instruction at d034:59. The assigned slips require a written reason. The displayed reminders are removed before the fresh case. I found no additional copyable complete answer.

| Case | Teaching line or source |
|---|---|
| 1, emergency and reform | d021:53–61, d022:43 |
| 2, capacity and access | d023:46–50, d032:65–69 |
| 3, shared evidence | d024:51–55, d028:36–38, d029:41 |
| 4, diplomacy | d029:61,77, d030:36 |
| 5, limits and achievement | d020:57–73, d021:53–73 |
| 6, vote totals | d024:55–71, d025:38 |
| 7, delegate roles | d022:55–79 |
| 8, ratification and amendments | d024:41–71, d025:38 |
| 9, political counting | d023:46–50 |
| 10, treaty enforcement | d025:42–58, d026:47 |
| 11, access | d026:69–75, `sources-26.md:26` |
| 12, media order | d026:51–61, `sources-26.md:22` |
| 13, mechanisms and coexistence | d026:53–57, d027:40,60 |
| 14, verification | d026:41–57, `sources-26.md:32` |
| 15, editorial reception | d027:44–48, d028:38,54–58 |
| 16, rival transfer | d030:70, d031:36. Earlier transfer evidence gap counted under day 30. |
| 17, federal reach | d031:52–68, d032:37 |
| 18, party programs | d029:55–77 |
| 19, Osage Nation consent | d031:52–56, d032:37–39 |
| 20, congressional choice and state approval | d020:57, `sources-20.md:10–14` |
| 21, Convention charge | d022:55, `sources-22.md:12` |
| 22, representation | d022:55–75, `sources-22.md:16` |
| 23, executive selection | d022:75, `sources-22.md:16` |
| 24, three protections of slavery | d023:44–68 |
| 25, makers and public voice | d027:44–48, d028:46–62 |
| 26, Washington diplomacy | d029:61–77, `sources-29.md:22–26` |
| 27, Adams crisis | d030:42–52,64 |
| 28, gain and human cost | d022:75, d023:62–68. Missing repair source counted in the section report. |
| 29, finance and enforcement | d029:47–59,71–77 |

**Day 34 readiness**

| Item | Prior teaching and exposure check |
|---|---|
| R1 | Grade 5 `u01-2/d006.md:32`, US History I d025:46–60. Current government is taught. The ancestry distinction requires an explanation. |
| R2 | Grade 5 `u07-1/d097.md:37` and `u07-2/d100.md:35`. The imposed-movement case is withheld during group work. |
| R3 | Grade 5 `u06-2/d083.md:29–31,49`. The purchase reminder mentions New Orleans, but leaves the farmers' transport and market connection to the student. |
| R4 | Grade 5 `u06-3/d087.md:35`. Neither the repair display nor the case slips supply the definition of impressment. The concealed sheet is released after correction collection. |

- The day 35–37 and day 40–41 lesson files do not yet exist. Receiving section plans `u03-1.md:57,70,90,110` and `u03-2.md:99,119,122` carry the intended repairs. Future implementation remains unchecked.
- Historical checks used the [Neutrality Proclamation](https://avalon.law.yale.edu/18th_century/neutra93.asp), Washington's [domestic](https://millercenter.org/president/washington/domestic-affairs) and [foreign affairs](https://millercenter.org/president/washington/foreign-affairs), the [Library of Congress party history](https://www.loc.gov/exhibits/creating-the-united-states/formation-of-political-parties.html), [Adams's foreign affairs](https://millercenter.org/president/adams/foreign-affairs), [election account](https://millercenter.org/president/adams/campaigns-and-elections), [Alien and Sedition Acts](https://www.archives.gov/milestone-documents/alien-and-sedition-acts) and [A New Nation](https://www.americanyawp.com/text/06-a-new-nation/).
- Jefferson and readiness checks used the National Archives accounts of [Marbury](https://www.archives.gov/milestone-documents/marbury-v-madison) and [McCulloch](https://www.archives.gov/milestone-documents/mcculloch-v-maryland), [Jefferson's foreign affairs](https://millercenter.org/president/jefferson/foreign-affairs), [The Early Republic](https://www.americanyawp.com/text/07-the-early-republic/), and the Osage Nation's [historic preservation](https://www.osagenation-nsn.gov/who-we-are/historic-preservation) and [real estate services](https://www.osagenation-nsn.gov/services/real-estate-services) accounts. The dated teacher background's appellate disposition was checked against the [Fifth Circuit opinion](https://www.ca5.uscourts.gov/opinions/pub/25/25-10534-CV4.pdf). It is absent from student tasks as intended.
- Classroom pacing judgments rest on the printed allocations, comparable earlier lesson timings and professional judgment from memory. No live classroom trial or blind key read was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:us-history-i:29": {"courses/us-history-i/u02-3/d029.md": "7bf17d65eecdc67f"}, "day:us-history-i:30": {"courses/us-history-i/u02-3/d030.md": "89aacf9d2fc74d46"}, "day:us-history-i:31": {"courses/us-history-i/u02-3/d031.md": "e2e0a164b43689bd"}, "day:us-history-i:32": {"courses/us-history-i/u02-3/d032.md": "6b73c80ddfcd10ba"}, "day:us-history-i:33": {"courses/us-history-i/u02-3/d033.md": "6daa01bcb6bcd209"}, "day:us-history-i:34": {"courses/us-history-i/u02-3/d034.md": "2b4f9fcc62131d6f"}} -->
