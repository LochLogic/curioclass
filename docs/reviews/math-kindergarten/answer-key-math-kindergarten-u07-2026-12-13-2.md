# Key read: math-kindergarten unit 7, recheck (2026-12-13, second run)

- Run: math-kindergarten-u07-20261213-2
- Items: 8 (s07-X120a, s07-X120b, s07-X122a, s07-X123, s07-X124, s07-F3s6, s07-F4b3, s07-F4b4)
- Solved cold: 8 of 8. Unsolved: none.
- Reader: a new cold reader (Claude agent). I did not write, read, review or fix any part of this unit before this run.
- Directions file: _scratch/keyread/directions-math-kindergarten-u07.md (given through the packet). Open points given: none.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: the job file (/tmp/mk/key-u7-2.md), docs/pipeline/briefs/key-read.md, the run's
packet.md, its six item pictures, answers.csv, and these pages through `keyread.py view`: u07-1/d120.md (for
s07-X120a, s07-X120b, s07-F3s6; student page only), u07-1/position-scenes.md (for s07-F3s6, and its picture),
u07-2/d123.md (for s07-X123), u07-1/d122.md (for s07-X122a). A helper script was written to
_scratch/l87/tmp/math-kindergarten-read-u7-2/ (the folder without `-2` already existed; I checked only that path).

After reveal: reveal.md, AGENTS.md, and the full courses/math-kindergarten/u07-1/d120.md (to settle the s07-X120a
description point below).

## Item by item

| Item | My answer | Key | Result |
|---|---|---|---|
| s07-X120a | Square fills one half of the two-square outline; the two triangles join into a square for the other half; no gaps or overlaps | Same, either end and either diagonal | Match |
| s07-X120b | 3 | 3 (accept an accurate count of an incomplete build) | Match |
| s07-X122a | A question joining the 2 squares and 5 triangles that asks for the whole, e.g. "How many pieces in all?" | Same (both groups, whole unknown) | Match |
| s07-X123 | 7 = 3 + 4; squares to 3, triangles to 4 | Same | Match |
| s07-X124 | 9 | 9 | Match |
| s07-F3s6 | Behind the other object (I called it "the box") | "Behind the tray."; equivalent language accepted, names not required | Match |
| s07-F4b3 | Cylinder | Cylinder | Match |
| s07-F4b4 | Cone | Cone | Match |

Sample records (Sample for checking keys only. Not class data.): Child 9's "On top of the table." for s07-F3s6, "a
can." for s07-F4b3 and "a triangle hat." for s07-F4b4 all score not yet seen under the key. "a can." gets a descriptive
note (not error x); "a triangle hat." may carry error F if the teacher hears it as calling the cone a triangle. The key
handles all three cleanly.

Set checks: s07-X120a and s07-X120b score coverage and count separately, and s07-X120b accepts a count matching an
incomplete build, so nothing is scored twice. s07-X122a scores only the spoken question; its answer is s07-X122b (not
in this run). s07-X123 asks for every link full credit needs. s07-F4b3, s07-F4b4 and s07-F3s6 rest on recorded
exact words. Each item tests its day goal and code; words and length suit kindergarten. No page was held back.

## Faults

No blocking fault.

Small faults:

1. s07-X123, ambiguous word "part" (small: wording; the day's practice sets up shape groups, and the key's "Look for
   each group linked to its own addend" fits that). The build can also be split as the lone left square and the
   other six pieces, which matches 7 = 1 + 6. A child who reads "part" that way gives a defensible match the key
   would score as a distractor. Suggested change (page): print the stem as "Join each group of shapes in this build
   to its number in the matching equation." Stage: page.
2. s07-F3s6, picture six of position-scenes (small: a picture that could mislead, but the key accepts any equivalent
   relation and requires no names). The arrow tip (520,497) stops close to the tray's top edge (y 519), and the tray
   is drawn as a deep lidded box, so a child may think the arrow points at the tray. Suggested change (page): end the
   arrow nearer the middle of the folded card, for example at about (500,490) to (480,485), well clear of the tray.
   Stage: page.
3. Directions file, s07-X120a (small: lead's description only, not a course page). It says exit-120 shows "four loose
   pieces drawn at the top, a long empty outline below". The slip shows three pieces (a square and two half-square
   triangles) with the dashed outline at the top right and a write box below; d120.md's teacher page agrees with the
   slip ("three loose exit pieces"). Suggested change: correct the description in the directions file. Stage: lead's
   directions.

## My errors, what I did not check, rules

- No error of mine against the keys. I named the tray a "box", which the key's "Do not require names" covers.
- Not checked: conference-card.md and naming-cards-127.md (not needed for these items; conference-card.md was not in
  the view list), the teacher pages of d122, d123, d124 and d134, wrongs.csv beyond what reveal.md shows. Step 6 (full
  read checks: reuse ledger, sources, held passages) does not apply to a recheck and was not done.
- Rules: none broken that I know of. I used one `python -c` call to check whether the helper folder path existed
  (both exact paths only, no listing).
