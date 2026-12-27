STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 10.2

I read the full section plan, all ten pieces, the unit plan, the relevant course rules and ledger rows, and days 97 through 99. The section teaches both intended skills and reserves distinct assessment cases. One error classification contradicts the unit register. The section needs that correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-2.md:20 | FIRM | content | The plan assigns both sitting nearby and threading the beads to D. Unit plan s10.md:93 and errors.csv:124 define D as taking over despite the reply. Sitting nearby fails to provide requested help but takes nothing over. UNIT-PLAN.md:201-204 requires each wrong answer to fit its letter. The mistake reaches d098.md:36. | Keep D for threading the beads. Describe sitting nearby as another response that misses the request, without assigning D. In the day 98 contrast, show both unsuccessful actions and restore holding just the requested end. Keep J for helping without checking. |
| u10-2.md:83 | SOFT | content | The independent task changes the arrangement of the links but returns to the same broken chain, retreating helper and newly available working space already rehearsed with links.md. The different spatial arrangement gives some independent work, but the transfer is narrow. | Use a different worker needing space to spread out paper shapes. Have the child arrange the shapes to show what becomes possible. Keep the three minutes and the existing repair group. |
| u10-2.md:84; message.md:7-11 | SOFT | one-adult | The blank board has no way to retain loose pictures when raised. The instruction to secure answers leaves the method unspecified, especially for a child signing with both hands. The scan allows 90 ÷ 30 = 3 seconds per board. | Have children finish their messages behind folders, sign or speak on the signal, then reveal the boards flat on their desks. Specify a seated arrangement allowing the teacher to inspect all 30 in the allotted time, or provide reusable transparent sleeves. |
| u10-2.md:109 | SOFT | other | The planned day 98 question, “What can the puppet do now?”, is conveyed indirectly in partner work. There is no corresponding practice row in items.csv:493-494. LESSON-DAY.md:54-57 requires a row for each question. | Add a spoken practice row and use its reference during the second exchange on day 98. |
| builder.md:7; care.md:7; links.md:7; yarn.md:7 | SOFT | other | The saved teacher notes contain corrupted quotation marks and an apostrophe. The same corruption appears in sources.csv:321-324. These notes print on the teacher page. | Restore the intended quotation marks and apostrophe in all four notes and their matching source rows. Verify the saved UTF-8 text. |
| u10-2.md:101,113; sources.csv:6,30,315,323 | SOFT | other | The original-source usage records omit some reuse days that the materials rows and section plan name. The necessary files are present. | Add the relevant reuse days to the source records listed below. |

Counts: 1 FIRM, 5 SOFT.

Data fixes for the lead:

- `items.csv` add `s10-P98-3`, stretch `10`, unit `10.2`, day `98`, check `practice`, n `3`, code `~CASEL.Social Awareness.5`, part `thanks`, judged `teacher`, path `spoken`, skill `g1-soc-thankful`. Stem “What can the puppet do now?” Answer “Spread out the links to fix the chain.” Accept equivalent descriptions of how the extra space helps. Use “The helper stepped back” as the example missing the benefit.
- `wrongs.csv` add `s10-P98-3`, shown `The helper stepped back.`, error `E`, note `Names the act without its effect on the worker.`
- `sources.csv` restore the intended punctuation in `note` for `s10-builder`, `s10-care`, `s10-links` and `s10-yarn`.
- `sources.csv` append `99` to `s01-turn.days`, `97` to `s02-faces.days` and `s10-sail.days`, and add `97` to `s10-links.days` so its value is `97 98 99`.
- No change to `s10-X97` or its existing wrong-answer rows is needed. Those rows already distinguish takeover from skipping the question correctly.

For the layer above:

- `s10.md:86-97` omits J and K from the unit's prose error register, although `errors.csv:130-131` records them and the unit items use both. Add J, helping without asking, and K, naming the benefit without the act, with their existing examples and repairs. The unit register should agree with the unit's data.
- The five-minute Warm-ups agree with `days.csv` and the current kit. The older four-minute opening language in `s10.md:33` and `scope-and-sequence.md:11,13` should be reconciled when those documents are next maintained. No reduction of the current return time is warranted.

For the layers below:

- Correct the D classification on day 98 with the section correction above.
- The once-weekly handoff from day 97 is absent from the receiving teaching pages in 10.3. See the days report.

Checked / not checked:

- Read all eleven section-plan fields, ten pieces, the full unit plan, relevant frame and scope provisions, DEFAULTS.md, the specified engine and lesson rules, and the applicable CSV records.
- Checked the care and thanks reservations against `s10-E4` and `s10-E5`. Asking before acting is taught in d097.md:45-53 and d098.md:38-48. Linking the act and benefit is taught in d097.md:47-53, d098.md:50 and d099.md:59-63. Neither reserved case appears in the section's practice materials.
- Checked the pictures against their intended content and keys. No factual picture contradiction found. Visual quality and rendered dimensions were outside this read.
- All three standard schedules total 20 minutes. The once-weekly schedule totals 5 + 4 + 5 + 3 + 3 = 20 minutes. The short-year schedule totals 5 + 2 + 3 + 2 + 4 + 4 = 20 minutes.
- Both `dayshape.py` reports identify only day 27 in section 3.2, outside this read. `frame.py check` returned zero failures.
- The repository-wide filtered `lesson.py check` stopped because the sandbox had no writable temporary directory. The course-specific check with printing disabled returned zero failures for these three days and ten pieces. Printed page counts and slip fit remain unchecked.
- The section uses original fictional cases. No outside factual source was required. The anticipated errors are identified as from memory in the plan and register. No classroom trial was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:10.2": {"courses/social-and-emotional-learning-grades-k-to-2/u10-2/builder.md": "01aae6d0f35e8cc7", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/care.md": "fc3cd6d5d48d45c9", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/links.md": "8b719c9eb2a7f34b", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/message.md": "54cb32427ec5d750", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/notes.md": "83034d3a1b77625c", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/opener.md": "f8e2a09dbd667304", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/view97.md": "332f360a660a537a", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/view98.md": "b076d0974eff8a0e", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/view99.md": "cf10aaad842228a4", "courses/social-and-emotional-learning-grades-k-to-2/u10-2/yarn.md": "fef1116c8da2df35", "docs/courses/social-and-emotional-learning-grades-k-to-2/u10-2.md": "f824d50cb5081239"}} -->
