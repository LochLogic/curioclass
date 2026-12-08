# Key read: social-studies-kindergarten unit 4, recheck r2 (Claude, 2026-12-08)

- Run: social-studies-kindergarten-u04-20261208-2
- Items: 6 (s04-E1, s04-E1b, s04-E2, s04-E2c, s04-E2d, s04-E2b). Directions: none. Open points given: none.
- Solved cold: 2 (s04-E1, s04-E1b). Left unsolved: 4 (s04-E2, s04-E2c, s04-E2d, s04-E2b).
- Reader: a worker who had not written, read, reviewed or fixed any part of this unit.

## Exposure

None. Files opened before reveal: the job file, packet.md, answers.csv, and through `keyread.py view`:
u04-2/d039.md (student side only, `--for` all six ids), u04-1/sheet-dated-picture-log.md (`--for none`),
u04-2/cards-day40.md (`--for none`), u04-2/d040.md (`--for none`). None of them showed an answer for these items.

## Results by item

- **s04-E1:** my order matches the key for all four sets. Pass.
- **s04-E1b:** matches. I flagged the risk of scoring one ordering error twice; the key already handles it
  ("credit the card just before the star in the child's own arrangement"). Pass.
- **s04-E2, s04-E2c, s04-E2d, s04-E2b:** unsolved. The packet's stem gives only a three-part month strip and the
  event names, not where the four cards sit. The card positions are on u04-2/response-rows.md, Row 2. That page was
  in the packet's view list, but I did not open it before reveal (my error, below). After reveal, checked against
  Row 2, the key's placements are right: hanging is on the Wednesday marker (today), the class visit is seven boxes
  back (last Wednesday, across the thick week line, so last week), drawing is the box before the marker (yesterday,
  this week), and taking down is in the next month part. The guesses I wrote from event names alone were wrong for E2, E2c and E2b.
  That shows the cards' positions, not the order the events would make sense in, decide the answers (see fault 1).

## Faults

1. **Blocking, s04-E2 set (shown most in s04-E2c): the story contradicts the calendar.** The class visit to the art
   display sits a week *before* the pictures are drawn (yesterday) and hung (today). A picture of a class visiting a
   display has to show pictures hanging, so the card shows something that had not yet happened. A child who reasons
   from the story, which is what E1 just taught, will not put the visit last week. It could confuse a child and
   affect the E2c score. Suggested change (response-rows.md Row 2 and the item stems): replace "a class visit" with
   an event that comes before drawing, e.g. "getting paper and paints", seven boxes before the marker, and update the
   E2c key to "A token on getting paper and paints". Stage: section plan / page (response-rows.md, items rows).
2. **Blocking, s04-E2b: the answer line is narrower than the steps.** The steps credit "a time word that fits the
   calendar", but the answer reads only "Yesterday, or before today". "This week" and "this month" are also true
   for the Tuesday box and fit the calendar. A teacher reading the answer line could mark them wrong. Suggested change
   to the answer: "Yesterday (also credit this week, this month or before today; not last week, tomorrow or now)."
   Stage: data (items row).
3. **Small, s04-E2/E2c/E2d/E2b: the item stem leaves out the card positions.** The items.csv stem says nothing about
   the day boxes, the week line or where each card sits. Only response-rows.md does. The sheet is the source, so a
   child is not affected, but a reader or teacher working from the item stem cannot check the key. Suggested change: add to the
   E2 stem "boxes for each day, a thick line between weeks; cards placed as on response-rows.md Row 2". Stage: data.
4. **Small: the packet named no print page for these items.** response-rows.md carries no `[[id]]` marks (they are
   on d039.md's teacher section), so `pack` listed "Pages the items print on: (none)" and did not point the reader
   to the sheet that holds the positions. Suggested change: add the `[[s04-E1]]` to `[[s04-E2b]]` marks at Row 1 and Row 2
   of response-rows.md, or link the sheet to these items. Stage: page.

## My errors, unsolved items, what I did not check

- My error: I did not `view` response-rows.md before reveal, though it was listed. That left the four E2-set items unsolved and
  unlinked to that sheet. They go in `--unsolved` and should go to a new reader with the sheet linked.
- Because those items are unsolved, faults 1 and 2 go in `--open`, not `--bad`.
- Not checked: whether `view` strips the "Key (teacher)" section of response-rows.md (I read it only after reveal).
  Also not checked: the step 6 full-read checks (this was a named-item recheck), sources, and the ledger.
- No rule broken knowingly. No files edited except this report.
