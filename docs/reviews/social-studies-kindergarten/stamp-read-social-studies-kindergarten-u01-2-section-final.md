STATUS: PASS
Line: section social-studies-kindergarten 1.2 (trusted final read)

Read the section plan docs/courses/social-studies-kindergarten/u01-2.md in full and its seven pieces (opener, Sharing the Glue, day 3 matching cards, rule-maker cards, claim-frame and candidate-rule cards, exit cards days 3 to 5, exit key), against s01.md, the days.csv rows for days 3 to 5, items.csv and wrongs.csv rows s01-X3 to X5c and s01-E2 to E4, parts.csv, DEFAULTS.md, UNIT-PLAN.md and the ssk-rules-why progression row. As found the section matched the unit on goals, codes, owned items 2 to 4, the charter, the claim frame on day 5 and safety (no punishment, no child singled out, consequences fall on shared things). It had four FIRM faults: the day length (20 minutes stated, 30 in the rows); E4's mark ("circle the person who made the rule") against the unit and s01-X4 ("circle what the gate keeps children away from"); E5 labeled "I would just change it so I go first" as J, while wrongs.csv labels it x and gives J as "I would change the rule myself and not say"; and the day 4 reopen lacked the two-minute point back to the wonder wall that unit field 4 requires for item 1's bridge. The opener's 2/6/10/2 day also contradicted s01 field 5. Rule-maker facts (town decides a crosswalk, library staff the quiet sign, the park office a playground sign) are simplified but correct and marked from memory.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u01-2.md:5 | FIRM | minutes, self-contradiction | "Each day runs 20 minutes" while rows add to 3+8+14+5 = 30 | Now 20 to 30 minutes; rows are the 30-minute route; 20-minute route 2, 5, 9, 4 (s01 field 5) |
| u01-2.md:27 | FIRM | contradicts unit and data | E4 mark "circle the person who made the rule"; s01 field 5 and s01-X4: "circle what the gate keeps children away from" (the exit card and key already agree with the unit) | Mark text now copies the unit |
| u01-2.md:28 | FIRM | wrong error letter | "I would just change it so I go first" (J); wrongs.csv: that is x, J is "I would change the rule myself and not say" | Wrong example now "I would change the rule myself and not say" (J) |
| u01-2.md:65 | FIRM | contradicts unit | Day 4 reopen had no point back to the wonder wall (s01 field 4: "day 4 opens with a two-minute point back to the wonder wall") | Reopen now two minutes at the wonder wall tied to a day 3 rule, then one minute for the E3 repair if many missed it |
| courses/social-studies-kindergarten/u01-2/opener.md:16 | FIRM | contradicts unit | Day of 2/6/10/2 minutes; s01: 3/8/14/5 (2/5/9/4) | Minutes now copied from s01 field 5 |
| u01-2.md:107 | SOFT | house rule | "neighbourhood" | "neighborhood" (fixed) |
| u01-2.md:60,72,84 (added) | SOFT | checker | plan.py shape-note FAIL for days 3 to 5 | Added "Shared shape" notes from the s01 goal map |
| u01-2.md:79; cards-claim-frame.md:22 | SOFT | goal fit | Day 5 goal "the class proposes rules", but the teacher prints three candidates beforehand and children vote; the claim-frame card says counters on a card, the plan a closed cup | Let children name a fourth rule the teacher sketches live; pick one voting form |
| courses/social-studies-kindergarten/u01-2/cards-rules-day3.md:26 | SOFT | picture | "Two empty open hands ... each holding a small tick-mark" is self-contradictory | Drop "empty" |
| readaloud-sharing-the-glue.md:22 | SOFT | grammar | "Mimi holds the glue stick and gluing leaves" | "and glues leaves" |
| items.csv s01-X3, s01-X5b, s01-E4 | SOFT | one ask | plan.py one-ask FAIL (data, above) | For the layer above |

Counts: 5 FIRM, 6 SOFT.

Items whose printed task or key changed: none (the plan's E4 mark and E5 wrong example now copy items.csv s01-X4 and wrongs.csv s01-X5c; no piece's printed item or key changed)
For the layer above: items.csv s01-X3 ("What rule could help here, and why?"), s01-X5b (two questions) and s01-E4 (two questions) fail plan.py one-ask; split them. Unit field 4 asks day 4's reopen for a two-minute wonder wall point back and the E3 repair inside three minutes; consider allowing four minutes on day 4.
For the layers below: day 4 file: check that its reopen includes the wonder wall point back (plan now says so).

Checked:
- Days 3 to 5 goals, codes, notes (no scenario singling out a child; claim frame first met on day 5) against days.csv.
- E3 to E5 against s01 field 5, items.csv and wrongs.csv; exit cards and key (day 3 (a); day 4 the car in the lane; day 5 (b)); no exit reuses a teaching case.
- Sharing the Glue: invented and labeled, the consequence falls on the glue, safe/fair/learn answers pointed to pages.
- Rule-maker cards: maker against carrier, no printed words, no logos; reason keys.
- Candidate-rule cards against unit item 2 (scissors tub, door line); what-if picture shows a shared change.
- Item 2 bridge (day 3) and item 1 bridge (day 4); minutes on both routes for 30 children.
Not checked: day files.

The read found 5 FIRM. Fixed and re-checked:
1. u01-2.md line 5: day length 20 to 30 minutes with the 20-minute route.
2. u01-2.md line 27: E4 mark copies the unit.
3. u01-2.md line 28: E5's J example copies wrongs.csv.
4. u01-2.md line 65: day 4 reopen holds the wonder wall point back.
5. opener.md line 16: minutes copy s01 field 5.
Checks: unitplan.py PASS u01-2.md; plan.py shape-note lines for u01-2.md cleared (data one-ask lines remain, above); gate.py 0 failing, 0 new lines against baseline. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:1.2": {"courses/social-studies-kindergarten/u01-2/cards-claim-frame.md": "009f98988e11be3e", "courses/social-studies-kindergarten/u01-2/cards-exits-3-5.md": "daccfc5d7dc87465", "courses/social-studies-kindergarten/u01-2/cards-rule-makers.md": "bfbfd0e5bfec545e", "courses/social-studies-kindergarten/u01-2/cards-rules-day3.md": "a4e6630fec4fc4e0", "courses/social-studies-kindergarten/u01-2/key-exits-3-5.md": "386e0acb8fab4a37", "courses/social-studies-kindergarten/u01-2/opener.md": "36ad85abe8bc2a5f", "courses/social-studies-kindergarten/u01-2/readaloud-sharing-the-glue.md": "7b057afdcc49119a", "docs/courses/social-studies-kindergarten/u01-2.md": "988b2a72b0c5741e"}} -->
