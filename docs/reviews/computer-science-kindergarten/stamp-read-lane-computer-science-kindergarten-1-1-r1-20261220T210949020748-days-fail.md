STATUS: FAIL
Line: days computer-science-kindergarten 2,5-6

I read days 2, 5 and 6 in full, in order, and checked their item text, pieces, minutes, incoming evidence and outgoing handoffs. Day 2 has a substantive individual-work failure when many children need repair. Day 5's assessment and private speaking schedule fit the unit allocation, with two SOFT findings. Day 6 loses independent time and gives different versions of the rule retry in class and at home. These pages need a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d002.md:55–63 | FIRM | engine | “Include everyone if over a third missed” turns five minutes into collective coaching. With 11 misses, 30 children receive only 8 − 5 = 3 minutes of independent rehearsal against the six-minute explicit floor. | Keep the eight-minute part. Use one minute for the spoon comparison and one minute for the two-user demonstration. Give each child one minute to rematch the users independently, two minutes to locate and tap the paper parts independently, and three minutes to rehearse and draw. Coach flagged children during their attempts. |
| d002.md:73–75 | SOFT | timing | The exit spends 60 seconds on setup and 30 × 10 = 300 seconds on inspection, exactly 360 seconds. There is no explicit allowance for moving between tables or collecting the figures, although the scans include ticks. | Specify that children place checked figures and drawings in their own trays immediately. Budget nine seconds per pose including ticks, leaving 30 seconds for the four moves and final collection. |
| d005.md:45,104; items.csv:19 | SOFT | content | The generated eighth paper prompt reads “Circle the animal?s group.” The damaged punctuation is present in the CSV and the generated text. The picture note and section plan supply a clearer prompt. | Change `s01-E3a` to “Circle where the animal goes.” Advance the item and day versions. The resulting 59 + 1 = 60 student words meet the cap. |
| d005.md:23,55–57 | SOFT | handoff | The directions leave names blank and collect closed folders without specifying how the teacher associates each child's two paper faces with the private speaking record and individual retry route. | Give each folder a private roster number or matching symbol before class. Use that same identifier on both faces and the teacher record. Keep fictional labels blank. |
| d006.md:56–68 | FIRM | engine | The six-minute individual part contains a paired exercise. R2 costs 15 + 35 + 5 + 35 + 30 = 120 seconds. Even treating the child's own oral response as individual work, 35 seconds of partner listening and five seconds of switching reduce the maximum independent time to 320 seconds. The second child hears a possible answer before sketching. | Give two minutes each to independent R1, R2 and R3 responses. For R2, have children plan and sketch both components privately. In the Exit ticket, hear the two independent explanations after the sketches are committed, 35 + 5 + 35 = 75 seconds. Use the remaining 105 seconds for collection, kit return and prepared feedback cues. |
| d006.md:61,86; cart.md:7; items.csv:31 | FIRM | content | The classroom teacher reads the cart piece about counting returns. The generated home question uses `s01-P2`, which describes finding the tablet first. The latter contains no teacher counting. The same retry therefore has different facts, available explanations and evidence conditions across rooms. | Use `[[s01-P2]]` for the classroom prompt as well as the home prompt. Make the cart note reproduce the same first-finder case. Keep the sketch and the separate action and benefit criteria. Remove the count from the downstream follow-up. |
| d006.md:76–86,114–124 | SOFT | other | The home view supplies the cart question and key, but the fresh picture directions depend on classroom headings. The generated home question list omits the R1 and R3 rows, and the student read-aloud list by itself does not describe the maker's and singer's needs or define the two posting destinations. | Name the classroom teacher page and the two picture masters explicitly in Swap. Direct the adult to read the two user requests, tool and job labels, posting headings and four picture descriptions from the fresh-evidence part before asking the corresponding missed prompts. |
| d002.md:111–113; d005.md:89–91; d006.md:104–106 | SOFT | other | The three Credit sections omit the course's prescribed standards attribution. The day generator's ordinary `ours` credit does not supply it. | Add the credit line specified in `frame.md:40–41` to each applicable Credit section. Preserve day 2's separate instructional-source credit and the original-work declarations. |

Counts: 3 FIRM, 5 SOFT

| Day | FIRM | SOFT | Verdict |
|---|---:|---:|---|
| 2 | 1 | 2 | FAIL |
| 5 | 0 | 3 | PASS |
| 6 | 2 | 2 | FAIL |

The shared credit finding is counted once overall and once against each affected day.

**Data fixes for the lead**

- `items.csv:19`, `s01-E3a`, set `stem` to `Circle where the animal goes.` and `version` to `3`.
- `sources.csv:20`, `U1P15`, replace the unfinished-count instruction with the first-finder note specified in the section report.
- Keep `s01-P2`, its current answer and wrong-answer distinctions. Keep the five-minute day 2 repair and six-minute day 6 individual-work allocations. The teacher directions need the timing changes.

**For the layer above**

- Correct the section's day 2 repair branch, day 6 individual-work allocation and R2 case as specified in the section report.
- Refresh the stale day 5 unit day-list row from `days.csv:6`. The current assessment page correctly follows unit field 5 and the current CSV.

**Checked / not checked**

- **Day 2.** The parts total 3 + 4 + 4 + 8 + 5 + 6 = 30 minutes. Retrieval requires every child to point. Together uses an allowed signal, checks hands and replays missed cues. Four partner rounds cost 4 × (15 + 45) = 240 seconds, followed by 2 × 30 = 60 seconds. The exit accepts waiting or asking without requiring an explanation. Day 3 receives the early-grab evidence.
- **Day 5.** The parts total 3 + 15 + 11 + 1 = 30 minutes. Check-day exceptions apply. Four tables cost 4 × (6 × 45 + 30) = 1,200 seconds, exactly minutes 9 to 29. The last nine paper minutes overlap the visits as planned. The fifth table remains part of the original sitting. Between-session marking allows 30 × 20 = 600 seconds. The one-adult schedule is arithmetically consistent, although its classroom pace is untested.
- **Day 6.** The parts total 3 + 7 + 5 + 5 + 1 + 6 + 3 = 30 minutes. The final table costs 6 × 45 + 30 = 300 seconds and leaves 120 seconds for unfinished turns. Retrieval uses visible fingers and a silent scan before feedback. The privacy scan costs 30 × 2 = 60 seconds, leaving 60 seconds in R3 for spoken descriptions, marks and positioning. Day 7 provides 30 + 2 × 45 = 120 seconds for the rule follow-up, with drawings for additional children and unheard reasons left open.
- Checked the relevant teacher and student text, generated question wording in memory, picture choices, conditional tool scoring, private-information categories, disclosure wording against `health/APPROACH.md:80–83`, paper alternatives and the absence of requests for real personal information.
- Checked the home totals of 22, 25 and 20 minutes against the course defaults. No classroom trial, rendered-page review or complete independent key read was performed.
- Both required day-shape reports completed without findings on these days. The normal lesson check encountered the sandbox temporary-directory failure. The nonprinting checks returned zero failures for these three days. Day 5's missing-group NOTE is informational because the groups occur in the separate Respond lesson. The frame check returned zero failures.
- Outside instructional and safety checks use the linked sources in the section report. Timing judgments use the supplied allocations and arithmetic. The plan's anticipated errors are marked from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-kindergarten:2": {"courses/computer-science-kindergarten/u01-1/d002.md": "3f038ddebc3fb1ae"}, "day:computer-science-kindergarten:5": {"courses/computer-science-kindergarten/u01-1/d005.md": "977a9c360f5465e6"}, "day:computer-science-kindergarten:6": {"courses/computer-science-kindergarten/u01-1/d006.md": "6e2781e291de7517"}} -->
