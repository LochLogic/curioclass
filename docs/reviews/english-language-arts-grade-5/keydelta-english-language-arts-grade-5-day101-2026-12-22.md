STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-grade-5:102, section:english-language-arts-grade-5:3.3, section:english-language-arts-grade-5:3.4, unit:english-language-arts-grade-5:3, ss:english-language-arts-grade-5, day:english-language-arts-grade-5:95

Change read at commit adca7350b.

- Section 3.3: the plan's retry, minutes and marking line match the page. The opener cues now cover what both writers saw and a detail from each. Cue and record is 30 seconds in the opener and in the 39 minutes.
- Day 102: C1 to C3 are per student and the C4 script is per room in materials, print and materials.csv (used 101 and 102). The Return part reopens them for the day 101 priority. Rereading C4 takes under half a minute of the five for corrections. No exit question or answer is touched.
- Section 3.4: the plan promises the day 101 priority is corrected on day 102. The page now makes that possible. No plan change is needed.
- Unit 3 and s03.md line 386: unchanged since my first read, and still true.
- Day 95: unchanged since my first read, and passes as reported there.

| Place | Kind | What is wrong | Exact fix |
|---|---|---|---|
| u03-3 opener, "Use the C leaves only during the check." | SOFT, missed in my first read | Days 101 and 102 reopen them after the check. | "Keep the C leaves sealed until the check." |
| days.csv day 101 "Issue C1 to C3 only during the check." and ledger.csv "Issue C1 to C3 at 101 only." | SOFT | Same old wording, now behind the day 102 reopening. | "Keep C1 to C3 sealed until the check." and "Keep C1 to C3 sealed until 101. Reopen on 102 for corrections." |

Counts: 0 FIRM, 2 SOFT. Both can wait; neither fails a node.
Day 102 was read as a change, not in full. Not checked: gate.py, lesson.py, print layout.
