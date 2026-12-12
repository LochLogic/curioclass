STATUS: PASS
Small-change read of unit:health-grades-k-to-2:1, :3, :4, :5, :6, :7

## unit:health-grades-k-to-2:1 (s01.md)
Changed: the family notes now carry a [date]/[fecha] placeholder, with an instruction to insert day 3's date (week 3 weekly, week 16 twice weekly). Verdict: PASS. Week 3 matches days.csv (day 3, school day 13). Week 16 matches the scope's twice-weekly rule for kindergarten (weeks 15 to 28, week 14 + ceil(3/2) = 16), and it is two weeks after the week-14 send.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit:health-grades-k-to-2:3 (s03.md)
Changed: the day 18 timing (11 observations in class and 19 in the routine; 1 minute to collect, then 5 to respond) and the §7 response wording. Verdict: PASS. Day 18 adds to 1+3+3+6+11+1+5 = 30. 11 + 19 = 30 children, the same total as before. §7's "final 5 minutes" matches §5.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| s03.md:80 | SOFT | "On a tie use care" is terse. "Care" means the kind-act step (item 5), but the line does not say so. | none |

## unit:health-grades-k-to-2:4 (s04.md)
Changed: the Unit 3 handoff is now marked as planned only, with "Supply the message again on day 20." Verdict: PASS. This matches day 20 in days.csv (rehearsal using the I-statement words) and s03.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit:health-grades-k-to-2:5 (s05.md)
Changed: the Builds-on links are now planned only, with a Kit garden fallback. The Ari scene now has three separate adults. The Lou scene now uses a welcome-song surprise and a greeting arm hold that continues. Items 1b, 2a and 2b, the look-fors for 2b, error E and the E response were reworded to match. Verdict: PASS. Kit's garden model exists (s04 §1, u05-1). The items, error letters, look-fors and response all agree with each other. Day 26 still matches days.csv (point to "tell" and to a helper).

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| s05.md:38 | SOFT | "That person" has no clear antecedent, because the greeting's holder is never named. | none |
| s05.md:36 | SOFT | The studio-visitor distractor for 1b has no error letter. | none |

## unit:health-grades-k-to-2:6 (s06.md)
Changed: the day 32 timing line was rewritten, the 5a prompt now names an announcement and offers three sound options, and the 5c scene now has both hands on the line plus an overshirt. Verdict: PASS. 3+4+7+4+4+3+5 = 30, which matches the day length and the §8 line 96 breakdown (25 + 5). The old figure of "20-minute check" is gone.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit:health-grades-k-to-2:7 (s07.md)
Changed: the day 37 and 38 timings now use 75 seconds per hearing. Day 38 hears eight children, and the routine books 15 minutes for the other twelve. Item 4 now has an alternate route (leave at once and keep telling), with refusal and repetition sampled on day 40. Verdict: PASS. Day 37: 2+6+5+12.5+4.5 = 30, and 10 x 75 s = 12.5 min. Day 38: 2+10+2+11+5 = 30, and 8 x 75 s + 1 = 11. 12 x 75 s = 15. 10 + 8 + 12 = 30, which matches days.csv (a third on day 37 and the rest on day 38). Per hearing, 20 + 45 + 10 = 75 seconds.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| s07.md:59 | SOFT | Item 4's alternate route samples refusal and repetition on day 40, a course-level respond day, rather than within the unit. This fits §8 ("Group other unfinished steps on day 40"), but it puts evidence outside the unit's check. | none |

RIPPLE: yes. The lower layers below need to pick up the s05 scene rewrites and the s07 day 40 sampling.

## For the lower layers
- u05-1 and the day 26 page need to show the Ari scene's three separate adults (the secrecy adult, the studio visitor and the teacher who handled the spill) and the new Lou scene (welcome-song surprise, greeting arm hold that continues).
- The day 40 page needs to include safe-cue sampling of refusal and repetition (stop gestures accepted) for children who took the item 4 departure route on day 38.
- The day 18 page (s03) needs the timing of 11 children in class, 1 minute to collect, then 5 minutes to respond.
- The day 37 and 38 pages (s07) need the 75-second hearing timings.
- The day 32 page (s06) needs the 30-minute split and the new 5a and 5c prompts.

## Fixed and re-checked
none. Ran `python -X utf8 scripts/unitplan.py check health-grades-k-to-2` anyway: every file passes.

<!-- read-kind delta -->
<!-- read-hashes {"unit:health-grades-k-to-2:1": {"docs/courses/health-grades-k-to-2/s01.md": "549cf566b783b34f"}, "unit:health-grades-k-to-2:3": {"docs/courses/health-grades-k-to-2/s03.md": "f1d7118261a54eae"}, "unit:health-grades-k-to-2:4": {"docs/courses/health-grades-k-to-2/s04.md": "3ec2a0c30a429078"}, "unit:health-grades-k-to-2:5": {"docs/courses/health-grades-k-to-2/s05.md": "3a4d3e92df116efd"}, "unit:health-grades-k-to-2:6": {"docs/courses/health-grades-k-to-2/s06.md": "4c27b3f50578aaf4"}, "unit:health-grades-k-to-2:7": {"docs/courses/health-grades-k-to-2/s07.md": "374e154f873265c3"}} -->
