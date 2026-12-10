STATUS: FAIL
Line: unit media-arts-grades-k-to-2 09 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/media-arts-grades-k-to-2/stamp-read-s09-unit-read-gemini.md) found 4 FIRM. The fixes were made in the unit plan in the same change and are re-checked in media-arts-grades-k-to-2-s09-unit-final-recheck.md. The full read follows.


Read docs/courses/media-arts-grades-k-to-2/s09.md in full (through plan_facts.py) against the frame's unit 9 row, Seams, Models carried, leave-out, sensitivity and safety lines, the scope's unit 9 section and the year 2 check rows, days.csv days 129 to 146 (every column), and progression rows ma-g2-read and ma-g2-society (one hop to ma-g1-read, ma-g1-society and the grade 3 rows), with the shared context and plan-arts.md "Settled". As found the plan failed on four FIRM faults: every work linked to a home page with "browser check", one work named only as a whole series (*Water Life*, whose other photographs treat illness and menstruation), "Builds on" claiming a handoff from unit 8 that neither the progression nor the frame's Seams row gives, and the misstated screen-time rule. Day list, kinds, codes, rotation and check days, the hall showing, the Red Star looking-only control and the bilingual family note hold. After the fixes it passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s09.md:19, :20, :143 | FIRM | work link / Settled | Donaghue poster linked to loc.gov home page; *Four Seasons* to wendyredstar.com and moma.org home pages with "browser check" | Donaghue: item page https://www.loc.gov/item/98518682 (found by search, would not open: browser check, listed); *Four Seasons*: the Met's Fall panel page (checked) and the artist's site |
| s09.md:21 | FIRM | work / Settled / sensitive | *Water Life* named as a whole series, linked to a home page; some of its photographs treat illness and menstruation | Names one photograph, *Knowing the Way to Tomorrow* (2018), says only it is shown, links https://aidamuluneh.com/water-life/ (checked) |
| s09.md:30 | FIRM | claim not supported | "Strong handoff from Year 1 unit 8 (s08.md day 126 leaves media-ethics-check, look-describe-interpret ...)": the frame's Seams row and the rows' assumes give ma-g1-read and ma-g1-society from unit 5 | Builds on names unit 5 (days 65 to 82), the two rows and their models, retrieved on day 130 |
| s09.md:133 | FIRM | safety | "max 10-minute screen breaks" inverts the frame's rule; no hand-washing after glue | Rule restated as the frame's; hands washed after glue |
| s09.md:7 | SOFT | pipeline note | "Proposed section breaks (for the lead ...)" sits in the plan | Move to the report (breaks follow days.csv: 129 to 137, 138 to 146) |
| s09.md:80 | SOFT | scored work | Kept poster card filled day 140, before the critique (141) and revision (142) that work on the poster; the card itself gets no critique | Let day 142's revision include the card |
| s09.md:100 | SOFT | goal map | Day 133 exit shape garbled ("tell why Red Star made Four Seasons vs. WPA poster feel") | "Tell how the poster and the photograph each make a viewer feel" |
| s09.md:23 | SOFT | words | Four words; the frame lists six (culture and fair dropped) | Add them, or the lead aligns the frame with APPROACH's three to five |
| s09.md:16, :132 | SOFT | style | Slash chains | Plain words |

Counts: 4 FIRM, 5 SOFT.

For the layer above: as unit 7: frame.md's "six words in depth" against APPROACH's three to five.
For the layers below: section breaks proposed at day 137 and 138 follow days.csv; the day 134 work card shows only *Knowing the Way to Tomorrow*; the Donaghue item page needs a browser check before the work card is printed.
For the brief: A series is not a work: name one photograph, and check the rest of a series for content children should not see. "Builds on" comes from the Seams row, never the unit just before. Copy the screen-time rule exactly.

Checked:
- Day list against days.csv 129 to 146: matches word for word; retrieval day 130 (ma-g1-read, ma-g1-society) as days.csv; talk check day 145 (5 + 5 + 21 + 4 + 5 = 40); respond 146 (40).
- Comes back: day 156 warm-up, day 169 (Cn11.1.2b, Re7.1.2a), day 191 (Re7.1.2b): match the scope.
- Web: Met, *Four Seasons Series (Fall)*, Wendy Red Star, Apsáalooke, born 1981, 2006; Red Star interviewed March 2026: living, as of December 2026. Muluneh's own collections page lists *Water Life* (2018) and a 2025 series: living; photograph titles and captions from a camera maker's story on the project (commissioned for a water charity, June 2018). The maker's return in grade 4 with *The World is 9* confirmed in the 3 to 5 frame.
- Sensitive ground: Red Star by looking only, no dressing or posing; cultural-life tasks from work cards, never a child's family; no Cn10 task here.
- unitplan.py check: PASS.

Not checked: section plans, days, items. The Library of Congress item page for the Donaghue poster did not open (client error; the fetch budget then ran out): its title, creator and item number are from search results only, marked browser check.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Lines 19, 20 and field 10: item and object links; field 10 now points to field 2.
2. Line 21: one named photograph from *Water Life*, with the shown-only line and its page.
3. Line 30: Builds on rewritten from the Seams row.
4. Line 133: screen-time rule restated; hand washing added. Field 10 trimmed to stay under the word cap.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.
<!-- read-hashes {"unit:media-arts-grades-k-to-2:9": {"docs/courses/media-arts-grades-k-to-2/s09.md": "592ee9216ef1b20e"}} -->
