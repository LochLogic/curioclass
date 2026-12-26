STATUS: PASS
Line: delta section:social-studies-grade-5:3.2
RIPPLE: none

# Small-change read: social studies 5, section 3.2, page types

Read: the diff from e382124fc, the seven changed pages, d030 and d031, opener.md, the exit and repair rows in items.csv, and how scripts/lesson.py checks and builds `opener` and `blank`. The single-file check functions were run on each page (not the whole-folder command), and each page was printed. Prints: S:/CurioClass/_scratch/push-2026-12-22/filing/ss5print/.

## Must fix

None.

## What passed

- All seven pages check clean and print whole: exit-masters on two sides, the other six on one side each.
- fresh-slips builds as a student sheet and shows questions only, no answers. The six `opener` pages build as teacher pages, not student sheets. key-u3 holds no answers, only a pointer to the 3.1 key.
- Day 30: the printed source card has notices A to E, and the slip has a line for each letter and the X30b question about notice D. Both stems match items.csv.
- Day 31: the printed source card has the Penn, Boston and Virginia summaries, and the slip has the X31 stem word for word.
- So both exits can be run from the printed pages. The slips do not print the item ids; the day headings and stems identify them.
- Only line 2 changed in each of the seven files.

## Depends on 3.1

key-u3.md here points to ../u03-1/key-u3.md, which failed its check at first. It was fixed and rechecked on disk 2026-12-23 and now checks clean (see the 3.1 report).

## Ripple

Only the page type changed, not a word below the header, and the unit plan and days 30 to 32 name these pages by file name only, so no day, plan or neighbouring section becomes wrong. `keyread.py status` still shows unit 3 as pass, and the recorded answers rest on unchanged text.
For a later key read, not a re-read now: keyread.py will refuse to show `opener` pages. A new blind read of X30a to X32b (exit-masters), and Q3c, Q4a, Q4b and Q5 (policy-cards, power-notes, action-cards) must be given the needed text another way, with no answer in it.

## Optional

- exit-masters.md: notices A to E print run together as one paragraph, and so do the day 31 records. A blank line between them would print each on its own line.
- exit-masters prints the heading "Day 32 half slip" at the foot of side 1 and the slip itself on side 2.
- fresh-slips.md has one Name line for three cut slips.

<!-- read-kind delta -->
<!-- read-hashes {"section:social-studies-grade-5:3.2": {"courses/social-studies-grade-5/u03-2/action-cards.md": "20717597db60a373", "courses/social-studies-grade-5/u03-2/exit-masters.md": "fe6a560301c5ae85", "courses/social-studies-grade-5/u03-2/fresh-slips.md": "c94882f77cd3606f", "courses/social-studies-grade-5/u03-2/key-u3.md": "1f023881a8f37ea0", "courses/social-studies-grade-5/u03-2/opener.md": "efb293fd6c8b76d8", "courses/social-studies-grade-5/u03-2/policy-cards.md": "294447af458a844d", "courses/social-studies-grade-5/u03-2/power-notes.md": "b14edbe9992d8699", "courses/social-studies-grade-5/u03-2/record.md": "c0e173592710fbef", "courses/social-studies-grade-5/u03-2/repair-guide.md": "0e56bf23726df48c", "docs/courses/social-studies-grade-5/u03-2.md": "ea535462002365fd"}} -->
