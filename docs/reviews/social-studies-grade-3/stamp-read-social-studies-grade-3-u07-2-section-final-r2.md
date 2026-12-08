STATUS: PASS
Line: section social-studies-grade-3 7.2 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-3/u07-2.md in full and its six pieces (cards-day146, cards-day147, cards-exits-146-148, key-exits-146-148, strip-day148, opener), against s07.md, days.csv rows 146 to 148 and 159, items.csv s07 rows, sources.csv and the course rules. As found the read failed on one FIRM: the opener told the teacher that the day 146 supplied interview is sources.csv U7S, the Bisceglia oral history that s07 reserves as transfer card C for day 159 only. Fixed. Otherwise the section holds: minutes sum to 40 on each day, the interview is family-chosen and declinable with a supplied fallback, no status, money, religion or family make-up question is asked, the exits test N, D and K on new made-up cases, and the 148 strip arithmetic (ferry 1880 to 1910, bridge from 1900, overlap 1900 to 1910; trams overlap 1920 to 1935) is right.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u07-2/opener.md:26 | FIRM | reserved source used in teaching; contradicts plan and unit plan | Supplies said the day 146 interview transcript is sources.csv U7S (card C, reserved for day 159) | Fixed: the interview is the Local Interview transcript, checked against its recording; card C's interview is reserved and never used here |
| courses/social-studies-grade-3/u07-2/cards-exits-146-148.md:10 | SOFT | label wording | Cards print "made up, for practice"; plan header says "invented for practice" | Align one to the other |
| key-exits-146-148.md:23, 41 (built) | SOFT | wrong rows do not answer the ask | E146b wrong "Yes, every child skated there" (D) answers no open-question ask; E148b wrong "Yes, the electric tram took its place" (K) answers no changed-and-stayed ask | Layer above: wrongs.csv rows (prep pass flagged them) |
| u07-2.md:60 to 62 | SOFT | pieces still to make | The take-home question sheet and the made-up recall cards for 146 are not written; a no-prep teacher must make them | Add both to cards-day146.md |
| u07-2.md:27 | SOFT | owned items vs data | items.csv gives 7.2 s07-R2 (the day 142 note, revised), which the plan does not list and s07 calls practice only | Layer above: settle R2 |
| s07-Q1 (owned by 7.2) | SOFT | key looser than unit plan | s07 requires two groups "one of them workers"; the items.csv key credits "Irish and Italian neighbors" | Layer above |
| u07-2.md days 146 to 148 | SOFT | plan.py shape-note FAIL | No "Shared shape" note per day (course-wide baseline) | Add when the course takes the rule |

Counts: 1 FIRM, 6 SOFT.

Items whose printed task or key changed: none.
For the layer above: (1) wrongs.csv s07-E146b: replace with "Did you skate on the pond? (a yes or no question, not open)" or another unlettered wrong; s07-E148b: "Nothing changed; the trams were the same." (2) items s07-R2 scores the day 142 note while s07 field 5 P0a says the day 142 and 145 records are practice only: retire R2 or change s07. (3) items s07-Q1 stem: "Name two groups who shaped this town, one of them workers," or relax s07's Meets. (4) The same sources.csv U7S row should say "day 159 only, never the day 146 supplied interview".
For the layers below: d146 and d147 should not point to U7S for the supplied interview (not opened).

Checked:
- Exits E146 to E148b against items.csv and the built key; every right answer credited; each on a new case.
- Interview consent: family-chosen, declinable, supplied transcript fallback, no home access needed.
- Tradition read from its community's public account, no sacred practice, no required part.
- Day 148 cue arithmetic (30 children, about ten seconds each, inside 8 minutes).
- printday.py and keypages.py check: no FAIL.

Not checked: day files.

The read found 1 FIRM. Fixed and re-checked: (1) opener.md supplies line no longer names U7S; the reserved card C interview is kept out of teaching.
Checks: unitplan.py PASS for u07-2.md; plan.py lines for u07-2.md are baseline shape-note and existing goal-piece notes; gate.py: 0 new failing lines. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none

Delta read of section 7.2 against the layer-above changes: s07 now gives this section the MA.3.T1.2 row (Q1, Q1b and Q1c on the Boston edition, with any two supported groups, no longer "one of them workers") and scores P0a from the revised day 142, 146 and 147 records as R2, R2b and R2c. The exit row for 148 now names the Strip Card. B and C stay on the Boston edition until the regional editions exist. Also read: the changed wrongs s07-E146b and s07-E148b, and the U7S row, now "card C on day 159 only, never the day 146 supplied interview". The own-file change in key-exits-146-148.md is right: both new wrongs answer their asks, and this clears the earlier SOFT. E146 to E148b in the plan match the unit plan rows and items.csv on asks and keys. The opener still keeps U7S out of teaching. Earlier SOFTs on Q1 ("one of them workers") and on R2 are settled above. One FIRM: the owned-items line had not caught up with s07 and items.csv. Fixed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u07-2.md:27 (and 22) | FIRM | Owned items named Q1 only and P0a as the day 146 and 147 records. s07's MA.3.T1.2 row (owner 7.2) and items.csv give 7.2 Q1, Q1b and Q1c, and P0a is now scored from the revised day 142, 146 and 147 records (R2, R2b, R2c, all 7.2), so the plan contradicted the unit plan on what is scored | Fixed: owned line lists Q1, Q1b and Q1c (Boston edition until regional editions exist) and P0a as the day 142 note (from 7.1) plus the 146 and 147 records, scored as R2 to R2c, with the 148 timeline as R3 and R3b. Line 22 names 7.1's day 142 note in P0a |
| docs/courses/social-studies-grade-3/u07-2.md:32 | SOFT | The plan's E148 Ask 2 wrong "Yes, the electric tram took its place" (K) no longer matches the built key, whose wrong is now "Nothing changed; the trams were the same" (x). Both are fair wrongs; nothing scored differs | Copy the key's wrong into the plan line at its next edit |
| docs/courses/social-studies-grade-3/u07-2.md:30 | SOFT | The plan's E146 Ask 2 wrong "Did you skate?" is shorter than the key's "Did you skate on the pond?" (same error) | Optional alignment |

Fixed and re-checked:
- u07-2.md lines 22 and 27 now agree with the s07 MA.3.T1.2 row, P0a, and the items.csv s07-Q1, Q1b, Q1c, R2, R2b, R2c, R3 and R3b rows. The day pages are untouched and nothing they print changes. unitplan.py check: PASS on every file. printday.py check: the only FAIL lines are s05-S1 to s05-S8 (unit 5, day 120), none in this section.

<!-- read-hashes {"section:social-studies-grade-3:7.2": {"courses/social-studies-grade-3/u07-2/cards-day146.md": "c46e4c8a69a852ab", "courses/social-studies-grade-3/u07-2/cards-day147.md": "c8974ad24d4ef406", "courses/social-studies-grade-3/u07-2/cards-exits-146-148.md": "5cc6512745e240cd", "courses/social-studies-grade-3/u07-2/key-exits-146-148.md": "1ec85d1cbfa149e0", "courses/social-studies-grade-3/u07-2/opener.md": "13fc8f2dded4b342", "courses/social-studies-grade-3/u07-2/strip-day148.md": "d5c361b36477671e", "docs/courses/social-studies-grade-3/u07-2.md": "d8df6c10349a3775"}} -->
