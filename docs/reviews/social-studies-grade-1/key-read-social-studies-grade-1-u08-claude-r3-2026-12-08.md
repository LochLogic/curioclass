# Key read: social studies grade 1, unit 8, recheck (Claude, run 3, 2026-12-08)

- Run: social-studies-grade-1-u08-20261208-3
- Items: 5 (s08-X85b, s08-X88b, s08-X90, s08-E4, s08-E6). Directions: none. Open points given: none.
- Solved cold: 5 on the packet path. The revised-record path of s08-E4 and s08-E6 was not solved cold (see "My own errors").
- Reader: Claude, a blind cloud worker who had not written, read, reviewed or fixed any part of this unit.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: CLAUDE.md (loaded by the session), the job file, packet.md, answers.csv, and through `keyread.py view`:
courses/social-studies-grade-1/u08-2/cards-exits-85-87.md (for s08-X85b),
courses/social-studies-grade-1/u08-2/cards-ama-and-lena-day-85.md (for s08-X85b),
courses/social-studies-grade-1/u08-3/cards-exits-88-90.md (for s08-X88b, s08-X90),
courses/social-studies-grade-1/u08-3/cards-saving-reasons-day-88.md (for s08-X88b),
courses/social-studies-grade-1/u08-3/sheet-three-jars-day-90.md (for s08-X90),
courses/social-studies-grade-1/u08-4/packet-day-92.md (for s08-E4, s08-E6),
courses/social-studies-grade-1/u08-3/cards-corner-bank-day-89.md (for s08-E6).

Opened after reveal: reveal.md, AGENTS.md, courses/social-studies-grade-1/u08-2/sheet-my-two-shops-page-day-87.md,
courses/social-studies-grade-1/u08-3/sheet-my-bank-page-day-89.md, courses/social-studies-grade-1/u08-4/d092.md.

## Item by item

- **s08-X85b:** matches the key on both asks (no, 2 and 5 make 7, more than 6; the book, 2 tokens). No fault.
- **s08-X88b:** matches the key on both asks. Two blocking faults below.
- **s08-X90:** matches the key (save jar; tokens kept for the watering can; the snack waits). No fault.
- **s08-E4:** packet path matches the key (each shop joined to a buyer, a different reason from each card, same price). Not solved cold on the revised-record path, so it goes in `--unsolved`.
- **s08-E6:** packet path matches the key (record page; record, interest, loan repaid; interest is not wages). Two blocking faults below.

## Blocking faults

1. **s08-X88b, key step for the first ask is narrower than what was taught (data stage, items.csv).** The step credits only "the ticket was planned and the gate was not". Day 88 teaches the comparison as "which can wait, which cannot" (cards-saving-reasons-day-88.md, "Compare two") and the day goal says the same. A child who answers "the gate cannot wait, the ticket can wait" gives a taught, right difference and may get no credit. Change the step to: "says the ticket was planned (a known day) and the gate was not, or that the ticket can wait and the gate cannot".
2. **s08-X88b, the card's mark gives away the spoken answer (page stage, cards-exits-88-90.md, day 88 exit card).** The mark is read aloud before the spoken ask: "circle the reason to save for something nobody planned". The first spoken ask then asks how the gate and the ticket differ, and the key's answer is that the gate was not planned. The mark hands the child the key's words. Change: hear the spoken ask before the mark is read, or (as the day 85 card does) put the spoken ask on a new case that the mark does not use.
3. **s08-E6, the revised My Bank Page path cannot show interest (page and data stage).** d092 scores items 1 to 6 first from revised records; the key says the record card meets the circle and a loan drawn with money coming back meets the borrowers part. But the savers step needs "recorded and earns a little interest", and the second ask is "Is interest wages?". sheet-my-bank-page-day-89.md never asks about interest, so no part of that record can meet the interest step or the wages ask. Change: either add a box to My Bank Page, "The little extra the bank pays the saver (interest)", or write in the key that the interest part and "Is interest wages?" are scored only from the day 92 spoken ask.
4. **s08-E6, the savers step asks for more than the question (data stage, items.csv).** "What does the bank do for savers and for borrowers?" is answered fully by one thing for savers and one for borrowers, but the step needs both "recorded" and "earns a little interest". A grade 1 child who says "keeps your money safe and pays a little interest; borrowers pay it back" could lose credit. Change the step to: "names one thing the bank does for savers (keeps or records their savings, or pays a little interest) and says borrowers repay".

## Small faults

- **s08-E6, mark choices:** the read-aloud stem says "the card that shows what the bank records" and the right choice is "savings on a page", so the mark can be passed by matching words. Soft under AGENTS.md (an exit passable by pointing). Change: "circle the card that shows something a bank really does".
- **s08-E4:** the stem says "Use the packet story", but only Part 4 (the shop cards) is needed. Change to "Use the two seed shop cards".
- **s08-X85b:** "What does it cost" could be heard as "what is given up" (the game). Day 85 teaches cost as tokens, and the exit comes before day 86, so the risk is low. A child who adds "and Nia can't get the game" should not lose credit. The key already counts that as teacher talk.
- **Tool (not unit):** the packet showed 0 pages under "Pages the items print on", although d092 prints [[s08-E4]] and [[s08-E6]] and says they are scored first from revised records. So a blind reader could not see the revised-record path before reveal. This is for the lead, as a keyread.py point.

## My own errors, unsolved items and rules

- I did not view the revised records (My Two Shops Page, My Bank Page) before reveal and did not make up a sample for them, because the packet listed no print page and I did not find the record path. That leaves s08-E4 and s08-E6 unsolved on that path. I list s08-E4 in `--unsolved`. s08-E6 goes in `--bad` because of faults 3 and 4, and will go to a new reader anyway. Its record sheet link is still missing and must be made on that read.
- The job file said to fill answers.csv with the Edit tool. I wrote the whole file at once with the Write tool. No helper script was used, and every answer was solved by hand.
- No helper folder was needed, so none was made.
- Not checked: the record sheet (record.md), day pages d085, d088 and d090 (where the exits print), sources, ledger reuse (not a full read), and the other items of the unit.
