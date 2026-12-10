STATUS: FAIL
Line: unit media-arts-grades-k-to-2 03 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/media-arts-grades-k-to-2/stamp-read-s03-unit-read-gemini.md) found 5 FIRM. The fixes were made in the unit plan in the same change; at least one FIRM is still open (see the table). The full read follows.


I read docs/courses/media-arts-grades-k-to-2/s03.md in full (and its plan_facts.py view) against the frame's unit 3 row and the lines naming unit 3, the scope's unit 3 section (including the day 47 candidate), days.csv days 43 to 52 (every column), the ma-k-make and ma-k-judge rows and the four ids' words lines, APPROACH, UNIT-PLAN, the lens and the plan-arts.md "Settled" list. Days, kinds, ids by day, rotation days 48 to 50, the day 51 talk check (5 + 5 + 21 + 4 + 5 = 40), the day 44 retrieval, scored work (cards made on day 45, critique on 48, revision on 49, scored after 51) and the Day list all agree with the layers above. As found, the read failed on five FIRMs. Four are fixed. One stays open: the lianhuanhua book is not picked, so the plan names no specific book and gives no rights page, which day 43's days.csv note requires.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s03.md:11, 18, 23, 132 | FIRM (OPEN) | work and rights (days.csv day 43: "the unit plan picks a children's animal or folk-tale book and records its rights line"; Settled: one specific piece and date) | The pick is "Hong Xuntao (author), The Magic Brush ... lianhuanhua edition; illustrator, publisher, and publication date pending browser check", with no museum or library page. So there is no rights line. Line 23 also claims, without support, that the pick is not 1950s to 1970s political propaganda. Hong Xuntao's text is a 1950s PRC story. Its common telling ends with the greedy ruler lost in a painted storm, which needs a look against APPROACH's content-note rule (a killing). That was not verified here; the fetch budget ran out | Pick one lianhuanhua children's animal or folk-tale book with an item page at a museum or library (title, artist, publisher, city, year, item URL, rights: described and linked). Name its pages and check its ending against the content-note rule. Then rewrite lines 11, 13, 18, 20 (Range), 23, 126 and 128 (family note) and 132 to match |
| s03.md:21 | FIRM | showing contradicts the frame (Settled: the showing copies the frame's audience) | "to a partner class (or the class)". The frame and days.csv day 50 say a partner class | Removed "(or the class)" |
| s03.md:122 | FIRM | safety content wrong | "Screen breaks max 10 minutes" inverts the frame's rule | Replaced it with the frame's rule |
| s03.md:73, 104 to 111 | FIRM | error register (Settled: a wrong answer goes under the letter whose text describes it) | Day 51 "praise without a change idea or vice versa (A)": the "vice versa" case (a change but nothing appealing) is not described by A. A also joined two errors | A is now praise only with no detail. New letters: F appealing but no change, G a change but nothing appealing. The day 51 item is re-lettered |
| s03.md:105, 50, 58, 66 | FIRM | error register (one misconception per letter) | B was "only one piece or vague words" | B is now one piece only. New H is a vague word. Items on days 48 to 50 and the respond groups (line 117) are re-lettered |
| s03.md:20, 132 | SOFT | work line | Robinson's rights page was "theartoffun.com / publisher page; exact URL needs browser check". The day 47 note's check of every arts frame for a repeat was not recorded | Fixed in the same lines: the publisher's book page in field 10, "As of December 2026: living and still publishing", and "no other arts frame names it" |
| s03.md:19 | SOFT | work line | The Atkins plate Dictyota dichotoma is public domain, but its item URL is still "browser check" (no days.csv note requires a rights check; the fetch budget ran out) | Name the NYPL Digital Collections item for the plate |
| s03.md:22 | SOFT | words | The frame lists six words (make, change, card, notice, like, version). The plan drops "card" | Add "card" (see unit 2: brief against frame) |
| s03.md:40 | SOFT | retrieval | The miss move covers the storyboard only, not the viewfinder part of the prompt | Add "and the two-hand viewfinder hold" |
| s03.md:126, 128 | SOFT | family note | "students 18 or older" clause in a kindergarten note | Remove |

Counts: 5 FIRM, 5 SOFT.

For the layer above: none. The open FIRM is fixable in the unit plan, but it needs a verified pick.
For the layers below:
- Day 43's section plan shows only the pages of the picked book that the sensitivity read clears.
- Day 47 uses the Robinson book described and linked, never shown as copied pages.
For the brief:
- A days.csv note that says "the unit plan picks" is met only by a named item with its page, never "pending".
- Do not claim a book is free of political content without the holding page.
- Check every folk tale's ending against the content-note rule.

Checked:
- Day list, header counts, ids per day, observe and end days.
- Talk-check minutes and the respond day (5 + 25 + 5 + 5).
- Retrieves column: day 44 only (ma-k-ideas).
- Model start days: revision log on day 46, critique card on day 47.
- Kamishibai boundary kept.
- Web:
  - Robinson's Another: 2019 (search results for the publisher's page and Kirkus: release March 5, 2019). A 2026 title in search results shows he is still publishing.
  - No other arts frame names Robinson (grep).
- Lianhuanhua candidates were searched: University of Hawaii (bot wall), National Museum of Singapore (Hong Kong children's pictorial books, not Shanghai lianhuanhua), Princeton Cotsen. No item page could be fetched before the shared fetch budget ran out.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. Showing (line 21): partner class only.
2. Safe use (line 122): screen rule restated.
3. Error register (lines 104 to 111): A split into A, F and G; day 51 item re-lettered.
4. Error register: B split into B and H; days 48 to 50 items and respond groups re-lettered.
Also fixed (SOFT): the Robinson line and field 10 source.
Still open: the lianhuanhua pick (FIRM 1).
unitplan.py check: 0 failures on s03.md. Result after fixes: FAIL (one FIRM remains: the lianhuanhua book is not picked). Final read: the University of Hawaii Lian Huan Hua item page (digital.library.manoa.hawaii.edu/items/show/32951) is behind a JavaScript bot wall and was not worked around; museum searches (British Museum, V&A, Princeton Cotsen) gave no lianhuanhua item page. Line 23's unsupported "not political propaganda" claim was dropped; the line now says the ending must be checked, and notes (from memory) that The Magic Brush's common telling ends with the ruler drowned, a killing, so that edition needs a content note or a swap to an animal tale (the family note's "no content note is needed" then changes). A person must open a museum or library item page for one lianhuanhua animal or folk-tale book (title, artist, publisher, city, year, rights) in a browser, e.g. the Hawaii collection above or Princeton's Cotsen catalog.
<!-- read-hashes {"unit:media-arts-grades-k-to-2:3": {"docs/courses/media-arts-grades-k-to-2/s03.md": "915068560cec879b"}} -->
