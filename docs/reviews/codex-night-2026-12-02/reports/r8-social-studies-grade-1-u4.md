STATUS: EXPOSED
Run: social-studies-grade-1-u04-20261201-2
Course: social-studies-grade-1  Unit: 4

## Opened before reveal

1. Ran the requested pack command. It reported 24 items, zero pages shown and zero pages held back.
2. Read `_scratch/keyread/social-studies-grade-1-u04-20261201-2/packet.md`.
3. Ran `keyread.py view` on `courses/social-studies-grade-1/u04-1/cards-exits-32-34.md --for s04-X32,s04-X33`.
4. Ran `keyread.py view` on `courses/social-studies-grade-1/u04-2/cards-exits-35-37.md --for s04-X36,s04-X37`.
5. Ran `keyread.py view` on `courses/social-studies-grade-1/u04-3/cards-exits-38-41.md --for s04-X39,s04-X41`.
6. Ran `keyread.py view` on `courses/social-studies-grade-1/u04-3/packet-day40.md --for s04-E1,s04-E2,s04-E2b,s04-E4,s04-E5,s04-E6,s04-E7,s04-E8,s04-E9,s04-E10,s04-E12,s04-E13,s04-E14,s04-E15,s04-E16,s04-E16b,s04-E17,s04-E18`.
7. Read the run's `answers.csv` to see its columns. Read its IDs, filled all 24 answer and method pairs, then read the file back to verify every pair. Only then ran reveal.

Each view used `python -X utf8 scripts/keyread.py view social-studies-grade-1-u04-20261201-2` followed by the page and arguments above.

## Exposure before reveal

Course page paths below are relative to `courses/social-studies-grade-1/`. Line numbers refer to the source files. In the findings, `items.csv` means `data/plans/social-studies-grade-1/items.csv`.

| Exposed items | File and line shown by view | What the reader saw |
|---|---|---|
| s04-X32, s04-X33 | `u04-1/cards-exits-32-34.md:10` | Directions about which six children to hear, printing, keeping the cards closed and avoiding previously used cases. |
| s04-X36, s04-X37 | `u04-2/cards-exits-35-37.md:10` | Directions about which children to hear, printing and when to open the cards. |
| s04-X39, s04-X41 | `u04-3/cards-exits-38-41.md:10` | The same teacher-only administration and printing directions. |
| s04-E1, s04-E2, s04-E2b, s04-E4, s04-E5, s04-E6, s04-E7, s04-E8, s04-E9, s04-E10, s04-E12, s04-E13, s04-E14, s04-E15, s04-E16, s04-E16b, s04-E17, s04-E18 | `u04-3/packet-day40.md:10`, lines 30 and 37 | Administration order, accepted response modes and the teacher's scoring scale. Line 10 also explicitly gave E1's two tally totals, seven and four, before I counted the marks described on line 14. |

## Item results

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s04-X32 | Talk first. If still apart, vote so everyone is heard and each vote counts equally. | Talk, then vote equally if needed. Give one fairness reason. | FAIL | The picture shows a disagreement. The mark asks what the group does, although no decision has happened. Only six children hear the follow-up about fairness. See 1. |
| s04-X33 | Choosing the chair. Two votes give friends more say. | The vote for chair is the election. Everyone gets one equal vote. | PASS | Both the office choice and the problem with extra votes are identifiable. |
| s04-X36 | Many people pay taxes together. The town makes the pool rules. | Shared taxes. Running the pool, making its rules or paying its workers. | FAIL | The item stem names all three credited jobs before asking for one. The home question also permits jobs outside the pool. See 2. |
| s04-X37 | Voters choose again. I would ask whether the mayor listened when people needed help. | Another election and one thing voters might consider about the mayor's work. | FAIL | The child's page prints the marked answer. The home follow-up elicits who decides while the key scores a fact about the work. See 3. |
| s04-X39 | One private ballot each. Talking left different choices for one job. | One equal private ballot each. They still disagreed after talking. | FAIL | The correct picture duplicates the rule picture. The teacher then says the credited reason aloud immediately before asking why. See 4. |
| s04-X41 | Tell the counters to check. Yes, because the leader gave everyone a turn. | Tell the counters. Either choice earns credit with a reason that fits the club. | FAIL | The question supplies a ready-made positive judgment. The lesson look-for can exclude the key's valid reason for choosing someone new. See 5. |
| s04-E1 | Nell. Five and two make seven, which is more than four. | Nell has more votes. Counting, grouping and pairing marks all work. | FAIL | The classroom opening discloses whose term followed this vote before children compare the tallies. See 6. |
| s04-E2 | The first group, choosing its captain. | The nature-display group choosing its captain. | FAIL | The spoken follow-up names the correct group, and the class script places it in the same item before collection. See 7. |
| s04-E2b | They vote for a person to do the captain's job. | An election chooses a person for a job. | PASS | The explanation identifies what makes the vote an election. Its wording compromises E2, which is scored separately. |
| s04-E4 | People can choose freely because others cannot see their votes and pressure them. | Explain one benefit of privacy, such as choosing freely. | PASS | The rule supplies the procedure. The child supplies its benefit. |
| s04-E5 | Both belong. Being captain should give you no extra say. | Both belong or the job gives no extra vote. The sample also accepts the same-rule explanation. | FAIL | The read-aloud gives both halves of the sample explanation: everyone votes once and each vote counts equally. See 8. |
| s04-E6 | I can kindly disagree, accept the count and help with the display. | Any one respectful action, including accepting, congratulating or asking for a check. | PASS | The scoring steps accept several reasonable actions and do not require all of them. |
| s04-E7 | Tell the counters, leave out the extra vote and check the count. | Any fair correction restoring one counted vote per member, including a fresh vote. | FAIL | The spoken question works. The assigned paper response asks children to circle an action and supplies no actions to circle. See 9. |
| s04-E8 | A mayor helps run a city. A governor helps run a state. | Two elected offices and an accurate duty for each. Other accurate pairs count. | FAIL | The key asks children to produce two offices and duties. The classroom task asks them to match supplied pictures, and the student source gives no matching choices. See 10. |
| s04-E9 | A captain leads one team. A government makes rules and does work for a whole community. | Distinguish leading one group from governing a community. | PASS | The distinction about whom each serves satisfies both scoring steps. |
| s04-E10 | The council made a rule for taking turns on the bridge. | Any one of four town jobs on the card. | FAIL | Every sentence the child hears about the town names an accepted answer. The child can repeat any one sentence. See 11. |
| s04-E12 | Town workers empty the trash bins. | Trash collection or helping cars cross. | FAIL | The read-aloud explicitly says what the town workers do, twice, using the same subject as the question. See 11. |
| s04-E13 | People in town pay taxes together for the bridge and the workers. | Many people pay together through taxes. | FAIL | The jar says “Town taxes,” which answers the question as asked. A child who says “taxes” can miss the required many-people step. See 12. |
| s04-E14 | Someone who belongs to a town or country as a member. | A member of a town, city or nation under its rules, in the child's words. | FAIL | A child can correctly describe membership without mentioning rules. The scoring step requires both. See 13. |
| s04-E15 | No. Children our age can belong and still be too young to vote. | No, with one valid reason such as a first grader's age. | PASS | One counterexample answers the question, and the key accepts it. |
| s04-E16 | There is another election. Voters can pick the same mayor or someone else. | The town holds another election or votes again. | FAIL | The first sentence names the method the child is asked to supply. The classroom order also lets children hear “The next election is now” before responding. See 6 and 14. |
| s04-E16b | The town's voters. | The voters. | PASS | With E16's town as the referent, identifying the people who decide is sufficient. |
| s04-E17 | Vote for Nell again because she asked for everyone's ideas. | Either choice with a true, supporting detail from the record. | FAIL | The student page asks for a reason “for Nell.” The key allows either choice, including a relevant detail about the closed room. See 15. |
| s04-E18 | I would vote for Nell again. She asked for everyone's ideas. That is why I want Nell as captain. | Choice, true supporting detail and a closing. Repeating the choice can close the piece. | FAIL | A child can follow the printed instruction to draw a reason and omit the separately scored closing. See 15. |

## Blocking faults

1. **s04-X32.** At `u04-1/cards-exits-32-34.md:16`, replace “Circle how the group decides” with **“Circle the way you think the group should decide.”** Use the same mark instruction in `u04-1/d032.md:39` and `items.csv:71`. Keep the three choices and the spoken why. This makes the decision the child's to make.

2. **s04-X36.** At `items.csv:77`, replace the sentence before “Mark” with **“This made-up town has a pool. Look at the sign and the worker in the picture.”** The rule sign and the brush on `u04-2/cards-exits-35-37.md:20` give evidence for the child to interpret. At `u04-2/d036.md:55`, replace the home question with **“Tell one thing the town does for this pool.”**

3. **s04-X37.** At `u04-2/d037.md:81`, replace the student heading “Voters choose again” with **“The mayor's term.”** At line 67 replace the filled frame with **“When the mayor's time is up, I think ___.”** At line 43, before handing out the exit card, add **“Have children turn over their term drawings. Cover the completed term strip.”** At line 59 replace the home question and expected response with **“Ask, ‘What is one thing about the mayor's work that could help people choose?’ Accept one thing voters could check, such as whether the mayor listened to people.”**

4. **s04-X39.** At `u04-3/cards-exits-38-41.md:20`, replace the three choice-card descriptions with **“Show a member asking to see another member's marked ballot. Give three picture choices. Let the member look. Give that member another ballot. Let the voter keep the mark hidden.”** At line 22 use **“Circle what the counters should do. Why was a vote fair for choosing this leader?”** At `u04-3/d039.md:43` replace the read-aloud through the spoken question with **“Say, ‘Only one person can lead. The hikers talk. Then five point to Dara's name and four point to Eli's. Look at the rule card. Someone asks to see another hiker's marked ballot. Circle what the counters should do.’ Ask, ‘Why was a vote fair for choosing this leader?’”** Use the same case and questions for the home exit at lines 58 and 59 and the stem at `items.csv:82`. Replace the marked-answer step with **“Keeps the ballot private.”** For the spoken step use **“Connects the different choices for one job to giving each member an equal say.”** The tally now supplies the evidence of disagreement.

5. **s04-X41.** At `u04-3/cards-exits-38-41.md:28`, `u04-3/d041.md:35` and line 51, and `items.csv:83`, use **“The leader handed the book to each member to read one page. The leader's time is up. Would you pick this leader again or choose someone else? Why would your choice help the club?”** At both lesson look-fors, use **“For the count, accept asking the counters to check. For the leader, accept either choice with a reason that fits the club, including giving someone else a turn to lead.”** This removes the fairness verdict and gives the teacher both creditable paths.

6. **s04-E1 and s04-E16.** `u04-3/packet-day40.md:10` delays Nell's record. `u04-3/d040.md:23` instead directs the teacher to read it with the other cases at the start. The record at `u04-3/packet-day40.md:22` identifies the officeholder and announces the next election. Replace the reading-order directions at `u04-3/d040.md:23` with **“Show the two group pictures and the tally. Children finish and hand in their winner and election choices before they see another card. Read the rule card at item 2 and the town card at item 3. At item 4, ask the mayor questions before anyone sees or hears Nell's record. Then read Nell's record for the final choice and drawing. Reread each card on request once it has been introduced.”** At lines 77 and 79, use **“Look at the class tally. Circle one name.   Nell   /   Lio.”** The child can now record a choice on paper while using the displayed marks.

7. **s04-E2.** At `items.csv:86`, the E2b question “Why is the captain vote an election?” identifies E2's correct choice. At `u04-3/d040.md:27`, both prompts occur before the paper goes in. Replace the E2b spoken question with **“What makes the vote you picked an election?”** Replace the line 27 administration directions with **“Show both groups and the tally. Everyone marks the winner and the group that held an election. Collect the marks. Then ask group 1 how they knew who won and what makes the vote they picked an election.”** At lines 81 and 83 use **“Which group held an election? Circle one.   The group choosing a captain   /   The group choosing art for the wall.”**

8. **s04-E5.** Compare the rule read aloud at `u04-3/packet-day40.md:18` with the answer sample at `items.csv:89`. The rule can stay available for all the children. Replace the E5 spoken question with **“The captain says, ‘Give my pick two marks because I lead the group.’ A new member gets one mark. Is that fair? Why?”** Replace the sample with **“No. Being the leader should not make your pick count more than mine.”** For scoring use **“Explains that the captain's job gives the captain no extra say, or that both members deserve the same say.”**

9. **s04-E7.** At `u04-3/d040.md:91` and line 93, the student sees “Circle what to do” and a sketch space. `u04-3/packet-day40.md:31` names ballot equipment and specifies no corrective actions to mark. Replace the paper prompt with **“One member puts in two votes. Draw or tell one way the group can fix the count.”** Use that wording for the extra-vote direction at `u04-3/d040.md:31` and `u04-3/packet-day40.md:31`. A child can show telling a counter, setting aside an identifiable extra ballot, or voting again.

10. **s04-E8.** `items.csv:92` scores naming two elected offices and a duty for each. `u04-3/d040.md:35`, lines 95 and 97, and `u04-3/packet-day40.md:32` call for matching instead. Replace the office task at all three locations with **“Think of two government leaders people vote for. For each one, draw or tell the name of the job and one thing that leader does. First leader: ___. This leader ___. Second leader: ___. This leader ___.”** Keep the town-card part of the packet instruction. Use the same spoken prompt at `items.csv:92`. It leaves the choice of offices open.

11. **s04-E10 and s04-E12.** At `u04-3/packet-day40.md:26`, “The town council made a rule that cars must take turns crossing” answers E10. The two sentences beginning “Town workers” and “On trash day” give both E12 examples verbatim. Replace the four read-aloud sentences with **“This bridge is narrow. A sign from the town council says, ‘One side at a time.’ A town worker raises a hand. Cars on one side wait while the others cross. On Monday the bins outside the homes are full. A town truck comes by. When it leaves, the bins are empty.”** At `items.csv:94`, use **“Look at the bridge sign and the waiting cars. What is one job the town does here?”** At `items.csv:96`, use **“Pick the bridge picture or the bin picture. What work does a town worker do to help people there?”** For E10, use the key **“The town makes a rule about crossing or helps cars take turns. Accept either job.”** Both pictures still support a short answer grounded in evidence.

12. **s04-E13.** At `u04-3/packet-day40.md:26`, replace the jar label “Town taxes” with **“Town money.”** Keep the homes, coins and both outgoing arrows. At `items.csv:97`, replace the spoken question with **“Follow the coins. Who puts money together? Show or tell one thing the town pays for with it.”** Replace the scoring steps with **“Shows or says that people from many homes pay together and identifies the bridge or a worker's pay. Accept tracing both parts of the picture. The word ‘taxes’ is welcome.”** Use the example answer **“People from lots of homes pay together. The town uses some of the money to pay the workers.”**

13. **s04-E14.** At `items.csv:98`, replace the membership scoring step with **“Accept ‘a member of a town, city or country,’ ‘someone the country counts as one of its people,’ or the same idea in the child's words. A child may give an example. Mentioning voting or rules is optional.”** The blind answer identifies membership. The current step adds “under its rules” as a condition for credit.

14. **s04-E16.** At `items.csv:100`, replace the spoken stem with **“The people of this town chose Jo to be mayor for two years. Those two years are almost over. Jo would like to stay. How does the town choose who serves next?”** A child must supply the election. Use the ordering in fault 6 so Nell's card cannot supply it first.

15. **s04-E17 and s04-E18.** At `u04-3/d040.md:99`, replace “Draw why for Nell” with **“Circle your choice.   Vote for Nell again   /   Vote for someone else. Draw, write or tell one thing from the record that helped you choose. Finish by saying your choice again or telling why that detail matters.”** At line 39, replace the paper and group-order directions with **“Ask group 4 the citizen and mayor questions before showing Nell's record. Then read the record to everyone. Each child chooses, gives one reason from the record and adds a last thought.”** Replace the line 39 direction about a deed with **“Accept either choice with a true detail that supports it. The room closure can help explain why the late display did not change a child's choice.”** At lines 51 and 52 use the same final prompt as on the student page after reading Nell's record. Both choices require a new election, and both permit a complete response.

## Small faults

- At `u04-1/cards-exits-32-34.md:20` and `items.csv:72`, introduce “chair” as **“chair, the person who leads the club.”** It is easy to hear “chair” as a piece of furniture.
- At `u04-3/packet-day40.md:14` and `items.csv:85` and line 86, **“two kinds of wall art”** can stand in for “a mosaic and a mural.” Knowing the art terms is incidental to recognizing an election.

## Refused by keyread

None. All four requested views opened.

## Held back

None. The held-back list in reveal.md was empty.

## Not checked

The review covers the 24 requested items. I checked the written prompts, keys, scoring steps and relevant day directions. The pictures were available as descriptions. I did not inspect rendered handouts or observe which directions a teacher actually read in class.
