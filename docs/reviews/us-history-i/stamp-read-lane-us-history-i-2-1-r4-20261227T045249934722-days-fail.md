STATUS: FAIL  
Line: days us-history-i 20-25

I read all six days in order, the section plan and its eleven supporting pieces, the unit plan, the relevant course rules and ledger rows, and the available handoffs. The lessons follow the `sources` engine and preserve the main historical progression. Three FIRM findings remain, concerning the day 20 readiness record, independent work during day 22's repair, and the answer supplied in day 24's scored retry. The days need a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/us-history-i/u02-1/d020.md:46-50,64,76,105` | FIRM | handoff | `u02-1.md:65` requires affected writers on either readiness route to submit a named, folded retry, recorded separately beside the day 19 result and returned with the next ticket. Day 20 administers P20-4 but collects and records only X20. Day 21:33 returns only the ticket. The opener at line 14 also omits P20-4. The nine marking minutes already equal 30 × 18 seconds, leaving no time for the separate record. | On both routes have affected students name and fold P20-4, collect it with X20, record it separately against R1 and return both privately on day 21. Allow up to six additional marking minutes, 30 × 12 seconds. Set day 20 `mark_min` to 15 and add `mark_why`. Synchronize the opener, section metadata and handback rows. |
| `courses/us-history-i/u02-1/d022.md:33-41` | FIRM | one-adult | The five-minute small-group repair leaves the other students checking the lawmaker against the diagram. They have already identified the council in P22-1. `lessons.txt`, fault 25, requires independent work lasting the teacher's entire absence. With ten writers receiving the repair, twenty others have 300 seconds each for one already answered identification and one diagram match. Even allowing 60 seconds to retrieve the diagram, 60 to locate the job and 60 to check the label leaves 120 seconds without assigned work. The 45-minute route retains this opening. | Keep the repair group and five minutes. Give the others two minutes to connect the council and messenger to the appropriate jobs, two to explain why announcing a rule does not establish who made it, and one to check their distinction against the diagram. Use the existing P22-1 case and notebook. |
| `courses/us-history-i/u02-1/d024.md:45-49,93,108,122-124` | FIRM | key | The separately recorded P24-4 retry supplies both facts it scores. `items.csv:283` says the speaker “wants a union with protections against broad searches.” The two required entries are support for union and limits on searches. Students can copy those exact phrases into the two spaces without distinguishing the positions. This breaks `AGENTS.md:110-113` and the changed-evidence retry required by `s02.md:49-51`. | Replace P24-4 with an invented speaker whose position must be inferred from two actions, using the replacement row below. Ask for the evidence supporting each judgment in both classroom and home directions. Keep the two-minute retry, separate record and day 25 follow-up. |
| `courses/us-history-i/u02-1/d022.md:53,95-98` | SOFT | handoff | The unit plan at `s02.md:21` calls for a jointly written question about who gained through compromise. Day 22 tells the teacher to post a question. The home route does not establish one for day 23's revision. | Have students suggest wording, agree on one question and save it on the board. At home, write it in the notebook after the seat comparison. Day 23 can then revise the same question. |
| `courses/us-history-i/u02-1/d025.md:48-50,66-70,76` | SOFT | other | Two different questions have a part b. P25-8 asks for revision of the board question and P25-7 asks how salmon can symbolize justice. The instruction to answer “part b” in the caption can send students to the earlier question. | Say “In the caption, explain how salmon could symbolize justice.” Reserve revision of the constitutional question for Partners. |

**Counts: 3 FIRM, 2 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 20 | 1 | 0 |
| 21 | 0 | 0 |
| 22 | 1 | 1 |
| 23 | 0 | 0 |
| 24 | 1 | 0 |
| 25 | 0 | 1 |

**Data fixes for the lead**

- `handbacks.csv`, row `19,20,s02-R1`. Append to `note` “Collect folded s02-P20-4 with s02-X20. Record the distinction between state collection and direct national taxation separately. Return both on day 21.”
- `handbacks.csv`, row `20,21,s02-X20`. Append to `note` “Return folded P20-4 with the ticket.” Keep the existing five-minute A repair.
- `items.csv`, `s02-P24-4`. Keep the identifier, day, code, part and judgment type. Replace `stem` with “An invented speaker urges the states to join under one government but refuses to sign until officers must give a reason before entering a house. a. Would this speaker accept a national government? Give evidence. b. What power would the speaker restrict?” Replace `answer` with “Yes. The speaker urges the states to join. The speaker wants limits on officials' power to search homes.” Replace `steps` with “Look for support for joining under one government and a restriction on searches, each grounded in the speaker's actions.” Replace `samples` with “The speaker urges joining, so accepts a union. Requiring a reason before entry limits searches. | Refusing to sign means opposing every union.” Keep the existing wrong-answer row. Update the day version under `LESSON-DAY.md:320-321`.

**For the layer above**

`docs/courses/us-history-i/u02-1.md:65,73,83` and `courses/us-history-i/u02-1/opener.md:14` need one consistent day 20 retry route. The general instruction covers every assigned readiness gap, including item 1 at lines 78-79, but the named slips and marking allowance cover only the other three. Add P20-4 to the list, specify its collection at the day 20 exit and allow 15 marking minutes. The unit's ten-minute repair and historical goal remain intact. This is the same handoff finding counted on day 20.

**Checked / not checked**

- Read the required kit guidance, engine rules, lesson specification, unit and section plans, course defaults, relevant frame and scope lines, all six day files and every non-day piece in section 2.1. Checked the relevant rows of `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `materials.csv`, `handbacks.csv`, `errors.csv`, `ledger.csv`, `hard-to-see.csv`, `source-map.csv` and `sources.csv`.
- Both verbose `dayshape.py` reports ran. No finding named section 2.1 or days 20-25. The reported faults were in Unit 5. `frame.py check us-history-i` returned zero failures.
- The filtered repository-wide `lesson.py check` had not finished in the sandbox at reporting time. The equivalent scoped `lesson_course.py us-history-i 20 25` returned **zero failures in six days** and zero failures on all eleven pieces. Chrome printing was disabled to preserve read-only operation. Printed side counts and physical ticket fit were not checked.
- The lesson checker noted the unwritten day 29 and the number 21 in the plans for days 23-25. The latter is the kit identifier. The former remains a future receiving-page check.

**Engine and minutes**

| Day | Warm-up + Teach + Together + On your own + Partners + Exit | I1 retrieval | I2 check and response | I3 and I4 |
|---|---|---|---|---|
| 20 | 10 + 10 + 6 + 15 + 5 + 4 = 50 | Lines 32-40, representation and constitutional limits | 56-60, check diagrams and redraw levels | 62-68, 74-78, 105. Separate retry missing. |
| 21 | 9 + 10 + 6 + 15 + 5 + 5 = 50 | 33-35, causal reason | 57-61, inspect every link and supply the missing mechanism | 63-73, 79-83, 110 |
| 22 | 8 + 10 + 6 + 15 + 5 + 6 = 50 | 33-35, making versus reporting a rule | 57-61, inspect chamber checks and identify the second actor | 63-73, 79-83, 110. Opening repair issue above. |
| 23 | 8 + 9 + 8 + 15 + 5 + 5 = 50 | 32-34, exclusion | 54-58, inspect every mark and reconnect the restriction to Congress | 60-68, 74-78, 105 |
| 24 | 9 + 10 + 6 + 15 + 5 + 5 = 50 | 33-35, what a roll establishes | 55-59, scan verbs and distinguish recommendation from approval | 61-71, 77-81, 108. Retry giveaway above. |
| 25 | 5 + 7 + 14 + 13 + 8 + 3 = 50 | 32-38, claim and dissent | 54-58, check connections and trace the earlier treaty | 64-72, 78-82, 109 |

- Days 20-24 reach 45 minutes by dropping the five-minute Partners part. Day 25's shorter route is 5 + 5 + 12 + 13 + 7 + 3 = 45. All retain the independent-work block and exit.
- Fifteen simultaneous pairs can complete two one-minute turns in two elapsed minutes. The five-minute partner blocks leave three for checking and revision. Day 25 allows three minutes for thirty connection checks, averaging six seconds per mark before any common correction. Its short route retains those three minutes.
- Ordinary ticket marking is 30 × 18 seconds = nine minutes. The three explicitly recorded readiness retries add up to 30 × 12 seconds = six minutes each on their respective days. Home routes total 34, 35, 34, 33, 35 and 33 minutes.
- Recounted reading using `lesson.words()` across the student page, prompts, ticket, fresh source sheet and applicable branch diagram, counting each prompt once and excluding specified whole-class readings. The resulting working counts were 394, 357, 353, 384, 333 and 353 words before incidental consultation of returned records. The stated read-aloud allocations accommodate the excluded passages. No demonstrated violation of the 450-word cap.

**Question-by-question teaching and answer exposure**

| Item | Where the required work is taught | Where the answer was checked |
|---|---|---|
| P20-4 | `d020.md:36-46`, `sources-20.md:16,22` | The requisition and direct-tax examples teach the distinction. The new expense requires comparison. The separate return is missing. |
| X20 | `d020.md:36-52,64-68`, `sources-20.md:10-18` | Checked the levy, fort and army cases, returned readiness work and diagram. The common war-debt application remains separate. Folders close at line 76. |
| P21-4 | `d021.md:43-49`, `sources-21.md:10-12` | The headlines teach permission versus evidence. The attendance count supplies a fresh test of the claim. |
| X21 | `d021.md:53-73`, `sources-21.md:14-18` | Checked the reform proposal, court closures, two tracks and Ordinance note. The counterfactual writer's inference is new. Tracks and folders close at line 81. |
| P22-4 | `d022.md:43-49`, `branches.md:14-20` | The mail-law model teaches legislation, enforcement and review. The postal-road challenge asks students to distinguish the two decisions. |
| X22 | `d022.md:53-73`, `sources-22.md:12,16,20` | Checked the four named contributors, seat rules, electors and diagram. The new clerk's agenda requires reconstruction after materials are put away at line 81. |
| X23 | `d023.md:44-68`, `sources-23.md:14-24` | Checked the three original provisions, glosses, teacher model and question revision. The two 1805 letters are unseen. Folders close at line 76. |
| P24-4 | `d024.md:41-49`, `sources-24.md:10` | Checked the pamphlet, printed retry and two-space home directions. The retry itself supplies both scored entries. FIRM above. |
| X24 | `d024.md:51-71`, `sources-24.md:10-28` | Checked the three convention records, voting table, recommendations and amendment chronology. The invented 30-to-20 record is distinct. Folders close at line 79. |
| X25 | `d025.md:42-76`, `sources-25.md:10-26` | Checked the treaty, Fish Wars, ruling, sovereignty exchange, cartoon and revised question. The disputed hunting order transfers the fishing reasoning to a fresh case. Folders close at line 80. |

- All six printed section exit keys match the corresponding `items.csv` answers word for word. No additional key that rejects a supported answer was identified.
- Checked the day 19 sending instructions and day 26 receiving instructions. Day 26 returns X25, addresses J and revisits press credibility. The day 29 plan receives judicial review. Its lesson page and the later day 31 and 32 lesson pages were unavailable for verification.
- Checked historical claims against the [Articles of Confederation](https://www.archives.gov/milestone-documents/articles-of-confederation), [Constitution transcript](https://www.archives.gov/founding-docs/constitution-transcript), [Bill of Rights](https://www.archives.gov/founding-docs/bill-of-rights-transcript), [Northwest Ordinance](https://www.archives.gov/milestone-documents/northwest-ordinance), [Virginia commercial resolution](https://avalon.law.yale.edu/18th_century/const03.asp), [Annapolis proceedings](https://avalon.law.yale.edu/18th_century/annapoli.asp), [National Archives Convention history](https://www.archives.gov/founding-docs/more-perfect-union), [American Yawp](https://www.americanyawp.com/text/06-a-new-nation/), [Mount Vernon account](https://www.mountvernon.org/library/digitalhistory/digital-encyclopedia/article/annapolis-convention) and [National Park Service history](https://www.nps.gov/articles/000/historical-overview-of-fallen-timbers-battlefield-and-fort-miamis.htm).
- Checked continuing governments against the [Shawnee Tribe](https://www.shawnee-nsn.gov/), [Miami Tribe of Oklahoma](https://www.miamination.com/), [Delaware Tribe of Indians](https://delawaretribe.org/) and [Citizen Potawatomi Nation](https://www.potawatomi.org/).
- Checked Convention and ratification details against the [Franklin biography](https://www.archives.gov/founding-docs/founding-fathers-pennsylvania), [Federalist 51](https://avalon.law.yale.edu/18th_century/fed51.asp), [Brutus No. 1](https://teachingamericanhistory.org/document/brutus-i/), [Massachusetts instrument](https://avalon.law.yale.edu/18th_century/ratma.asp), [Virginia instrument](https://avalon.law.yale.edu/18th_century/ratva.asp), [New York instrument](https://avalon.law.yale.edu/18th_century/ratny.asp), [National Archives vote totals](https://www.archives.gov/founding-docs/constitution-q-and-a) and [Senate Virginia timeline](https://www.senate.gov/states/VA/timeline.htm).
- Checked day 25 against the [Puyallup Tribe's account](https://www.puyalluptribe-nsn.gov/news/reflecting-on-50-years-since-the-boldt-decision/), [Nisqually Indian Tribe's heritage page](https://www.nisqually-nsn.gov/heritage) and an [accessible OSPI Level 1 edition](https://ospi.k12.wa.us/sites/default/files/2023-10/us-hs-unit1-level1.pdf). The [exact linked guide](https://ospi.k12.wa.us/sites/default/files/2024-01/4-us-hs-unit-1-level-1kt_.pdf) was inaccessible through the web tool and remains a browser check.
- Checked the care instructions, private alternatives, historical treatment of enslavement, continuing sovereignty and prohibition on role play and personal disclosure. No safety fault identified. No historical finding rests solely on memory. Timing estimates and proposed classroom repairs are reader judgments, untested.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:us-history-i:20": {"courses/us-history-i/u02-1/d020.md": "3cc57b452229695f"}, "day:us-history-i:21": {"courses/us-history-i/u02-1/d021.md": "f64c1eb76496be08"}, "day:us-history-i:22": {"courses/us-history-i/u02-1/d022.md": "4a204300f0ad3f0e"}, "day:us-history-i:23": {"courses/us-history-i/u02-1/d023.md": "08a0463b01317189"}, "day:us-history-i:24": {"courses/us-history-i/u02-1/d024.md": "c60c76ee3ac1ceaa"}, "day:us-history-i:25": {"courses/us-history-i/u02-1/d025.md": "d86d01dd53633286"}} -->
