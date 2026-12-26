STATUS: FAIL  
Line: section us-history-i 1.1

I read the complete section plan, all nine supporting pieces, the unit plan, the relevant course rules and data rows, and days 1 through 4. The inquiry sequence is coherent, the historical excerpts are supported by their sources, and the four exits use fresh situations. The section needs a repair route for students whose late tickets reveal misconceptions after the scheduled group has met. The readiness wording and the paper arrangement also need reconciliation.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u01-1.md:146-152, handbacks.csv:54-55 | FIRM | handoff | The Day 3 exception explicitly substitutes the E2 makeup for its repair. Day 4 does the same for E3. Neither provides a subsequent check, return and repair for a late miss. The Day 2 exception supplies all three for late E1 and readiness work. This breaks lessons.txt points 11 and 12 and the promised repairs at lines 49-51. A student who misses the makeup has no remaining slot for that error. | Extend the Day 2 exception to E2 and E3. Check late slips after class at 16 seconds each, return them privately and provide a separate five-minute supervised repair later on Day 3 or 4 when needed. For E2 use the existing 2+2+1 revision. For E3 use the existing 2+3 trace and revision. Record both routes in the handbacks and receiving pages. |
| u01-1.md:27, readiness.md:18-24, items.csv:111-112 | SOFT | content | The plan says to give the unit's readiness questions unchanged. R2 has been rewritten and R3 has different sentence punctuation from s01.md:58-59. Their intended answers survive, but the printed copies do not match word for word. | Restore the R2 and R3 stems directly from the corresponding unit-plan cells. Keep their IDs, keys and separate response routes. |
| u01-1.md:59,140, sources-4.md:10-17 | SOFT | content | The instrument explanation promises separate printed pages and two sheets for lateral reading. The supplied festival guide, funding notice and directory occupy successive blocks on one sheet. The independent maker is still identifiable. | Describe the actual paper routine in field 5. Have readers cover the other blocks, leave the guide, expose the funding notice and then expose the independent directory. |
| u01-1.md:172, opener.md:12, sources-4.md:25-34 | SOFT | other | Field 11 still calls the archive entries and town-meeting background sources to check. The pieces now exist and sources.csv records checked sources U1-23, U1-39 through U1-41 and U1-47. | Replace the outstanding-source sentence with the completed source IDs and retain only genuinely outstanding production work. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead:

- `handbacks.csv`, rows identified by `s01-X2` and `s01-X3`. Append to each `note` the late-paper check, private return and separate five-minute supervised repair on its receiving day. Preserve the existing ordinary-class slot and minutes.
- `items.csv`, `s01-R2`, replace `stem` with “A government repeatedly violates rights. In the Declaration's argument, who may replace it, and why?”
- `items.csv`, `s01-R3`, copy the complete stem from `s01.md:59`, preserving its original punctuation.

For the layer above:

- The assessment source requires reconciliation before the later sections are finalized. `s01.md:78-80,88-91,222` reserves the January 1777 Massachusetts petition. `sources.csv:151` and `items.csv:162-164` instead specify a 1779 Connecticut petition for E5, E7 and E8. Restore the unit-plan source in those downstream records unless the lead authorizes a change to the assessment. Neither petition appears in this section's teaching archive. This discrepancy does not fail section 1.1.
- `s01.md:63` describes the ten-minute readiness response in more than one way. The actual section and handbacks use five opening minutes and five teaching minutes. Clarify that allocation in the unit plan and preserve the worked example, consistent with UNIT-PLAN.md:109-113.

For the layers below:

- Carry the late E2 and E3 routes into `d003.md` and `d004.md`.
- Make the Day 4 assessment-practice handback executable while preserving the student's original source register.
- Correct the Day 1 marking direction and clarify the Day 2 supporting-question preparation, as detailed below.

Checked / not checked:

- Read the section's eleven fields, all four day blocks, opener, family note in both languages, readiness sheet, record, private key and four source sheets. Checked the relevant days, items, wrongs, errors, parts, handbacks, materials, ledger, source-map, sources and hard-to-see rows.
- Both required `dayshape.py report` commands completed. Their eight reported exceptions concern Unit 5. None names this section or its four days. `frame.py check us-history-i` returned zero failures.
- The filtered `lesson.py check` stopped with `FileNotFoundError` because the sandbox had no usable temporary directory. The read-only `check_day`, `check_piece` and additional gate functions returned zero failures for all thirteen files. Printed page and ticket fit remain unverified.
- Verified the colonial and founding excerpts against the [Massachusetts Body of Liberties](https://history.hanover.edu/texts/masslib.html), [Pennsylvania Charter of Privileges](https://avalon.law.yale.edu/18th_century/pa07.asp) and [Declaration transcription](https://www.archives.gov/founding-docs/declaration-transcript). The town-election example agrees with the [National Park Service account of Samuel Adams](https://www.nps.gov/articles/000/samuel-adams-boston-revolutionary.htm).
- Verified both interpretations and their surrounding arguments in [Fiske, volume II](https://www.gutenberg.org/files/41266/41266-h/41266-h.htm) and [Becker, chapter VI](https://www.gutenberg.org/cache/epub/3093/pg3093-images.html). The omitted crowd actions and persuasive purpose agree with the [National Gallery of Art appraisal](https://www.nga.gov/stories/articles/paul-revere-artist-american-revolution).
- Verified the four archive extracts against the 1776 constitutions of [North Carolina](https://avalon.law.yale.edu/18th_century/nc07.asp), [Pennsylvania](https://avalon.law.yale.edu/18th_century/pa08.asp) and [New Jersey](https://avalon.law.yale.edu/18th_century/nj15.asp), and [Abigail Adams's March 31 letter](https://www.americanyawp.com/reader/the-american-revolution/abigail-and-john-adams-converse-on-womens-rights-1776/).
- The anticipated misconceptions are expressly from memory in the plan. Timing and teaching judgments are estimates, without classroom observation. No historical finding relies solely on memory. No rendered-art review or independent sensitivity study was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:1.1": {"courses/us-history-i/u01-1/family.md": "8b68d002b95c6f20", "courses/us-history-i/u01-1/key.md": "32f5b3caa9f32f34", "courses/us-history-i/u01-1/opener.md": "c716727d3d098af1", "courses/us-history-i/u01-1/readiness.md": "cb7aaf8abb93eba9", "courses/us-history-i/u01-1/record.md": "3354e132bc1ae469", "courses/us-history-i/u01-1/sources-1.md": "1d2093c0c80e27ce", "courses/us-history-i/u01-1/sources-2.md": "7a7d4fa937f297d2", "courses/us-history-i/u01-1/sources-3.md": "68817a0979aa79db", "courses/us-history-i/u01-1/sources-4.md": "030647026a8fe66c", "docs/courses/us-history-i/u01-1.md": "9512343ceac08196"}} -->
