# Answer key read: social-and-emotional-learning-grades-k-to-2 unit 1

**Result: Fail. 3 items in this run are blocking, and 1 more outside it has the same fault.** Run `social-and-emotional-learning-grades-k-to-2-u01-20261222-1`, 8 items, all answered and locked before any of the seven units was revealed.

## What I opened before reveal

The job brief, `keyread.py status`, this run's packet with its teacher directions, and 27 student pages and cards of the unit through `view`, with their pictures. No items file, plan, key, earlier review or fix ledger. No item was seen before reveal.

## Findings

### Blocking

1. **s01-X8b, s01-X8d, s01-X8e (and s01-X8c, not in this run). The second child hears the answer.** `courses/social-and-emotional-learning-grades-k-to-2/u01-2/d008.md` line 47 gives a pair one scene and says "Switch after 20 seconds each including ticks for one pair." Both children answer the same scene, so the second can say the first one's words back and be ticked. Section plan 1.2 says to mark only the first speaker for a paired exit, and items X1, X3, X5 and X6 say so in their steps. The X8 items and the day page do not. s01-X8a is not affected: it is about waiting for the turn, not about words.
   - Fix in `data/plans/social-and-emotional-learning-grades-k-to-2/items.csv`, file rows 18 (s01-X8b), 19 (s01-X8c), 20 (s01-X8d), 21 (s01-X8e): add to `steps` "Mark the first speaker. A partner's words said back stay blank."
   - Fix in `courses/social-and-emotional-learning-grades-k-to-2/u01-2/d008.md` line 47: "Switch after 20 seconds each. Tick only the first speaker in the pair you hear."
   - Fix in `docs/courses/social-and-emotional-learning-grades-k-to-2/u01-2.md` line 162: after "20 seconds each way" add "Mark only the first speaker."

### Small

None.

## Check of the other scored exits

Every other scored exit in days 1 to 8 was read against its script. X1, X3, X5 and X6 mark the first speaker. X2 marks waiting, and any guess counts. X4 is done alone. E1 and E1b are whispered with the pair facing apart, beyond whisper range. E2 is done by all at once. No scene line, question or picture note gives an answer. The earlier giveaway in X8e is gone: the chairs are now set out silently.

## Late leans

None.

`school_year.py pack` printed nothing for this course, because it only covers the English language development and library courses. I used the late leans that `school_year.py check` lists for units 1 to 7.

## Every item

| Item | My answer before reveal | Key | Result |
|---|---|---|---|
| s01-X1 | Can you help me open it, please? | A request for help. | Agrees |
| s01-X3 | Point to the teacher and say: Can you get the paper, please? | Ask the teacher for assistance. | Agrees |
| s01-X4 | The spiral flag | Shell. | Agrees |
| s01-X5 | Can I play with you? | A request to join the game. | Agrees |
| s01-X6 | Kit put a tray under the paint so it did not spill on the floor. | Kit caught the paint with a cloth. | Agrees |
| s01-X8b | Raise a hand or go to the teacher: Can you help me get more tape, please? | Ask for help or for tape. | Blocking (heard from a partner); my answer agrees with the key |
| s01-X8d | Can I play too? | Ask the player to participate. | Blocking (heard from a partner); my answer agrees with the key |
| s01-X8e | You put the chairs in a row. That helped. | Name or mime setting out seats. | Blocking (heard from a partner); my answer agrees with the key |
