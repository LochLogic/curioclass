STATUS: PASS
Line: days science-grade-2 52-59

I read days 52 to 59 in full, in order, with the pieces each one leans on. I judged them against the section plan, s05.md, the days.csv rows, items.csv (s05-X52a to s05-X56h, s05-E1 to E16, c1-M57a to c1-X59i), DEFAULTS.md, ENGINES.md and the `dayshape.py shape` output. The retrofit runs its engines in substance, not just in name, and every day header reads `version: retrofit draft 2026-12-15`.
- Day 52 (`investigation`, apply): the Warm-up sketches the day 50 line from memory and holds the error A repair. The Teach has `Show: cards`, with scanning and a reteach for any dark-and-dry pairing. On your own runs 9 minutes, and the day 51 error B group meets then. The exit uses fingers for every child, and Tomorrow carries C and D forward.
- Day 53 (`explicit`, explain): the Warm-up holds the C repair and a sketch from memory. Together has `Show: boards` with a reteach. On your own runs 13 minutes, and the error D group meets then. The exit is every child's signal, and Tomorrow carries B forward.
- Days 54, 55, 57 and 58 are check days and run their check shape.
- Days 56 and 59 run `respond`: a sort with `Show:` and a redirect, groups with the teacher visiting each, On your own of 10 and 13 minutes, and an exit every child files.
The days.csv goals, items, exits and hand-offs were all kept. I found two FIRMs and fixed both: one is a one-adult gap on day 54, the other a missing preparation step on day 55.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/science-grade-2/u05-2/d054.md:27,35 | FIRM (fixed) | one-adult | Only "the other 15" (tables 4 to 6) had named work during the 12 observation minutes. Tables 1 to 3 run in three 4-minute windows, so each of those 15 children spends 12 - 4 = 8 minutes outside their window with nothing to do: 15 x 8 = 120 child-minutes unsupervised, while the one adult is watching 15 x 30 s = 7.5 min inside the windows. The plan (u05-2.md:98) says "Waiting children graph day 52". | Windows part now reads: "Everyone not at a window, all 15 of tables 4 to 6 and each child of tables 1 to 3 before and after their own window (8 minutes each), draws [[s05-E4]] alone from day 52 (5 minutes), then adds color symbols." Graph part now reads: "Everyone checks [[s05-E4]]: bars up from the shared zero line, one square a centimeter, three condition labels. Anyone not finished completes it." |
| courses/science-grade-2/u05-2/d055.md:17,31 | FIRM (fixed) | handoff | The first 15 children enter their final line ([[s05-E13]], days.csv goal "Complete the two-week plant record") "from the measured photograph of their own plant". No page says who takes that photograph or when, and it has to be dated day 55. As written, half the class cannot answer E13. | Before class now adds: "Before class today, photograph each of the nine plants of tables 1 to 3 beside a ruler with zero at the soil, the plant's label and today's date in view, and print one copy for each child who read that plant." |
| d052.md:6 | SOFT | other | The materials list names "the exit cards" twice. | Delete the first "the exit cards,". |
| d052.md, d053.md | SOFT | timing | Both days run 40 minutes against the unit plan's 35-minute budgets; the frame allows 35 to 40. Counted once, in the section report. | None. |
| d054.md:29, d055.md:33 | SOFT | other | "Moves and wipe-down" sits after the windows, but the moves happen between them. | Optional: say "between windows". |
| d056.md:37 | SOFT | one-adult | The retry asks have no slack: six asks (A 2, B 2, C 1, D 1) in 6 minutes is 60 s each, including the read and the scan. | Optional: 45 s each for C and D. |

Counts: 2 FIRM, 4 SOFT. Per day: d052 0 FIRM, 2 SOFT; d053 0 FIRM, 1 SOFT (the shared timing note); d054 1 FIRM, 1 SOFT; d055 1 FIRM, 1 SOFT (the moves note shared with d054); d056 0 FIRM, 1 SOFT; d057, d058 and d059 none.

Retrofit verdict per day:
- d052, investigation (apply), better: the comparison-card check before the groups measure, a named B group, and an exit with every child's fingers replace talk-only checks.
- d053, explicit (explain), better: it starts from the class table, the boards check every child on the Day 7 oats, there are 13 solo minutes with the D group, and every child shows the exit.
- d054, check, same: the check shape is unchanged; the fix makes the waiting children's work explicit.
- d055, check, same: the check shape is unchanged; the preparation step is now named.
- d056, respond, better: a `Show: cards` sort with a redirect, groups of three minutes, a 10-minute solo retry, and the exit mat collected from every child.
- d057, check, same: paper check, timings match days.csv.
- d058, check, same: paper check, timings match days.csv.
- d059, respond, better: retrieval sketch and finger sort, a 13-minute solo retry, and four exits every child files.

Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: as in the section report. In s05.md field 5, exit rows 52 (chive, May 2/4) and 56 (radish) disagree with days.csv and items s05-X52a/b and X56a/b (sage and chive; spinach). The 35-minute budgets for days 52 and 53 predate the 40-minute retrofit.
Checked / not checked:
- Checked: the four invariants and part order on every teaching and respond day; floors (`shape`: investigation On your own at least 4 and Warm-up at least 3; explicit Warm-up 3 to 7, Teach and Together 10 to 14, On your own at least 10, Partners at most 6; respond On your own at least 10); the minutes of every part summed against days.csv `shows` (54, 55, 57 and 58 match exactly); one-adult arithmetic (d052 watched readers 6 x 30 s = 3 min inside two 3-minute rounds; d054 and d055 15 x 30 s = 7.5 within 12; d056 4 x 3 = 12; d059 3+3+4+2+1 = 13; marking loads 30 x 20 s to 30 x 3 min); at home 30 to 45 minutes; keys (all right); safety; no disclosure asks.
- Not checked: the d051 and 5.1 pieces beyond the cards these days reuse; print rendering.
The read found 2 FIRM. Fixed and re-checked:
1. d054.md: named solo work (E4) for every child outside a window, and turned the Graph part into a check for everyone.
2. d055.md: Before class now says who photographs the nine first-group plants, when, and how.
Checks after fixes: clean. lesson.py shows 0 failures (d054 teacher 471 words, d055 509 words, under 525); the only lines are the existing NOTEs on respond groups. Neither `dayshape.py report --verbose` nor `--plans --verbose` names days 52 to 59.

<!-- read-hashes {"day:science-grade-2:52": {"courses/science-grade-2/u05-2/d052.md": "d456a8fe6f6ae142"}, "day:science-grade-2:53": {"courses/science-grade-2/u05-2/d053.md": "7a993a462a66fb5c"}, "day:science-grade-2:54": {"courses/science-grade-2/u05-2/d054.md": "c1804d83a4825fe2"}, "day:science-grade-2:55": {"courses/science-grade-2/u05-2/d055.md": "a3fb1d98ec89c3bf"}, "day:science-grade-2:56": {"courses/science-grade-2/u05-2/d056.md": "4d9832748b88231c"}, "day:science-grade-2:57": {"courses/science-grade-2/u05-2/d057.md": "bcdfb1d6d72a96dc"}, "day:science-grade-2:58": {"courses/science-grade-2/u05-2/d058.md": "b21c8c8c492b2c3b"}, "day:science-grade-2:59": {"courses/science-grade-2/u05-2/d059.md": "37d3f6d9b8040baf"}} -->
