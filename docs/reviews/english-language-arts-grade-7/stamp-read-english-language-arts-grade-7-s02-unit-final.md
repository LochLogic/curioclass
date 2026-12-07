STATUS: PASS
Line: unit english-language-arts-grade-7 02 (trusted final read)

Read docs/courses/english-language-arts-grade-7/s02.md in full, cold. I judged it against the frame's unit 2 row, seams and check 1, the scope and sequence's unit 2 section, the days.csv rows for days 31 to 60, and the progression rows e7-fiction-and-history, e7-central-ideas-develop, e7-interactions, e7-informative-writing and e7-phrases-clauses (with e6-revise-edit for the retrieval). Sound as found:
- sections, day spans and the counts by kind;
- the minutes on days 43, 54 and 55, which match the days.csv split (20/10/15 plus 5);
- the cold story The Notice and its pairing: the 1937 model law went to the governors, and the first district came on August 4, 1937;
- the National Weather Service Black Sunday facts, checked on the page: the cloud arrived at 2:49 p.m. on April 14; Dodge City had 12 dense and 14 light dust days in March and 14 dense and 12 light in April, so 26 dusty days each.

Two faults were FIRM. The generated Day list was stale against days.csv for days 34 and 38. Field 4 left out the day 34 retrieval of e6-revise-edit that days.csv, the scope and the frame name, and instead placed a pronoun retrieval on day 34, which contradicts the scope's "pronoun reference was retrieved on day 30". Both are fixed. Verdict as found: FAIL. After fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:243, 247 (Day list) | FIRM | data mismatch | The day 34 and day 38 notes are missing their current days.csv text: the e6-revise-edit retrieval, and the named NWS Dodge City page and paragraph. | Regenerated the unit 2 Day list rows from days.csv (unit 2 only). |
| s02.md:51-52 | FIRM | contradicts days.csv and scope | There was no retrieval row for day 34's e6-revise-edit recast. "Retrieve pronoun reference orally ... on day 34" contradicts the scope, which places it on day 30. | Changed the sentence to "Pronoun reference was retrieved on day 30." Added a day 34 row: recast an unworked feature sentence and state the change in emphasis, with a response for a miss. |
| s02.md:22-29 | SOFT | vocabulary | The weekly lists depart from the scope's week 7 to 12 lists without saying which scope words are absent from the texts. "phrase, clause" is listed in week 9, after first teaching on days 34 and 40. | List the scope words that were replaced and the reason. Move the clause terms to week 7 or 8. |
| s02.md:30, 113-117 | SOFT | writing calendar | The frame calls the day 45 scene on-demand, but the plan revises it on day 47 and scores the revision. Day 53 also scores W.7.3 and SL.7.1, which are not on day 53's days.csv codes (day 56 does list them). | Score the day 45 scene as written, or name the day 47 revision as feedback use only. |
| s02.md:106 | SOFT | timing | Day 53 has 5 submission minutes and then 45 minutes of independent reading. That is a weak use of a whole period. | Use part of the time for conferences on the missing evidence, or for the narrative revision. |
| s02.md:24 and others | SOFT | spelling | "ploughing" is not US spelling. The feature's title keeps "Plough". | Use "plowing" outside the title. |
| s02.md:229 | SOFT | source | The day 43 Coon Creek key (Roosevelt, the work corps, jobs) was not re-verified in this read. | Answer-key agent confirms the wording on the reserved paragraphs. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: Section 2.1's day 34 should open with the e6-revise-edit recast and not a pronoun retrieval.

Checked:
- Day span, sections, kinds, codes and assessed days against days.csv; Day list regenerated
- Retrieval placements against the scope's last-use table and days.csv notes
- Frame unit 2 row: texts, film score caution, writing pieces and sensitivity
- Item minutes and keys on days 43, 53, 54 and 55; error letters map to repairs
- NWS Black Sunday facts and counts; NRCS district dates
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Day list rows for days 34 and 38 regenerated from days.csv.
2. Field 4: the pronoun sentence corrected and a day 34 e6-revise-edit retrieval row added.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-7:2": {"docs/courses/english-language-arts-grade-7/s02.md": "88e205e8bb91b9cc"}} -->
