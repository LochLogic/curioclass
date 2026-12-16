STATUS: PASS
RIPPLE: none
Line: delta section:math-grade-1:3.4

One line changed since the final read of 2026-12-13: the E56 Shape line in courses/math-grade-1/u03-4/key-exits.md:59 now lists the day 56 split practice as 8 + 3, 7 + 4, 9 + 8 and 2 + 9 (it said 6 + 5 for the second sum). It matches the data and the plan: items.csv s03-X56 holds the same Shape text, the s03-P56-1 to s03-P56-4 rows are 8 + 3, 7 + 4, 9 + 8 and 2 + 9 (keys 11, 11, 17, 11), the section plan's day 56 line (docs/courses/math-grade-1/u03-4.md:104) and E56 Shape (line 42) list the same four, and split-and-trace.md prints them in that order. The math holds (7 + 4 = 7 + 3 + 1 = 11), the claim is true (no practice uses 9 + 7 or prints 10 + □), and the change moves the practice off S67's numbers (5 and 6), as handbacks.csv row 74 already intends. The line sits in a teacher-only key, so nothing on a child's page gives an answer away; wrongs.csv s03-X56 (7, error C) is unchanged and still matches line 57. Verdict: PASS. Nothing below the section copies this line, so RIPPLE: none.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| data/plans/math-grade-1/items.csv:989 (s03-P56-2 note) | SOFT | The note "written over the printed 6 + 5" describes the sheet's history. The sheet now prints 7 + 4, so the note may confuse a reader. | Optional data tidy for the lead: drop the history phrase. |

## Data fixes for the lead

None needed. (Optional SOFT tidy: the s03-P56-2 note, above.)

## Fixed and re-checked

Nothing to fix.

<!-- read-kind delta -->

<!-- read-hashes {"section:math-grade-1:3.4": {"courses/math-grade-1/u03-4/exit-54.md": "23ece9db5649601d", "courses/math-grade-1/u03-4/exit-55.md": "76ca8591d11dad55", "courses/math-grade-1/u03-4/exit-56.md": "4947116cec56a5eb", "courses/math-grade-1/u03-4/key-exits.md": "e97f9be658057053", "courses/math-grade-1/u03-4/make-ten-slip.md": "1e4f6839de8748f4", "courses/math-grade-1/u03-4/matching-cards.md": "4f21823fb85169d2", "courses/math-grade-1/u03-4/opener.md": "b9372c5a72ffbe44", "courses/math-grade-1/u03-4/p54-slip.md": "e45836ded655feee", "courses/math-grade-1/u03-4/p55-slip.md": "3da79cf0a0e8085f", "courses/math-grade-1/u03-4/split-and-trace.md": "4084dade15138e26", "courses/math-grade-1/u03-4/three-group-sheet.md": "d8b3b9c1b3f0b601", "courses/math-grade-1/u03-4/train-story-cards.md": "a6f93e19738e01fd", "docs/courses/math-grade-1/u03-4.md": "16d9ff0b4abb6a4c"}} -->
