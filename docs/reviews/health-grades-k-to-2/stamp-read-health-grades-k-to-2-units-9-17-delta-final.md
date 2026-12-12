STATUS: PASS
Small-change read of unit:health-grades-k-to-2:9, :10, :11, :12, :13, :14, :17

## unit 9 (s09.md)
Changed: day 47 now splits S.HBO8 (buckle reminder) from V.HBO7 (separate pictured help-seeking scene, adult narrates only); section 9 now sends the Unit 10 notes on day 49 weekly or day 47 twice weekly, with delivery checked on day 49.
Verdict: PASS. Day 47 still matches the days.csv goal and codes (HECAT.S.HBO8; V.HBO7). Note timing matches scope section "Family notes" (unit 10 note on day 49) and "Twice a week" (four lessons ahead = day 47). Minutes in section 7 (days 49, 50) are unchanged.
Findings: none.

## unit 10 (s10.md)
Changed: section 3 handoffs reworded as "planned only"; day 51 exit ticket scene and split prompt; section 9 advance-note timing and date placeholders in place of "weeks 23 and 24".
Verdict: PASS. Unit 7 days 33 to 38 and unit 9 through day 50 match days.csv. Note timing agrees with s09 and the scope. The [date] placeholders follow the instruction to insert the school's calendar dates. The exit key still fits the new scene.
Findings: none.

## unit 11 (s11.md)
Changed: builds-on reworded as planned links; day 54 items 1, 3 and 4 have new distractors and prompts; error register A and B reworded to match; U3 day 53 adds Alba's doubt and a split prompt; U8 says the links are planned only.
Verdict: PASS. The distractors, the register and the section 7 repairs agree. Day 53's "inviting only moms and dads shows A" still fits the new A ("leaves the caregiver out"). The day 54 check still matches the days.csv goal ("pick the respectful words and say why").
Findings: none.

## unit 12 (s12.md)
Changed: day 61 items 1 and 7 prompts; day 59 and day 60 goal-map exit prompts; section 10 sources condensed and three dated CDC/MedlinePlus facts added (20 seconds of scrubbing, sleep and attention, well-child growth checks, all accurate).
Verdict: PASS after one fix.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| s12.md:68 | FIRM | Day 60 exit prompt now asks for "a reason tied to the wait", but the exit key's meets example ("The tortilla gives Teo energy to play") does not use the wait. The key no longer fits the prompt. | Key's meets example now ties to the wait (see below). |
| s12.md:51 | SOFT | Item 1's miss example repeats the reason given in the prompt itself. It is still scorable. | none |

## unit 13 (s13.md)
Changed: day 64 response row now uses Paz and a labeled medicine checked by a trusted adult, in place of an unfamiliar pill.
Verdict: PASS. It fits the day 64 days.csv goal ("medicines and cleaners stay with adults") and agrees with u13-1's Paz opening.
Findings: none.

## unit 14 (s14.md)
Changed: day 74 item 2 miss now coded H (with "leave unexplained silence unclassified"); new register row H; new response row for H.
Verdict: PASS. H is defined, used and answered within the file. It matches u14-1's register H. Minutes are unchanged.
Findings: none.

## unit 17 (s17.md)
Changed: day 81 drops the same-age tooth comparison ("reserve the comparison for day 82"); the day 82 items and day 81 exit ticket have split prompts with pauses.
Verdict: PASS. Day 81 still teaches that changes happen "at different times", so day 82 item D (same age, different timing) is still taught, not new. It fits the days.csv day 81 and 82 goals.
Findings: none.

RIPPLE: none

## For the lower layers
- u12-1 and the day 60 page: carry the "tied to the wait" exit prompt and its revised key (hunger while waiting plus energy to play).
- u09-1 and the day 47 page: add the separate V.HBO7 pushing picture (adult narrates, no contact acted out).
- u10-1 and the day 51 page: use the new exit scene (librarian approaching, Bo's adult across the room) and the split prompt.

## Fixed and re-checked
- docs/courses/health-grades-k-to-2/s12.md:68: “The tortilla gives Teo energy to play” meets -> “The tortilla helps Teo stop feeling hungry while waiting and gives energy to play” meets
- `python -X utf8 scripts/unitplan.py check health-grades-k-to-2`: all PASS. days.csv was not edited, so plan.py was not run.

<!-- read-kind delta -->
<!-- read-hashes {"unit:health-grades-k-to-2:9": {"docs/courses/health-grades-k-to-2/s09.md": "e9c5108ba12363bd"}, "unit:health-grades-k-to-2:10": {"docs/courses/health-grades-k-to-2/s10.md": "fa2ed7e3135218ca"}, "unit:health-grades-k-to-2:11": {"docs/courses/health-grades-k-to-2/s11.md": "aba7709859e29e0a"}, "unit:health-grades-k-to-2:13": {"docs/courses/health-grades-k-to-2/s13.md": "07acc489c5ff5535"}, "unit:health-grades-k-to-2:14": {"docs/courses/health-grades-k-to-2/s14.md": "8757861c1183c8a8"}, "unit:health-grades-k-to-2:17": {"docs/courses/health-grades-k-to-2/s17.md": "1d21a22f5781ed44"}} -->
