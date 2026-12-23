STATUS: PASS
Line: delta ss:library-and-research-skills-grade-2
RIPPLE: yes (docs/courses/library-and-research-skills-grade-2/s03.md field 4: its retrieval table, headed "The row and task (days.csv)", lists days 16 and 17 only, and days.csv now names a grade 1 retrieval on day 18 too)

Second read, of the text on disk after a repair. The first read failed the node because day 15's `retrieves` cell named g1-author-and-title while the scope page and the frame say a unit's first day holds only the hook, the question and the show-me. That cell is empty again, so the contradiction is gone. Two cells now differ from the version that passed: day 18 `retrieves` (g1-find-in-a-book) and day 24 `assess` (observe). Both are right.

Is the empty day 15 cell honest? Yes, at this layer. The scope plans no retrieval on day 15: its goal, its note, the scope page and the frame name none, and a blank cell is allowed (docs/pipeline/kit/data.txt line 5). It leaves unsaid something the lower layers do, though. The page's warm-up has every child touch the title and the writer, and ledger.csv line 233 records that as a review of grade 1 day 16. So "from day 4, not grade 1" is only half the picture: day 4 itself reviews the grade 1 source line (u01-1/d004.md line 105). That is a mismatch in the layers below, listed there, and does not fail this node.

## Findings

SCOPE = docs/courses/library-and-research-skills-grade-2/scope-and-sequence.md. DAYS = data/plans/library-and-research-skills-grade-2/days.csv.

| Where | FIRM or SOFT | Finding | Exact fix |
|---|---|---|---|
| SCOPE line 17 | SOFT | The list of where g1-find-in-a-book returns gives days 8 and 17 and now misses day 18. It does not say "only", so it is incomplete, not false. | "g1-find-in-a-book (day 8, and again on days 17 and 18 as a same-year retrieval)" |
| DAYS line 19 (day 18, `note`) | SOFT | Every other day with a filled `retrieves` cell describes the recall in its note. This one does not. | Add: "Retrieval (2 minutes): each child jots a search word for the question and matches it to a heading (grade 1, used again on day 17)." |

## Counts

FIRM 0. SOFT 2.

## For the lower layers

- docs/courses/library-and-research-skills-grade-2/s03.md lines 33 to 38: the retrieval table has no row for day 18. Add it, with the prompt and what to do on a miss.
- Day 15 warm-up (courses/library-and-research-skills-grade-2/u03-1/d015.md line 37; u03-1.md, Day 15) holds a short recall, while SCOPE lines 21 to 22 and frame.md lines 36 to 37 say a first day holds only the hook, question and show-me. The ledger (line 233) calls it a grade 1 review; the page calls it day 4's. A lower-layer read should settle which it is, or the lead may choose to loosen the frame's sentence.
- Unit 4's day 24 page, when written, should carry end items 1 to 3 as a record marked by watching, as s04.md line 46 sets out. Not a fault now.

## Late leans

- Days 17 and 18 bring back the same skill a week apart. That is close, but a fair step: day 17 practices with the card, day 18 uses the search inside the inquiry with the card withdrawn. SCOPE line 233 already relies on "day 18's own find step".

## Checked

1. **Taught in grade 1: yes** (both skills checked, though only g1-find-in-a-book is in the changed cells now). g1-find-in-a-book: grade 1 days.csv lines 8, 9 and 11 (days 7, 8, 10), assessed day 11; page courses/library-and-research-skills-grade-1/u02-1/d007.md lines 37 to 39; progression data/progressions/library.csv line 11. g1-author-and-title: days.csv lines 17 to 19 (days 16 to 18), assessed day 19; page u03-1/d016.md line 37; progression line 12. The progression leads the first to g2-fact-sort and g2-two-books-differ, and the second to g2-who-made-it and g2-credit-line, so both fit unit 3.
2. **True recall on day 18: yes.** courses/library-and-research-skills-grade-2/u03-1/d018.md lines 39 to 43, each child jots a search word and holds it up, then line 47, pairs point to the heading that answers; u03-1.md, Day 18 Teach, agrees. The packs print two headings per page to search.
3. **Day 24 `observe`: right.** s04.md lines 38 to 40 put end items 1 to 3 on day 24: the pair's poster (a product), the say-back and the look-back (spoken). u04-1.md items 1, 2 and 3 agree. Day 24's own note and SCOPE lines 173 to 176 say it is marked on the checklist during the share. `observe` is allowed for K to 2 (data/plans/README.md line 162; scripts/sequence.py line 38) and is the kit's value for a record scored later (docs/pipeline/kit/data.txt line 43). The kindergarten library course uses it the same way on an Application day (day 4). Day 25 keeps `end`, so the unit still has its check day. Nothing is assessed before taught: day 24 judges the poster shown on day 21 and drafted on day 23, and the say-back and look-back use moves practiced in earlier units' shares and self-checks.
4. **Rules and neighbors.** scripts/plan.py does not itself define the `assess` values; scripts/sequence.py, the gate it runs, does. That gate, rerun after the repair, reports 0 failures on this course. The brief for scopes (docs/pipeline/briefs/sequence-write.md line 110) bars a readiness check on a first day, not a recall. Day 16 (g2-credit-line) and day 17 (g1-find-in-a-book) do not conflict with the day 18 cell.

No parent diff was in the packet. No other reader's report was opened.

<!-- read-kind delta -->
<!-- read-hashes {"ss:library-and-research-skills-grade-2": {"data/plans/library-and-research-skills-grade-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "a66ab463ff43c632", "docs/courses/library-and-research-skills-grade-2/scope-and-sequence.md": "0e33f7c656433e74"}} -->
