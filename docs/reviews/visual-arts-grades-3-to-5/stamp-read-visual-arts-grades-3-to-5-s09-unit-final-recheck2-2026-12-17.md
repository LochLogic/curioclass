STATUS: PASS
Line: unit visual-arts-grades-3-to-5 09 (trusted final re-check of the fixed text)

The first reader's fixes (drift 0.074, a small change) dropped a stray "proposed section breaks" line that contradicted days.csv (one section, 9.1), replaced the vague museum-search links with item pages (Rivera at SFMOMA 35.4516 with its copyright line; the Anishinaabe bag now a named object, RISD Museum 1991.027, CC0), honestly marked the Yangliuqing print as not yet named because no open-access museum page was found, corrected the builds-on last-use days (va-g4-look day 98, va-g4-craft day 80, both confirmed in days.csv), removed an irrelevant "18 or older" line from the family note, and pointed field 10's sources at field 2. Every changed fact checks out on the web and against the layers above; nothing the change touches breaks. The open Yangliuqing pick is a to-make item honestly flagged, not a wrong fact or a rights fault (nothing is copied). Verdict: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/visual-arts-grades-3-to-5/s09.md:16 | SOFT | The Yangliuqing print is still unnamed and "described in our words and linked" has nothing to link yet; frame and days.csv day 131 expect an open-access museum page, and day 179's year-end check depends on this print | Name one print when found (a museum or library page with an open licence, or a pre-1931 print on a museum page marked public domain) and add its maker/date/rights line; until then read "described in our words, link to come" |
| docs/courses/visual-arts-grades-3-to-5/s09.md:114 | SOFT | "Each work's page ... on its line in field 2" is not true for the Yangliuqing print yet | Resolves when line 16 names the print |
| docs/courses/visual-arts-grades-3-to-5/s09.md:27 | SOFT | "Unit 5, last used day 98" reads as if day 98 were in Unit 5 (it is the year 4 mid-year check's respond day) | Optional: "taught Unit 5; last used day 98, the year 4 mid-year respond day" |

Counts: 0 FIRM, 3 SOFT.
For the layer above: the frame's works cell asks the unit plan to pick a Yangliuqing print "on an open-access museum page", and days.csv day 131 says "open-access image". On 2026-12-17 the Met (v1.1 API), Cleveland (CC0 API) and the Art Institute of Chicago returned no Yangliuqing print; holdings found (Pitt Rivers, HKBU, Roots.gov.sg, UCSD/Calisphere, Google Arts and Culture) state no open licence on the search page. The lead may need to loosen the cell to "described and linked" or have someone pick a print in the browser.
For the layers below: none (the section, days and year-end check day 179 still need the named print, already listed in field 10).
Checked:
- SFMOMA item page 35.4516: Diego Rivera, The Flower Carrier, 1935, oil and tempera on Masonite, copyright Banco de Mexico Diego Rivera and Frida Kahlo Museums Trust / ARS (web, 2026-12-17). Rivera 1886 to 1957 right.
- RISD Museum 1991.027: unknown Anishinaabe (Ojibwe) maker, upper Midwest, 1875 to 1899, linen plain weave and cotton velvet with glass beads, vegetal and floral motifs, worn by men on formal or festive occasions, often made as gifts to other groups; public domain, CC0 1.0 (web, 2026-12-17). Fits the frame (Great Lakes, nineteenth century; maker recorded as the museum gives it).
- Yangliuqing open-access search repeated (Met, Cleveland, AIC APIs and web): none found, so the plan's "not found" statement is supported.
- days.csv: va-g4-look last in skills on day 98 (mid-year respond); va-g4-craft last in skills on day 80 (days 90 and 122 only retrieve it); unit 9 is one section, 9.1, days 129 to 144, matching the removal of the proposed breaks.
- Day list matches days.csv; family note still has English and Spanish and the family yes for outside showing; sensitive ground for the bag (looking only, no design copied) intact.
Fixed and re-checked: none. unitplan.py check: 0 failures on s09.md (s10.md fails the word cap, not this node).

<!-- read-hashes {"unit:visual-arts-grades-3-to-5:9": {"docs/courses/visual-arts-grades-3-to-5/s09.md": "7b2fd917f6efd82c"}} -->
