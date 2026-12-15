STATUS: PASS
Line: days health-grades-k-to-2 1-5

Read cold: courses/health-grades-k-to-2/u01-1/d001.md to d005.md in full, in order, with the pieces they lean on, against the section plan, s01.md, days.csv, items.csv, handbacks.csv, DEFAULTS.md and ENGINES.md. Found: days 1 to 4 run people-skill in substance: each Together carries a closed-list `Show:` with a real teacher move (check every row or card, scan every child, model and repeat), Partners runs 8 to 10 minutes of rehearsal, On your own is 5 to 13 minutes of drawing a K child can do alone with the small group named from the last exit (A, E, B), and every exit is a paper half slip all 30 answer. Day 5 is a sound check (15 timed minutes, simultaneous marks, five-minute re-rehearsal). Found 3 FIRM kinds across days: Warm-ups on days 1 to 4 had no move every child shows (I1); days 2 to 5 never named the earlier exit they hand back (4 lesson.py FAIL pairs); day 5's student page was 102 words a student reads (FAIL). All fixed inside the 450-word cap; facts, safety and sensitivity are right.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d001.md:31 | FIRM | engine | I1: the Warm-up asked the hook question and heard a few; no move every child shows | Added "Everyone mimes one idea at once. Show: try it on the signal. Scan every child and name three ideas back. Mime washing beside any child who is stuck." Done |
| d002.md:29 | FIRM | engine | I1: "Review day 1. [[s01-P2-1]]. Expect washing." heard a few | Now "[[s01-P2-1]] Everyone holds up the body match. Show: cards. Scan every card. If fewer than most show washing, point to the heart again." Done |
| d003.md:29-31 | FIRM | engine | I1: the 5-minute Warm-up was the C repair with "Listen for the next ringer"; no retrieval every child shows | P3-1 now asked first with "Show: fingers. One for only Sol, two for Sol and the next ringer. Scan every hand. Anyone showing one joins the C group."; the repair follows, "then all retry". Done |
| d004.md:31 | FIRM | engine | I1: "Accept the thought cloud for mind" heard a few | Now "Show: fingers. One for body, two for mind, three for friends. Scan every hand. If fewer than most show two, point to the cloud again." Done |
| d002.md:51, d003.md:31, d004.md:59, d005.md:46 | FIRM | handoff | lesson.py FAIL x 8: days 2 to 5 returned "day 1 work", "day 2 exits", "day 3 slips", "day 4 slips", so no day names the exit it hands back (s01-X1a/b to X4a/b, handbacks.csv) | Each now returns "the day N exit tickets face down" in the handbacks.csv part (On your own, Warm-up, On your own, Rehearse). Done |
| d005.md:11, 28, 82-88 | FIRM | mechanical | lesson.py FAIL: student page 102 words a student reads (15 end stems), cap 60 | Stems print once on panels.md under each story (word for word); the student page keeps the I-can line and "Mark your answers on the story sheet."; Set-up reads "Answer only on the story sheet."; print line "One student page and one tabloid story sheet per child." Done |
| d002.md:31-39 | SOFT | timing | Teach (2 min) holds the why, the moments and a full sink demonstration with a 20-second scrub; Together (1 min) holds a full dry wash (about 40 s with the 20-second scrub) and a repeat if between-fingers is missed: 40 s + 40 s = 80 s > 60 s | Give Together 2 minutes from the 13-minute On your own (still above the 5-minute floor) in the plan and day |
| d002.md:43-51, d004.md:52-59 | SOFT | one-adult | The default path has an adult at each of two sinks while 28 children work at seats; the one-adult route (opener) moves 14 washes (14 minutes) outside the period | As the section report: lead with the one-adult route |
| d005.md:42 | SOFT | one-adult | Collect and tally: 30 sheets x 8 s = 240 s of the teacher scanning with no named task for 29 kindergartners | Name a seated task for those 4 minutes (rest heads and hum the song, or look at a book) |
| d005.md:35 | SOFT | key | Item 2c's read-aloud options describe the right picture at length ("rubbing all over including backs, between fingers and under nails") against "still hands" and "drying": a length cue | Read all three options in equal short words ("still hands", "rubbing all over", "drying") |
| d005.md:22, 32 | SOFT | one-adult | "One scribe per child needing one" assumes extra adults (s01.md field 5: "Arrange scribing support") | Name the one-adult case: the teacher scribes for one child per item after reading it, the others marking at once |

Counts: 9 FIRM (in 3 kinds), 5 SOFT. Per day: day 1, 1 FIRM, 0 SOFT; day 2, 2 FIRM, 2 SOFT; day 3, 2 FIRM, 0 SOFT; day 4, 2 FIRM, 1 SOFT (shared with day 2); day 5, 2 FIRM, 3 SOFT.
Engine verdict per day:
- Day 1, people-skill: yes. A sort taught, checked on cards, rehearsed in pairs, drawn alone, transferred to a new worried character.
- Day 2, people-skill: yes. Model wash, everyone tries on the signal, every child washes with feedback, A group in On your own, three-mark exit.
- Day 3, people-skill: yes. Words-only Teach kept within days.csv limits; strip rehearsal in pairs; E group in On your own; missing-step exit.
- Day 4, people-skill: yes. Bedtime list checked on cards, independent wash recorded before correction, B group, new-scene exit.
- Day 5, check: yes. Five unseen stories, 15 timed minutes, marks at once, five-minute re-rehearsal, gaps to day 13.
Items whose printed task or key changed: none (stems moved onto panels.md word for word).
Data fixes for the lead: none.
For the layer above: scripts/dayshape.py flags all four teaching days "parts out of the people-skill order" though they run Warm-up, Teach, Together, Partners, On your own, Exit ticket exactly as engines.csv says: the alone-then-partners swap in check_block reverses Partners and On your own before matching. Swap only when the engine puts On your own first (exact change in the section report).
Checked / not checked:
- Checked: minute sums (30 each); people-skill floors (Partners 8, 10, 8, 10 min against 7.5; On your own 6, 13, 5, 13 against 5); Teach under 8 min; every exit's timing (day 1: 1 + 3 + 0.5 + 1.5 = 6; day 2: 3 x 1; day 3: 2 x 2; day 4: 2 x 1); day 5 item timing (3 x 40 s, 4 x 60 s, 4 x 45 s, 3 x 60 s, 2 x 90 s = 15 min); pair turns (6 x 45 s = 4.5 min in 8); sink turns (9 + 6 pairs at 1 min on two sinks); after-class marking (30 x 30 s = 15 min); handbacks.csv `where` parts; day 3 against the days.csv sensitivity note (once, words only, opt-out with another adult, disclosure steps, no later item asks the names); CDC and NHLBI facts; At home minutes (22, 20, 18, 21, 25).
- Not checked: keys beyond 2c (none looked wrong); pictures beyond labels; printed sides (no browser).
The read found 9 FIRM. Fixed and re-checked:
1. d001.md Warm-up: `Show: try it on the signal` with a move.
2. d002.md Warm-up: `Show: cards` with a reteach move.
3. d003.md Warm-up: `Show: fingers` that picks the C group.
4. d004.md Warm-up: `Show: fingers` with a reteach move.
5. to 8. d002.md, d003.md, d004.md, d005.md: each returns "the day N exit tickets face down".
9. d005.md: stems moved to panels.md; student page 16 words.
Words trimmed to stay at or under 450 (d001 447, d002 449, d003 450, d004 448, d005 448), cutting only repeated or optional lines. The "Students 18 or older" sentence was cut from d001's Before class.
Checks after fixes: clean (lesson.py 0 failures on d001 to d005; NOTEs only, for days 6 and 13 not yet written; `dayshape.py report` lines on days 1 to 4 are the checker fault above).

<!-- read-hashes {"day:health-grades-k-to-2:1": {"courses/health-grades-k-to-2/u01-1/d001.md": "028ee286f58bac9c"}, "day:health-grades-k-to-2:2": {"courses/health-grades-k-to-2/u01-1/d002.md": "c9449cdcf8f8ba1e"}, "day:health-grades-k-to-2:3": {"courses/health-grades-k-to-2/u01-1/d003.md": "fb1686c76b9d40f3"}, "day:health-grades-k-to-2:4": {"courses/health-grades-k-to-2/u01-1/d004.md": "6f23d7971ca914f0"}, "day:health-grades-k-to-2:5": {"courses/health-grades-k-to-2/u01-1/d005.md": "1046485320c61261"}} -->
