STATUS: PASS
Line: days math-kindergarten 1-5

I read courses/math-kindergarten/u01-1/d001.md to d005.md in full and in order. I read each against its section plan block in u01-1.md, its days.csv row (all columns), its items, wrongs and handbacks rows, and the pieces each day names. Each day teaches its row's goal in the plan's order. Frontmatter materials match days.csv supplies word for word. The timed parts match check_min and add up to 60. Every exit and end item is the row's, and no lesson case reappears on an exit: practice and models use five loose pieces, three cubes or three blocks, while the exits use four buttons, four crayon pictures, four boxes, four cars and a choice among leaf trays. Hand-offs work both ways: each day's Tomorrow names the errors on its exit (A or B, then A or C, then A or D, then A or B, then F), and the next day's Return and repair handles exactly those. Timing, one adult and 30 children:
- Partner turns: 15 pairs at once x 2 x 45 s = 1.5 minutes.
- Exit: 1 + 2 + 6 x 0.75 + 0.5 = 8 minutes.
- Return and repair: 1 + 1 + 2 + 1 = 5 minutes.
- Day 1 hook: scanning 15 pairs x 20 s = 5 of the 8 minutes.
- Guided pairing on days 2 to 5: model and puppet about 1, fix turns 1.5, practice 1.5 running alongside the six-child listening of 6 x 45 s + 30 s = 5, so about 8.5 of 10 minutes.
- Washing: 30 x 45 s = 22.5 minutes inside the 25-minute window.
Every child's spoken count is heard once by day 5. One FIRM fault: days 2, 4 and 5 left out the handwashing that their days.csv safety cell requires. It is fixed. Verdict: PASS after the fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d002.md:46, d004.md:42, d005.md:42 | FIRM | safety | Days 2, 4 and 5 handle shared pattern blocks, solids and cubes, but had no handwashing step. Their days.csv safety cell says "After shared turns, stagger washing with soap during exploration and Guided pairing. Allow 30 turns of 45 seconds at a supervised sink", and plan field 6 "Handling" says the same. Days 1 and 3 had the step; these three days contradicted their own rows. | FIXED: added the day 3 paragraph at the top of each day's 20-minute part: "Supervise trays and keep tools out of mouths. Five minutes in, stagger washing after each last shared turn. Allow 30 turns of 45 seconds with soap and towels through Guided pairing. Schedule listeners around washing. Use individual paper afterward or throughout if needed." Arithmetic: 22.5 minutes of turns fits the 15 + 10 = 25 minutes from minute 5 of the long part to the end of Guided pairing. |
| d001.md:64 | SOFT | one-adult | "Uncover only at each child's turn. Read [[s01-X1]] aloud at each turn" reads as 30 separate turns. Line 66 has 24 children work together for two minutes. The same wording appears on days 2 to 5 ("exactly as each turn begins"). | Change to: "Read [[s01-X1]] aloud once to the 24 as they uncover together, then again at each of the six turns." |
| d001.md:66 (same on d002.md:68, d003.md:66, d004.md:68, d005.md:72) | SOFT | one-adult | After their two minutes, the 24 have nothing to do while the teacher hears six children for 4.5 minutes. | Add: "The 24 then fold their slips away and look at books or draw on scrap paper until collection." |
| d002.md:58, d003.md:62, d004.md:62, d005.md:62 | SOFT | one-adult | The teacher hears six children one at a time while sink turns are still running. That works only if the sink is in sight. | Add "at a table in sight of the sink" after "Hear the rotating six". |
| d004.md:46 | SOFT | timing | In "Build with solids", 5 + 5 + 10 minutes already make 20, so the K4-1 model only fits if it sits inside the last ten minutes. The page does not say so. | Move "Model [[s01-K4-1]]" and its steps after "In the last ten minutes," or write "Open the last ten minutes with [[s01-K4-1]]." |
| d005.md:72 | SOFT | handoff | The set-up for the day 6 repair ("Prepare five jumbled blocks ... every block in reach") sits inside the day 5 exit part, which is not where a teacher will look for it. | Move those three sentences to "Tomorrow". |

Counts: 1 FIRM, 5 SOFT. Per day: day 1, 0 FIRM, 2 SOFT; day 2, 1 FIRM (washing), 0 SOFT of its own (shares the d001 exit and listening SOFTs); day 3, 0 FIRM, 0 SOFT of its own (shared); day 4, 1 FIRM (washing), 1 SOFT; day 5, 1 FIRM (washing), 1 SOFT. The one FIRM is counted once and covers three files.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none beyond the section report (the s01.md U3 day 5 spoken ask differs from items.csv s01-X5).
Checked / not checked:
- Checked: each day against its plan block and days.csv row (goal, kind, code, supplies, safety, timed parts, exit); rule 4 (exit cases against every model, practice, repair and center); timing and one-adult arithmetic for every part; the listening roster against record.md; the Return and repair slots against handbacks.csv; Tomorrow and next-day hand-offs; At home minutes (30 each day); piece sizes for choking risk (all large cut paper, about 1.3 to 1.5 in); no disclosure of family, home or money.
- Not checked: a full solve of every item key (left to the blind key read); the source lesson text.
The read found 1 FIRM. Fixed and re-checked:
1. Handwashing added to d002.md (line 46), d004.md (line 42) and d005.md (line 42), the same wording as d003.md. daycheck.py re-run: clean.
daycheck.py after fixes: clean

<!-- read-hashes {"day:math-kindergarten:1": {"courses/math-kindergarten/u01-1/d001.md": "b318b0c7c9bdc721"}, "day:math-kindergarten:2": {"courses/math-kindergarten/u01-1/d002.md": "afa62033e2eeeace"}, "day:math-kindergarten:3": {"courses/math-kindergarten/u01-1/d003.md": "b3b647c37f775ced"}, "day:math-kindergarten:4": {"courses/math-kindergarten/u01-1/d004.md": "b30d6dbaf44eecba"}, "day:math-kindergarten:5": {"courses/math-kindergarten/u01-1/d005.md": "847e3c914f9b1065"}} -->
