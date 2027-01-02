STATUS: PASS
Line: section world-history-i 10.1

I read the complete section plan, all eight supporting pieces, the unit plan, the applicable course rules and the relevant data rows. The section is ready for Claude's final read. It develops the English exception through two distinct historical inquiries, preserves the assessment material for day 154 and establishes the public-history task for day 151. I found no hard content, sequencing or feasibility fault. Three smaller issues merit correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u10-1.md:30-34` | SOFT | key | E139 asks for two rulings. The example also expects a link from the transfer of power to the settlement. A writer could explain both rulings accurately without mentioning the transfer. The prompt also omits the parenthetical gloss printed in `items.csv:1097`. | Retain both demands and the printed gloss. End the stem with “How would you rule on both demands? Explain how the change of rulers in 1688 led to the settlement you used and what remained restricted.” Synchronize the section and item row. |
| `courses/world-history-i/u10-1/sources-138.md:10-14`, `sources-139.md:10-18`, `bank.md:12-20` | SOFT | content | The accounts are attributed and their rights are recorded in the register, but the individual summaries lack the source-level rights lines called for by `LESSON-DAY.md:441-445`. | Add a short rights line beneath each selection identifying it as an original factual summary, with the corresponding source-register identifier. Keep the existing credits. |
| `data/plans/world-history-i/ledger.csv:968` | SOFT | mechanical | The planned text entry contains `Parliament?s`. The written ledger entries and student texts preserve the intended meaning. | Correct the entry to `National Army Museum trial account beside a royal history and Parliament's invasion and settlement accounts` through the ledger script. |

Counts: 0 FIRM, 3 SOFT

Data fixes for the lead:

- `items.csv`, `s10-X139`, `stem` = `Made up in England after 1689. The crown extends an expired duty (a tax that has ended) on bell metal by royal order. A buyer demands a personal ballot. How would you rule on both demands? Explain how the change of rulers in 1688 led to the settlement you used and what remained restricted.`
- `ledger.csv:968`, correct the `entry` cell as specified above. Preserve the other cells.

For the layer above:

- `docs/courses/world-history-i/s10.md:112` says day 139 opens with ten minutes of direct teaching. Line 61 requires the opening repair and first five teaching minutes when many miss. The section preserves both the repair and ten full minutes of new teaching. Clarify line 112 to say “On day 139, give ten minutes of direct teaching after the opening retrieval and repair.” This removes the ambiguity without changing the lesson or its minutes.

For the layers below:

- Day 138 needs clearer instructions for the observer retry.
- Day 139 needs an explicit source-opening instruction and a more precise materials record. See the days report.

Checked / not checked:

- Read all eleven section fields, the opener, both source sheets, family note, bank, individual record, quick record and criterion record. Verified the Spanish text and chain arrows directly as UTF-8.
- Checked the relevant days, items, wrong answers, parts, handbacks, materials, errors, source records, source map, ledger and hard-to-see rows.
- Both verbose day-shape reports returned no findings for this section.
- The filtered lesson check stopped because the read-only sandbox had no usable temporary directory. `frame.py check world-history-i` returned zero failures. The individual in-memory piece checks and additional piece gates returned zero failures.
- The [National Army Museum's Civil Wars history](https://www.nam.ac.uk/explore/british-civil-wars) and [royal history of Charles I](https://www.royal.uk/charles-i) support the trial, revenue conflict, Commonwealth, Protectorate and Restoration.
- Parliament's [invasion account](https://www.parliament.uk/about/living-heritage/evolutionofparliament/parliamentaryauthority/revolution/overview/invasiondesertion/) and [settlement account](https://www.parliament.uk/about/living-heritage/evolutionofparliament/parliamentaryauthority/revolution/overview/billofrights/) support the invitation, desertions, flight and distinction between receiving the crown and enactment.
- The [1689 statute](https://avalon.law.yale.edu/17th_century/england.asp), [Commons franchise history](https://researchbriefings.files.parliament.uk/documents/RP13-14/RP13-14.pdf) and [Nine Years War account](https://www.nam.ac.uk/explore/nine-years-war) support the taxation, debate, participation and wider-conflict summaries.
- Checked the bank against [Mount Vernon](https://www.mountvernon.org/george-washington/constitutional-convention/convention-president), the [National Archives](https://www.archives.gov/founding-docs/constitution/how-did-it-happen) and [Farrand's convention records](https://dev.oll.libertyfund.org/titles/farrand-the-records-of-the-federal-convention-of-1787-vol-1/read). The [registered Library of Congress PDF](https://tile.loc.gov/storage-services/service/ll/llscd/llfr001/llfr001.pdf) was inaccessible. The alternate edition confirms the May 14 gathering and May 25 election in the Journal, and Yates's separate May 25 account.
- Assessment reservations checked against A1, A2 and the unit's reserved packet. Neither unseen legal provision appears in the teaching pieces.
- No historical finding rests solely on memory. Error A is identified in the unit register as anticipated from memory. Timing judgments are estimates, untested in a classroom. Rendered print dimensions were not verified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:10.1": {"courses/world-history-i/u10-1/bank.md": "d06203b206ccab62", "courses/world-history-i/u10-1/family.md": "351f672e4d84721e", "courses/world-history-i/u10-1/opener.md": "fe2be41fa73c3baa", "courses/world-history-i/u10-1/points.md": "77533dac33c193cb", "courses/world-history-i/u10-1/quick.md": "276481885a495b2b", "courses/world-history-i/u10-1/record.md": "272f9792a9431d00", "courses/world-history-i/u10-1/sources-138.md": "e905cce3a476e6e5", "courses/world-history-i/u10-1/sources-139.md": "16df491e187955eb", "docs/courses/world-history-i/u10-1.md": "942cf60ffe3b5b95"}} -->
