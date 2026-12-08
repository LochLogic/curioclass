STATUS: PASS
Line: section social-studies-grade-1 8.3 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-1/u08-3.md in full and its eight pieces (opener, saving reasons cards, Corner Bank cards, the credited federal extract, My Saving Page, My Bank Page, three jars sheet, exit cards 88 to 90, repair cards), against s08.md, days.csv rows 88 to 90, items s08-X88 to s08-X90 and s08-E5a to s08-E7, wrongs.csv and sources.csv 88A to 89E. Days, codes, owned items 5 to 7, collection and revision days (items 4 and 5 revised together on 90, item 6 collected 90 and revised 91) and the bank facts agree with the layers above. Bank facts: a record of the saver's amount, a little interest, loans repaid. They rest on 89A to 89C and the extract quotes 89A exactly with date. One FIRM: the E90 second spoken ask differed from s08-X90 and its card. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u08-3.md:39 | FIRM | copy of data | E90 second ask was "What does Pat wait to buy?" (ambiguous: the can or the snack). s08-X90 and the exit card say "What does Pat give up today to keep saving?" | Set to the item's ask (done). |
| docs/courses/social-studies-grade-1/u08-3.md:15, :81, :123 | SOFT | stale source note | Says the federal page was read 2026-11-14 and the credited extract is "to be made", "source to check". The extract exists (extract-savings-page-day-89.md), read 2026-11-20 per 89A. | Name the extract file and the 2026-11-20 read date; drop "to be made". |
| courses/social-studies-grade-1/u08-3/cards-repairs-section-8-3.md:14 | SOFT | reused case | E and O retry "three new cards" includes a bus fare for a trip next spring, already a day 88 table card. | Replace with, e.g., "a sun hat for the summer fair". |
| docs/courses/social-studies-grade-1/s08.md:83 | SOFT | layer above | Unit plan exit table day 90 spoken "What does Pat wait to buy, and why?" differs from items X90. | Align s08 table to items.csv. |
| docs/courses/social-studies-grade-1/u08-3.md (days 88 to 90) | SOFT | check | plan.py shape-note FAIL, course-wide baseline. | Course-wide pass. |

Counts: 1 FIRM, 4 SOFT.

Items whose printed task or key changed: none (plan copy only; the card already matched the item)
For the layer above: s08 field 5 exit table day 90 spoken ask to match s08-X90.
For the layers below: none

Checked:
- Plan vs s08, days.csv 88 to 90 (notes on collection and five-minute revisions), items X88 to X90 and E5a, E5b, E6, E7, wrongs E, F, O, P, Q, R.
- Extract quoted against 89A note; interest and lending wording against 89A to 89C; no real bank named; deposit insurance not taught; sharing may be zero.
- Jar arithmetic (8+8+4=20; 5+3+2=10).
- No family saving or bank questions.
- Minutes on each day.
- unitplan.py, plan.py, gate.py.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u08-3.md E90 second spoken ask now matches s08-X90.
Checks: unitplan.py PASS for u08-3; plan.py only course-wide shape-note lines; gate.py 0 failing, no new failing lines, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:8.3": {"courses/social-studies-grade-1/u08-3/cards-corner-bank-day-89.md": "7093f79d70f8cd86", "courses/social-studies-grade-1/u08-3/cards-exits-88-90.md": "443e55a690b2be9f", "courses/social-studies-grade-1/u08-3/cards-repairs-section-8-3.md": "9efd3809b6b0c008", "courses/social-studies-grade-1/u08-3/cards-saving-reasons-day-88.md": "49e421465e3f16c1", "courses/social-studies-grade-1/u08-3/extract-savings-page-day-89.md": "25b3bb1900afb9d8", "courses/social-studies-grade-1/u08-3/opener.md": "d80b999858396811", "courses/social-studies-grade-1/u08-3/sheet-my-bank-page-day-89.md": "3bcf8630e170495b", "courses/social-studies-grade-1/u08-3/sheet-my-saving-page-day-88.md": "58419f5c4dbe11de", "courses/social-studies-grade-1/u08-3/sheet-three-jars-day-90.md": "87a211683050bdce", "docs/courses/social-studies-grade-1/u08-3.md": "217b529a596a8554"}} -->
