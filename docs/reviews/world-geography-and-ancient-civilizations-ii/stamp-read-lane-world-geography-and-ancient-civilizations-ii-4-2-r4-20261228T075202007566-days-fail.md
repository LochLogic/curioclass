STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 42

I read Day 42 in full, including its home and shorter paths, both student pieces, all six item rows and the relevant incoming and outgoing handoffs. The lesson runs the sources engine in substance. Its independent work and repairs fit both schedules, and the exit uses a fresh combined inset. One required vocabulary entry is recorded as taught but never appears in the lesson. That discrepancy needs correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d042.md:39,85` | FIRM | lost | `ledger.csv:685` assigns **middleman** to Day 42 as `written,yes`. `data/plans/README.md:179-183` defines that designation as vocabulary the page teaches students. The progression's `ss7-silk-road-trade` row, `social-studies.csv:159`, also names the word. The lesson teaches *intermediary* but never introduces *middleman*, and neither the student pieces nor the item rows supply it. This breaks the recorded vocabulary commitment and `LESSON-DAY.md:455-456`. | In Teach, immediately after introducing the intermediary, add “Another word for a trade intermediary is middleman. A middleman can buy goods from one trader and sell them to another.” In Together, have the teacher look for the middleman's role when checking the handoffs. Give the same short gloss in the home exploration. Keep the existing vocabulary row and accept equivalent explanations. |
| `d042.md:57,109` and `items.csv:298` | SOFT | key | P42-5 asks whose travels “each history” follows and which date each supports. The student sheet names three histories, while the key discusses Court and Community only. Route supplies no independent date. A student could reasonably address all three. | Introduce the item with “Compare Court and Community.” Alternatively, name those two histories directly in the stem and update its version. Retain the distinction between the Han mission and the approximate arrival of Buddhist teaching. |
| `d042.md:31,43` | SOFT | other | The relay sketch, retry and transfer check are workable, but the teacher page leaves the three-stage practice line implicit. The printed source supplies it at `sources-42.md:22-24`. The no-printer directions explicitly reproduce the four-place historical line without naming the separate made-up relay. | In Together add “Use the made-up depot, town, landing and destination line. Without copies, say those four stops while students draw the three arrows on blank paper.” Keep the historical mission line separate. |

Counts: 1 FIRM, 2 SOFT  
Day 42: 1 FIRM, 2 SOFT

Data fixes for the lead: none. The existing vocabulary entry is supported by the progression. Restore its teaching on the page. The partner clarification can be made in teacher directions without changing the item.

For the layer above: none

Checked / not checked:

- The engine shape and both verbose reports passed. The filtered `lesson.py check` stopped because the sandbox provided no usable temporary directory. The fallback frame check passed. Direct read-only `check_day` and `new_day_gates` calls found no FAIL. The sole NOTE concerned the plan's kit number 21. Printed fit remains unchecked.
- **I1.** Lines 29 to 31 return the prior exit and retrieve two earlier ideas. The Warm-up uses 60 + 60 + 15 + 75 + 90 = 300 seconds. The final 90 seconds allow three seconds per student's relay mark.
- **I2.** Lines 43 to 47 require both students to mark their own sources, followed by `Show: mark the page.` The teacher scans all thirty responses and responds to widespread or individual errors. Together uses 5 + 2 + 1 + 1.5 + 0.5 = 10 minutes. Checking sources during turns saves the advertised minute on the short path.
- **I3.** Lines 49 to 57 give the previous exit group five minutes of instruction while peers sort and analyze the community account. Coached students have nine timeline minutes plus five converted partner minutes alone. On the short schedule they receive nine timeline minutes plus four justification minutes. Both meet the thirteen-minute floor.
- **I4.** Lines 59 to 61 and 87 to 89 provide an individual exit, private marking and next-day repair. Day 41's Tomorrow at line 87 lands in Day 42's Warm-up and independent block. Day 43 at lines 31 and 51 receives the slip, mission, transfer, origin and arrival distinctions.
- Full schedule is 5 + 10 + 10 + 14 + 5 + 6 = 50 minutes. Short schedule is 5 + 7 + 9 + 18 + 6 = 45. Home is 6 + 10 + 14 + 5 = 35. Preparation is six minutes copying plus three folding and stacking. Exit distribution and answering take four minutes, followed by 15 + 90 + 15 = 120 seconds for collection and checking. Marking is 30 × 20 seconds = 10 minutes.
- The teacher prose measures 879 words, within the Kit 21 ceiling of 24 × 50 = 1,200 specified in `voice.txt:1-4` and implemented in `lesson.py:602-605`. The home block measures 106 words. The current student materials total 316 words before oral exclusions. Including the returned Day 41 strip and question adds 36 + 24 = 60, giving a conservative total of 376 against the 400-word ceiling.
- **P42-1.** Day 19, lines 35 and 39, teaches the distinction between a visit and evidence of conversion. The invented log supplies only arrival.
- **P42-2.** Unit plan line 47 and `ledger.csv:578,581` establish the intended retrieval of successive exchanges. The question precedes the worked relay and receives a five-minute repair when missed.
- **P42-3.** Lines 37 to 39 teach the envoy's role and the difference between a carrier's destination and cargo's reach. `sources-42.md:12-18` supplies the distinct historical accounts students must interpret.
- **P42-4.** Line 39 models separate timeline marks. `sources-42.md:26` supplies the transmission evidence. Day 19, line 39, supplies the distinction between travel and adoption. The independent explanation requires applying that distinction.
- **P42-5.** The court and community accounts provide the evidence for the comparison. The ambiguous scope is recorded above.
- **X42.** Lines 35 to 39 teach Han expansion, intermediaries and return goods. Lines 43 to 53 and `sources-42.md:12-26` establish the western silk relay and Buddhist transmission. I checked the student page, item stems, source histories, opener panels, teacher modeling and `evidence-42.md:11-19` for an answer students could copy. The new inset supplies movements to interpret, omits the arrival date and requires a combined explanation. The histories are filed before the exit. No same-question answer giveaway or incorrect scoring requirement was found.
- The religious-content safeguards are present at line 25 and in the opener. No student must disclose beliefs or enact worship. Historical verification used the linked sources in the section report. No additional factual judgment rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:42": {"courses/world-geography-and-ancient-civilizations-ii/u04-2/d042.md": "abb871c618ab1401"}} -->
