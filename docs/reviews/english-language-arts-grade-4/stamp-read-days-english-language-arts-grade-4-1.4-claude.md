STATUS: PASS
Line: days english-language-arts-grade-4 14-17

Checked: part headings of d014 to d017 against days.csv. All agree and each day sums to 90. opens_min matches (d014 10+11=21, d015 30, d016 20, d017 15+10+5+15=45). Day numbers, titles and sections are correct. No stray markers.

d014.md read in full. Opening (line 24) now reads naturally: it returns day 12's exit ticket (s01-X12), which matches handbacks.csv 12->14 (s01-X12, Opening, 5 min). Day 13's assessment papers are returned in minutes 1 to 5 of the 23-minute block (line 40) and corrected in minutes 6 to 10 (line 42), 10 minutes total, which matches handbacks.csv 13->14 (Return, 10 min: 5 teach, 5 revise). The oral record finalization is stated at line 42 and matches the 0-minute row. Parts add to 90.

FIRM: none.

SOFT: handbacks.csv 12->14 has a 0-minute row saying to return the day 12 spelling and word-box marks (s01-P12-spell1, -spell2, -parts, -sense) privately at the start. d014 does not mention that return in its Opening or its Word work warm-up (line 56). The 0 minutes and the 'next Word work warm-up' wording on day 13 and in day 12's page may cover it, so a teacher would not be stuck, but a one-clause mention in d014 line 56 would close the gap.

Check output: daycheck.py english-language-arts-grade-4 u01-3, u01-4 and u01-5 each ended "0 FAIL line(s)", every day page "0 failure(s)". unitplan.py check english-language-arts-grade-4 printed PASS for all 34 plan files (s01 to s04 and u01-1 to u04-7), including u01-3, u01-4 and u01-5.

<!-- read-hashes {"day:english-language-arts-grade-4:14": {"courses/english-language-arts-grade-4/u01-4/d014.md": "f44e62ec3dd13410"}, "day:english-language-arts-grade-4:15": {"courses/english-language-arts-grade-4/u01-4/d015.md": "9a3b4855b1fb0580"}, "day:english-language-arts-grade-4:16": {"courses/english-language-arts-grade-4/u01-4/d016.md": "e218244c25e0967d"}, "day:english-language-arts-grade-4:17": {"courses/english-language-arts-grade-4/u01-4/d017.md": "4bb163829639bbd1"}} -->
