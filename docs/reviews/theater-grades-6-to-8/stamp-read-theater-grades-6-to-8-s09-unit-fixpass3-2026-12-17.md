STATUS: PASS
Line: unit theater-grades-6-to-8 09 (trusted final re-check of the fixed text)

The first reader's fix (drift 9 percent) corrects the header day kinds to 8/3/4/2/1, which matches days.csv. It moves the rights sources to item pages (Gutenberg 24761, a BYU theater education page for Stanislavski's objectives, and a University of Chicago explainer for Spolin). It also gives each wrong answer its own error letter (A to H), states the baseline across days 133 and 136 as days.csv does, rebuilds the day 146 response budget (3+3+4+26+4 = 40, three groups) and lists the safe use by floor day. One fault came in with the change. The new Spolin source (UChicago) does not support the claim on line 27 that her games were "developed with immigrant children in Chicago". The page links Hull House to immigrants but never ties Spolin's own work to immigrant children. That is a claim the source does not support (FIRM). I fixed it by adding the Viola Spolin estate's biography, which says she worked as WPA drama supervisor in Chicago from 1939 "with children and recent immigrants" and gives 1906 to 1994. Everything else agrees with the frame row, the scope's unit 9 block and days.csv rows 129 to 146. Verdict: PASS after the fix.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| s09.md:27, :130 | FIRM (fixed) | The Spolin claim "theater games developed with immigrant children in Chicago" was cited only to news.uchicago.edu/explainer/improv-explained, which does not say she worked with immigrant children. | Added the source "her WPA work with children and recent immigrants, and her dates, from the Viola Spolin estate's biography `https://www.violaspolin.org/bio`" on line 27, and `https://www.violaspolin.org/bio`, checked December 2026, on the Sources line 130. |
| s09.md:26 | SOFT | The Britannica dates link could not be opened by automated fetch. | Keep it as a browser check. The dates 1863 to 1938 are standard. |

Counts: 1 FIRM (fixed), 1 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Gutenberg ebook 24761 is *The Rivals: A Comedy*, Richard Brinsley Sheridan (1751 to 1816), public domain in the USA.
- tedb.byu.edu/page-id-337 is a BYU Theatre Education lesson on the Stanislavski system that explains objectives and the super-objective. It fits the frame's "museum's or university's page".
- news.uchicago.edu improv explainer covers Spolin, Hull House and Neva Boyd, but not her work with immigrant children (hence the fix).
- violaspolin.org/bio (the Spolin estate): WPA Recreational Project drama supervisor in Chicago from 1939, worked "with children and recent immigrants", 7 November 1906 to 22 November 1994.
- The header kind counts were recounted from days.csv (understanding 129, 130, 131, 132, 134, 135, 137, 141). The baseline on days 133 and 136, the error letters and the respond-day arithmetic are consistent.
Fixed and re-checked:
1. s09.md lines 27 and 130: Spolin source added as above. unitplan.py check: 0 failures.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:theater-grades-6-to-8:9": {"docs/courses/theater-grades-6-to-8/s09.md": "e9afdbb8180a2a62"}} -->
