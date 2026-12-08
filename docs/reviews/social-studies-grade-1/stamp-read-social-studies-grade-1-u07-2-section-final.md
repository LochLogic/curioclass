STATUS: PASS
Line: section social-studies-grade-1 7.2 (trusted final read)

Read cold: docs/courses/social-studies-grade-1/u07-2.md in full and every piece of the node (opener, exit cards 72 to 74, Pim and Dov and the retrieval card, role cards and the possible-view card, idea filter and ballot slip, step cards and safe-step check, action log, two-views sheet, repair cards), against s07.md, days.csv rows 72 to 74, and items.csv and wrongs.csv rows s07-X72, X72b, X73, X74 and s07-E5. As found, the section failed on two points. E72 described a different case from item s07-X72 (painting and building at a table, where the item has dance and blocks on a floor mat). The day 72 exit could not run in its 3 minutes: a 1-minute mark plus six children at 30 seconds each is 4 minutes. The safety limits, the secret-ballot procedure, the vote-not-election teaching, seated roles and the retrieval task are sound. Both FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u07-2.md:23 | FIRM | contradicts data | E72 had the case "same table, paint and build", the answer "paint needs room to dry", and the wrong option "the painter's way only". s07-X72 and X72b and the exit card use Hana's dance step and Bo's block city on the big floor mat, with the wrong option "the dancer's way only" | E72 rewritten to the item's case, answer and wrongs (D) |
| docs/courses/social-studies-grade-1/u07-2.md:56 | FIRM | cannot run in its minutes | Exit 3 min = mark 1 + six heard x 30 s (3) = 4 min | Now "three or four of the rotating six heard (about 30 seconds each, 2 minutes)": 1 + 2 = 3. This matches X72b's teacher note "ask 3 to 4 children" |
| docs/courses/social-studies-grade-1/u07-2.md:21 | SOFT | unclear | "plus the day 74 row above": there is no row above | Say "E74 is owned here" |
| courses/social-studies-grade-1/u07-2/cards-pim-and-dov-day-72.md:23-25 | SOFT | order | The two-sides sort for a child who missed the retrieval task uses Pim and Dov in "Return and repair", before Pim and Dov are taught | Use a separate pair for the sort |
| docs/courses/social-studies-grade-1/u07-2.md:79 | SOFT | prep | Day 74 needs three adults near three groups of ten; with only the teacher, the plan does not say which jobs are seated and in the room | Add "with one adult, all three groups work in the classroom" |
| docs/courses/social-studies-grade-1/u07-2.md (days 72-74) | SOFT | checker | plan.py shape-note FAIL on days 72, 73 and 74. This is course-wide and in the baseline | Add a "Shared shape" note when the course does it |

Counts: 2 FIRM, 4 SOFT.

Items whose printed task or key changed: none.
For the layer above: none.
For the layers below: d072 "3 min. Exit ticket" hears "the fourth six, 30 seconds each" after a 1-minute mark (4 minutes). It should hear 3 to 4 children, as X72b says. The gate's warm-up lines for d073 and d074 are in the baseline.

Checked:
- Plan against s07 (exit rows 72 to 74, errors D, I, P and H, action limits, the tie runoff, keeping the unchosen proposal for day 95).
- Pieces against the plan; exits against items.csv and wrongs.csv.
- Day minutes: 72, 73 and 74 each sum to 30. Ballot casting: 30 children x 10 s = 5 min.
- The safety of the day 74 step and repair cards.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u07-2.md E72 aligned to s07-X72 and X72b.
2. u07-2.md day 72 exit timing fixed to 1 + 2 minutes.
Checks: unitplan.py PASS. plan.py: only the course-wide shape-note lines. printday.py and keypages.py: no FAIL. gate.py: 0 failing findings against the baseline, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:7.2": {"courses/social-studies-grade-1/u07-2/cards-exits-72-74.md": "df723a1b4bf20dda", "courses/social-studies-grade-1/u07-2/cards-idea-filter-and-slip-day-73.md": "a5ba33a52f9c8f74", "courses/social-studies-grade-1/u07-2/cards-pim-and-dov-day-72.md": "f80b20f276b5a16f", "courses/social-studies-grade-1/u07-2/cards-repairs-section-7-2.md": "f5f0d969bcce7b11", "courses/social-studies-grade-1/u07-2/cards-role-and-possible-view-day-72.md": "af340094818e812e", "courses/social-studies-grade-1/u07-2/cards-steps-and-safe-check-day-74.md": "92a72c41d4e7518b", "courses/social-studies-grade-1/u07-2/opener.md": "07b83471395c04d1", "courses/social-studies-grade-1/u07-2/sheet-action-log-day-74.md": "7ccc5fb3a74fc988", "courses/social-studies-grade-1/u07-2/sheet-two-views-columns-day-72.md": "0c80562f02e60fdb", "docs/courses/social-studies-grade-1/u07-2.md": "f9db757326526fa2"}} -->
