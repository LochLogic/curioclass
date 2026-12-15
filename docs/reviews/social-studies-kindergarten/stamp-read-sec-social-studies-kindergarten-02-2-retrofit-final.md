STATUS: PASS
Line: section social-studies-kindergarten 2.2

Read in full: docs/courses/social-studies-kindergarten/u02-2.md and its pieces (opener, cards-class-problem-spots, cards-count-plan-step, cards-cushions-problem, pictures-cushion-puppets, pictures-paper-box-puppets), against s02.md (fields 2 and 5, the day 14 procedure), days.csv rows 13 and 14, the items and wrongs rows used (s02-P13-1 to P13-3, K13-1, X13, P14-1 to P14-3, X14), materials.csv, DEFAULTS.md, ENGINES.md and `dayshape.py shape`. Both days run the default `sources` engine in role order. Together carries `Show: mark the page` with a scan-and-retry move, On your own is a 5-min drawing with a small group from the last exit, and the exits are marked by every child. Goals, the vote procedure, the tie rule, dissent without names, and safety and access never voted on all agree with the unit plan.

As found, four faults:
- The 2.2 opener told the teacher to count hands when everyone accepts the change. The unit plan and the section plan say every child still directs a block "even when confirming agreement".
- The day 13 Partners part could not run in its minutes.
- The day 13 Exit could not run in its minutes.
- The day 14 exit said "points", but the plan's own E14 and the item say "circle", and a point cannot be scanned while the teacher writes six children's words.

All four were fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-kindergarten/u02-2/opener.md:16 | FIRM | content (contradicts the layer above) | "if every child accepts it, say so and count hands; if any child still wants the other, each child directs one identical block". This contradicts s02.md:27 and u02-2.md:7: "Even when confirming agreement, each child directs one identical block into a choice tower." | Fixed: "...ask what change both could accept before any vote; then each child directs one identical block into a choice tower, even when every child accepts the change; compare, count, record." |
| docs/courses/social-studies-kindergarten/u02-2.md:55 | FIRM | timing | Day 13 Partners, 4 min: partner compare 60 s + blocks into cups 30 s + gather and count 30 blocks aloud 75 s + tie 20 s + elicit, draw and read two proposal cards 90 s = 275 s > 240. | Fixed: "Read aloud two safe, accessible ideas for the chosen problem from children's pages as the two proposals; draw the proposal cards after class." That is about 215 s. Field 6's after-class line now says "draw the two proposal cards". The s02 wording "Day 13 ends with two proposal cards drawn from children's ideas" still holds. |
| docs/courses/social-studies-kindergarten/u02-2.md:56 | FIRM | one-adult, timing | Day 13 exit, 4 min: tell six pages 60 s + reveal 20 s + tokens 10 s + scan 30 tokens 75 s + six private reasons x 20 s = 120 s, so 285 s > 240. | Fixed: "Hear three of the six now and three in day 14's routines". That is 225 s. d014 Before class now names the three. |
| docs/courses/social-studies-kindergarten/u02-2.md:68 | FIRM | one-adult, other | The day 14 exit said "points to the count", which contradicts field 3's E14 and s02-X14 ("Mark: circle"). A point cannot be scanned while she writes six children's words (6 x 25 s = 150 s). | Fixed: "Each child circles the count on the fresh E14 cards". |
| docs/courses/social-studies-kindergarten/u02-2.md:53 | SOFT | engine | The Together reteach fires "if anyone blames a child", but the hooks card has no person (cards-class-problem-spots.md:12). There is a scan, but its trigger cannot occur. | Suggest: "If fewer than most mark the pile, trace the pile and the crowded walkway and check again." |
| docs/courses/social-studies-kindergarten/u02-2.md:55 | SOFT | engine | "Partners: pool ideas" is mostly a whole-class block vote. Partner work is about 1 of the 4 min. | Optional: rename it "Partners: compare, then pool ideas", or move the vote to the Exit lead-in. |
| docs/courses/social-studies-kindergarten/u02-2.md:66 | SOFT | timing | Day 14 Together, 15 min, is tight. P14-2 tokens 2 x 65 s = 130 s + preferences 60 s + agreement attempt (s02 allows 3 min) + vote 5 min + first step 5 min + record 60 s = 17.2 min. It fits only if the vote takes about 2.5 min with no tie. The page already says "If discussion runs long, vote on a reversible trial". | Optional: "Allow three minutes to vote (five on a tie)". |
| data/plans/social-studies-kindergarten/items.csv s02-P13-2 | SOFT | key | The sample wrong answer "The problem is the child at the edge" names a child, but the hooks card shows no person. | See Data fixes. |

Counts: 4 FIRM, 4 SOFT.
Items whose printed task or key changed: none (the s02-X14 day text now matches its stem "circle").
Data fixes for the lead: in items.csv, s02-P13-2 `samples`, change the second sample "The problem is the child at the edge." to "The problem is whoever left the coats there." Make the same change in the wrongs.csv s02-P13-2 row, `shown` column; its note stays "a person blamed; no register letter". The hooks card has no person to point to.
For the layer above: none.
For the layers below: d013 Partners and Exit timing and d014 exit "points" (all fixed; see days-social-studies-kindergarten-02-2.md).
Checked / not checked:
- Checked: every field; the Day 13 and Day 14 blocks against d013 and d014 (minutes, parts, `Show:`, moves, small groups); the keys of X13 (cushions card), X14 (card 1, the count) and K13-1 (right); the tie rule, dissent, safety and access never voted on, no cause picked by the course, the K.CC.B.5 bridge (heights, then counting with the teacher).
- Not checked: the art (not made yet); unit 5's holiday lesson placement, beyond the plan's line.
The read found 4 FIRM. Fixed and re-checked:
1. opener.md:16: every child votes with a block, even when confirming agreement.
2. u02-2.md:55 and d013:47: the two proposals are read from children's pages and drawn after class.
3. u02-2.md:56 and d013:51: three of the six are heard at the exit and three in day 14's routines (d014:17).
4. u02-2.md:68 and d014:47: "circles" replaces "points".
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 11 to 14; lesson.py check: 0 failures on every u02-1 and u02-2 file; unitplan.py check PASS on u02-1 and u02-2)

<!-- read-hashes {"section:social-studies-kindergarten:2.2": {"courses/social-studies-kindergarten/u02-2/cards-class-problem-spots.md": "f2deece8907570bd", "courses/social-studies-kindergarten/u02-2/cards-count-plan-step.md": "ef045a7897c69ce7", "courses/social-studies-kindergarten/u02-2/cards-cushions-problem.md": "e2362ccda147058e", "courses/social-studies-kindergarten/u02-2/opener.md": "ffcd83daaf55d444", "courses/social-studies-kindergarten/u02-2/pictures-cushion-puppets.md": "c95bbeab80d3eef8", "courses/social-studies-kindergarten/u02-2/pictures-paper-box-puppets.md": "e376e21b11950cce", "docs/courses/social-studies-kindergarten/u02-2.md": "40a20c7a58c4acc3"}} -->
