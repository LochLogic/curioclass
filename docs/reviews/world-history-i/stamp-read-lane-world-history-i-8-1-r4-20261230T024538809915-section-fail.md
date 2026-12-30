STATUS: FAIL
Line: section world-history-i 8.1

## Reader: clock (its own verdict: pass)

I read the section plan, all nine non-day pieces, the unit plan, the applicable course rules and the relevant data rows. The section's schedules accommodate the required repair groups and preserve the independent work and exit minutes on both paths. One printing detail needs clarification. The timing faults below arise in Day 111's implementation.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-i/u08-1/insert-111.md:8-14`, `docs/courses/world-history-i/u08-1.md:51` | SOFT | other | Orders supplies one display per printed page. The half-slip generator supplies two ticket fronts per page (`scripts/lesson.py:2723-2728`). Straight duplex copying of 15 sheets gives 30 fronts but only 15 displays. The nine-minute preparation allowance assumes a matching reverse master. | Put two identical Orders displays on the master, one centered in each half, or specify the copier setting that produces that arrangement. Check alignment before copying the 15 sheets. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Day 111's opening scan exceeds its slot. Its solo alternative during Partners leaves an extended gap while the teacher guides a repair group.

Checked / not checked:

- Checked the 50-minute schedules and the 45-minute schedules with and without a second repair group. Day 111 totals 50 minutes ordinarily, 45 after dropping Partners, and 45 with two groups using 8 + 6 + 6 + 19 + 6 minutes.
- Checked preparation, private returns, distribution, repair allocation, collection, marking and the source and slip masters against the materials and handback rows.
- Checked the section's safety provisions and the one-adult arrangements. No unsafe activity found.
- The read-only `dayshape.py shape` command confirmed the 50-minute block and 13-minute independent-work floor. Mechanical checks, question quality, historical verification and curriculum handoffs were outside this reader's assignment. No outside sources or memory-based historical claims were used.
- Printing was examined from the source files and generator code. Physical copying and classroom timings were not trialed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan and the relevant course and data records. The shuffled exit display loses a historically important condition in Portugal’s decree. The independent comparison of Núñez Muley’s appeal with the later royal order is otherwise well supported.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u08-1.md:25`, `insert-111.md:14` | FIRM | content | The display says “Portugal, 1496, Jews ordered out.” The unit plan at `s08.md:56` expressly supplies an order to leave or convert. The display drops the baptism condition, making the Portuguese order appear identical to the Spanish entry and obscuring the distinction between the decree and subsequent forced baptisms. The condition is documented in [Vanderbilt, chapter 28, p. 5](https://cdn.vanderbilt.edu/t2-my/my-prd/wp-content/uploads/sites/1281/2014/01/Chapter-TwentyEight.-Beginning-of-the-Burning-Times-in-Western-Christendom.pdf). | Replace the Portuguese entry in both places with “Portugal, 1496, Jews ordered to leave unless they accepted baptism.” Keep the forced baptisms of 1497 off the display so students must supply that intervening event independently. |

Counts: 1 FIRM, 0 SOFT

Data fixes for the lead: In `items.csv:876`, `s08-X111`, replace “Portugal issued its decree in 1496 and imposed baptisms in 1497” in `answer` and the meeting sample with “In 1496 Portugal ordered Jews to leave unless baptized and in 1497 imposed baptisms.” Retain the existing requirement for forced conversions in both countries.

For the layer above: none

For the layers below: Day 111 has the question and key findings in the days report. The Portuguese display fault is counted here only.

Checked / not checked:

- Checked the day 111 source sheet, exit insert, supporting material, source rows and the section’s question design against `s08.md:51–56,88,128` and `days.csv:112`.
- Verified the distinction between the Portuguese decree and subsequent enforcement against [Vanderbilt](https://cdn.vanderbilt.edu/t2-my/my-prd/wp-content/uploads/sites/1281/2014/01/Chapter-TwentyEight.-Beginning-of-the-Burning-Times-in-Western-Christendom.pdf) and the [Center for Online Judaic Studies](https://cojs.org/portugal/).
- Checked the neighboring pieces for disclosed answers and inspected their SVG labels and drawing code. Day 111 itself has no picture. Supporting references included [Taíno history](https://www.uctp.org/taino-history-art), the [museum exhibition](https://americanindian.si.edu/explore/exhibitions/item?id=966), [Mercan](https://dergipark.org.tr/en/download/article-file/2163955), [the history of Ceuta](https://assets.cambridge.org/97805214/09087/excerpt/9780521409087_excerpt.htm) and the [Library of Congress account of Manila](https://blogs.loc.gov/international-collections/2021/10/negotiating-empire-part-i-from-magellan-to-the-founding-of-manila-16th-18th-centuries/).
- The [Strayer](https://marcuse.faculty.history.ucsb.edu/classes/2c/2c14/StrayerChap14ocr.pdf), [Biedermann](https://discovery.ucl.ac.uk/id/eprint/10118027/1/Biedermann%20ORE%20Estado%20da%20India%202020.pdf) and [Putong](https://memory.nhcp.gov.ph/wp-content/uploads/2024/03/Putong-Bohol-and-its-People-1965.pdf) files did not open directly. Their neighboring-day questions were outside this assignment.
- Mechanical checks, timing and handoffs were left to the other readers as instructed. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the unit plan, relevant course rules and ledger rows, and the neighboring pages that receive its handoffs. The section preserves the principal instructional sequence and paper returns. One explicit classroom safeguard remains confined to the plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-1.md:53`, `opener.md:15` | FIRM | lost | The plan directs teachers to correct dehumanizing claims immediately. The opener covers warnings, disclosure and reenactments but omits that intervention. None of the three teacher pages supplies it. `LESSON-DAY.md:313-314` requires the teacher to be able to teach from the opener and day page. | Add to the opener's shared care paragraph, “Correct dehumanizing claims immediately. Name the people affected and return to what the evidence establishes.” This covers days 110, 111 and 112. |

Counts: 1 FIRM, 0 SOFT

Data fixes for the lead: none

For the layer above: `s08.md:49-51` assigns both readiness and daily exit repairs to Warm-up above one third, otherwise to small-group time. On day 113 these rules collide when both R3 and E112 exceed one third. Two five-minute class repairs require ten minutes against one five-minute Warm-up repair slot. The section plans, `d112.md:87`, `d113.md:32-36,57` and `handbacks.csv:285,305,312-313` consistently give R3 priority. Add an explicit day 113 exception to the unit plan specifying that R3 determines the slot and that the other repair receives the separate five-minute slot, with whole-class guidance when its threshold is exceeded.

For the layers below: Day 111 loses the planned decree question and the explicit B and Q contrasts detailed below. On day 112, the home repair at `d112.md:71` uses only `s08-P112-2`, which distinguishes powers but supplies no dates or communities for error B. Carry the chronology correction from `d112.md:34` into that home opening when B is flagged.

Checked / not checked:
- Checked section promises, source-sheet identities, assessment reservations, readiness returns, repair routing, record components, family note and alternative paths.
- Both requested dayshape reports contained no finding naming section 8.1 or day 111. The frame check reported zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The read-only course checker with rendering disabled reported zero failures for all three days and nine pieces. Printed fit remains unverified.
- Source assignments were checked against the repository records. No independent historical-source investigation or memory-based factual judgment was needed for this handoff read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:8.1": {"courses/world-history-i/u08-1/family.md": "ca88faf8e627793a", "courses/world-history-i/u08-1/insert-110.md": "1d279be4db62f909", "courses/world-history-i/u08-1/insert-111.md": "2e6e9a4a46defd9b", "courses/world-history-i/u08-1/insert-112.md": "30b914aaffbdd54b", "courses/world-history-i/u08-1/opener.md": "7b34ef65d08e0aa1", "courses/world-history-i/u08-1/record.md": "51200bda31814aca", "courses/world-history-i/u08-1/sources-110.md": "64dffd2ca348b049", "courses/world-history-i/u08-1/sources-111.md": "aebc550e089617e7", "courses/world-history-i/u08-1/sources-112.md": "43e6695a8d5494bb", "docs/courses/world-history-i/u08-1.md": "1b5bcc3d3e1741ca"}} -->
