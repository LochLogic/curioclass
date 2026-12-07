STATUS: PASS
Line: unit economics 09 (trusted final read)

Read cold: docs/courses/economics/s09.md in full, against the frame's unit 9 row, its personal finance rules, the Algebra II bridge and the unit 9 teacher background, the scope and sequence's unit 9 section and course-level check 2, days.csv days 68 to 80, the progression rows econ-saving-interest (with ss8-public-budget one hop back), econ-credit, econ-borrowing-plan, econ-investing and econ-financial-regulators, the lens, the standard's check-set part and DEFAULTS.md. Days, sections, kinds, codes, the day 68 retrieval task with day 69 support, portfolio observations on days 74 to 76, and the assessment and respond days all match the layers above. Every offer and loan key was recomputed and is right, including the amortized payments. Two FIRMs were found. (1) The portfolio table claims to round the NYU Stern series, but two values are wrong against that file: the stock index at the end of 2009 is 79.9 (written 79), and the cash index at the end of 2008 is 101.4 (written 102). The fund value and the item 16 answers carried the error. (2) Field 2 said day 70's card is carried "into day 71 only; day 72 uses new offers". That contradicts the days.csv day 70 note, the frame and the econ-credit row: one offer and its payment table are set up once for days 70, 71 and 72. Both are fixed. Verdict as found: FAIL; after the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/economics/s09.md:93-96,63,117 | FIRM | wrong fact against the named source | The NYU Stern file gives S&P 500 with dividends -36.55% (2008) and +25.94% (2009): 100, 63.45, 79.9. It gives 3-month bills +1.40% and +0.15%: 100, 101.4, 101.55. The table had stock 79 in 2009 and cash 102 in 2008. The fund value, the day 76 total and the item 16 key followed the wrong stock value. | Stock 2009 is now 80 and cash 2008 is now 101. The fund in 2009 is 93.5 ((80+107)/2, no rebalancing). The common allocation reads 900, 823.50 and 841.50, with returns 0%, -8.5% and -6.5%. Items 16 (line 63) and the line 117 sample now say 841.50 and "still a 6.5% loss". |
| docs/courses/economics/s09.md:22 | FIRM | contradicts layer above | "Carry day 70's card into day 71 only; day 72 uses new offers". days.csv day 70 says the offer and its payment table are set up once for days 70, 71 and 72, and the frame and the econ-credit row say the same. | Changed to: carry day 70's card and its payment table, set up once, into day 71's report and day 72's credit plan. The plan totals that offer from its table before comparing new car offers C and D and the aid offers by the same method. |
| docs/courses/economics/s09.md:218 | SOFT | missing figures | The day 70 teaching card has no printed payment-table figures, though the goal map and days.csv rely on that table. | Give the table, for example a fixed monthly payment after the promotion, with its total. |
| docs/courses/economics/s09.md:182,88,86 | SOFT | minutes | A ten-minute whole-class repair "in the next teaching day's first ten minutes" collides with the fixed first five minutes on days 75 and 76 (portfolio observation and feedback). | Name which later part gives up the minutes on those days. |
| docs/courses/economics/s09.md:220-224 | SOFT | check set | No Tennessee row, although the frame asks each unit plan for one. | Add the Tennessee comparison. |
| docs/courses/economics/s09.md:49-66 | SOFT | one ask | Several items stack three or four asks (for example items 2, 8, 9 and 11). | Split them where the time allows. |
| docs/courses/economics/s09.md:76 | SOFT | dated figures | The G.19 rates (release of November 6, 2026) are stated without a "recheck before teaching" note, unlike the frame's other current figures. | Add "recheck before teaching". |
| docs/courses/economics/s09.md:202 | SOFT | sensitivity study | "Reached or not reached: unrecorded" for the community voices. | Record which sources were read. |
| docs/courses/economics/s09.md:158 | SOFT | register | Error C (nominal versus real) is shown on day 69, but real rates are taught and exited on day 68. | Show error C on day 68. |

Counts: 2 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: the section plan and day 70 must print the card's payment table (now carried to day 72) and use the corrected portfolio series (80, 101, 93.5; 841.50). The section plan must also read the saver's credit page and the withheld rights summaries in full before use. No u09 section plan was present to compare.

Checked:
- Agreement with the frame, the scope and days.csv: days 68 to 78, sections, kinds, codes, the retrieval task and its support, the running credit case, the college aid inside T3.6 and T2.6, the portfolio days, the assessment sitting and the respond day. Course-level check 2 draws on earlier units.
- The arc: the compelling question, supporting questions per day, a closing claim on day 76 revised on day 78.
- Every key recomputed: interest totals, real rates, car payments (316.59 and 216.14 for 7,000; 274.11 and 142.29 for 6,000), aid repayment (61.06 a month and 7,327.20 in total), exit figures and the matrix totals. The portfolio series was checked against the NYU Stern histretSP file.
- Minutes on days 69, 71, 74, 75, 76, 77 (6+4+6+10+5+7+7 = 45, plus 5 marking) and 78.
- Safety: no real lender, fund or money; no family debt asked; bankruptcy taught without shame; the vacated rule flagged; the agency status follows the frame's background.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s09.md, the portfolio table and its key (lines 93 to 96), item 16 (line 63) and the item 16 sample (line 117): corrected to match the NYU Stern file.
2. s09.md line 22: day 70's offer and payment table are now carried into days 71 and 72, as days.csv and the frame set.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:economics:9": {"docs/courses/economics/s09.md": "aca49a7789c54848"}} -->
