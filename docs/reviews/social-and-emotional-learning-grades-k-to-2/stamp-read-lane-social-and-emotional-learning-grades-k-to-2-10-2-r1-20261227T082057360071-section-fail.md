STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 10.2

I read the complete section plan, opener and nine other pieces against unit 10, the relevant course rules, engine requirements and data rows. The sequence from asking what helps to thanking someone for a specific act and its effect is coherent. The section needs fixes before final read. The two shortened calendars lose required work, the grade 1 opening routine is incomplete, and the shortened day 99 cannot deliver its promised observation schedule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-2.md:101 | FIRM | engine | The once-weekly session allocates 5 + 3 + 4 + 5 + 3 = 20 minutes. It leaves zero minutes for independent practice before E97. ENGINES.md:54,103 requires a three-minute individual block. The independent exit cannot also supply that block. The combined outline also leaves the all-child check implicit. | Use five minutes for the E94 return, calm cue and tray retrieval, four for the mitten and arch model with the cards check, five for coached care and thanks, three for drawing the effect independently with the E94 group supported, and three for E97. Specify the scan and retry. Total 20. |
| u10-2.md:79-84,94-101 | FIRM | handoff | The separate short-year path in scope-and-sequence.md:123-125 folds day 98 into day 99. The plan supplies only the once-weekly combination. On the short-year path E97 has no scheduled return, and day 99 opens by returning an E98 that was never taken. Its small group also depends on that missing exit. | Add a day 99 short-year branch. Return E97 and repair D/J in the five-minute opening, including the offer-and-wait exchange. Use the two-minute Together for the paper-chain reply and check, three minutes for yarn care, two for trading the act and effect of thanks, four for the independent counter note and exchange, and four for E99. Use E97 for the group. Omit E98 feedback on this path. Carry the branch onto d097 and d099 and into handbacks.csv. |
| u10-2.md:36,54,64,79,94,109 | FIRM | lost | Unit plan s10.md:33 and scope-and-sequence.md:11,16 require the opening calm routine, including counting to five in grade 1. The plan offers only an optional stop and breathe before a turn. All three day pages inherit the omission. | Put the grade 1 cue in each opening. Allow 15 seconds to stop, breathe and count to five or watch, 105 seconds for the return, contrast and retrieval, then 2 × 90 seconds for exchanges. Total 300 seconds. On 97 reserve the second minute for the tray and mitten. |
| u10-2.md:54,90,96-97 | FIRM | one-adult | The common instruction promises one pair heard in the opening and two during Partners. Dropping “explain the fit” on 99 leaves 90 seconds of private preparation and one 90-second exchange. Hearing two pairs requires 4 × 45 = 180 seconds of exchanges. Only 90 remain. The 90-second private preparation cannot be counted again. | On the shortened day 99, seat three selected pairs beside the teacher. Hear one in each opening exchange and the third in the yarn exchange. Put that exception in the plan, opener and d099 print instructions. |
| links.md:7,11 | FIRM | content | The teacher note promises separate pictures of the act and new space. The first panel shows a person beside broken links. The second shows the links with outward arrows. Neither depicts the helper stepping back. The plan at u10-2.md:94 requires every child to point to that act, and d099.md:39 checks that exact point. This is missing picture content. | Give the first panel a clear helper moving away from the links, with the original and new positions distinguishable. Retain the second panel for the resulting workspace. Keep one actor per view and leave both panels free of answers to E98. |
| u10-2.md:40 | SOFT | content | The C example conveys the same error as errors.csv:123 and u10-1.md:45 but changes both example lines. The brief asks for copies of data to agree word for word. | Use the existing contrast of the dough watcher claiming the mitt versus “Mine isn't ready yet.” Carry the same contrast onto day 97. |
| care.md:7,11 | SOFT | content | The care pictures show a question and positions. The pictured waiting hand promised at u10-2.md:109 is missing. The coach is told to point to a pause, although the hand gesture can still be modeled live. | Add a waiting palm beside the question cue on the practice card and identify it in the teacher note. |
| builder.md:7, care.md:7, links.md:7, yarn.md:7 | SOFT | other | The teacher notes contain malformed quotation marks and an apostrophe. Direct UTF-8 inspection confirms that these characters are in the files and the corresponding sources.csv notes. | Restore ordinary quotation marks around the spoken lines and the apostrophe in Kay's. Correct the four matching source notes together. |
| notes.md:7,11 | SOFT | content | The starter pictures depend on color to identify the blue counters. LESSON-DAY.md:217 calls for readable black-and-white printing. The spoken description helps, but the printed distinction may disappear. | Give blue counters a consistent internal mark and leave the other counters unmarked. Mention that distinction when describing the starters. |
| u10-2.md:123 | SOFT | other | The closing inventory still says to make the scenes, cards, response pieces and records. The files and source rows now exist. | Replace the outstanding inventory with the actual remaining work, including the card-content corrections and any pending print verification. |

**Counts: 5 FIRM, 5 SOFT.**

**Data fixes for the lead:**

- In `handbacks.csv:97`, retain the ordinary 97 to 98 route and add to `note` that the short-year route returns E97 in day 99's five-minute Warm-up instead.
- In `handbacks.csv:98`, add to `note` that this route applies only when day 98 runs separately.
- In `ledger.csv:1046`, replace “Offer a quiet pause” with “Open with stop, breathe and count to five, or watch.” Record the same returning routine on days 98 and 99.
- In `sources.csv:321-324`, restore the punctuation in `note` to match the corrected teacher notes. Update `s10-care`, `s10-links` and `s10-notes` descriptions for the corrected picture cues.
- Keep the ordinary day totals and exit IDs unchanged.

**For the layer above:**

- `s10.md:86-97,105` needs the two additional error letters already established in `errors.csv:130-131`, `wrongs.csv:549,551,553,565,567` and the section's field 4. Add J, helping without asking despite a fitting action, and K, naming the benefit without the act. Add their existing repairs to field 7. Kit 21 voice rule 12 requires the unit register to hold letters used by the wrong-answer rows. The section already distinguishes these errors correctly.

**For the layers below:**

- Carry the opening, calendar and shortened observation fixes onto the affected days. Restore the planned day 97 discussion question and complete the practice-question records described in the days report.
- Day 99 needs the corrected helper-act picture for its opening.

**Checked / not checked:**

- Read all 10 section pieces, the full unit and section plans, applicable frame and scope lines, DEFAULTS.md, the named engine and lesson rules, and relevant CSV records. Checked the adjacent handoffs without reading earlier reports.
- Both verbose day-shape reports found no issue in 10.2. Their sole plan finding concerned section 3.2, day 27. The frame check returned zero failures.
- The full filtered lesson check produced zero failures for these three days and remained running through the repository's remaining files. The course-specific equivalent completed with zero failures across the three days and all ten pieces. Browser printing was disabled to preserve the read-only boundary.
- Checked picture content from the source markup. Rendered appearance, physical print fit and classroom performance were not tested.
- The scenes and pieces are original. The error examples are identified as from memory in the plans. No outside factual source was required for this section. The school walk belongs to 10.3.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:10.2": {"courses/social-and-emotional-learning-grades-k-to-2/u10-2/builder.md": "01aae6d0f35e8cc7", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/care.md": "d86216f2387e06d2", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/links.md": "ac365a2c57c47ac9", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/message.md": "54cb32427ec5d750", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/notes.md": "a00a9b3191a0e08f", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/opener.md": "eaac4e45259598c0", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/view97.md": "332f360a660a537a", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/view98.md": "b076d0974eff8a0e", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/view99.md": "cf10aaad842228a4", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/yarn.md": "fef1116c8da2df35", "docs/courses/social-and-emotional-learning-grades-k-to-2/u10-2.md": "80a1f5f7c416754d"}} -->
