# Key fix: physical education K to 2, units 6, 9 and 11 (2026-12-22)

Fixes the blocking faults in the u06, u09 and u11 answer key reads dated 2026-12-14. Changed items wait for a new reader. Every changed item is now version 2. No `safety:` or `materials:` field was edited.

## Unit 6

**Body questions, s06-X63, X64, E2c, X67b. Fault was still there.** "Body clue" was only in teacher notes, so the words are now taught on day 60 and used on days 63 and 64.

| Item | Old words | New words |
|---|---|---|
| X63 | Tell me what changed when you played at that station. | Think of one of our body clues. What changed in your body at that station? |
| X64 | What changed in your body during that last turn? | Think of one of our body clues. What changed in your body during that last turn? |
| E2c | What changed in your body while you were moving? | Think of one of our body clues. What changed in your body while you were moving? |
| X67b | Show a change you noticed in this round. | Think of one of our body clues. Show what changed in your body this round. |

- Steps for all four: after "Accept signs or words." added "One change is enough. Accept a named clue, such as heartbeat, as what changed." The second sentence is a new ruling. The question asks what changed, so naming the clue answers it.
- d060 Teach: added "Breath, warmth and heartbeat are our body clues." At home: "Notice breaths." became "Say “Breath, warmth and heartbeat are our body clues.”"
- d063: "trade body observations" became "trade one body clue each". At home: "Step and share observations." became "Step and share a body clue."
- d064: "Trade one observation each" became "Trade one body clue each". At home: "Share a change." became "Share a body clue that changed."
- s06.md: question 2 matched. Field 2 gained "Call breath, warmth and heartbeat our body clues."
- u06-1.md: E63, E64 and E67 B matched. Day 60 Teach gained "Name breath, warmth and heartbeat as our body clues."

**Stop on the signal, s06-E3a, E3b, and X65, X67d with them. Fault was still there.** Aligned up to unit plan field 7. "Prompt" is the word unit 1 already uses for this stop.

- Answer, all four. Old: "A controlled stop in bounds on the first signal." New: "A prompt, controlled stop in bounds on the first signal."
- Steps, all four. Old: "Note delay separately." New: "A brief delay or a stop on a repeated signal is shown with help. Note which."
- record.md. Old: "Use the middle mark only after prompting." New: "Use the middle mark only after prompting or for a late stop. A late stop is a brief delay on the first signal or a stop on a repeated signal. Note which." Old: "Note timing on the first signal and change". New: "Note which signal brought the stop, any delay and change".
- d065 exit. Old: "Watch for a steady stop inside the path on the first signal. Note delays separately." New: "Watch for a prompt, steady stop inside the path on the first signal. Mark a brief delay or a stop on a repeated signal shown with help and note which."
- d066. Old: "Watch control in bounds. Note delays." New: "Watch for a prompt, controlled stop in bounds. Mark a brief delay or a stop on a repeated signal shown with help and note which."
- d065, d066 and d067 `print:` field. Old: "shown with help after prompting, or not yet seen". New: "shown with help after prompting or for a late stop, or not yet seen".
- u06-1.md: the private record paragraph and the scoring lines for item 3, E65 and E67 D say the same. s06.md question 3: "a prompt, controlled stop" and "stops after a brief delay or only on a second signal (D)".

## Unit 9

**s09-X101d. Fault was still there.** The question and its answer are the same. The setup changed so the day 92 example no longer answers it.

- Steps. Old: "For E pause after lowering from sitting onto both forearms behind." New: "For E pause after easing from hands and knees onto forearms and knees."
- Sample and wrongs.csv. Old: "Points only to the seat." New: "Points only to the knees."
- d101 class. Old: "Pause from sitting onto both forearms behind." New: "From hands and knees ease onto forearms and knees. Show this without words. The child copies and pauses."
- d101 at home. Old: "seated pause onto forearms". New: "pause easing from hands and knees onto forearms and knees, shown without words".
- u09-1.md, day 101 shape. Old: "with a forearm pause for E". New: "for E a pause easing from hands and knees onto forearms and knees, shown silently,".

## Unit 11

**s11-E1. Fault was still there.** Item row, s11.md and d120 (at home) now match.

- Old: "From this new mark, get your ball to the wall and back with a bounce."
- New: "From this new mark, bounce the ball to the wall. Get it back under control here."

## Already fixed

- Unit 9 small fault 2. d099 now prints the three requests in its home directions. "Read question 1 below" is gone from d099 and d100.

## Left

- **s06-E1, small.** Unit field 5 gives "Run, dance and sit still" shown with help. The section plan and record keep that mark for prompting or a late stop. E1 is settled, and fixing it would reopen it.
- **s06-E1, small.** Its directions wording. E1 is not in this read.
- **s09-E1 and E1r, small.** Directions wording. They are not in this read.

## For the lead

1. **Movement safety.** Hands and knees to forearms and knees is a new movement for this unit. The key read asked for the unit's movement review to cover it. The safety lines were not changed.
2. **days.csv, day 122.** Add SHAPE.S4.2.9 to the codes, then refresh the day list in s11.md (u11 read, finding 2). Not edited here.
3. **Time.** No minutes were changed. The X67b call is seven words longer inside a 20-second group turn on day 67. On day 101 the silent showing sits inside a ten-second wave. Neither has been tried with a class.

## Items to read

- Unit 6: s06-X63, s06-X64, s06-E3a, s06-X65, s06-E3b, s06-E2c, s06-X67b, s06-X67d
- Unit 9: s09-X101d
- Unit 11: s11-E1

These match `keyread.unread`. X65 and X67d were settled before and are open again because they share the stop key. E2a and E2b are marked separately from E2c and did not change.

## Checks

Before and after: `unitplan.py check` all PASS. `rows.py check` 0 problems. `keyprep.py check` the same 3 faults, none in these units. `plan.py check` differs only in two word-count notes. `lint.py --changed` 0 lines after; the run before the first edit did not finish. `keypages.py` was not run: these units have no key page files. The course gate was not run.
