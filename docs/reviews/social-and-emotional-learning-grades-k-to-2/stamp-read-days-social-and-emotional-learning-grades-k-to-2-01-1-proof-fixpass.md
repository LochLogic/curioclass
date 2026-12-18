STATUS: PASS
Line: days social-and-emotional-learning-grades-k-to-2 1-3

Read in full, in order: courses/social-and-emotional-learning-grades-k-to-2/u01-1/d001.md, d002.md and d003.md, against their section plan blocks, the days.csv rows (goal, shows, check_min, exit, leans_on), items s01-R1, X1 to X3 and P1-1 to P3-1, handbacks.csv, DEFAULTS.md and the people-skill engine. Each day teaches its days.csv goal with its items and hand-offs. Parts run Warm-up, Teach?, Together, Partners, On your own, Exit ticket. Every Together has a `Show:` from the list with a teacher move, and every part's minutes add up for one adult (arithmetic below). Verdict as found: 1 FIRM. Day 3's exit had the teacher tick both steps "per speaker" while 15 pairs speak at once, so the record would hold requests nobody heard. It is fixed. The substance gap on days 1 and 3 (On your own is the unit plan's whole-class circle) is SOFT and listed for the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-and-emotional-learning-grades-k-to-2/u01-1/d003.md:52 | FIRM | one-adult | "Hear one pair closely. Tick both steps in three seconds per speaker during switches." 15 pairs speak at once for 45 s each way, and one adult hears one pair. Ticking the request step for 30 speakers (30 × 3 s = 90 s) marks requests nobody heard, against the record's "Leave unwitnessed work blank". The helper step (where the puppet points) can be scanned; the words cannot. | "Scan every puppet’s point and tick helpers. Tick requests only for the pair heard closely." (done) |
| courses/social-and-emotional-learning-grades-k-to-2/u01-1/d001.md:48 | SOFT | engine | "On your own: entry circle" is a whole-class circle: 30 × 15 s = 7.5 min + 30 s = 8 min. Each child works alone for about 15 s, and no small group is possible. The unit plan sets it. | For the layer above (sec report, item 1). |
| courses/social-and-emotional-learning-grades-k-to-2/u01-1/d001.md:28 | SOFT | engine | The Warm-up is a hook with no retrieval every child shows. It is the course's first day. | None needed. |
| courses/social-and-emotional-learning-grades-k-to-2/u01-1/d001.md:54 | SOFT | one-adult | "Hear one pair closely after four circle turns. Tick each in two seconds during turns." The circle is already over, and "tick each" was unclear (entry ticks, or unheard exits?). E1 is heard from one pair only. | "Hear one pair closely. Finish entry ticks during switches." (done) |
| courses/social-and-emotional-learning-grades-k-to-2/u01-1/d001.md:54 | SOFT | one-adult | The spoken paired exit gives the teacher 2 of 30 answers. | For the layer above (DEFAULTS spoken path). |
| courses/social-and-emotional-learning-grades-k-to-2/u01-1/d002.md:44 | SOFT | handoff | "Gather those who only described" draws the small group from day 1's one-pair sample. The rest get the contrast to all, which the day also does. | None in this file (follows from the spoken exit). |
| courses/social-and-emotional-learning-grades-k-to-2/u01-1/d003.md:46 | SOFT | engine | "On your own: job circle" is again a whole-class circle: 30 × 13 s = 6.5 min + 30 s = 7. Each child works alone for about 13 s. The day 2 early starters are seated near, a small group in name only. The unit plan sets it. | For the layer above (sec report, item 1). |
| courses/social-and-emotional-learning-grades-k-to-2/u01-1/d003.md:52 | SOFT | one-adult | E3 words are heard from one pair. The point is now scanned for everyone. | As above. |

Arithmetic (one adult, 30 children): d001 Partners 3 rounds × 90 s = 4.5 min + 30 s dictation = 5. Exit 45 s × 2 + 30 s = 2. d002 Warm-up 4. Partners 3 × 90 s + 30 s retry + 30 s set-up + 45 s × 2 = 7. On your own 5. Exit 45 s × 2 + 90 s = 3. d003 Partners 2 scenes × 90 s + 90 s feedback + 30 s = 5. Exit 90 s + 30 s = 2. All fit.

Counts: 1 FIRM, 7 SOFT. d001: 0 FIRM, 4 SOFT. d002: 0 FIRM, 1 SOFT. d003: 1 FIRM, 2 SOFT.
Engine verdict per day:
- d001, people-skill: partly. Teach, Together with fingers and a replay move, Partners and the exit run in substance. On your own is the unit plan's entry circle, not solo work. There is no retrieval on the first day.
- d002, people-skill: yes. Warm-up retrieves day 1 with every child retrying. Show (try it on the signal) has a recheck. On your own is solo request practice with the E1 group. The exit is acted and scannable.
- d003, people-skill: partly. Warm-up, Together (cards), Partners and the exit run in substance. On your own is the unit plan's job circle, about 13 seconds of solo work per child.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: see the 1.1 section report, items 1 (s01 circles in the solo slot), 2 (dayshape false order flag: the only report lines naming days 1 to 3) and 3 (spoken paired exits).
Checked / not checked:
- Checked: goals, shows and leans_on against days.csv; check_min against part minutes; handbacks X1 to day 2 On your own 5 and X2 to day 3 Warm-up 5; R1 to day 2 Warm-up; keys; safety; disclosure; At home minutes (16 each, within 15 to 30); teacher words under 300.
- Not checked: printed sides (no Chrome); pictures rendered.
The read found 1 FIRM. Fixed and re-checked:
1. d003.md:52, exit ticks limited to what one adult can witness (helpers scanned for all, requests for the pair heard).
Also fixed (SOFT): d001.md:54, the exit tick line made clear.
Checks after fixes: clean (lesson.py: 0 failures on d001 to d003. dayshape report lists only the false "parts out of the people-skill order" line for each day, a checker bug for the lead.)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:1": {"courses/social-and-emotional-learning-grades-k-to-2/u01-1/d001.md": "d37c89b493b3bbfe"}, "day:social-and-emotional-learning-grades-k-to-2:2": {"courses/social-and-emotional-learning-grades-k-to-2/u01-1/d002.md": "7a0776b573c3c6d4"}, "day:social-and-emotional-learning-grades-k-to-2:3": {"courses/social-and-emotional-learning-grades-k-to-2/u01-1/d003.md": "9ccdd4886c9633f1"}} -->
