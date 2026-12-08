STATUS: PASS
Line: section social-studies-kindergarten 1.3 (trusted final read)

Read cold in full: the section plan docs/courses/social-studies-kindergarten/u01-3.md and its nine pieces (opener, talk-rule pictures, reply cards, two-view cards, teaching card, exit cards 6 to 10 and their key, the day 9 check cards with key, the day 10 fresh-try cards), against s01 as it now stands (field 5's split of the check into the day 9 pair step and the picture step opening day 10), the unit's days.csv rows 6 to 10 and items.csv rows s01-X6 to s01-X10 and s01-E1 to s01-E8. Exits E6, E7, E8 and E10 match s01 field 5 and items.csv; the day 9 cards and keys match s01-E2 to s01-E8; minutes add up on both routes (day 6 to 7: 3+8+14+5; day 8: 4+7+14+5; day 9: 2+25+3; day 10: 2+20+8; 20-minute routes as in s01). As found, three places still described the check before the split, contradicting s01 or the plan itself: 3 FIRM, all fixed in the section; 6 SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u01-3.md:13 | FIRM | contradicts itself and s01 | Says MA.K.T1.1 is sampled "on fresh cases in the check (the picture step opening day 10)"; line 25 and s01 field 5 put item 2's asking and answering in day 9's pair step, on a charter rule picture. | Fixed: "sampled in the check (MA.K.T1.1's asking and answering in day 9's pair step; the others on fresh cases in the picture step opening day 10)". |
| docs/courses/social-studies-kindergarten/u01-3.md:145 | FIRM | contradicts s01 | "Still to make: the fresh packet of s01 field 5 and its day 8 response row"; s01 field 5 now says "day 8 has no response row". | Fixed: deleted "and its day 8 response row". |
| courses/social-studies-kindergarten/u01-3/opener.md:12, 16 | FIRM | piece contradicts the plan and s01 | Day 10 given as "twenty for at most four groups, eight to finish children not yet heard"; the plan (lines 109 to 110) and s01 field 7 give twenty for the picture step and eight for at most four groups. Line 12 also omitted the picture step. | Fixed: line 16 "twenty for the picture step of all five groups, eight for at most four groups, where children not yet heard are finished (2, 13, 5)"; line 12 adds "its picture step opens day 10" and "after the picture step". |
| docs/courses/social-studies-kindergarten/u01-3.md:99 | SOFT | clarity | "item 1 is scored from the group answer" can be read as the day 9 group; item 1 is scored in day 10's picture step. | "item 1 is scored in day 10's picture step." |
| docs/courses/social-studies-kindergarten/u01-3.md:101 | SOFT | clarity | "about three minutes each, as on the 30-minute route" when the 30-minute route gives five. | "the same tasks as on the 30-minute route". |
| courses/social-studies-kindergarten/u01-3/cards-day9-check.md:40 to 51 | SOFT | key incomplete | The key has no line for item 1 (asked in the picture step) or item 5; their look-fors are only in s01 field 5. | Add "Item 1 and item 5: see s01 field 5 look-fors (s01-E1, s01-E5)." |
| courses/social-studies-kindergarten/u01-3/opener.md:35; cards-talk-rules.md:20 | SOFT | safety | A "smooth stone" talking piece, size unstated. | "a smooth stone larger than a child's fist, or a block". |
| courses/social-studies-kindergarten/u01-3/opener.md:35 | SOFT | supplies | The supplies list omits the day 10 fresh-try cards. | Add "the three day 10 fresh-try cards". |
| courses/social-studies-kindergarten/u01-3/cards-exits-6-10.md:14 | SOFT | picture | Picture (a) shows the scarves already "on a low hook" while the idea read aloud asks to hang them lower. | "a row of scarves on a high hook; the second points lower, with a smile". |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: days.csv still places the whole check on day 9, while s01 field 5 hears items 1, 3, 4 and 7 in a picture step opening day 10. Suggested: day 8 note "the claim items are heard on day 9" to "the claim items are heard on day 9 and in the picture step opening day 10"; day 9 goal: add "the picture-card, rule-change and compelling-question parts are heard in a picture step opening day 10"; day 10 goal: "Respond: the check's picture step, then small groups re-teach ...". items.csv s01-E1 stem "Heard in the child's own day group" to "Heard in the picture step opening day 10". The section follows s01, its direct parent, so this does not fail the section.
For the layers below: d008 to d010 should show the split (d008 no response row and the packet sealed; d009 the pair step only; d010 the picture step, then move groups). Not opened.

Checked:
- Plan fields 1 to 11 against s01 (fields 2, 5, 6, 7, 10) and days.csv rows 6 to 10 (kinds, codes, check_min 2/25/3).
- E6, E7, E8, E10 against s01 field 5 and items.csv s01-X6 to s01-X10; keys credit every right answer.
- Day 9 cards and key against s01-E2 to s01-E8; the packet is withheld until day 9; the cases are new (rule 4).
- Minutes on both routes for about 30 children; the pieces and the plan let a teacher run each day.
- Safety and sensitivity: pretend cases labeled, no disclosure, pass allowed, stillness and eye contact not look-fors, no child is assigned a view.
- unitplan.py, plan.py, gate.py.
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u01-3.md:13, the MA.K.T1.1 sampling now names day 9's pair step.
2. u01-3.md:145, "and its day 8 response row" deleted.
3. opener.md:12 and 16, the day 10 minutes and the picture step match the plan and s01.
Checks: unitplan.py PASS (u01-3.md); plan.py 0 failures; gate.py 0 new failing lines (new note line only: the opener's word count). Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:1.3": {"courses/social-studies-kindergarten/u01-3/cards-day10-fresh-tries.md": "4cd7f65ab8ea6927", "courses/social-studies-kindergarten/u01-3/cards-day9-check.md": "72aa4b2ddec8756a", "courses/social-studies-kindergarten/u01-3/cards-exits-6-10.md": "ed7dc6a17c124075", "courses/social-studies-kindergarten/u01-3/cards-reply-cards.md": "ba40c8d957d7b5c4", "courses/social-studies-kindergarten/u01-3/cards-talk-rules.md": "ac8021ba906115cf", "courses/social-studies-kindergarten/u01-3/cards-teaching-card.md": "d963fde6de0048d3", "courses/social-studies-kindergarten/u01-3/cards-two-views.md": "fd898e7a49bbd3ee", "courses/social-studies-kindergarten/u01-3/key-exits-6-10.md": "5763e185d90d339a", "courses/social-studies-kindergarten/u01-3/opener.md": "d112ce76ece696f0", "docs/courses/social-studies-kindergarten/u01-3.md": "ca8f056ba7318911"}} -->
