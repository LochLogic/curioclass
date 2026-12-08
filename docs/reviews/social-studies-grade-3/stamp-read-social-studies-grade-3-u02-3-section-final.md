STATUS: PASS
Line: section social-studies-grade-3 2.3 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u02-3.md in full and all fifteen pieces of courses/social-studies-grade-3/u02-3/ (six blanks, seven card pieces, the key page and the opener). I judged them against s02.md, the days.csv rows for days 33 to 37, the items.csv rows s02-E33 to s02-P37c and Q4, Q5, Q9 to Q11, UNIT-PLAN.md and DEFAULTS.md. As found, one fault: the plan's day 33 fallback law (Tumbleford's leash law about dogs scaring children) contradicted the piece blank-rule-frame.md (Tumbleford's no-bicycles boardwalk law). It is now fixed. The exits are fresh cases, the keys credit every right answer, a right is never made a prize, no child describes their home or who votes there, and each day fits 40 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u02-3.md:69 | FIRM | plan contradicts its piece | The fallback was "Tumbleford's leash law ... dogs scaring small children", but the piece prints a boardwalk law against bicycles. | Now reads "Tumbleford's boardwalk law, invented, no bicycles on the boardwalk after bicycles bumped into walkers" (done). |
| courses/social-studies-grade-3/u02-3/cards-exits-33-37.md:29 | SOFT | case versus unit plan | The Service Card is a coat bin at the town hall, but the unit plan exit and goal map name a bus-stop shelter. The item stem is neutral. | Use the bus-stop shelter, or accept as a fresh case. |
| docs/courses/social-studies-grade-3/u02-3.md:71 | SOFT | count versus unit plan | The plan and the piece use six rule and six problem cards; the unit plan goal map says five. | None needed in the section (the goal map is above). |
| docs/courses/social-studies-grade-3/u02-3.md:5 | SOFT | wording | "made-up places ... Rilla and Jun", but Jun is a person. | "Rilla (a place) and Jun (a person)". |
| courses/social-studies-grade-3/u02-3/blank-rule-frame.md:26 | SOFT | case overlap | The boardwalk-bikes fallback is close in shape to E26c (park bikes) and to day 47's footpath carts law. | Choose a fallback of a different kind (for example a noise or litter law). |
| docs/courses/social-studies-grade-3/u02-3.md:35 | SOFT | copy of data | The E36 stem in the plan adds "the town" and differs from s02-E36. | Copy the items.csv stem. |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: none
For the layers below: d033 (check that it uses the boardwalk fallback, not a leash law).

Checked:
- Days 33 to 37 rows, kinds and codes; owned items Q4, Q5, Q9 to Q11 and the records they score from
- Exits E33 to E37b against items.csv and the key page; fresh cases; kinds match the goal verbs
- Minutes: 5+8+12+5+7+3, 5+8+10+4+10+3, 5+3+10+9+7+3+3, 5+7+10+12+3+3, 5+9+18+5+3, all 40
- Sensitivity: invented family, no home reports, biography of a person no longer living from a credited page
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u02-3.md day 33: the fallback law matches blank-rule-frame.md.
Checks: unitplan.py PASS u02-3.md; plan.py no line names u02-3; printday.py and keypages.py no FAIL; gate.py 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:2.3": {"courses/social-studies-grade-3/u02-3/blank-biography-day35.md": "d0860555f7700e88", "courses/social-studies-grade-3/u02-3/blank-day34-record.md": "2925f5a05981bc0c", "courses/social-studies-grade-3/u02-3/blank-day36-record.md": "ec463ed39baafe21", "courses/social-studies-grade-3/u02-3/blank-day37-chart.md": "4ec3366910768117", "courses/social-studies-grade-3/u02-3/blank-four-box-strip.md": "e58ce57b3fb431ce", "courses/social-studies-grade-3/u02-3/blank-rule-frame.md": "618256fa710476fe", "courses/social-studies-grade-3/u02-3/cards-exits-33-37.md": "9c4486d643a3cd4e", "courses/social-studies-grade-3/u02-3/cards-five-settings.md": "da3c157008a6a28c", "courses/social-studies-grade-3/u02-3/cards-five-ways.md": "4a5ddbe33c8c9b8c", "courses/social-studies-grade-3/u02-3/cards-group-rules.md": "d5393358d101f0fd", "courses/social-studies-grade-3/u02-3/cards-retrieval-35.md": "8602d8aa4cc7d6de", "courses/social-studies-grade-3/u02-3/cards-rule-problem-match.md": "cea006a475bd3b5d", "courses/social-studies-grade-3/u02-3/cards-three-deciding.md": "dd20f8f7dd11a107", "courses/social-studies-grade-3/u02-3/key-exits-33-37.md": "c622e9d75203c7e9", "courses/social-studies-grade-3/u02-3/opener.md": "d3a000e2b16243a7", "docs/courses/social-studies-grade-3/u02-3.md": "73afdd6fab201338"}} -->
