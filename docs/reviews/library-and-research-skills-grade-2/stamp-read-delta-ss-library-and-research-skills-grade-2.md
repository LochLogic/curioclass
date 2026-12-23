STATUS: PASS
Line: delta ss:library-and-research-skills-grade-2
RIPPLE: none

Second look, at the text now on disk. Two cells differ from the passed read: day 18 `retrieves` (g1-find-in-a-book) and day 24 `assess` (observe). Both are right. My first look failed the node because a day 15 `retrieves` value contradicted the scope's and frame's rule that a unit's first day holds only the hook, the question and the show-me move. That cell is empty again, as it was when the node passed, so the contradiction inside the scope is gone.

**Is the empty day 15 cell honest?** Yes at this layer, with a gap to note. An empty cell makes no claim, it agrees with the scope (lines 21 to 22) and the frame (lines 36 to 37 and 144), and the plan's list places g1-author-and-title on day 9. But the reason given, that the page names day 4 of this year, does not settle it alone. Day 18's page names this year's day 8 in the same way and its cell is filled. Day 15's page does have a short recall by every child, and the ledger files it as a review of g1-author-and-title. The mismatch is between the scope's rule and the lower layers, so it is listed there and does not fail the node.

Paths: `days.csv` is data/plans/library-and-research-skills-grade-2/days.csv; the scope, frame, s and u files are in docs/courses/library-and-research-skills-grade-2/; day pages are in courses/library-and-research-skills-grade-2/.

| Where | FIRM or SOFT | Finding | Exact fix |
|---|---|---|---|
| scope-and-sequence.md lines 17 and 134 to 136 | SOFT | The retrieval lists give g1-find-in-a-book on days 8 and 17, and unit 3's retrieval on days 16 and 17. Day 18 now records it too. Nothing says the lists are the only days, so this is a gap, not a false claim. | Line 17: "(day 8, and again on days 17 and 18 as a same-year retrieval)". Line 136, after "the first practice round": "; day 18 matches a search word to a heading". |
| days.csv line 19 (day 18), `note` | SOFT | The notes on days 16, 17, 22, 23 and 24 name the retrieval and its minutes. Day 18's does not, so the new cell has no matching words in its own row. | Add "Retrieval (2 minutes): turn the question into a search word and match it to a heading (grade 1, used on days 8 and 17)." |
| scope-and-sequence.md lines 35 to 36 | SOFT | "End-of-unit assessments are sheet items read aloud, scanned pointing items and, in unit 4, a station of three" leaves out day 24's watched share, which now carries `observe`. Lines 173 to 176 state it correctly. | "..., and, in unit 4, a watched poster share (day 24) and a station of three (day 25)". |

Counts: 0 FIRM, 3 SOFT.

## For the lower layers

- Day 15 has a recall that the scope and frame say a first day does not have: d015.md line 37 ("Every child touches the title, and then the writer"), u03-1.md line 246 ("Day 15 retrieve a source line from a turtle cover"), and ledger.csv line 233, which files it as a review of g1-author-and-title. The records should agree. Either the scope and frame allow this one quick touch and the cell is filled, or the touch is treated as part of the hook and the ledger row and u03-1.md line 246 are reworded.
- u03-1.md line 16 names credits on day 16 and headings on day 17, not day 18's heading search.
- The grade 2 ledger.csv has review rows for g1-find-in-a-book on days 8 and 17 (lines 146 and 232), none on day 18.

## Late leans

None. The retrieved skill comes from the year before. Day 24's three codes are not checked before they are taught: the poster and credits are drafted on day 23, the say-back and look-back are rehearsed on day 23 (s04.md line 50), and the star and wish frame comes back at the start of day 24.

## Checked

1. **Taught in grade 1.** Yes, both.
   - g1-find-in-a-book: data/progressions/library.csv line 11, handed to g2-catalog-lookup, g2-fact-sort and g2-two-books-differ. Grade 1 days.csv line 8 (day 7, show-me) and line 9 (day 8, practice), then assessed on day 11 and on the year-end check, day 28. Page courses/library-and-research-skills-grade-1/u02-1/d007.md lines 37 and 39 teaches the contents, heading and page number.
   - g1-author-and-title: library.csv line 12, handed to g2-who-made-it and g2-credit-line, both unit 2 or 3 rows here. Grade 1 days.csv line 17 (day 16, show-me) and line 18 (day 17, practice), then assessed on days 19 and 28. Page u03-1/d016.md lines 35 to 43 teaches title and author and has every child touch each.
2. **Brought back here.**
   - Day 15 (cell now empty), u03-1/d015.md line 37: every child touches the title and then the writer, with the cover in view, and a miss is traced and retried. A real but light recall.
   - Day 18, u03-1/d018.md lines 39 to 43: each child writes a search word and holds it up, both headings are read, and a word that will not lead to an answer is sent back to the question. At line 47 pairs point to the heading that answers. A true use of the skill on new pages, not a mention.
3. **Day 24 `observe`.** s04.md lines 38 to 40 and u04-1.md lines 38, 42 and 46 put end items 1 to 3 on day 24: the pair's poster marked as a product, the say-back heard once with a paper record, and the spoken look-back. The scope says the same at lines 173 to 176. `observe` is allowed: data/plans/README.md line 162 (K to 2 only, and this is grade 2), scripts/sequence.py line 38, and docs/pipeline/kit/data.txt line 43 ("`observe` for a record scored later, `mid` or `end` for a check day"). Day 24 is an Application day, so `end` would be wrong; day 25 keeps `end`. All three day 24 codes are named in s04.md's day 24 item rows, which scripts/unitplan.py asks of an `observe` day. Computer science grade 1 also uses the value. Unit 4's day pages are not written, as expected.
4. **Agreement.** Neighbouring days hold: day 16 brings back g2-credit-line, day 17 g1-find-in-a-book, day 23 g1-class-book with two grade 2 rows. scripts/spacing.py reads `retrieves` for returns, and one more return only adds to it (read, not run). School days, goals, kinds and codes did not change. No contradiction is left inside the scope or with the frame. The refreshed packet diff shows only the two cells, and the values on disk match it.

No script was run as a gate, no git was run, and nothing under docs/reviews/ was opened.

<!-- read-kind delta -->
<!-- read-hashes {"ss:library-and-research-skills-grade-2": {"data/plans/library-and-research-skills-grade-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "a66ab463ff43c632", "docs/courses/library-and-research-skills-grade-2/scope-and-sequence.md": "0e33f7c656433e74"}} -->
