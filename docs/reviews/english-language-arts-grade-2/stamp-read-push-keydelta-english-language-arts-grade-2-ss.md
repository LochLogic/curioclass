STATUS: PASS
RIPPLE: none
Nodes read: ss:english-language-arts-grade-2

Three cells changed in days.csv; scope-and-sequence.md did not. All three changes are true.

| Day, column | Change | Checked against |
|---|---|---|
| 22 `shows` | "choose facts for the school book" goes from none to s01-X22v2 | The item asks which fact from the paragraph could go in the school book, and why. The day teaches and practices choosing facts first. |
| 77 `codes` | adds L.2.2d and RI.2.1 | c1-X77e builds cloak, stoop, croon (L.2.2d). c1-X77f asks a question about a short note (RI.2.1). Every child does both. |
| 160 `codes` | adds W.2.1, RI.2.9 and L.2.2d | c2-X160a gives an opinion with a reason (W.2.1). c2-X160b compares two cards (RI.2.9). c2-X160f builds three words (L.2.2d). |

The scope and sequence calls days 77 and 160 the single response days after the course checks, and both still are. It says no opinion or paired-article check repeats unit 4. Day 160 keeps to that: its two tasks are retries for the handoff, and earlier scores stand.

| Place | FIRM or SOFT | What is wrong | Exact fix |
|---|---|---|---|
| days.csv day 77 `skills` | SOFT | L.2.2d was added, but the skill of c1-X77e is not listed. | Add `e2-spelling`. |
| days.csv day 160 `skills` | SOFT | Three codes were added, but the skills of c2-X160a, b and f are not listed. | Add `e2-opinion; e2-compare-texts; e2-spelling`. |
| days.csv day 77 `shows` | SOFT, not part of this change | "writing task = c1-X77f", but that item is spoken. The written task is c1-P77-1. | `writing task = c1-P77-1`, if practice items are allowed there; otherwise `none`. |

Counts: 0 FIRM, 3 SOFT. Nothing was edited.

The diff file has lost its plus and minus marks and the old lines, so it does not show what changed. I compared the two versions named on its index line (d08d465d6 and da492c636) with a read-only git command. The current days.csv matches the new version.

Checked: the full pages and every item of days 22, 77 and 160; the course-check, unit 1, assessment and shorter-path parts of the scope and sequence.
Not checked: the other 157 day rows, the rest of the scope and sequence, and the frame above it.

<!-- read-kind delta -->
<!-- read-hashes {"ss:english-language-arts-grade-2": {"data/plans/english-language-arts-grade-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "bb4cf959991e004e", "docs/courses/english-language-arts-grade-2/scope-and-sequence.md": "7e6b2d706e1e75a0"}} -->
