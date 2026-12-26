STATUS: PASS
Line: delta section:social-studies-grade-5:3.1
RIPPLE: none

# Small-change read: social studies 5, section 3.1, page types

Read: the diff from e382124fc, the three changed pages, the exit parts of d027 to d029, opener.md, the exit rows in items.csv, and how scripts/lesson.py checks and builds `opener` and `blank`. The single-file check functions were run on each page (not the whole-folder command), and each page was printed. Prints: S:/CurioClass/_scratch/push-2026-12-22/filing/ss5print/.

## Must fix

None open. One was found and fixed, below.

## Found and fixed (1)

Rechecked on disk 2026-12-23 after the fix: line 2 is now `piece: blank`, the page checks clean, and it builds only as key-u3-key.html, the teacher key, with no student sheet. The finding as first written:

**File:** courses/social-studies-grade-5/u03-1/key-u3.md, line 2
**Exact words:** `piece: opener`
**Exact replacement:** `piece: blank`

Why: `opener` has a 1,200-word cap and this key is 9,647 words. The check says: "the section opener is 9647 words; the cap is 1200". The build skips a page that fails its check, so the unit key still does not print. Section 3.2's key page only points to this one.
`blank` was tried in memory: no faults, and it builds as key-u3-key.html. The script treats any `blank` whose file name starts with `key` as the teacher's key, never a student sheet, and skips the two-side limit for it. 244 other key files in the repo already use `blank`.

## What passed

- exit-masters: checks clean, prints whole on two sides. repair-guide: checks clean, prints whole on one side.
- No answer on exit-masters. `opener` pages build as teacher pages, not student sheets.
- Exits: the stems on exit-masters match X27a, X27b, X28, X29a and X29b word for word. Days 27 and 29 tell the teacher to use the covered Exit box plus a one-item slip instead of the two-item master, and those boxes are on the student pages. Day 28's claim map and source card are on the student page, and the slip has the exact stem. All three exits can run.
- Only line 2 changed in each of the three files, the key fix included.

## Ripple

Only the page type changed, not a word below the header, and the unit plan, days 27 to 29 and the 3.2 to 3.5 key pages name these pages by file name only, so no day, plan or neighbouring section becomes wrong. `keyread.py status` still shows unit 3 as pass, and the recorded answers rest on unchanged text.
For a later key read, not a re-read now: keyread.py will refuse to show `opener` pages. A new blind read of X27a to X29b must be given the needed text another way, with no answer in it.

## Optional

- exit-masters.md: the day 27 and 29 slips still carry two items, though the days ask for one. The days say so, so nothing breaks.
- exit-masters prints the day 29 slip across the side break (Name on side 1, questions on side 2).

<!-- read-kind delta -->
<!-- read-hashes {"section:social-studies-grade-5:3.1": {"courses/social-studies-grade-5/u03-1/cause-chain.md": "1071873f4b2a4444", "courses/social-studies-grade-5/u03-1/exit-masters.md": "e431822fa42af6c6", "courses/social-studies-grade-5/u03-1/family.md": "7c9b007d5adc8112", "courses/social-studies-grade-5/u03-1/fresh-slips.md": "dd3447138b6fb782", "courses/social-studies-grade-5/u03-1/key-u3.md": "e848368a63528844", "courses/social-studies-grade-5/u03-1/nation-notes.md": "417b984bc78b20e1", "courses/social-studies-grade-5/u03-1/opener.md": "f68a38f41aede642", "courses/social-studies-grade-5/u03-1/question-board.md": "01cfbb5888a5bf7b", "courses/social-studies-grade-5/u03-1/record.md": "082105d1cb209212", "courses/social-studies-grade-5/u03-1/repair-guide.md": "cac8a78e5fc091ef", "docs/courses/social-studies-grade-5/u03-1.md": "874608cd12ac5c02"}} -->
