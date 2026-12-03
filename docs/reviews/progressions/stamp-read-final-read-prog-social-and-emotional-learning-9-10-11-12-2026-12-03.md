STATUS: PASS
Line: prog social-and-emotional-learning 9,10,11,12
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/sel.csv, the 160 grade 9 to 12 rows, with the grade 8 rows they build on; the CASEL sub-skills and the three AASL codes placed in SEL; every skill id the notes cite, checked against the progression files (all present: health g9-meh-influences-judge-plan and g9-meh-suicide-and-self-harm-help, social studies wh2-apartheid, us1-jim-crow, us2-civil-rights-laws); `progression.py check sel` (0 failures). No Codex read of this slice is on file; this is its first read.

Verdict: Grade 12 owns each of the 40 CASEL sub-skills once, plus AASL.III.D.2, V.D.1 and V.D.2, and grades 9 to 11 begin each with a stated step. The 9 to 12 models are introduced once in grade 9 (the coping plan, the six-step stop-think-choose, the support map, the check-back) and carried through. Every case is invented or optional to make up, family and culture are never checked by name, the care and calm-down rows route disclosures to health's steps and the counselor, and the settled-history rows state their facts correctly (the 1954 ruling; apartheid's laws repealed 1990 to 1991, ended with the 1994 election) and leave the history to social studies. No row states something false or unsafe. Two SOFT items.

Earlier findings: none on file.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/sel.csv:509 | g12-rds-solve-problems | SOFT | safety | a park cleanup is carried out "where allowed" with none of the handling limits the grade 5 park row carries | add: "For a cleanup, use teacher-checked ground under school policy, wear gloves and leave glass, sharp objects and medical waste for staff; off-site work is a school-run trip." | unit 5 grade 12 days |
| data/progressions/sel.csv:520 | g12-soc-thankful | SOFT | ladder | the owner-year step (thanks to people who helped through school, choosing how and when) is grade 10's receiver-chosen thanks with new people | add: "and thanks someone the student once disagreed with or let down, naming what their help made possible" | unit 6 grade 12 days |

For the lower layers:
- none found from the rows alone; the frame and scope were not part of this read.

Counts: FIRM 0. SOFT 2. Lower-layer items 0.

<!-- read-hashes {"prog:social-and-emotional-learning:10": {"data/progressions/sel.csv#10": "1bab9217f0699cd0"}, "prog:social-and-emotional-learning:11": {"data/progressions/sel.csv#11": "e5c1f743a51221c3"}, "prog:social-and-emotional-learning:12": {"data/progressions/sel.csv#12": "5bc174a21ad8d864"}, "prog:social-and-emotional-learning:9": {"data/progressions/sel.csv#9": "a614a2837eacd5ed"}} -->
