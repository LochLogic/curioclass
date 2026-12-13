# Key read: math-kindergarten unit 7 (full read, round 1)

- Run: math-kindergarten-u07-20261213-1
- Items: 53 (all). Solved cold: 53. Left unsolved: none.
- Reader: a new cold key reader (Claude). I did not write, read, review or fix any part of this unit before this run.
- Directions file: _scratch/keyread/directions-math-kindergarten-u07.md (passed to pack). Open points given: none.
- Bar: the blocking bar of the brief, step 5 (Lemay, 2026-12-08), applied from this first round.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal, all with the Read tool or `keyread.py view`:
- /tmp/mk/key-u7.md (job file) and docs/pipeline/briefs/key-read.md (brief)
- the run's packet.md, its pictures (every PNG the packet and views named) and answers.csv
- `view` pages: courses/math-kindergarten/u07-1/position-scenes.md (--for s07-F31 to s07-F36, s07-F3s, s07-F3s2 to
  s07-F3s6), u07-1/d120.md (--for s07-X120a, s07-X120b), u07-3/cylinder-components.md (--for s07-X129).
  u07-4/conference-card.md was refused by the tool as a teacher page (asked --for s07-F2f, s07-F4b3, s07-F4b4); the
  directions file quotes its words, so nothing was missing.
- my helper script _scratch/l87/tmp/math-kindergarten-read-u7/save_answers.py (checked the folder was new first).

After reveal: reveal.md, AGENTS.md, and five `ledger.py show math --before math-kindergarten` filters ("Rin",
"folded card", "sign with", "u07", "behind").

## Summary

| Item | Result | Fault |
|---|---|---|
| s07-X120a | mismatch | blocking: the slip does not show which shape is the outline |
| s07-X120b | mismatch | blocking: scored with X120a; a count of 4 is keyed as error L |
| s07-X122a | match | blocking: X124 (day 124) and X123 (day 123) print the same 2 and 5 join before most turns |
| s07-F3s6 | mismatch | blocking: panel 6 reads as "on top of", key says "behind" |
| s07-F2c | partial | small: key says "no required total", stem says "the flat faces" |
| s07-X123 | match | small: a split by position also fits 7 = 2 + 5 |
| s07-X130b | match | small: "next to" is also true of the drawing; stray down arrow on the slip |
| s07-X132b | match | small: left arrow tip sits near the left cone |
| s07-F1d | match | small: row four prints two forms (cylinder and block) |
| s07-F4b2, s07-F4b3 | match | small: key does not say whether object words (ball, can) earn credit |
| s07-F4b3, s07-F4b4 | match | small: key steps say "pair 1" and "pair 2"; the card prints "Pair three" and "Pair four" |
| all other items | match | none |

## Blocking faults

### 1. s07-X120a and s07-X120b: the outline cannot be told from the pieces (page, u07-1/exit-120.md)

What I did cold: the picture shows four shapes in a row at the top (a 2-by-1 rectangle, a square, two half-square
triangles, all drawn the same way) and a long empty box below. The stem says "Fill this outline with these pieces."
I took the long box as the outline, found the pieces cannot fill it (pieces 80 units tall, box 110 tall, total
area 25600 against 64900), and answered 4 pieces for X120b. The lead's own directions file reads the slip the same way
("four loose pieces drawn at the top, a long empty outline below").

Key: the outline is the 2-by-1 rectangle; one square and two triangles fill it; the count is 3, and "writes 4" is
error L. The long box is the lower panel for the count.

Why blocking: nothing printed marks the rectangle as an outline rather than a fourth piece (same stroke, same fill,
same row, no label, and the teacher gives no pointing). A child can reasonably treat it as a piece, try to fill the
long box, and write 4, which the key scores as error L. A child cannot do the task as printed with certainty, and a
reasonable reading is keyed wrong.

Suggested change: redraw the top panel of exit-120 so the outline is clearly the target: draw the 160 by 80 rectangle
apart from the pieces, dashed or thick-ruled and empty, under a small picture of the three pieces (or print only the
outline and rely on the three handed pieces). Keep the long box only on the lower panel, and make it look like a
writing box (shorter, or with a numeral line). Optional: in the directions, "Point to the outline once as you read."
Stage: page (exit slip). X120b goes back with X120a since it is scored with it.

### 2. s07-X122a: the joining question is modeled with the same parts before most children's turns (page, d123/d124)

The sign is 2 squares and 5 triangles. Children 1 to 3 ask their question on day 122; the rest are heard on days 123
to 127 (key steps). On day 123 every child sees exit-123 with "7 = 2 + 5" printed among the choices, and on day 124
every child hears and solves "Rin has five pieces. Rin adds two pieces. Show how many pieces Rin has now." The key's
own sample answer for X122a is "Rin has two square pieces. Rin adds five triangle pieces. How many pieces does Rin
have now?" So about 27 of 30 children meet a ready-made joining question with the same two parts (and the same
actor) before they are asked to originate theirs. That gives the answer away for most of the class.

Suggested change: change X124 to other numbers and another actor (for example 4 and 3, or 6 and 2 kept clear of the
day 123 practice), and replace the 7 = 2 + 5 distractor on exit-123 with another true equation for 7 that does not
match the sign (for example 7 = 7 + 0). Or finish all X122a turns on day 122 and 123 before X123 is
revealed. Stage: section plan (case and turn schedule), then pages. This is also UNIT-PLAN rule 4 number reuse
inside the unit.

### 3. s07-F3s6: panel 6 reads as "on top of", key says "behind" (page, u07-1/position-scenes.md)

In panel 6 the folded card is drawn so its visible part ends exactly at the tray's top edge; the tray's front covers
its base. Cold, I read it as standing on top of the table/tray, and the made-up sample child said the same ("On top
of the table."). The key answer is "Behind the tray". A five-year-old sees an object rising from the top edge of a
box as sitting on it; nothing in the drawing (no overlap across the middle of the card, no back edge of the tray in
front of the card) shows depth. A reasonable right reading of the picture is keyed wrong.

Suggested change: redraw panel 6 so the tray's front edge crosses the card well below its top and the card shows
clearly above and beyond the tray's back edge (for example, draw the tray top as a shallow parallelogram with the
card's base hidden behind its far edge, and the card wider than the visible part), like panel 5 does for "in front
of". Or, if the picture stays, add "on top of" to the accepted answers. Stage: page (picture).
s07-F36 (the mark) is fine: the arrow is clear.

## Small faults (do not stop a pass)

4. s07-F2c (key): the stem asks for "the flat faces" and the key says "no required total". My sample scoring asked for
   all three faces the cube drawing shows; the key would accept one. Not a mark-flip on a right answer, but scoring
   will vary between teachers. Suggest one line: "One clear flat face on each solid is enough" or "Mark every face you
   can see." Stage: section plan (key).
5. s07-X123 (key): the build also splits by position (the bottom two squares, then the other five pieces) to fit
   7 = 2 + 5. The key says "The other true equations have different parts." A child who splits by rows and links
   correctly may be scored wrong. Children will almost always split by kind of piece, so this is an edge case.
   Suggest: "Accept any two-part split of the build whose counts match the addends it links." Stage: section plan.
6. s07-X130b (key and page): the cone is also to the right of the container, so "next to" or "beside" is true. The key
   names only "behind" (in front of is error E). Suggest one key line on a true relation that is not about depth
   (for example: record "next to" descriptively; it does not show the depth goal but is not error E). The "↓" glyph at
   the bottom left of exit-130 and exit-box-130 points at nothing a child can use; remove it or explain it. Stage:
   page and key.
7. s07-X132b (page): the left arrow tip lands at the front top edge of the first cube, close to where the left cone
   stands. The key confirms the cube. Suggest moving the tip to the middle of the cube's front face. Stage: page.
8. s07-F1d (page): row four prints a tipped cylinder and a small block in one cell; "Mark this form" could mean either.
   The key steps say "Point only to the leaning form in the last row," which covers it. Suggest drawing the block as
   part of the scene's ground line or leaving it out. Stage: page.
9. s07-F4b2 and s07-F4b3 (key): the key says nothing about everyday object words ("ball", "can", "cube block"). The
   sample child's "ball" and "a can" will be scored differently by different teachers. Suggest one line on whether an
   object word earns credit for K.G.A.2 (I would record it and not count it as the shape name). Stage: section plan.
10. s07-F4b3 and s07-F4b4 (key): the steps say "Indicate only pair 1 / pair 2 on naming-cards-130.md" but the card
    prints "Pair three" and "Pair four". Suggest "pair three" and "pair four". Stage: section plan (key steps).
11. s07-X121 (none): equal-area builds make "more" ambiguous in general, but the stem's "marking the extra pieces"
    settles it, and the key says the misleading spacing is deliberate. Not a fault.

## Item by item, the rest

Matches with the key, no fault: s07-X121, s07-X122b, s07-X124, s07-P124-exitbox-removal, s07-X125a, s07-X125b,
s07-P125-exitbox, s07-X126, s07-X127a, s07-X127b, s07-X128a, s07-X128b, s07-X129, s07-X130a, s07-P130-exitbox,
s07-X131a, s07-X131b, s07-X132a, s07-X133a, s07-X133b, s07-F1, s07-F1c, s07-F1b, s07-F2a, s07-F2b, s07-F2d,
s07-F2e, s07-F2f, s07-F31 to s07-F36, s07-F3s, s07-F3s2 to s07-F3s5, s07-F4a, s07-F4b, s07-F4b4.

Sample check (made-up Child 9, "Sample for checking keys only. Not class data."): filling the records from the
sample gives F1 rows one to four right (row four after revision); F2a incomplete (two rectangle sides); F2b right
after revision; F2c right under the key's "no total"; F2d two of three (cube and cylinder "both roll" is false);
F2e three of three; F2f meets "face flat, whole goes back"; F31 to F36 right (F34 after revision); F3s, F3s2, F3s3,
F3s4 right; F3s5 wrong (behind for in front, error E); F3s6 keyed wrong though it is the reading the picture invites
(fault 3); F4a three pairs right with B-H left wrong; F4b right; F4b2 and F4b3 unsettled (fault 9); F4b4 wrong
(triangle for cone, error F). Every scoring step rests on something asked and kept (paper, exact recorded words,
revisions beside first marks). I found no double scoring: X120b and X122b both say to score their own count apart
from the linked build or question.

Withheld pages: reveal lists none. conference-card.md was refused by `view` as a teacher page, which is right.

## Step 6 checks (full read)

- UNIT-PLAN rule 4 (ledger filters only): Rin is a recurring actor from unit 2 (not a reused case). Within unit 7,
  the 2-and-5 join reuse is fault 2. The day 125 practice ("eight remove two, six remain") shares the start number 8
  with the day 124 Exit box (8 remove 3), number-only reuse, different case. No reused picture or story found from
  earlier courses (the math ledger before math-kindergarten is empty).
- Sources: every fact here is plain kindergarten geometry and counting (faces of a cube and cone, sums to 10). I
  opened no source; all were judged.
- Held material before its check: exit-box-130 (day 130, everyone) prints the X130 scene that is heard over days 130
  to 133; the key returns paper and spoken records together after both turns, so no answer is given early. The X122a
  leak (fault 2) is the one case where a day page prints the answer before its check.

## My own errors and limits

- I misread the exit-120 layout (fault 1), which is itself the evidence for that fault.
- For F2c I scored more strictly than the key (fault 4).
- Not checked: teacher pages d1xx.md (not shown), live printing or PDF build, browser views, and the practice pages
  (practice-120 to practice-133) except where a direction quoted them. I did not run the gate (the brief forbids it).
- Rules: none broken. I ran only keyread.py commands, the ledger filter, and the one answers.csv save script the job
  file allows.

## For close

- --bad: s07-X120a, s07-X120b, s07-X122a, s07-F3s6
- --exposed: none
- --unsolved: none
- --open: none
