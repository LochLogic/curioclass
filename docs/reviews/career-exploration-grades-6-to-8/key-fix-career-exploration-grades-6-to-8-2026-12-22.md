# Key fixes, career exploration grades 6 to 8, units 2, 4, 5 and 6 (2026-12-22)

Units 1, 3 and 7 belong to another worker and were not touched.

## Changed

| Item | Where | Old words | New words |
|---|---|---|---|
| s04-P1b (version 2) | items.csv, samples | Turn the screen off overnight. | Run the menu screen from 6:45 to 9 a.m. and noon to 2 p.m. so staff can update it and diners can read it at both meals. |
| s04-P1b | s04.md field 5, positive and wrong-dollar examples | Try switching off unused lights. | In August, run the menu screen from 6:45 to 9 a.m. and noon to 2 p.m. Staff can update it and diners can read it at both meals. |
| s06-Q7 (version 3) | items.csv, stem; same prompt in s06.md and u06-1.md | Why couldn’t Ren’s preparation alone explain getting the interview then? | Name one thing Ren did to prepare. Why couldn’t preparation alone explain getting the interview then? |
| s06-Q4 (version 3) | items.csv, stem; matching teacher line in u06-1.md | Recommend coverage for both jobs by name using their costs and the dated budget line. | Name both jobs and recommend a Saturday package. Compare its combined cost with the dated budget line. |

Answers and full-credit criteria did not change. s06-Q4 was a small fault, fixed because the item goes back to a reader anyway. The reader's wording for s06-Q7 named chance and timing. It was not used because it gives students part of what they must explain. Days 57 and 83 print items by id, so they needed no edit.

## Already fixed when checked

- s05-Q1 to s05-Q8. Day 67 exists and prints all eight by id, so the words match items.csv. Every sheet needed is there: frame, pickup, industry, short, mark, and a separate slip for Q8. Nothing found on them gives an answer away.
- s05-P1 to s05-P8. Day 67 prints them, and days 62, 65 and 66 with their sheets tell students to make every part that is scored.
- Unit 6 missing page. Day 83 exists and prints P1 to P6 and Q1 to Q8 by id. All its sheets exist. Nothing found on them gives an answer away.
- Unit 2. Day 29 exists too, and prints Q1a to Q5 and P1a to P5.

## Directions files written

In the worktree, `_scratch/keyread/directions-career-exploration-grades-6-to-8-u02.md`, `-u04.md`, `-u05.md` and `-u06.md`. Each holds a complete made-up sample for the scored work. The s02-X30 and s06-X84 slips are left blank for the reader. keyread's own check found no printed answer in any of them.

## Left, and why

These are small. None can change a score. Each fix would reopen pages or plans that are green now.

- s05-Q1. frame.md line 22 "Repairs paid for by customers $58" is close to Jo's opening story. Possible wording: "Mat cutting paid for by customers $58", with the same change in s05.md line 66.
- s05-Q2, s06-Q3, s02-Q2. A number also appears in earlier practice (10 inches, twenty plates, 17 sales). The number does not supply an answer.
- s06-Q2. Practice slip C on tray.md is a close match.
- s06-Q5c. The last sentence of band.md, "His employer supported him as he learned.", could be deleted.
- s02-Q4. On models.md, "Update a teammate." could become "Arrange shared supplies so the next shift can find them", with days 20 and 21 changed to match.
- s04-Q1, s04-Q4, s04-X58, s06-R2, s02-X24. Small faults in items that are not going back to a reader.

## For the lead

- No text change is needed in a file I may not edit.
- s04.md, s06.md and u06-1.md changed. The stamps for unit plans 4 and 6 and section 6.1, and the pages under them, need a re-check.

## Ids to read

- Unit 2 (19): s02-X28, s02-Q1a, s02-Q1b, s02-Q2, s02-Q3a, s02-Q3b, s02-Q4, s02-Q5, s02-P1a, s02-P1b, s02-P1c, s02-P2a, s02-P2b, s02-P2c, s02-P3, s02-P4a, s02-P4b, s02-P5, s02-X30
- Unit 4 (1): s04-P1b
- Unit 5 (17): s05-P1, s05-P2, s05-P3a, s05-P3b, s05-P4, s05-P5, s05-P6, s05-P7, s05-P8, s05-Q1, s05-Q2, s05-Q3, s05-Q4, s05-Q5, s05-Q6, s05-Q7, s05-Q8
- Unit 6 (17): s06-Q1, s06-Q2, s06-Q3, s06-Q4, s06-Q5a, s06-Q5b, s06-Q5c, s06-Q6, s06-Q7, s06-Q8, s06-P1, s06-P2, s06-P3, s06-P4, s06-P5, s06-P6, s06-X84

## Checks

plan.py check: same as before my edits except two word counts (s04.md, s06.md). keyprep.py check: same as before, 0 faults. rows.py check: 0 problems. lint.py --changed: 0 lines. The course has no key-pages.csv, so keypages.py was not run. gate.py was not run.
