STATUS: PASS
Line: unit theater-grades-9-to-12 6

**This is a small-change read** of the three swaps in `reads/theater-06-small2.md`. The plan is byte for byte the output of that `fix2.py`. The reader who wrote the swaps also did this check, so it is not a fresh pair of eyes. All three are in place and nothing in how the unit runs is contradicted. One heading is now out of step with the new rule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:125 | SOFT | wording (left behind by the last fix) | The form's heading says "new students only", but line 145 now also gives it to a student who took Level 1 here and missed days 159 and 160. Line 145 is explicit, so a teacher can still act on it. Unit 11 has the same pair of lines (s11.md:148 and 182). | Change "(new students only; 35 minutes; day 162," to "(new students, and a student who took Level 1 here but missed days 159 and 160; 35 minutes; day 162," |

Counts: 0 FIRM, 1 SOFT.

For the layer above: none
For the layers below: none

The fix is in `tmp/r2-read-th06/fix3.py <in> <out>`, run on a copy: 1 swap, unitplan.py check passes. It is optional.

Checked, swap by swap:
- **"a box the teacher read" (line 172):** now fits both full-path reads (two drafts on day 161, Line and Cue on day 163) and the one short-path read. An empty box not yet read is no longer called a gap.
- **Student who missed both days (line 145):** the form's day, clock and late rule are the new student's (lines 165, 185, 188, 189), so no new minutes are needed. "For the record only" keeps the bar and placement of line 162 to new students, and agrees with its last sentence. The form counts toward the three an evening of line 179; the lines for more forms (184) cover any extra.
- **Roster (line 170):** "the parallel forms" now takes in both kinds of student and agrees with line 145.
- Pages opened: none; no swap makes an outside claim.

Not checked: section plans, days, items (none written).

unitplan.py check: 0 failures on s06.md.

<!-- read-hashes {"unit:theater-grades-9-to-12:6": {"docs/courses/theater-grades-9-to-12/s06.md": "4fcb04f3815103a4"}} -->
