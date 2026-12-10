STATUS: PASS
Line: unit social-and-emotional-learning-grades-k-to-2 13

Read docs/courses/social-and-emotional-learning-grades-k-to-2/s13.md (Unit 13, Rules here and there, days 129 to 136) in full with its plan_facts output. Read it against the frame (Models carried, unit 13 row, Inside the band seams, handoffs, Evidence, Leave-out, Course-level checks), the scope-and-sequence (unit 13 section, How the band is laid out, grade 2 mid-year check, codes not sampled), days.csv rows 129 to 136 (plus 148, 155, 164, 185 to 191 for the plan's "comes back" claims), the six g2 rows in data/progressions/sel.csv with their g1 `assumes` and g3 `hands_on` rows, the SEL APPROACH, lens, STANDARD sections 3, 5 and 7, UNIT-PLAN fields and rules, and the CASEL codes in casel-5.txt. Verdict as found: no FIRM. The day list matches days.csv, header counts and school days are right, retrieval rows and days match days.csv `retrieves` and notes, the end test fits its minutes, the safety and sensitivity controls match the frame, and every APPROACH field is present. Seven SOFTs, all about item and exit sharpness or timing.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:73 | SOFT | item giveaway | Item 4's stem says "Washing it now means missing the first turn at a game," then asks what telling might cost the friend, so the stem gives the cost (the owner-year step of SA4). | Replace that sentence with "A game starts in one minute." and keep the look-for and samples. |
| s13.md:70 | SOFT | elimination | Item 1 matches three signs to three places one to one, so the last match falls out by elimination. The follow-up question also names "the dog run" aloud. | Add a fourth sign picture that is not used ("two places, one category"), or ask for two of the three. Say "At the gate sign" in place of "At the dog run". |
| s13.md:72 | SOFT | stem near-giveaway | Item 3's first group is described as children who "in turn reach the front of the line and get the ring". That nearly states the rule the child must infer. | Describe the action only: "Each child who throws hands the ring to the child standing behind." |
| s13.md:82 | SOFT | exit not a new case | Day 130's exit (greet a newcomer quietly) is the same first-day case the pairs just practiced. Its wording also gives the fitting response ("quietly"). | Use a different situation for the exit, such as a classmate back after a week away, and drop "quietly". |
| s13.md:63 | SOFT | tight timing | T1 allows about a minute per trio for three exchanges. Day 134 is 7 min for 6 trios = 70 s per trio. Day 135 is 5 min for 4 trios = 75 s. Each exchange gets about 20 s (position 2 s, question 2 s, answer 4 s, "I hear ... I think ... because" 8 s), and moving the next trio in takes about 10 s. It fits, but only just. | Say that a trio not finished in its minute carries over to day 136's opening, or count it as two exchanges seen. |
| s13.md:59 and :68 | SOFT | clarity | The day 134 SO6 trial sits in the end-of-unit table with look-fors and samples. The text calls it "rehearsal for item 3", and field 7 never says whether it is marked. | Mark the row "(observed, not scored; item 3 scores SO6)" or drop it from the table. |
| s13.md:54 | SOFT | wording | "When a child missed the original talk turn card, teach ... in the first ten minutes on day 129" adds a bridge the frame does not place (its talk turn card bridges are days 39 and 65). For one child it reads as a whole-class change. | Reword it as a one-child catch-up: "teach that child the wait-and-take-a-turn form during the day 129 rehearsal." |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none
For the layers below: Section plans 13.1 and 13.2 should carry the SA4 item 4 and item 3 stem rewordings if the lead takes them. Day 155 (unit 15) does not name the talk turn card in days.csv, though the s15 plan uses it on 153 to 155. The s13 "comes back" claim is supported by s15, not by the day row.

Checked:
- Day list against days.csv rows 129 to 136, word for word (unitplan.py also checks it). Header: 8 sessions by kind, school days 323 to 340 = grade 2 days 3 to 20, weeks 1 to 4.
- Codes and skills per day. Assess days are observe 134, end 135 and respond 136. The day 134 card stands for SO5, as the scope says.
- Field 4 is retrieval only. The rows and days match `retrieves`, with openings as the days.csv notes say. At least half the items serve 13.1 (3 of 6). The leave-out `Given:` path follows STANDARD 5.6.
- Progression rows: the g1 cases in the retrieval prompts and the g2 steps (cost, chance, disagree frame used beside the talk turn card, STANDARD section 7). The g3 handoffs match the frame's handed-on table.
- Skill arc: steps are named and modeled on day 129 or 132 and practiced in pairs on 130 or 133. The models are withdrawn before the first solo turn on day 131, day 133 or day 134.
- Items: one code each, invented new cases, look-fors and two samples each, error letters filed. Nothing is scored on a first-teaching day. P1 gets written feedback and a revision before it is scored (UNIT-PLAN field 5).
- Time: day 134 is 4+3+10+3 = 20. Day 135 is 4+5+8+3 = 20, with page items 1.5+2+2.5+2 = 8. Day 136 is 4+12+4 = 20. Short path sessions are 4+2+11+2+1 = 20 and 4+8+5+3 = 20. Marking takes 25 min for 30 pages and cards.
- Safety and sensitivity: invented cases only. SO6 is limited to play, with no past or current dispute. SA4 is checked on the invented case only. Children play no one who excludes or is excluded. Disclosure follows the reporting route, the counselor and the home route. No clinical words. Family and culture are not asked about.
- APPROACH fields: skill names and cues, carried items and withdrawal days, builds on (strong or weak), leads to, comes back, the ELA link, the field 6 letters with sources, field 7 groups (at most four) and self-check, field 8 paper tools, fidelity sheet and the $10 cost, the field 9 note in EN and ES with the leave-out ids, and field 10 sources with the logic-model line and no claim of effect.
- `unitplan.py check`: PASS on s13.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:13": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s13.md": "7ffc7874ea50950d"}} -->
