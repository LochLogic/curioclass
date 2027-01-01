STATUS: FAIL
Line: days math-grade-6 151-154

I read days 151 through 154 in full and in order, including teacher, student and home directions, expanded item text, associated pieces, preceding repair promises and the receiving handback directions. All four days run the explicit engine in substance and teach their core statistical goals. Two FIRM discrepancies remain in the repair and return instructions. The second belongs on the receiving page in section 8.5. Neither requires changing a teaching goal or reducing assessment evidence.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d152.md:52,130; items.csv:1881 | FIRM | handoff | `wrongs.csv:1690` directs the teacher to order five shuffled cards and match ends for E151 error K. The day instead orders three cards, then inserts 22 into a row whose correct starting order is already printed. The five-card repair named in the key never occurs. `s08.md:136` requires one repair for each error, and `u08-4.md:46` requires ordering before insertion. | Give the K group five shuffled cards, 23, 11, 19, 29, 16. Order and match ends, restore the five, then insert 22 and circle the surviving pair. The six ordered values are 11, 16, 19, 22, 23, 29. The pair remains 19 and 22. Use 30 seconds for cues, 90 to order and match, 120 to restore, insert and match again, and 60 to check. Total 300 seconds. |
| d154.md:96–98; u08-5/d157.md:18,29,39 | FIRM | handoff | Day 154 promises that students locate both the marked Band folder page and E154 in the first minute of day 157 Groups. `handbacks.csv:182` and `materials.csv:365` require both. Day 157 lists and returns the slip only, and its preparation instruction places that slip above the two assessment originals. The Band folder page is absent from the receiving directions and its own material row ends on 154. This breaks the two-sided handoff required by `LESSON-DAY.md:145–149`. | Keep day 154's promise. On day 157 name the Band folder page in materials, file E154 directly above the marked Band page and both above the assessment originals, and direct students to locate both formative papers and read the visible corrections during minute one. Preserve the two minutes for each assessment record. Total 1 + 2 + 2 = 5 minutes on both paths. |
| d152.md:34 | SOFT | timing | The first 30 seconds hold opening folders, reading the mixture, calculating two products, writing both, revealing both answers, checking them and raising a response. The whole opening already uses 30 + 90 + 75 + 90 + 15 = 300 seconds. There is little margin for the first verification, although the arithmetic is accessible. | Have students raise their two large quantities together. Reveal the check immediately after the first scan and let students reverse-check while the second problem is introduced. Keep the two-minute reasoning and three-minute algorithm allocation. |
| d152.md:66; items.csv:1677 | SOFT | other | The generated slip allocates only one ruled line immediately after part (a), which asks for two justified choices. The larger response box appears after part (b). The blank reverse is available, so the task can still run. | Explicitly direct students to write the two reasons for part (a) on the blank reverse and label them Set 1 and Set 2. Keep part (b) on the front. |
| d154.md:67; items.csv:1679 | SOFT | other | The teacher assigns the plot to the squared reverse and the two-sentence caption to the front. The generated front places the larger response box beneath the drawing request and only one ruled line beneath the caption request. Students may overlook the available box. | Tell students to use the large front box for both caption sentences and the squared reverse for the plot. Preserve both sides and all requested evidence. |

Counts: 2 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 0 |
| 152 | 1 | 2 |
| 153 | 0 | 0 |
| 154 | 1 | 1 |

The day 154 count includes its outgoing handoff once. The receiving-page correction belongs to day 157.

Data fixes for the lead:

- `items.csv:1881`, `s08-P152-6`. Replace the stem with “Order the five cards 23, 11, 19, 29, 16. Match the ends. Restore the cards and insert 22. Circle the middle pair.” The answer, required steps and meeting sample should show the ordered five, middle 19, then the ordered six and pair 19 and 22. Preserve the ID and increment the version. The existing K repair note in `wrongs.csv:1690` can then stand.
- `materials.csv:334`, Band folder page. Change `used_days` from `143 154` to `143 154 157`. Add “File beneath Statistics slip 154 and return both privately in day 157 Groups. Neither is revised or scored.” Keep `scored=no`. Retain `handbacks.csv:182` and `materials.csv:365`.

For the layer above: none. The named repairs, lessons and assessment demands can be preserved.

Checked / not checked:

- **Mechanical checks.** Both verbose day-shape reports returned zero engine faults. The ordinary lesson check encountered the sandbox's temporary-directory restriction. The print-disabled rerun reported zero failures for each of the four days and five pieces. Direct in-memory day and piece checks also returned no failures. The frame check passed. Printed page fit remains unverified.
- **Engine and minutes.** Days 151 to 153 each total 5 + 10 + 5 + 20 + 5 + 5 = 50 minutes. Day 154 totals 5 + 5 + 12 + 18 + 5 + 5 = 50. Removing Partners gives 45 each time. The first three days retain 15 minutes after a five-minute repair. Day 154 puts the repair in its planned Teach slot and retains 18 minutes of individual work. All meet the 13-minute floor.
- **One adult.** Each opening allocates two scans of 30 × 3 = 90 seconds. Together on days 151 and 153 uses 120 + 90 + 90 seconds. Day 152 uses 60 + 90 + 90 + 60. Day 154's quartile retrieval uses 15 + 45 + 30 + 90 + 90 + 30 seconds. Its Together block uses 4 + 2 + 3 + 1 + 2 minutes. The seated pair work runs simultaneously for 1 + 1 + 2 + 1 minutes. Each exit uses 15 seconds to close work, 240 to answer and 45 for collection.
- **Preparation and marking.** The stated preparation is 5 + 3 = 8 minutes each day. Days 151 to 153 budget 30 × 20 seconds = 10 minutes of marking. Day 154 budgets 60 × 30 seconds = 30 minutes across two batches. These are planned estimates. Actual copier speed, handwriting and marking speed were not tested.
- **Reading and home work.** The checker reports student-page counts of 224, 220, 265 and 224 words. Including the principal reverse sheet and exit gives 272, 300, 343 and 316 respectively before applicable retries and reused material. The additional required reading remains within the 400-word limit when the earlier number cards are used for their numerals and the teacher reads contexts aloud as directed. Home plans total 35, 35, 36 and 39 minutes.
- **Safety and access.** The activities use supplied paper records, with no personal disclosure, food, hazardous movement or student cutting requirement. The pages provide alternate scales, written responses and exact dictation.

**Exit-by-exit teaching and answer audit**

| Item | Where taught | Where the answer was checked |
|---|---|---|
| E151 | `d151.md:38–46,54` teaches ordering, paired removal, halfway position and interpretation. | Checked Number panels, the posted spans, practice rows, partner check and student definition. The new list requires sorting before obtaining 7.5 centimeters. No worked answer for that list was visible. |
| E152(a) | `d152.md:38–46,54–56` compares coincident centers and centers separated by a distant reading. | Checked Moving ends, the changed plots, both practice claims and the partner example. Neither exit set is the modeled record. The key accepts either supported choice for Set 1. |
| E152(b) | `d152.md:40–46,56` demonstrates how changing one end changes the total and mean while preserving the middle position. | Checked the original row and all replacements. The effect of 17 on the new set must be explained independently. |
| E153(a) | `d151.md:38–46` and `d153.md:38–44,52` teach ordered halves, half medians and exclusion of a lone median. | Checked Number panels, Half brackets, the deliberately duplicated 16 and the added end cards. The exit list is fresh. Median 6 and quartiles 3 and 10 are correct. |
| E153(b) | `d153.md:40,52–54` contrasts full spread with the width between quartiles. | Checked both worked widths and the corrected partition. The new width of 7 centimeters requires using the correct two landmarks. |
| E154(a) | `d153.md:38–54` and `d154.md:39–53` teach quartiles, the five positions, scale, box, median and whiskers. | Checked both Box outlines figures, the six-card model, shifted landmarks and saved band dots. The new five-number summary is 1, 3, 5, 7, 9. No completed plot for that case is supplied. |
| E154(b) | `d143.md:49–59`, `d152.md:38–56` and `d154.md:49–57` teach counting repeated observations, measurement description, pattern and pair choice. | Checked the Band folder page, Box outlines, the sentence frame and teacher feedback. The measurement information is supplied as data. Students must count, recognize the new pattern and defend a pair. Both justified pairs receive credit. |

The four exit datasets are reserved from practice. The lesson directions close notebooks, folders, scrap and practice and cover the board, charts and models before individual evidence. Earlier histogram, equal-sharing and distance instruction was also checked against the preparation needed for F3 and F4. The [base unit's lesson sequence](https://im.kendallhunt.com/MS/teachers/1/8/index.html) supports the cited lesson numbers. Error predictions are from memory as labeled in the plan. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:151": {"courses/math-grade-6/u08-4/d151.md": "b7315cbdc41e39a3"}, "day:math-grade-6:152": {"courses/math-grade-6/u08-4/d152.md": "f6d895bb22a00c43"}, "day:math-grade-6:153": {"courses/math-grade-6/u08-4/d153.md": "a67dce705517bfec"}, "day:math-grade-6:154": {"courses/math-grade-6/u08-4/d154.md": "0e4b1bf27b028298"}} -->
