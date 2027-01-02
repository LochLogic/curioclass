STATUS: FAIL  
Line: days civics-government-and-civic-life 112-114

I read all three days in order against their section plan, unit plan, complete day rows, practice and exit items, supporting pieces and adjacent hand-offs. Day 112 passes. Days 113 and 114 exceed the section's explicit total-print ceiling. Their independent reading loads can fit with the specified read-aloud support. The day 114 engine-order fault and missing day 113 linear graph route are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d113.md:15 and work-113.md:8-75 | FIRM | content | Section plan:137 requires all print within 400 words. With item stems expanded using `lesson.words()`, the student packet has 274 words on the work sheet, 75 on Record 11, 56 on E113 and 23 in its questions. That is 428 even excluding the teacher's 79-word Side 1. The read-aloud exemption covers independent reading, but the section separately promises a total-print ceiling. | Remove at least 28 counted words from the student packet. Shorten the 34-word folding directions to “Fold at dots. Trace left, then reveal right. Keep Record 11 closed.” Move the repeated graph-reading directions into one concise legend and remove redundant directions already spoken. Recount with both exit stems and retain all curves and questions. |
| d114.md:15,98-120 and work-114.md:8-46 | FIRM | content | The same section-plan ceiling is exceeded independently on this day. Side 1 has 184 words, the work sheet 230, the exit case 18 and its question 16. Total 448 before a longer local panel replaces the Washington placeholder. A full 55-word replacement can raise that total to about 495. | Remove the repeated G, O and U directions from the work sheet where Side 1 already holds the prompts. Consolidate the source headings, comparison labels and repeated classroom directions. Provide separate repair and nonrepair versions of the lower panel if needed. Recount the longest 55-word local version with the exit included and keep the total at or below 400. |
| d112.md:31 and d113.md:31 | SOFT | timing | Each 90-second opening scan gives the other writers just one short label to add. The scan itself fits, at 30 × 3 seconds. The named work is unlikely to occupy the entire scan. | On day 112 have writers label the recipient and draw the direction of the payment. On day 113 have them label the voter count, write the turnout fraction and explain why the denominator represents the eligible group. Use the existing scan time. |
| d113.md:33,39 | SOFT | ladder | Unit plan:46 and section plan:93 call for retrieval of both buyer and seller interests. The opening asks who prefers lower prices. The teacher supplies the seller preference later. The concept is taught, but the retrieval gives incomplete evidence. | During the existing 45 seconds ask students to mark which side generally prefers a lower price and which prefers a higher price. Check both with the crossing. Put the additional instruction and answer in s07-P113-2. |
| d114.md:14 | SOFT | other | Days 113 and 114 both name the board. The room-board record in materials.csv:360 ends at day 112. The equipment is available in the day instructions, so the lessons can run. | Extend that room-board row through days 113 and 114. |

Counts: 2 FIRM, 3 SOFT

- Day 112: 0 FIRM, 1 SOFT.
- Day 113: 1 FIRM, 1 SOFT. The shared opening-scan finding is counted at day 112.
- Day 114: 1 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv`, s07-P113-2, append “Which side generally prefers a lower price and which a higher price?” to `stem`. Append “Buyers generally prefer lower prices and sellers higher prices” to `answer`, the required portion of `steps` and the successful sample. Increment version 2 to 3 and update the day version.
- `materials.csv`, `room board` with `made_day=108`, change `used_days` from `108 109 110 111 112` to `108 109 110 111 112 113 114`.
- No change to the numerical keys or exit goals.

For the layer above: `days.csv` day 113 says the exit occurs “within the five feedback minutes.” Replace that phrase with “in five minutes before five minutes of feedback,” matching `s07.md:89,287` and the actual day. The section-level findings and scope inconsistency are recorded above.

Checked / not checked:

- **Day 112 engine and time.** Retrieval at lines 31-33. Show and correction at 45-49. Fifteen genuine solo minutes after the five-minute E111 repair at 53-55. Individual exit and return at 63,90. Opening arithmetic is 60 + 20 + 90 + 10 + 25 + 25 + 45 + 25 = 300 seconds. Full day 5 + 10 + 5 + 20 + 5 + 5 = 50. Omitting Partners gives 45. Home totals 39.
- **Day 113 engine and time.** Retrieval at 31-33. Show and correction at 51-53. E112 repair at 55 fits the unit's expressly allocated guided minutes. Solo work at 59 gives 3 + 10 = 13 minutes, including a 30 × 8 = 240-second silent scan. Exit and subsequent feedback at 63-65, with U carried at 92. Opening arithmetic is 60 + 15 + 90 + 10 + 55 + 45 + 25 = 300 seconds. Full day 5 + 10 + 2 + 10 + 13 + 10 = 50. Removing the enlargement and three discussion minutes gives 45. Home totals 40.
- **Day 114 engine and time.** Retrieval at 31. The Show sequence at 43-47 needs the section correction. The five-minute repair at 51-55 permits 60 + 20 + 65 + 95 + 30 + 30 = 300 seconds for combined misses. Fifteen solo minutes remain at 57. Individual exit and hand-off at 65,92. Opening arithmetic is 60 + 25 + 90 + 10 + 90 + 25 = 300 seconds. Full day 50, shorter day 45, home 40.
- **E112, s07-X112.** Withholding, tax types and pooled receipts are taught at d112:37-41. Funding evidence and full-cost limits are practiced at 45-55. The wage values, tax-to-fund assignments and services on e112:12 are fresh. The student must join the records and distinguish the unrelated deductions. No complete answer is supplied.
- **E113, s07-X113.** Funding versus use is taught at d113:37,88,104 and work-113:14. The competing school applicants on e113:12 require a fresh rivalry judgment. No answer is supplied.
- **E113, s07-X113b.** Marginal benefits, unchanged supply and efficient crossings are taught at d113:41-43,51-53,106-108. The fresh graph at e113:14-26 gives private quantity 2 and efficient quantity 4. Students must explain the neighbor benefit and quantity gap. The graph is evidence for the inference.
- **E114, s07-X114.** Scarcity and forgone alternatives are taught at d112:33 and d114:39,57. Proposal, authorization and actual spending are distinguished at d114:35-47 and work-114:12-26. The fixed 30-unit recommendation at e114:12 requires a new conditional inference. The same answer is absent from the practice materials.
- **Practice and hand-offs.** Checked every practice ID against the day text and pieces. Record 11 moves from 3 to 4 for compost and 3 to 2 for freight. Budget changes are public health +$4,868,536, schools +$11,797,813 and parks −$291,000. The return chain matches d111:88 through d115:31,51, including the separate U flag. No personal financial disclosure is required.
- **Preparation and marking.** Each day allocates 5 + 3 = 8 preparation minutes, plus the separate 30-minute locality preparation. Each marking estimate is 30 × 20 seconds = 10 minutes including cues. These are untested estimates.
- **Mechanical checks.** Both dayshape reports and the frame check have no in-scope failure. The standard lesson check stopped because the sandbox had no writable temporary directory. The print-disabled rerun reported zero failures on these three days and only informational kit-number notes. Direct checks of the days and pieces also returned zero failures. The repository-wide rerun had not finished at reporting time.
- Physical print fit, handwriting space on rendered slips and live classroom performance were not verified. No outside factual finding rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:civics-government-and-civic-life:112": {"courses/civics-government-and-civic-life/u07-5/d112.md": "b4d0fa8cf6076b50"}, "day:civics-government-and-civic-life:113": {"courses/civics-government-and-civic-life/u07-5/d113.md": "0d208a2895aae9a4"}, "day:civics-government-and-civic-life:114": {"courses/civics-government-and-civic-life/u07-5/d114.md": "68a17efb43848aab"}} -->
