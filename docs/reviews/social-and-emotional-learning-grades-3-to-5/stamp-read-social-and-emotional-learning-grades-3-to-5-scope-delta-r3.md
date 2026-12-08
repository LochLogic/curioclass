STATUS: PASS
RIPPLE: none
Line: delta ss:social-and-emotional-learning-grades-3-to-5 (final re-check of the fix)

I checked the fix in /tmp/delta/sel-fix.diff: the new day 22 note in data/plans/social-and-emotional-learning-grades-3-to-5/days.csv and the new item 4 of "For the lead" in docs/courses/social-and-emotional-learning-grades-3-to-5/scope-and-sequence.md. (1) Against frame.md: unit 3's row (line 195) runs the gratitude wall from session 1 to session 9 (weeks 11 to 15), closing before the Check. Unit 8's row (line 200) starts the team project on session 1 and closes it on session 8 (weeks 6 to 9, four weeks), before the Check. The new text says both of these. (2) Against days.csv: unit 3 is days 22 to 32. Sessions 1 to 9 are days 22 to 30 (school days 54 to 74, weeks 11 to 15), group 3 is days 28 to 30, day 30's note closes the wall, and the Check is day 31. Unit 8 is days 75 to 84. Sessions 1 to 8 are days 75 to 82, group 2 is days 79 to 82, day 82's note closes the project, and the Check is day 83. All of these match. (3) Day 75's note still points to "scope For the lead 4". That item still exists and still covers the project, and the scope's unit 8 section (line 131: days 75 to 82, four weeks, Check day 83) agrees with it. The fix creates no new contradiction. (4) `scripts/sequence.py check` reports 0 failures. Verdict: the fix holds.
| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| none | | | |
Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the layers below: none

<!-- read-hashes {"ss:social-and-emotional-learning-grades-3-to-5": {"data/plans/social-and-emotional-learning-grades-3-to-5/days.csv": "5035feb04dfd3ab0", "docs/courses/social-and-emotional-learning-grades-3-to-5/scope-and-sequence.md": "c014e59e591e8463"}} -->
<!-- read-kind delta -->
