STATUS: PASS
Line: section biology 2.2

Read the complete section plan, all eight non-day pieces, the unit plan, the relevant course rules and ledger rows, and the four receiving day pages. The section is ready for a final read. It preserves the distinction between copying information and acquiring specialized jobs, supplies both directions of the required representation translation, and protects the unseen assessment case. The four exit records are usable and consistent with their keys. Three small corrections remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u02-2.md:5-7 | SOFT | other | The header omits the section's day range, counts by kind and the plan designation required by UNIT-PLAN.md:237-238. The information is recoverable from the day blocks. | Add “Biology. Days 18 to 21. Understanding 2, Fluency 1, Application 1. A plan, not a lesson.” Keep the unit link. |
| docs/courses/biology/u02-2.md:11-13,32 | SOFT | content | The standards field leaves the day 21 DNA-to-protein connection implicit. The first draft is explicitly HS-LS1-1 in items.csv:113 and uses the earlier sequence-to-function work. | Add “HS-LS1-1, connection on day 21. Reuse the sequence, chain, shape and function evidence from section 2.1 in the first unscored draft.” |
| docs/courses/biology/u02-2.md:147 | SOFT | content | The visible counting convention is still marked as needing a source check. The reference is already recorded in sources.csv:22. The photograph's source row also gives an inaccurate author and describes a classroom image as background reading. | Replace the outstanding source note with “Use the onion-root reference for visible chromosome changes. Counting each complete cell once is our classroom convention.” Correct B2-7 as specified below. |

Counts: 0 FIRM, 3 SOFT

Data fixes for the lead:

- `data/plans/biology/sources.csv`, B2-7, line 20. Set `author` to `Berkshire Community College Bioscience Image Library`, `kind` to `micrograph`, `use` to `teach`, and `citation` to `Berkshire Community College Bioscience Image Library, Mitotic Stages in Apical Meristem of Allium Root Tip`. Keep the existing URL, CC0 rights and days. The [photograph's catalog entry](https://commons.wikimedia.org/wiki/File:Mitotic_Stages_in_Apical_Meristem_of_Allium_Root_Tip_(37385546586).jpg) identifies the creator, magnification and license. Day 18 uses the photograph directly.

For the layer above: none

For the layers below: Day 21 needs the missing item row for its whole-class evidence check. The home directions and feedback presentation also have the smaller issues listed in the days report.

Checked / not checked:

- Read `u02-2.md`, `opener.md`, `fields.md`, `framed.md`, `copies.md`, `profiles.md`, `stem.md`, `feedback.md` and `tracking.md` in full. Checked the relevant portions of the frame, scope and sequence, defaults, engine rules, lesson rules and section-plan rules against `s02.md` and the section's CSV records.
- Checked section boundaries against days 17 and 22. Day 17 hands on both evidence errors and the cell-number question. Day 22 returns the drafts and ticket, gives five minutes to interpreting the notes and reserves successive five-minute D and E repairs.
- Checked the SVG content against the cases and keys. The backup contains 11 whole cells with five dividing figures. The framed exit contains three qualifying cells, including one cell with two clusters. The stem pictures contain 12, 17 and 23 cells. The tracking diagram gives both daughters a complete Z record. Visual quality and rendered print layout were outside the content judgment.
- Checked the copy audits, the two stem sequences, both profiles and the distinction between a model's prediction and the stipulated coating observations. The stem packet preserves the independent leaf assessment.
- Verified the biological background against [NHGRI's DNA fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Deoxyribonucleic-Acid-Fact-Sheet), [NHGRI's mitosis entry](https://www.genome.gov/genetics-glossary/Mitosis), [NIH Stem Cell Basics](https://stemcells.nih.gov/info/basics/stc-basics), [OpenStax Microbiology 7.4](https://openstax.org/books/microbiology/pages/7-4-proteins), [University of Arizona Online Onion Root Tips](https://biology.arizona.edu/cell_bio/activities/cell_cycle/activity_description.html) and [Tank, Carlson and Connelly's axolotl staging study](https://ambystoma.uky.edu/genetic-stock-center/documents/Tank%20et%20al%201976.pdf). The constructed protein records and counts are classroom inventions. The anticipated misconceptions are marked from memory.
- Both requested `dayshape.py report` runs produced no finding for this section. The 26 reported plan departures are elsewhere. `frame.py check biology` returned zero failures.
- The ordinary lesson check stopped because the sandbox supplied no writable temporary directory. Its read-only rerun with Chrome disabled printed zero failures for all eight pieces and four days. The scoped lesson check independently returned zero failures. Printed side counts and ticket fit remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:2.2": {"courses/biology/u02-2/copies.md": "e814da940b431be4", "courses/biology/u02-2/feedback.md": "1699ea4a4cbe8883", "courses/biology/u02-2/fields.md": "9519b557d7e7a4d9", "courses/biology/u02-2/framed.md": "9a8851926030f45e", "courses/biology/u02-2/opener.md": "739548bc35e5be2e", "courses/biology/u02-2/profiles.md": "aaaa9dbaed499c41", "courses/biology/u02-2/stem.md": "2055862c78fbeffa", "courses/biology/u02-2/tracking.md": "56900c9f40faba2a", "docs/courses/biology/u02-2.md": "b32665255e6cd89f"}} -->
