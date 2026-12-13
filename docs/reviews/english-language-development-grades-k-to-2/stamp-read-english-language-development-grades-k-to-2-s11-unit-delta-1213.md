STATUS: FAIL
RIPPLE: yes: sections and days 270, 271 (conference staffing and turn length) and the record sheet's marking scale

Line read: delta unit:english-language-development-grades-k-to-2:11

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s11.md:60 | FIRM | Conference turns are now 100 seconds each (45 place, 45 recount, 10 mark) and the block needs two trained listeners split ten and five. days.csv 270 note (copied at s11.md:156): "the teacher hears about 15 talk tasks, about a minute each, while the others work". The plan contradicts the ledger row it copies. Arithmetic itself is right: 15 x 100 s = 25 min; 10 x 100 s = 16:40 within 18; day 270 2+4+2+2+18+2 = 30, day 271 3+18+6+3 = 30. | Not fixable in the plan without returning to one-minute turns the fix job judged too short, which would make the part unable to run honestly. Left; listed for the layer above. |
| s11.md:66, 107 | SOFT | Marking scale is now "shown / shown with help / not yet seen" (the K-2 band default) while the copied ledger row (s11.md:156) says "seen" or "not yet". Meaning maps cleanly (shown = seen, not yet seen = not yet); respond-day grouping still works. | Upper sources disagree; listed for the layer above. |
| s11.md:74 | none | Day 253 exit: new two-fact message (role first, then place) and look-for "Places: hill by path behind tents. Roles: guide counts packs". Fits goal "Fill a text map grouped into places and roles" and note "Model: text map, grouped into places and roles". | none |
| s11.md:125 | SOFT | "Rights for both sets are source to check" sits right after naming Curio Class originals; "both sets" is unclear (host records and photo cards?). | Name the two sets. |
| s11.md:60 | SOFT | "Only today's speakers see the silent build and finished map" sits beside the whole-class "2 for the silent map"; reads as a constraint on who watches, workable but terse. | Say the non-speakers' view is screened during the build. |

## Fixed and re-checked
none

## For the layer above
- days.csv day 270 and 271 notes and frame.md (lines 24, 276): "the teacher hears about 15 talk tasks, about a minute each". The plan now counts 100 s per visit (two oral items) and needs two trained listeners per 18-minute block (one listener needs 25 minutes). Owner call: allow a second listener / longer conference time on the check days, or cut what the talk task asks (which must still cover each part of each code).
- days.csv notes on the check days (and the copied ledger rows in this plan's appendix) say the paper sheet marks "seen" or "not yet", and the respond-day note groups from "not yet" cells. The plan now uses the K-2 band scale (DEFAULTS.md, scripts/defaults.py: "shown, shown with help, not yet seen"). The two upper sources disagree; owner call to bring the days.csv notes (and frame.md lines 95 and 251) to the band scale.

## For the layers below
- Day pages 270 and 271: two listener stations, duplicate materials, screened views, rosters of ten and five, extended turns on the smaller roster; record sheet with three-mark scale and blank unobserved cells.

## Checked / not checked
Checked: every changed hunk in context (sections 5, 7, 10 and the goal-map row 253), minutes re-added for 270 and 271 and the per-visit arithmetic, day 253 against days.csv goal and note, copied ledger rows 270 to 272, DEFAULTS.md marking scale. Not checked: unchanged lines, host pictures, rights records.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:11": {"docs/courses/english-language-development-grades-k-to-2/s11.md": "4337034b1db6519b"}} -->
