STATUS: PASS
Line: section social-studies-grade-1 1.1

Read in full: docs/courses/social-studies-grade-1/u01-1.md and its ten pieces (opener, cards-block-corner, cards-exits-1-2, cards-fact-word, cards-mural-questions, cards-question-board, cards-subjects, key-exits-1-2, pictures-two-mural-panels, readiness, record, family), against s01.md in full, days.csv rows 1 and 2, items.csv and wrongs.csv rows s01-R1, s01-X1, X1b, X2, X2b, P1-1, P1-2, P2-1, P2-2, parts.csv and materials.csv rows for days 1 and 2, ENGINES.md, the dayshape shape line for the course, DEFAULTS.md. The retrofit is right: both day blocks run `sources` (K1 IW 15%, floor 5 min) as Warm-up, Teach, Together (Show: fingers / Show: cards with a re-check move), On your own (6 and 7 min), Partners, Exit ticket; minutes sum to 30 and agree with both days. Nothing from the old plan was lost: the four subjects, the three supporting questions with their facts and words, the wonder wall retrieval and the X1/X2 exits are all there. Verdict as found: no FIRM, three SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| key-exits-1-2.md:33-34 (from wrongs.csv) | SOFT | key | X2b wrongs carry the note "a place name with no link to before"; X2b is a civics question about a job, so "before" misleads the teacher | Data fix below; the key block is regenerated from it |
| opener.md:32 | SOFT | other | Error F example is muddled ("circles the map and says the slide ... about before") and does not match the plan's F row (u01-1.md:33) | "A child shows geography for 'who changes the clock' because it says hallway, but cannot say what the question finds out. Show a before and an after card for a door and ask which way of asking looks at before." |
| cards-exits-1-2.md:22 | SOFT | other | "Leave space to attach the small subject card" does not say how 30 children attach a card in a 4-minute exit | Add: "a paper clip at the top of each card holds the chosen subject card" |

Counts: 0 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: wrongs.csv rows 9 and 10 (s01-X2b, "The hallway." / "The wall."): note "a place name with no link to before" -> "a place name with no job or turn behind it".
For the layer above: none
For the layers below: d001 Warm-up and d002 Together are tight in their minutes (SOFT, see days report); no FIRM day fault.
Checked / not checked:
- Checked: plan fields against s01.md fields 2, 4, 5, 6; X1, X1b, X2, X2b stems and keys word for word against items.csv and the plan; error rows A and F; Show: lines and moves; minutes; facts (four subject descriptions); limits (no family report, "someone might say").
- Checked: piece keys P2-1 (stand, sit, stand) correct; every mural card's fit and its accepted alternative.
- Not checked: kindergarten ledger rows themselves; picture production (pieces are specs).
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (dayshape report and --plans name no day or plan of this section; lesson.py: 0 failures on u01-1)

<!-- read-hashes {"section:social-studies-grade-1:1.1": {"courses/social-studies-grade-1/u01-1/cards-block-corner.md": "2962ac3cedf97b62", "courses/social-studies-grade-1/u01-1/cards-exits-1-2.md": "b7877a0cc6859276", "courses/social-studies-grade-1/u01-1/cards-fact-word.md": "8b4ffd2efe0d4a98", "courses/social-studies-grade-1/u01-1/cards-mural-questions.md": "66a7ecbf5f5ca8a8", "courses/social-studies-grade-1/u01-1/cards-question-board.md": "52b28f4a55236df1", "courses/social-studies-grade-1/u01-1/cards-subjects.md": "4b17c48e108be119", "courses/social-studies-grade-1/u01-1/family.md": "b8fea4e3fa961829", "courses/social-studies-grade-1/u01-1/key-exits-1-2.md": "d05fb8faee2bad75", "courses/social-studies-grade-1/u01-1/opener.md": "cda992c0afaadbd4", "courses/social-studies-grade-1/u01-1/pictures-two-mural-panels.md": "6d83b1e672fd52dd", "courses/social-studies-grade-1/u01-1/readiness.md": "4a5bf3c3690617ec", "courses/social-studies-grade-1/u01-1/record.md": "9c5e22c1ec79df04", "docs/courses/social-studies-grade-1/u01-1.md": "929876a1a3a7eaa8"}} -->
