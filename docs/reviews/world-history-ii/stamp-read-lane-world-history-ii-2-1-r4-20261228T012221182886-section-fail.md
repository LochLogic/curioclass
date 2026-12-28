STATUS: FAIL  
Line: section world-history-ii 2.1

I read the complete section plan, all nine pieces, the unit plan, the applicable course rules and the relevant ledger rows. The section develops a coherent explanation of industrial growth and preserves the separate assessment cases. One required connection in the day 16 exit lacks prior teaching and disappears from the scoring instructions. The section needs that repair before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1.md:29-35,93-97` | FIRM | ladder | `s02.md:79` includes transport connecting inputs and markets in the required E16 explanation. The section's own answer uses canal boats to bring coal. Neither the day 16 teaching nor the Britain account teaches how transport connects suppliers, mills and buyers. The first worked connection arrives on day 17 at line 115. `items.csv:104` also omits transport from the required evidence. | Before E16, model a different route, such as carts bringing wool to a workshop and taking finished cloth to buyers. Preserve the canal district for the exit. Ask explicitly how supplies reach the mill and goods reach buyers, and restore that connection to the scoring instructions. |
| `u02-1.md:55`, `opener.md:14` | SOFT | other | The opener uses an absolute threshold of ten similar misses. `UNIT-PLAN.md:114` defines many as more than a third of the class. The distinction matters in smaller classes. | Use “more than a third of the class” in both places. |
| `sources-16.md:14-16` | SOFT | content | The account calls the presenter a speaker without identifying his office. The section promises a maker's check, including position, and the original parliamentary record identifies him. | Identify the Archbishop of Canterbury as the presenter. Keep the petitioners, presenter and children distinct. Include his qualification that he could not personally verify the reports. |
| `sources-17.md:8` | SOFT | other | The title ends in a backslash, while the corresponding organizer question in `items.csv:123` ends in a question mark. | Replace the trailing backslash with `?`. |
| `u02-1.md:161` | SOFT | content | The instruction to credit Rankin and Weise for chapter references is out of date against `source-map.csv:8,10,20,109`, which records independent accounts and cuts all three chapter selections. | State that the section uses independently written summaries with the references recorded in `sources.csv`. Retain the chapter references only as planning background. |

Counts: **1 FIRM, 4 SOFT**

Data fixes for the lead:

- `items.csv`, `s02-X16`, row 104. Append “Show how supplies reach the mill and cloth reaches buyers.” to `stem`. Add “Explain how transport connects supplies, production and buyers.” to `answer` and `steps`, retaining the existing requirements. Include the outward journey in the successful sample. Raise `version` from 1 to 2 and update the corresponding day version.
- `ledger.csv`, section `u02-1`, day 16. Add the distinct workshop delivery example as an invented teaching case when implementing the repair. Keep the canal district reserved.

For the layer above:

- `s02.md:79` should carry the same explicit transport direction as the revised exit. Its existing answer already requires that connection.
- `s02.md:80` should replace “coal is necessary but not sufficient” with “shared coal cannot explain the difference between these districts.” The case establishes neither universal necessity nor a unique ranking. The section already handles this distinction correctly.
- `days.csv:17,19` and `s02.md:18,147` should distinguish the original accounts used here from the proposed textbook adaptations. The section's source map records the selections as cut.
- `days.csv:17` should include the slavery sensitivity flag promised by `scope-and-sequence.md:5`. The day itself names forced cotton production and supplies appropriate safeguards.

For the layers below:

- Day 16 needs the transport teaching and exit revision above. Its retrieval sheet also exposes a test answer early, and its repair of the prior reflection overstates the evidence. See the days report.

Checked / not checked:

- Read `lessons.txt` first, then the complete section, exit evidence, reading sheets, opener, bilingual family note and individual assessment record. Checked the unit plan, applicable frame and scope lines, defaults, engine and lesson rules, and relevant CSV rows.
- Verified the parliamentary account against [the Rochester petition](https://api.parliament.uk/historic-hansard/lords/1832/mar/01/labour-of-children-in-factories), land claims against [UK Parliament on enclosure](https://www.parliament.uk/about/living-heritage/transformingsociety/towncountry/landscape/overview/enclosingland/), and machinery and fuel against [the Industrial Revolution reference](https://www.encyclopedia.com/history/modern-europe/british-and-irish-history/industrial-revolution).
- Checked forced cotton production and British textile markets against [the University of Manchester account](https://www.manchester.ac.uk/about/magazine/features/reckoning-links-to-slavery/) and [the Victoria and Albert Museum's Indian textiles history](https://www.vam.ac.uk/articles/indian-textiles/). Checked the harvest and bread-price account against [Christopher Brooks's French Revolution chapter](https://pressbooks.bccampus.ca/europesince1600revised/chapter/chapter-7-the-french-revolution/).
- Checked European industrial transfer and American railroad expansion against [Industrialization Spreads](https://onlinecampus.fcps.edu/media2/Social_Studies/WHGII_2010/Common_Resources/Patterns_WHGII/25_3.pdf), and the 1813 purchase and 1814 completion against [Waltham Museum](https://walthammuseum.org/index.php/about-waltham/history-of-waltham/). The [National Park Service's Waltham account](https://www.nps.gov/lowe/learn/photosmultimedia/waltham_lowell.htm) corroborates the machinery connection.
- Checked Japanese commissioning, training and diffusion against [the Japan Tourism Agency](https://www.mlit.go.jp/tagengo-db/en/H30-00385.html) and [the National Diet Library of Japan](https://www.ndl.go.jp/france/en/part1/s2_1.html). Verified the reserved Slater evidence against [Early American Manufacturing](https://www.nps.gov/articles/lowell-handbook-early-american-manufacturing.htm).
- Both requested shape reports produced no finding for this section. Eight plan flags concern later units. The frame check returned zero failures.
- The original lesson check encountered the sandbox's unavailable temporary directory. The repository-wide text-only retry had not finished at reporting time. The scoped `lesson_course.py world-history-ii 16 18` check with rendering disabled returned zero failures across the three days and nine pieces. Printed fit remains unverified.
- No historical finding rests solely on memory. Expected student errors are the plan's memory-based predictions. Timing is a desk calculation, with no classroom trial or separate sensitivity study.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:2.1": {"courses/world-history-ii/u02-1/exit-16.md": "e6d1caa7c9f893f9", "courses/world-history-ii/u02-1/exit-17.md": "1f744aebb1bc1d19", "courses/world-history-ii/u02-1/exit-18.md": "e19d0b50c813cc41", "courses/world-history-ii/u02-1/family.md": "9c6b265ce61c74bc", "courses/world-history-ii/u02-1/opener.md": "03be0b2a1c91207d", "courses/world-history-ii/u02-1/record.md": "4ee8208f9b80e9f0", "courses/world-history-ii/u02-1/sources-16.md": "fbf8ff2477763b57", "courses/world-history-ii/u02-1/sources-17.md": "3c731ae140e862e4", "courses/world-history-ii/u02-1/sources-18.md": "817561ae8c58b801", "docs/courses/world-history-ii/u02-1.md": "58d20742220efcd3"}} -->
