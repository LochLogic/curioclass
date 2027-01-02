STATUS: FAIL  
Line: section world-history-i 10.3

I read the complete section plan, opener, both source sheets, unit 10 plan, relevant course rules and ledger rows, and both teaching days. The historical sequence is coherent, the two exits use fresh evidence, and the distinction between exclusion and silence is handled carefully. Two FIRM findings prevent a pass. The section claims an assessment item assigned elsewhere, and the day 144 source sheet lacks the writing space its central task requires.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u10-3.md:19` | FIRM | content | Field 3 claims ownership of A3. The unit plan's owner column at `s10.md:89`, `parts.csv:85` and `items.csv:1124` all assign it to 10.6. `UNIT-PLAN.md:191-193,250-253` requires the ownership entries to agree. | Replace the ownership line with “Unit assessment items owned: None. This section prepares students for A3, owned and administered by 10.6.” Retain the reservation instructions on line 21. |
| `courses/world-history-i/u10-3/sources-144.md:10-20` | FIRM | content | `u10-3.md:45,101,109` promises separate, large writing margins. `items.csv:1200` requires four arguments in one margin and four justified boundaries in the other. The sheet supplies ordinary full-width paragraphs without writing columns or spaces. The first three selections occupy approximately two printed lines each at the sheet's specified type size. The ordinary half-inch page margins cannot hold the keyed responses. This breaks `LESSON-DAY.md:211` and kit lesson 72. | Lay out the first four selections with dedicated writing areas for the argument and the group whose situation remains unsettled. Alternatively, provide four numbered two-column rows on the same sheet and change the margin directions consistently in the plan, sheet and P144-4. Keep the Wheatley challenge in the notebook. Verify the backed-sheet fit. |
| `courses/world-history-i/u10-3/opener.md:10-14` | SOFT | safety | The opener addresses cruel comments, personal testimony and reenactment, but omits the advance warning, permission to pause or write later, and explicit direction against asking a student to represent a people. Day 144 supplies most of these protections. Kit lesson 78 places them in the opener too. | Add the warning and participation choices before the Wheatley guidance. State that no student speaks for a people and that the teacher stops slurs immediately. |
| `courses/world-history-i/u10-3/sources-143.md:10-14`, `sources-144.md:10-18` | SOFT | content | The selections identify their authors and works, and the register records their rights. The individual rights lines called for by `LESSON-DAY.md:441-445` are absent from the source sheets. | Add concise attribution and summary-rights lines under the selections. Preserve the distinction between Curio Class summaries and quoted original texts. |
| `docs/courses/world-history-i/u10-3.md:117` | SOFT | content | The Voltaire link names the French 1763 edition, while `sources.csv:750` identifies a different online edition. The chapter supports the summary, but the register does not identify the particular page cited in the plan. | Align the source register with the checked French chapter, or list both editions with their respective uses. |
| `docs/courses/world-history-i/u10-3.md:51` | SOFT | timing | The three observed pairs require 6 × 45 = 270 seconds of teacher attention. The five-minute block leaves 30 seconds for the answer check. The spoken exchanges and individual annotation can overlap as planned, but the directions give no allowance for changing pairs or starting the verification. | Specify adjacent seated pairs and an immediate signal between turns, or use 40-second turns, leaving 30 seconds for transitions and 30 for verification. Keep the written alternative. |

Counts: 2 FIRM, 4 SOFT.

Data fixes for the lead:

- No ownership change to `parts.csv` or `items.csv`. The section plan must follow those rows.
- If using the numbered organizer solution, change `items.csv`, `s10-P144-4`, stem to “For each of the first four selections, state the argument in the first column. In the second, name a group and explain why its situation remains unsettled. Apply Wheatley’s reasoning to one gap.” Retain the existing answer and look-fors.
- For `sources.csv`, `U10-tol`, record the [1763 edition, chapter XXII](https://fr.wikisource.org/wiki/Trait%C3%A9_sur_la_tol%C3%A9rance/%C3%89dition_1763/22) as the edition used by the section if that link is retained.

For the layer above: none.

For the layers below:

- Correct the day 143 definition of property and align the workshop prompt with its key, as detailed in the days report.
- Carry the day 144 organizer correction into school and home instructions.
- The receiving plan `u10-4.md:60-67` drops Partners on the short path but does not expressly carry the smaller E144 group's library repair into independent work or name the promised meeting-entry recheck. Preserve both routes from `handbacks.csv:348` when writing day 145. Its day file does not yet exist.

Checked / not checked:

- Read `lessons.txt` first, then the specified section and day files, all of `s10.md`, relevant frame and scope lines, defaults, engine rules, lesson-day rules, section-plan rules and read calibration.
- Checked the relevant rows of `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `errors.csv`, `handbacks.csv`, `materials.csv`, `hard-to-see.csv`, `ledger.csv`, `sources.csv` and `source-map.csv`. Checked the shared record sheet and adjacent handoffs.
- Both verbose day-shape reports completed with no findings naming this section or its days. `frame.py check world-history-i` returned zero failures.
- The standard lesson check stopped because the sandbox has no usable temporary directory. The targeted non-rendering check returned zero failures for both days and all three pieces. The repository-wide non-rendering retry had not finished at reporting time. Physical print fit remains unverified.
- Checked the historical claims against [Locke](https://www.gutenberg.org/files/7370/7370-h/7370-h.htm), [Montesquieu](https://plato.stanford.edu/entries/montesquieu/), [Rousseau](https://www.gutenberg.org/files/46333/46333-h/46333-h.htm), [Voltaire](https://fr.wikisource.org/wiki/Trait%C3%A9_sur_la_tol%C3%A9rance/%C3%89dition_1763/22), [Wollstonecraft](https://www.gutenberg.org/cache/epub/3420/pg3420.txt), [Muceni on du Châtelet's preface](https://montesquieu.unibo.it/article/view/14626), [du Châtelet's scientific work](https://plato.stanford.edu/entries/emilie-du-chatelet/) and [Wheatley's letter with its editorial introduction](https://hamilton.gilderlehrman.org/supporting-document/phillis-wheatley-reverend-samson-occom-slavery-1774).
- Checked background against [Enlightenment](https://plato.stanford.edu/entries/enlightenment/) and [Brooks on print and debate](https://pressbooks.palomar.edu/europeaconcisehistory2/chapter/the-enlightenment/). Confirmed the [Rankin and Weise textbook record](https://dc.etsu.edu/etsu-oer/13/), without independently collating the source-store chapter. The Mohegan biography remains marked browser check and is withheld from teaching.
- Anticipated errors are identified as memory-based in the plan. Timing estimates are planning judgments, untested in a classroom. No historical finding rests solely on memory.
- No rendered-image review, earlier reports, git history or prohibited folders were used. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:10.3": {"courses/world-history-i/u10-3/opener.md": "af3026db0af8cc4e", "courses/world-history-i/u10-3/sources-143.md": "445c22cee5f25adb", "courses/world-history-i/u10-3/sources-144.md": "6d6b130cc74b2366", "docs/courses/world-history-i/u10-3.md": "7e074e6dec179f33"}} -->
