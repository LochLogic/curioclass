# Key fix, Physical Education K to 2, unit 10, 2026-12-22

Fixer: pe-c. Read fixed: `answer-key-physical-education-grades-k-to-2-u10-2026-12-14.md`. Nothing here was tried with a class.

## Fixed

**1. s10-E1 and s10-E1r. The height the key scores is now in the request.** Still at fault when I started.

- s10-E1 stem, old: "From this spot, send five gentle underhand tosses your partner can catch."
  New: "From this spot, send five gentle underhand tosses your partner can catch between waist and chest."
- s10-E1r stem, old: "From this new spot, send five gentle underhand tosses your partner can catch."
  New: "From this new spot, send five gentle underhand tosses your partner can catch between waist and chest."
- Same words changed in the At home lines of `d110.md` and `d111.md`, item 1 in `s10.md` field 5 and day 111 in `u10-1.md`.
- The answer, the three of five and the four things watched are unchanged. I used four added words in place of the reader's
  second sentence, so the request stays one breath. Looking, stepping and swinging low are still not named to the child,
  because they are what the check tests.
- Minutes: the four words are read 15 times a day. They fit in the 75 spare seconds that `s10.md` and `u10-1.md` already set
  aside "for reading the line at each turn". No minute changed.
- Safety: the lines about sending below shoulders are untouched. Waist to chest sits inside them.
- Versions: s10-E1 blank to 2, s10-E1r 3 to 4.

**2. s10-E5, and s10-E5r with the same pictures and key. Any fitting feeling earns the mark.** Still at fault when I started.

- Answer, old: "First worried or equivalent, then happy or equivalent. Accept independent signs or selections."
  New: "Any feeling that fits each card, judged one card at a time. The first might be worried, unsure or sad. The second might
  be happy, excited or pleased. Accept independent signs or selections."
- `s10.md` item 5, old: "Identifies worried in the first scene and happy in the second."
  New: "Names a feeling that fits each card, such as worried, unsure or sad first, then happy, excited or pleased."
- `s10.md` field 5, old: "Accept an equivalent feeling word or selection using the child's communication system."
  New: "Accept any feeling word or selection that fits the card, using the child's communication system."
- `u10-1.md` item 5, old: "Accept equivalents such as nervous before the roll and pleased after the toss."
  New: "Accept any feeling that fits each card, such as worried, unsure or sad first, then happy, excited or pleased."
- `d110.md` and `d111.md`, added after the question: "Credit any feeling that fits each face, such as worried, unsure or sad
  first, then happy, excited or pleased."
- `d110.md` and `d111.md` At home, old: "Expect worry, happiness, three reachable sends".
  New: "Expect a worried, unsure or sad feeling, then a happy one, three reachable sends".
- The pictures, the question, both observations and the listed wrong answers are unchanged.
- Versions: s10-E5 blank to 2, s10-E5r 3 to 4.

**3. s10-X107b.** No change to the item. The directions file now holds a labeled sample with the result of both tosses and no
total.

## Already fixed before this job

- Finding 3: day 112 and its At home line use a missed roll for s10-X112b. Day 109 separates the full reading in Together from
  the short reminder. The day 111 lines in the new directions file are word for word.
- Finding 4: the steps of s10-X107b already say the count is the evidence and "Judge a kind act in the round itself."

## Conduct marks

I compared `s10.md`, `u10-1.md`, days 102, 105, 107 and 109 to 112, and the record sheet with the lead's edits to days 109 and 111
and the frame. Nothing disagrees. Both marks are taken once on day 109 and carried. The feeling question is asked only on days
110 and 111. I left the generated day list in `s10.md` to the lead.

## Left

- The code on s10-X107b stays SHAPE.S3.2.5, as the reader advised no change to the counting rule.

## For the next reader

Unread by `keyread.unread`: s10-X107a, s10-X107b, s10-E5, s10-E6, s10-E7, s10-E1, s10-E1r, s10-E2r, s10-E5r.
Add s10-E2, which is asked in the same visit as s10-E1.
Directions: `_scratch/keyread/directions-physical-education-grades-k-to-2-u10.md`.

## Checks

`plan.py check`, `lint.py --changed`, `rows.py check`, `keyprep.py check` and `unitplan.py check` were run before and after. My
only difference is the word count note for unit 10 (4,315 to 4,330 after my edits). Later runs also show other fixers' work. `s10.md` and `u10-1.md` stay PASS. `keyprep.py` shows the same
three faults in unit 13 as before. I did not run `gate.py`.
