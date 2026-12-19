STATUS: PASS
Line: unit theater-grades-6-to-8 09 (trusted final re-check of the fixed text)

The first reader's fixes (drift 0.099, so a delta read; the whole s09.md was still read once) corrected the day-kind counts to 8 understanding, 3 fluency, 4 application, 2 check, 1 respond, matching days.csv. They split the error register into eight single-error rows (A to H) and re-lettered the day 144 and 145 items to match. They also aligned the baseline look with days.csv (begun day 133, completed day 136), rebuilt the day 146 response time (3+3+4+26+4 = 40 minutes) with groups drawn from the new letters, and widened Safe use to name the floor days and their hazards. Source links were replaced with item-level pages: Gutenberg ebook 24761, a BYU lesson page for Stanislavski's objectives (days.csv asks for a museum or university page), and the Spolin estate biography plus a University of Chicago explainer. Every changed line agrees with days.csv, the frame and the scope, and the facts check out on the web. Verdict: PASS, no edit.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/theater-grades-6-to-8/s09.md:3 | SOFT | Header says "school days 3 to 45". The scope (line 140) and the Day list say school days 323 to 365. The numbers are year-relative and not wrong, but they read as a mismatch. | Optional: "school days 323 to 365". |
| docs/courses/theater-grades-6-to-8/s09.md:27 | SOFT | The UChicago explainer says Spolin trained at Hull House, which served immigrants. It does not itself say she worked with immigrant children. The estate bio does say that, so the claim stands. | None needed; the estate bio is the source for the claim. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Day-kind counts against the Day list: understanding 129, 130, 131, 132, 134, 135, 137, 141 (8); fluency 133, 138, 143 (3); application 136, 139, 140, 142 (4); check 144, 145; respond 146.
- Error letters A to H: each item's wrong answer points to the right register row; the day 146 groups cover A to H.
- Day 146 minutes add to 40. Baseline days 133 and 136 match the days.csv notes. The Safe use floor days are consistent with days.csv floor lines (129, 136) and exclude day 145 (no floor work).
- Web: gutenberg.org/ebooks/24761 is Sheridan, *The Rivals: A Comedy*, marked public domain in the USA.
- Web: tedb.byu.edu/page-id-337 is the BYU Theatre Education lesson "Day 2: Stanislavski System", which teaches objective and super objective.
- Web: violaspolin.org/bio gives Spolin's dates as 1906 to 1994, and her WPA work in Chicago (1939 to 1941) with children and recent immigrants, where the games "emerged out of necessity".
- Web: news.uchicago.edu/explainer/improv-explained covers Spolin, Hull House and Neva Boyd in Chicago.
- Stanislavski's dates (1863 to 1938) are unchanged and correct.
- No em dashes; "Curio Class" is written in full.
Fixed and re-checked: none. unitplan.py check: 0 failures (s09.md PASS).

<!-- read-hashes {"unit:theater-grades-6-to-8:9": {"docs/courses/theater-grades-6-to-8/s09.md": "e9afdbb8180a2a62"}} -->
