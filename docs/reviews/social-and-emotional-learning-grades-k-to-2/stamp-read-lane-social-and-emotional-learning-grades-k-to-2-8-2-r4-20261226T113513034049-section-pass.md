STATUS: PASS
Line: section social-and-emotional-learning-grades-k-to-2 8.2

I read the complete section plan, all 25 non-day pieces, the unit plan, relevant course rules and supporting data. Section 8.2 is ready for Claude's final read at the section layer. It carries all six skills at their assigned depth, separates practice from scored evidence, preserves the private vote and provides fresh retries. Two clarifications would improve implementation. The day-level reading-load fault is reported separately.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-2.md:179–182 | SOFT | handoff | The alphabetical tie rule does not resolve a tie between item 4 and item 7 when both have error B. The two items require different evidence, and line 60 calls for just one priority retry. | After the alphabetical rule, add “If the same letter ties across items, take the lower item number.” Preserve separate performance and choice retries. |
| u08-2.md:187 | SOFT | content | The shared 79/80 meeting budgets five minutes for modeling and retrying the observation step, but leaves the actual retry scene and division of those minutes implicit. The fresh bird performance is available in field 3. | Specify two minutes for the mural pause contrast, one minute for a paired rehearsal and two minutes for the screened X80a bird performance. Keep examples covered until every check response is complete. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Day 76 exceeds the combined student reading allowance on the longest printed path. The days report also identifies minor support, observation and home-use issues.

Checked / not checked:

- Read `lessons.txt` first, then the complete section plan and pieces, `s08.md`, relevant frame and scope lines, `DEFAULTS.md`, the named engine and lesson rules, and the applicable section-plan and repository rules.
- Checked `days.csv` in all columns for 76–80, all associated item and wrong-answer rows, the six standard parts, errors A–G, handbacks, materials, sources, source map, ledger and hard-to-see rows.
- Checked the section's references to the earlier calm card, game, symbol bank, record sheet, fidelity log and bilingual family note. The family note's US contact information agrees with [Childhelp's contact page](https://childhelphotline.org/contact-us/) and the [988 Lifeline](https://988lifeline.org/). The section's stories and pictures are original. No finding rests on memory.
- The three teaching days use `people-skill`. The Check uses the assessment exception and Respond uses the course's four-minute individual-work floor. All five planned part names, minutes, goals, `Show:` choices, `drop_first` and `look_back` entries agree with the corresponding day files.
- The full-class observation schedule fits. Two 90-second screened turns plus 20 seconds for transition give 200 seconds per set of five pairs. Day 78 accommodates two sets and 20 seconds for screening. Day 79 accommodates the final set. The once-weekly Application accommodates all three sets in 600 seconds.
- The once-weekly meetings total 20 minutes each. Combined 76/77 uses 4 + 5 + 5 + 3 + 3, or 10 + 4 + 3 + 3 with the kindergarten unit 6 bridge. Day 78 uses 3 + 1 + 4 + 10 + 2. Combined 79/80 uses 4 + 10 + 5 + 1.
- Checked picture content against the scenarios and keys, including the concealed second face, check strip, two ballot options, supply pictures and concealed observation cases. Visual finish and rendered print fit were not assessed.
- Both requested `dayshape.py report` runs completed. The only reported fault concerns section 3.2, day 27. `frame.py check` returned zero failures.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only `lesson_course.py` check for days 76–80 with browser rendering disabled returned zero failures for all five days and 25 pieces.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:8.2": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/beads.md": "6eb879ae1e46c921", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/bird.md": "e29b5c79f5133c5f", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/chat.md": "4d786f6caf1f5faf", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/corner.md": "85b46e019fac97c2", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/crowd.md": "993f161bf62f4ec9", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/desk.md": "29f3d87a03a23fd0", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/flag.md": "d935e03ca4cc73c0", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/goal.md": "f855126e6b193495", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/invite.md": "0dd3e740f4e964b0", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/key2.md": "597ac8ef59d22b05", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/map.md": "c6a4e6e9f47f112c", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/mat.md": "e077aa70799d5613", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/mural.md": "cb543fa908a07830", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/new.md": "86779930acada5d7", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/opener.md": "291028d036d5b60f", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/page.md": "ce609a3965cc35c2", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/paint.md": "a4192f09283067e0", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/pot.md": "5078328535b032f8", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/read79.md": "e570b58edfc0090b", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/seat.md": "8ea7ea90c976d337", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/self.md": "0fea819baeb02af3", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/shelf.md": "7731c68e3cd5e557", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/sign.md": "351501897ea756d3", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/watch78.md": "f3b48f59faad5a2f", "courses/social-and-emotional-learning-grades-k-to-2/u08-2/watch79.md": "030603d1c4557dd3", "docs/courses/social-and-emotional-learning-grades-k-to-2/u08-2.md": "b4cd9535db2e7603"}} -->
