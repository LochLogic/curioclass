STATUS: FAIL
Line: section biology 8.3

I read the complete section plan, all six pieces, Unit 8, the relevant course rules and ledger rows, and the incoming and outgoing handoffs. The assessment covers both high school expectations, preserves the amended spoken evidence and reserves fresh cases for transfer. Two timing conflicts prevent a pass. The opening cannot accommodate both promises made above it, and the preparation allowances do not support the board-only route as written.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u08-3.md:94-103` | FIRM | timing | `s08.md:65` requires five minutes reading both packets. `days.csv:123` specifies five minutes of silent preview. `handbacks.csv:176` requires a separate minute for X121 before distribution. The plan gives only four minutes of preview. Honoring both promises takes 1 + 5 + 20 + 20 + 3 + 2 = **51 minutes**. The short route saves only four minutes, leaving 46, although `voice.txt:9` requires the droppable part to release at least five. | Resolve the opening allocation with the lead as described below. Preserve both 20-minute assessments, the private return, review and collection. Until resolved, identify this as a protected assessment with no full five-minute cut, using the Check-day exception for `drop_first`. Synchronize day 122 and its home route. |
| `docs/courses/biology/u08-3.md:90,105,111,132,148` | FIRM | timing | `voice.txt:6` allows ten minutes of preparation, or fifteen for equipment. Day 122 explicitly costs 10 + 4 + 3 + 3 = **20 minutes** without copies despite `prep_min: 10`. Day 123 allows three minutes for repair columns and four for the coast and panels. At the section's own 26 words per minute, the three assessment stems alone require 110 ÷ 26 = **4.23 minutes**, before labels and covers. The complete repair evidence has 231 words, requiring another 8.88 minutes. Day 123 proposes abbreviated repair labels but supplies no abbreviated master or corresponding reading procedure. The same preparation problem remains on short days. | Supply a reusable display master or a timed board transcription for each day. For the latter, put the essential figures, labels and comparison grid on the board and supply a complete neutral reading script for the omitted text, with reading and rereading allocated inside the existing intervals. Preserve access to every observation and prompt. Count first-use preparation, covers and seating separately. If a complete accessible route cannot fit, refer the preparation exception to the lead. |
| `courses/biology/u08-3/packet.md:43-54` | SOFT | content | The valley table introduces site T without identifying it as the terrace. The unit record explicitly locates the flooding, deaths and deposits on that terrace. Students can infer the intended location, but the comparison is unnecessarily ambiguous. | Add “T is the terrace beside the stream” before the table. |
| `courses/biology/u08-3/packet.md:37-41` | SOFT | other | The separator is a Markdown horizontal rule. The piece renderer treats it as a divider, with no forced page break. The plan depends on Valley beginning on the reverse. Actual pagination could not be checked. | Force a print break before the Valley heading and verify that both panels fit their assigned sides at the standard print size. |
| `docs/courses/biology/u08-3.md:117` | SOFT | mechanical | The hard-to-see statement paraphrases `hard-to-see.csv:122`, despite the requirement that copies of data agree word for word. | Use “A smaller input may slow future loss without immediately restoring habitat.” |
| `docs/courses/biology/u08-3.md:152` | SOFT | other | The remaining-work field still calls for the packet, scoring grid, strips and panels that are present in the section folder. | State that these pieces exist and identify the outstanding print and board-route verification. |

Counts: 2 FIRM, 4 SOFT

Data fixes for the lead:
- `materials.csv:164`, Clean diagram, change `used_days` from `121 122` to `121 122 123`. The note already promises its return, and `d123.md:26,36` explicitly reopens it.
- The proposed opening adjustment below requires a lead decision before changing the day row. No assessment item, point value or error-letter change is needed.

For the layer above:
- Reconcile `s08.md:65`, `days.csv:123` and `handbacks.csv:176`. The first two reserve five minutes for preview, while the third requires one minute before packets are distributed. The recommended allocation is one minute for the private return and four for preview, with the four-minute reading allowance inside each assessment item retained. Amend the unit sitting description and the day row's `opens` and `check_min` descriptions together if accepted. Preserve the full 50-minute sitting and identify the shorter sitting honestly.
- The unit plan's assessment scoring allocation of 60 minutes is explicit at `s08.md:131`. Keep it. The day needs a clearer marking schedule, as noted below.

For the layers below:
- Apply both section timing corrections to `d122.md:26,34-36,64,71` and the board preparation correction to `d123.md:26,78`. These are counted above once.
- The remaining day-specific findings are listed in the days report.

Checked / not checked:
- Read `lessons.txt` first, then the section plan and `grid.md`, `opener.md`, `packet.md`, `panel1.md`, `panel2.md` and `repair.md` in full.
- Checked the unit plan, applicable frame and scope lines, defaults, engine and lesson rules, section-plan requirements, and relevant rows in the days, items, wrongs, errors, parts, materials, handbacks, hard-to-see, ledger, source-map and sources tables.
- Checked the assessment arithmetic. Island earns 9 + 3 = 12, Valley earns 1 + 3 + 3 + 2 + 3 = 12, and retained speech earns 2. The total is 26. The rates are 12 and 0.00004 square kilometers per year, with a factor of 300,000.
- Checked all seven independent repair comparisons, including the reversed speed ordering, oxygen balances and fossil intervals. No incorrect numerical key found.
- Verified the transfer background against [Westbrook and colleagues, Beaver assisted river valley formation](https://www.usgs.gov/publications/beaver-assisted-river-valley-formation). The abstract supports flooding, vegetation loss, deposition, drainage after a breach and subsequent plant establishment. The packet appropriately identifies its chronology and observations as invented.
- Checked the standards against [HS-ESS2-7, Earth's Systems](https://www.nextgenscience.org/pe/hs-ess2-7-earths-systems) and [HS-LS4-5 evidence statements](https://www.nextgenscience.org/sites/default/files/HS-LS4-5_Evidence%20Statements%20Jan%202015.pdf). The two assessment tasks address the intended performances.
- The prevalence of errors A, C and D rests on the author's stated memory. I did not verify their prevalence against student work. The invented classroom measurements were checked for internal consistency.
- Both day-shape reports completed without a finding for section 8.3. `frame.py check biology` returned zero failures.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct in-memory `check_piece` checks returned no failures for the six pieces.
- No printed rendering, classroom trial or independent observation of teacher copying speed was available. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:8.3": {"courses/biology/u08-3/grid.md": "5eb4778714013d6e", "courses/biology/u08-3/opener.md": "2fabde03b7b6840c", "courses/biology/u08-3/packet.md": "1673804e79d0fb4a", "courses/biology/u08-3/panel1.md": "d002d49949aa4da2", "courses/biology/u08-3/panel2.md": "26ed7724fb565188", "courses/biology/u08-3/repair.md": "2487c88dc8f86fee", "docs/courses/biology/u08-3.md": "afe64913d66a8485"}} -->
