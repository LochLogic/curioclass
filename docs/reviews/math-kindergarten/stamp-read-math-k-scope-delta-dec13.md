STATUS: PASS
Small-change re-check of ss:math-kindergarten

## ss:math-kindergarten

**What changed.** Since the Dec 12 read, option (a) from that report was applied (still uncommitted). items.csv:1367 gives `s07-P124-exitbox-removal` check `exit` again, with n 2. In days.csv:125, day 124's `exit` is now `s07-X124 s07-P124-exitbox-removal`. On d124.md, Side 2 (the Exit box) was taken off the student page. The `print:` line now names one exit-box-124 card. The class exit step and the at-home exit step now hand out or give that card.

**Checked and sound.** The FIRM is cleared without making the goal test less. Both goal pieces now trace to day exits: joining to s07-X124 and separating to s07-P124-exitbox-removal. `shows` is unchanged. The item's stem, key and error H are unchanged. `plan.py check math-kindergarten` shows only the 12 known duplicate-stem FAILs (s08-R, s08-G135..145, sC-E152, sC-P154..157). The day 124 shows FAIL is gone, and only the general "no end-of-unit item" note remains, as on days 122 to 133. `unitplan.py check` passes. Day 124 now matches the files around it:
- scope-and-sequence.md does not name the item, so there is no conflict.
- s07.md:185 (E124r) lists the item as an independent removal check, and s07.md:206 gives day 124's exit as `s07-X124 s07-P124-exitbox-removal`.
- u07-2.md:27-28 makes it the E124r exit and says to "keep exit-box-124.md ... separate", which the separate card now does.
- materials.csv:546 already has "unit 7 exit box 124" as a concealed student card, and courses/math-kindergarten/u07-2/exit-box-124.md exists with the stem and a blank box.
- No exit question prints on the student page. Side 1 carries only s07-P124.

The minutes still hold. The exit ticket is 11 = 5 (joining) + 1 (cover and reset) + 5 (removal), the same as days.csv. Handing out the card replaces turning the page. All 30 children get the card. The at-home version also uses the card.

**Verdict: PASS (no FIRM; two SOFT wording leftovers).**

| file:line | FIRM/SOFT | issue | fix |
|---|---|---|---|
| courses/math-kindergarten/u07-2/d124.md:18 | SOFT | "Keep student Side 2 face down under a cover." The student page has no Side 2 anymore. | Say instead: "Keep exit-box-124 cards in the concealed folder until the removal exit." |
| courses/math-kindergarten/u07-2/d124.md:71 | SOFT | At home: "Hide the back of the page." The exit is now a separate card. | Say instead: "Keep the exit-box card hidden until the exit ticket." |

RIPPLE: none (the change brings days.csv and items.csv back in line with s07.md:206, u07-2.md:27-28 and materials.csv. No higher-layer file needs to change).

## For the lower layers
- d124.md:18 and :71: the stale Side 2 and back-of-page wording (SOFT above).
- s07.md:212 still lists `s07-P130-exitbox` as a day 130 exit. days.csv and items.csv (check `practice`) do not, and day 130's `shows` uses only X130a/b. This was listed on Dec 12 and is still open. It is a listing, not a fault.
- items.csv: the 12 known duplicate-stem FAILs (unit 8 and sC) belong to the items layer.

## Fixed and re-checked
none

<!-- read-kind delta -->
<!-- read-hashes {"ss:math-kindergarten": {"docs/courses/math-kindergarten/scope-and-sequence.md": "8632cd55859f11a7", "data/plans/math-kindergarten/days.csv": "03d620ed56ddd8b0"}} -->
