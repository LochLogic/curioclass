STATUS: FAIL
Line: section world-history-ii 2.1

I read the complete section plan, all nine non-day pieces, the unit plan, the applicable course rules and the associated ledger rows. The section covers the intended causes and routes of industrialization, with distinct exit cases and a defensible comparison of Britain and Japan. It needs a correction to the promised retrieval repair and a correction to a historical attribution before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-1.md:94 | FIRM | handoff | Unit plan s02.md:42 requires modeling a crop-to-cloth chain for five minutes, then collecting a fresh chain with an equal-output trial in the second five minutes. The section models food supporting a road builder and teaches the cloth sequence separately. It checks the trial but postpones the farm-link recheck until the exit. That loses the unit's specified guided repair and collection. | In the first five minutes model how surplus food supports a weaver who produces cloth. In the second five have each student explain how a different surplus supports a spinner, connect spinning to cloth production and mark the equal-output observation. Check both responses then. Carry this change into d016.md:49-57 and the organizer. |
| sources-17.md:12-14 | FIRM | content | The harvest account credits Meghan K Bowe alone. The [chapter's own attribution](https://pressbooks.bccampus.ca/europesince1600revised/chapter/chapter-7-the-french-revolution/) identifies Christopher Brooks as the author of the main text containing the harvest and grievance account. Bowe contributed other material. The historical facts are supported, but the authorship given to students and in source 17A is wrong for this passage. | Credit the summary to Christopher Brooks, French Revolution, in the revised edition by Meghan K. Bowe. Correct source 17A accordingly. Retain the original paraphrase. |
| u02-1.md:55, opener.md:14 | SOFT | other | The opener uses a fixed threshold of more than ten misses. UNIT-PLAN.md:114 defines many as more than a third of the class. The two agree for thirty students alone. | Use “more than a third of the class” on both pieces and in d017.md:33. |
| u02-1.md:29, exit-16.md:10 | SOFT | content | The plan explicitly says to specify that the mill will spin cotton. The printed evidence identifies a cotton mill without specifying the operation. | Change the last sentence to “A nearby mill owner can borrow money to spin cotton but needs fiber and fuel.” |
| sources-17.md:8 | SOFT | other | The printed title ends in a backslash. The corresponding item names the sheet with a question mark. | Restore the title “Which link carries the most weight?” |
| u02-1.md:161 | SOFT | other | The instruction to credit Rankin and Weise is stale for these pieces. The three relevant source-map rows explicitly record the chapters as cut in favor of independent accounts. | State that these are original summaries from the credited independent references. Remove the instruction to credit an adaptation that was not made. |
| record.md:11-26 | SOFT | other | The individual record supports the eight assessment judgments, but this section supplies no accompanying one-page class exit record as described in LESSON-DAY.md:244-246. The day 16 class list is an available substitute without defined columns. | Add the three exit-status columns to the class list instructions, with shown, with help and not yet as the available marks. |

**Counts:** 2 FIRM, 5 SOFT.

**Data fixes for the lead:**

- `sources.csv`, source `17A`, change `author` to `Christopher Brooks` and `citation` to `French Revolution, harvest and bread prices (Christopher Brooks, in the revised edition by Meghan K. Bowe)`. Retain the URL, rights and use.
- `items.csv`, `s02-P16`, revise the surplus clause in `stem`, `answer` and `steps` to require the fresh connection from surplus through spinning to cloth. Add that connection to the meeting sample. Raise version 2 to 3.

**For the layer above:**

- `s02.md:80` says coal is necessary in the invented comparison. Both districts possessing coal establishes no such necessity. Replace that answer clause with “Shared coal cannot explain the difference. Transport investment and demand can help explain it.” The section's existing explanation at u02-1.md:41 correctly limits the inference.
- `scope-and-sequence.md:5` requires a sensitivity flag in the note column for slavery content. Append `sensitivity: slavery and forced cotton cultivation` to `days.csv` day 16's note. The goal and the actual teaching explicitly include this content.

**For the layers below:** Day 16 needs the revised retrieval repair, a feasible retry schedule and a better-matched access question. Day 17 needs its credit question aligned with its key. Day 19 needs an explicit E18 return identifier to resolve the mechanical failure reported against day 18.

**Checked / not checked:**

- Read the section plan, three evidence slips, three source sheets, opener, bilingual family letter and individual record. Checked unit assessment ownership, standards, retrieval, error routes, materials and handbacks.
- Verified the [Rochester petition](https://api.parliament.uk/historic-hansard/lords/1832/mar/01/labour-of-children-in-factories), [enclosure account](https://www.parliament.uk/about/living-heritage/transformingsociety/towncountry/landscape/overview/enclosingland/), [steam machinery reference](https://www.encyclopedia.com/history/modern-europe/british-and-irish-history/industrial-revolution), [forced cotton cultivation](https://www.manchester.ac.uk/about/magazine/features/reckoning-links-to-slavery/) and [Indian textile trade](https://www.vam.ac.uk/articles/indian-textiles/).
- Verified [French harvests and grievances](https://pressbooks.bccampus.ca/europesince1600revised/chapter/chapter-7-the-french-revolution/), [industrial diffusion](https://onlinecampus.fcps.edu/media2/Social_Studies/WHGII_2010/Common_Resources/Patterns_WHGII/25_3.pdf), [Japanese factory training](https://www.ndl.go.jp/france/en/part1/s2_1.html), [Tomioka commissioning and completion](https://www.mlit.go.jp/tagengo-db/en/H30-00385.html), [Pawtucket training](https://www.nps.gov/articles/lowell-handbook-early-american-manufacturing.htm) and [Waltham dates](https://walthammuseum.org/index.php/about-waltham/history-of-waltham/).
- Both requested day-shape reports ran. Neither named section 2.1 or its days. Eight findings concerned other section plans.
- The full lesson check stopped because the sandbox supplied no usable temporary directory. `frame.py check world-history-ii` returned zero failures. Direct read-only lesson piece checks returned zero failures.
- No classroom trial, rendered print inspection, independent sensitivity study or full blind key read. Error predictions are identified in the plan as from memory. No historical finding above rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:2.1": {"courses/world-history-ii/u02-1/exit-16.md": "e6d1caa7c9f893f9", "courses/world-history-ii/u02-1/exit-17.md": "1f744aebb1bc1d19", "courses/world-history-ii/u02-1/exit-18.md": "e19d0b50c813cc41", "courses/world-history-ii/u02-1/family.md": "9c6b265ce61c74bc", "courses/world-history-ii/u02-1/opener.md": "03be0b2a1c91207d", "courses/world-history-ii/u02-1/record.md": "4ee8208f9b80e9f0", "courses/world-history-ii/u02-1/sources-16.md": "061f958de64d50d9", "courses/world-history-ii/u02-1/sources-17.md": "c3083b8c6753b69c", "courses/world-history-ii/u02-1/sources-18.md": "598a37be23dc90ce", "docs/courses/world-history-ii/u02-1.md": "ab3f82ed5453e85d"}} -->
