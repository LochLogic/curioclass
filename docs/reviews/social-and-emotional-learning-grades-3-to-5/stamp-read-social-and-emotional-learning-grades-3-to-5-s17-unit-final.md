STATUS: FAIL
Line: unit social-and-emotional-learning-grades-3-to-5 17

I read s17.md in full alongside its plan_facts view, the frame row and the lines naming unit 17, the scope section and course-level checks, and days.csv rows 166 to 181. I also read the sel.csv rows for the eight g5 skills and their g4 assumes rows, the APPROACH, the lens, health APPROACH's disclosure steps, casel-5 and aasl-words. As found, the plan agreed with the layers above. The day list matches days.csv word for word, kinds are 3 U, 3 F, 4 A, and the day 180 page maps each code as day 180's note does (P, S, L from 172, H from 176, T from 179, items 1 to 3 and R on 180, items 4 and 5 sampling 16.1 and 16.2). Retrieval prompts sit at the grade 4 depth, and the session timings add to 30 (172: 5+17+5+3; 179: 5+4+16+3+2, with 8+7 = 15 pairs; 180: 2+3+20+5, 18 page minutes per watched student). The once-weekly path runs 6 sessions, matching the frame. Safety, disclosure (with hotline and 988 by purpose), the role-play rule and the "no cause chosen" rule are all present. The Helsinki Youth Budget source supports the claim (workshops, then a vote by 13 to 17 year olds; checked online). One FIRM was found: an unsupported rights claim. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s17.md:146 | FIRM | claim the source does not support | The AASL row says "Copyright 2026". The ledger (data/standards/aasl-words.txt) gives the copyright as the American Library Association, with no year. | Changed to "Copyright American Library Association." (done) |
| s17.md:67 | SOFT | item | Item H (habit clash) uses the same vote-versus-hear-concerns clash as the day 173 model, so it is not a new case. It stands because H is a revised project product. | Optional: vary the clash detail on the 176 card. |
| s17.md:150 | SOFT | source | Aino's vote habit is tied to the cited Helsinki source, but Luz's "talk until all agree" habit has no cited source. | Name a source or mark it "source to check". |
| s17.md:136 | SOFT | APPROACH field 9 | The family note names the activity but not the skill steps or the card words. | Add the thanks steps in both languages. |
| s17.md:140-152 | SOFT | APPROACH field 10 | There is no explicit "no claim of effect" line. | Add one sentence. |
| s17.md:94 | SOFT | time | Days 170, 173 and 177 fit a hook and three sub-skills into 9 model and 11 rehearse minutes, which is tight on 170, where teams also nominate and begin the improvement. | The section plan should name what is cut if time runs over. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (unitplan.py reports no u17 lines).

Checked:
- The day list against days.csv (every cell), the header kinds and spans, and the sections and their days
- The codes and skills table against the frame row, sel.csv, casel-5 and aasl-words
- The retrieval rows against the g4 rows and days.csv `retrieves`
- The field 5 evidence map against the day 180 note, the sample answers, the look-fors, and the ownership by section
- The arithmetic for days 170 to 180 and the once-weekly path
- Safety, sensitivity, disclosure (health APPROACH), the role-play rule and the places record (Ghana, Japan, Singapore, Tunisia, then Finland)
- The Helsinki source (one fetch)
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s17.md field 10, AASL source row: "Copyright 2026" became "Copyright American Library Association."
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-3-to-5:17": {"docs/courses/social-and-emotional-learning-grades-3-to-5/s17.md": "c2f46d4f85f0a58a"}} -->
