STATUS: PASS
RIPPLE: yes (section 2.6: the Thistle Town model, Q2 and Q7 wording and keys, and the day 44 Cedarbank exit; section 2.3: day 33's school-rule half. The pieces checked (packet-day47.md, key-day47.md, d044.md, cards-exits-44-46.md, d033.md, blank-rule-frame.md) already carry the change, and both sections need a look)

Small-change read of docs/courses/social-studies-grade-3/s02.md. The parent scope-and-sequence diff touches only the unit 4 and unit 7 blocks, so nothing above unit 2 moved. The Town model is now Thistle Town and prints no state or national leader. So Q2's level match (mayor town, governor state, President country) is answered from what was taught (day 28), and the branch labels come from the card. Q7's US Constitution origin is answered from day 43's teaching (u02-5.md: delegates, 1787, ratified), and the State card no longer prints it. Against the day 47 goal ("what each does = Q2, Q7; one power of a leader at each level = Q2d"), neither item tests less. Day 33's goal map and generated row now cover the school rule and the town law. Day 44's exit gathers a detail and its record. D1.4 is judged from the day 44 record revised on day 46 (field 5 D1.4 row). unitplan.py check passes; gate shows no new failing line.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/s02.md:156 | SOFT | The day 44 exit is now the "Cedarbank Card", while the generated day 44 row (line 299, from days.csv) still says "exit uses the new Question Link Card". | Fix the name at days.csv (scope layer), see below. |
| docs/courses/social-studies-grade-3/s02.md:174 | SOFT | Day 33's exit checks only the town record. The school-rule half is taught but not checked (days.csv shows "Trace one school rule = none"). | Optional: let the exit's second ask name the hall rule's problem. |

For the layer above
- data/plans/social-studies-grade-3/days.csv:45 (day 44 note): "Question Link Card" should become the Cedarbank Card. Its codes still list D1.4.3-5, which is now judged from the record, not the exit; that is fine as it stands.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-3:2": {"docs/courses/social-studies-grade-3/s02.md": "db51169db1a966f8"}} -->
