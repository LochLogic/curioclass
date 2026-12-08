STATUS: PASS
Line: section social-studies-kindergarten 1.3 (trusted final read)

Read the section plan docs/courses/social-studies-kindergarten/u01-3.md in full and its nine pieces (opener, talk-rule pictures, idea and reply cards, two-view cards, teaching card, exit cards days 6 to 8 and 10, exit key, day 9 check cards with key, day 10 fresh-try cards), against s01.md, the days.csv rows for days 6 to 10, items.csv and wrongs.csv rows s01-X6 to X10 and s01-E1 to E8, parts.csv, DEFAULTS.md, UNIT-PLAN.md and the ssk-talk-together and ssk-i-think-because progression rows. The exits, errors, talk rules, perspective model and claim routine matched the unit, and the cards are invented, labeled and access-aware (listening is never shown as stillness or eye contact). As found the section contradicted s01 field 5 on the assessment days. Day 8 had no four-minute observation first part, the whole-class response row marks that the unit's day 9 20-minute route depends on (its rows were 4+7+14+5). Day 9 heard only School Doorway and moved Garden Path to day 10, but the unit hears both settings for item 3 on day 9. Day 10 ran 2/13/15 against the unit's 2/20/8. The opener gave 15 and 10 group minutes. The day 9 card piece kept the packet sealed "until day 9", and no day 8 response row existed. The plan also said each day runs 20 minutes while its rows add to 30.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u01-3.md:5 | FIRM | minutes, self-contradiction | "Each day runs 20 minutes" while every day's rows add to 30 | Now 20 to 30 minutes; rows are the 30-minute route, 20-minute route in brackets under each day |
| u01-3.md:84-89 | FIRM | contradicts unit | Day 8 lacked the observation's first part (s01 field 5: 4, 7, 10, 4, 5; 20-minute 2, 4, 6, 4, 4) | Partner practice now 10 minutes; added "4 min. Observation, first part" (whole-class response row on School Doorway, Garden Path, ball card; items 3, 4, 6) and the 20-minute route |
| u01-3.md:99 | FIRM | contradicts unit | Day 9 groups heard School Doorway only, "Garden Path is heard on day 10"; unit: both notices (items 3 and 4), claim and importance (7 and 1), pairs on items 6 and 8 | Group row now copies the unit's content; 20-minute route 1, 17, 2 added |
| u01-3.md:110-111 | FIRM | contradicts unit | Day 10 minutes 2/13/15 and "fresh tries inside the thirteen group minutes"; unit: 2/20/8 (2/13/5) | Now 20 group minutes and 8 to finish children not yet heard; Garden Path catch-up removed |
| courses/social-studies-kindergarten/u01-3/opener.md:16 | FIRM | contradicts unit | 2-minute reopen and exit, day 9 "fifteen" group minutes, day 10 "ten" | Minutes now copy s01 field 5 on both routes, including day 8's observation part |
| courses/social-studies-kindergarten/u01-3/cards-day9-check.md:10,36-48 | FIRM | missing piece, contradicts unit | Packet sealed "until day 9" although day 8 opens it; the day 8 response row (two "what could happen" choices, the school rule, three "what could the class do" pictures, ball choice with same/different) did not exist | Envelope now opens at day 8's observation part; added "Day 8 response row" (five picture rows) and its key line |
| cards-teaching-card.md:10 | SOFT | house rule | "practise" | "practice" (fixed) |
| u01-3.md:140 | SOFT | fact | "the last day of the unit (day 9)"; the unit ends on day 10 | "the unit's check day (day 9)" (fixed) |
| u01-3.md:66,78,93,117 (added) | SOFT | checker | plan.py shape-note FAIL for days 6, 7, 8 and 10 | Added "Shared shape" notes from the s01 goal map |
| u01-3.md:12 | SOFT | standard wording | D4.1 quoted as "Make an argument supported by reasons"; parts.csv verb is "construct" and its text "Make an argument" / "Support the argument with reasons" | Quote the two parts.csv parts separately |
| s01 field 5, day 9 | SOFT | minutes (above) | About 30 seconds a child for items 3, 4 (two settings), 7 and 1 is very tight for kindergarten | For the layer above |
| items.csv s01-E5, s01-E6 | SOFT | one ask | plan.py one-ask FAIL (data, above) | For the layer above |

Counts: 6 FIRM, 6 SOFT.

Items whose printed task or key changed: s01-E3, s01-E3b, s01-E4, s01-E6 (a new printed day 8 response row and its key in cards-day9-check.md; the spoken stems and keys are unchanged)
For the layer above: s01 field 5 day 9 gives each child about 30 seconds for items 3 (both settings), 4, 7 and 1; consider 40 seconds and the look back cut to one minute, or let the day 8 marks stand for one setting on the 30-minute route too. Split items.csv s01-E5 (joined ask) and s01-E6 (three questions) for one-ask.
For the layers below: d008 lacks the four-minute observation first part and the response row; d009 line 30 hears School Doorway only ("Garden Path is heard on day 10") and keeps the packet sealed until day 9 (line 17); d010 line 36 hears Garden Path and its minutes follow the old 13/15 split. All need to follow the corrected plan.

Checked:
- Days 6 to 10 goals, codes, kinds, assess flag and notes against days.csv (perspective model day 7, claim routine day 8, observe day 9, respond day 10).
- E6, E7, E8 and E10 against s01 field 5, items.csv and wrongs.csv; exit cards and key (day 6 (a), C on (b); day 7 lines; day 8 (a); day 10 (a)); no exit reuses a teaching card.
- Day 9 fresh packet and key against items s01-E1 to E8; neutral reading of notices; no view assigned.
- Day 10 fresh-try cards against the s01 field 7 response table; four groups named by activity.
- Talk-rule, reply, two-view and teaching cards: invented, labeled, no stillness or eye contact as a look-for, no child ranked.
- Items 2 and 5 practice/scored timing against s01 field 5; minutes on both routes for 30 children.
Not checked: day files (opened only d008 to d010 by grep to confirm the "layers below" lines).

The read found 6 FIRM. Fixed and re-checked:
1. u01-3.md line 5: day length 20 to 30 minutes, 20-minute routes added under each day.
2. u01-3.md day 8: observation first part added, partner practice cut to 10 minutes.
3. u01-3.md day 9: groups hear both notices and the items in the unit's order.
4. u01-3.md day 10: minutes 2/20/8 (2/13/5).
5. opener.md line 16: all minutes copy s01 field 5.
6. cards-day9-check.md: envelope opens on day 8; day 8 response row and key added; u01-3.md field 11 lists it as still to make in art.
Checks: unitplan.py PASS u01-3.md; plan.py shape-note lines for u01-3.md cleared (data one-ask lines remain, above); gate.py 0 failing, 0 new lines against baseline. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:1.3": {"courses/social-studies-kindergarten/u01-3/cards-day10-fresh-tries.md": "4cd7f65ab8ea6927", "courses/social-studies-kindergarten/u01-3/cards-day9-check.md": "23f2852ee1a19735", "courses/social-studies-kindergarten/u01-3/cards-exits-6-10.md": "ed7dc6a17c124075", "courses/social-studies-kindergarten/u01-3/cards-reply-cards.md": "ba40c8d957d7b5c4", "courses/social-studies-kindergarten/u01-3/cards-talk-rules.md": "ac8021ba906115cf", "courses/social-studies-kindergarten/u01-3/cards-teaching-card.md": "d963fde6de0048d3", "courses/social-studies-kindergarten/u01-3/cards-two-views.md": "fd898e7a49bbd3ee", "courses/social-studies-kindergarten/u01-3/key-exits-6-10.md": "5763e185d90d339a", "courses/social-studies-kindergarten/u01-3/opener.md": "93291812158dc2ab", "docs/courses/social-studies-kindergarten/u01-3.md": "ff1de5ae7ca91b9f"}} -->
