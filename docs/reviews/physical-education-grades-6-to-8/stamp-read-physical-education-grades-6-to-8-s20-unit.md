STATUS: PASS
Line: unit physical-education-grades-6-to-8 20

I read the rendered unit 20 plan against the progression, frame, scope and sequence, day rows, standards paraphrases, PE guidance and band defaults. The first read found a mismatch in the baseline and a timing conflict in the shortened assessment. Both are fixed. The plan uses the dry-land stroke option.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:37 | FIRM | growth | A straight starting path gave no second turn for the two-alignment guide. | Use two close turns on both days with different signs and compare only alignment. |
| s20.md:193,197 | FIRM | time | The full rotation instructions took 4 + 5 × 4 = 24 minutes in a 21-minute focus on the shorter day 265. | Give directions in one minute and keep five four-minute groups. |

Counts: 2 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Days 256 to 267, section 20.1, both retrieval rows on 257, all nine exits, carried observations, response and the last ten minutes for unit 21. The day list matches the generated original. The header follows the frame's three weekly sessions.
- All three performances, six safety entries, independent cue use, feedback, conduct, adaptations and coverage for 30. On day 263 six bays allow five groups to retry in ten minutes before independent work.
- The six minutes in the day notes cover setup, counts and return. The rendered time hints misclassify them as an item budget. The plan follows the day notes and frame.
- Hiking, orienteering, emergency signals, forward stroke and the specific references in field 10. The error examples and dry adaptation are marked from memory. No browser check remains. The local site and Alberta guide remain for the safety read.
- check_safety.py reported all tools clean. The course-wide unitplan.py check reported PASS for s20.md and failed only on the unfinished s21.md.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Field 5 now uses the same two alignment opportunities at baseline and assessment. U6 keeps first compass attempts under observation.
2. U6 now fits the 21-minute rotation and spells out paddle station changes and retries.

unitplan.py check: 0 failures on s20.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:20": {"docs/courses/physical-education-grades-6-to-8/s20.md": "e70237f80f6d7fb1"}} -->
