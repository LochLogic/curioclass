STATUS: PASS
Line: days math-grade-1 33-36

Read cold: d033 to d036 in full and in order, against their u02-4.md blocks, their days.csv rows, and their items (Ret, P, X, Q, N) with wrongs, handbacks and errors. Every part was timed for one adult and 30 children. Each day teaches its row in the row's order. The exits are the row's own items, and no exit case or numbers appear in the lessons. Hand-offs both ways are consistent: day 32 sends X32, the roster groups run 2, 3, 4, 5 and day 37 starts group 1, and the strips return on days 35 and 36 and are kept for day 39. As found, there were 8 FIRM faults: one exit that skipped the plan's equations, four over-full strip parts, and three At home paths that dropped the retained strips the plan puts at home. All are fixed in the days. The three daycheck lines that remain can only be fixed in days.csv; see Data fixes. The pages agree with the days.csv `shows` order and the plan's order. The only conflict is with the days.csv `opens_min` value.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d033.md:54 | FIRM | content | Plan field 3 E33 says "Read 20 − 7 = □ for each star scene and 18 + □ = 19 for the last". The goal is "relationships their equations express". The day read no equation, so the exit tested less than the plan. | The day now reads each equation aloud: twenty minus seven equals box for both star pictures (not printed), and eighteen plus box equals nineteen for the Exit box. The plan's point, "same equation, the picture decides", is said. The At home line at :69 matches. (fixed) |
| d033.md:36 | SOFT | content | The error E repair said "link the two squares together", which does not show the extras. | Now "link each square to a circle". (fixed) |
| d033.md:42 | SOFT | one-adult | "Each child builds both sides" of 15 = 13 + 1 means two children each count 29 pieces from one pair tray (58 pieces). The plan's 15 = 13 + 2 rebuild had no minutes. | Now one builder a round (at most 29 pieces), partners trade for round 2, and the 13 + 2 rebuild comes at the end of round 1: 4 + 4 + 1 = 9 min. (fixed) |
| d033.md:54 | SOFT | other | The script said "seven red and the rest blue", but the slip prints open and dark stars. | The script now names red as the open stars and blue as the dark ones. (fixed) |
| d033.md:38 | SOFT | rule4 | The practice comparison uses tags (15 tags, 13 clips), and the Exit box uses tags (19 pins, 18 tags). The numbers differ. | Use another object in the practice scene. |
| d034.md:28 | FIRM | timing | 30 s hand-out + 6 rows x about 60 s + collect = about 7 min in a 6-minute part. | Strips now lie face down from before class (:18): 30 s + 6 x 50 s + 30 s = 6 min. (fixed) |
| d034.md:64-70 | FIRM | other | At home skipped the Equality strip ("school only"). Plan field 10 says "On day 34, use six practice minutes for Q". A home child would reach day 39 with no Q evidence. | At home is now 5 fresh try + 6 Equality strip + 9 under the flap + 5 exit = 25 min, with the strip kept for day 35. (fixed) |
| d034.md:42 | SOFT | safety | Match role cards handles pieces after the practice count-back, with no count-back before the exit. Plan field 6 says to count back in the last minute of handling. | Added "Last minute: count pieces back." (fixed) |
| d034.md:38 | SOFT | timing | 3 rounds x 4 min + 1 min count-back = 13 of the stated 14 min. One minute is loose. | Say "about four and a half minutes a round" or state the spare minute. |
| d034.md:38 | SOFT | other | "The student page stays in the folder" while children circle on it, here and in d033:42, d035:50 and d036:40. It means the page is not handed in. | Write "The student page is not handed in." |
| d035.md:28 | FIRM | timing | Return Q: private hand-back of 30 strips + 6 x 30 s + collect is more than 3 min. | Strips now go into folders before class (:18): 6 x 25 s + 30 s = 3 min. (fixed) |
| d035.md:46 | FIRM | timing | Unknown strip: 30 s hand-out + rows timed to fill the 8 minutes (the plan's 80 s each) + collect = 9 min in 8. | Now 30 s + 6 x 70 s + 30 s = 8 min. (fixed) |
| d035.md:66-78 | FIRM | other | At home skipped both strips. Plan field 10 sets the day 35 home path as retrieval 5, Q revision 3, model 5, practice 4, N 8 and exit 5. | At home is now 3 Q revision + 5 fresh try + 5 two equations + 4 same group + 8 Unknown strip + 5 exit = 30 min. (fixed) |
| d035.md:42 | SOFT | other | Partners "choose the picture that shows what happened", but picture-game.md prints one picture a scene. | See the section report. Say "point to the group that moved". |
| d035.md:34 | SOFT | rule4 | The F contrast 15 = □ − 2 comes just before N35f 6 = □ − 3, the same result-first form. This is plan-sanctioned ("Contrast F ... before N") and the numbers differ. | None needed. Note it for the key read. |
| d036.md:28 | FIRM | timing | Return N: 6 x 40 s = 4 min + 30 s collect = 4.5 min in a 4-minute part. | Now 6 x 35 s + 30 s = 4 min. The strips are already in folders (:18). (fixed) |
| d036.md:64-71 | FIRM | other | At home skipped the Unknown strip revision. Plan field 10 says "On day 36, use four practice minutes for the N revision". | At home is now 5 fresh try + 4 N revision + 11 missing starts + 5 exit = 25 min. (fixed) |
| d036.md:46 | SOFT | one-adult | In Discuss starts (10 min) only two pairs share, and 26 children listen for most of 10 minutes. | Add a partner retell of each start between the two shares. |
| d036.md:40 | SOFT | rule4 | In practice, partners invent the setting and actor for a given end and move. This is close to E36's invent-a-story shape. The plan allows it ("fills an adult-started scene") and the numbers differ. | None needed. |

Counts: 8 FIRM, 11 SOFT. Day 33: 1 FIRM, 4 SOFT. Day 34: 2 FIRM, 3 SOFT. Day 35: 3 FIRM, 2 SOFT. Day 36: 2 FIRM, 2 SOFT.
Items whose printed task or key changed: none. The added equations are spoken only, and the home strips are the same printed strips.
Data fixes for the lead (these clear the three remaining daycheck lines):
- days.csv day 34: opens -> "Equality strip; Model unknown roles", opens_min 10 -> 16.
- days.csv day 35: opens -> "Return Q; Model two equations", opens_min 10 -> 13.
- days.csv day 36: opens -> "Return N; Restore a start", opens_min 10 -> 14.
- days.csv notes for days 33 to 36: remove the sentence repeated three times.
For the layer above: see the section report (s02.md U3 exits for days 33, 35 and 36 against items.csv; U10 home path of 35 min against DEFAULTS 15 to 30). Otherwise none.
Checked / not checked:
- Checked: every part's minutes for one adult and 30 children (Synthesis 6 x 45 s + 30 s = 5 min; exit judging 30 x 30 s = 15 min after class; 45-second pair turns inside 4 to 5 minute rounds); roster rotation; hand-backs against handbacks.csv; At home lengths; safety lines; no family or money disclosure; the story numbers against items; the day 19 and day 20 retold stories against those days.
- Not checked: a blind solve of every item (that is the key read). The gate was not run.
The read found 8 FIRM. Fixed and re-checked:
1. d033: the exit now reads the plan's equations aloud.
2. d034: Equality strip timing now adds to 6 min.
3. d034: the Equality strip is now part of At home.
4. d035: Return Q timing now adds to 3 min.
5. d035: Unknown strip timing now adds to 8 min.
6. d035: Q revision and the Unknown strip are now part of At home (30 min).
7. d036: Return N timing now adds to 4 min.
8. d036: the N revision is now part of At home (25 min).
daycheck.py after fixes: d033 clean. d034, d035 and d036 each still print one line: "the parts after the warm-up do not add to the opening's 10 min in days.csv". Only the days.csv opens and opens_min changes above can clear these. Reordering the parts would break the days.csv `shows` order and the plan's order. No other FAIL lines.

<!-- read-hashes {"day:math-grade-1:33": {"courses/math-grade-1/u02-4/d033.md": "895ce2ea08a23be0"}, "day:math-grade-1:34": {"courses/math-grade-1/u02-4/d034.md": "27ee5c23d4f8d3f4"}, "day:math-grade-1:35": {"courses/math-grade-1/u02-4/d035.md": "2ffb6a9243248a9a"}, "day:math-grade-1:36": {"courses/math-grade-1/u02-4/d036.md": "73f25cdb250ab0df"}} -->
