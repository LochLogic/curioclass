# Key read recheck: social studies kindergarten, unit 4 (2026-12-01)

Run: social-studies-kindergarten-u04-20261201-2. Recheck of 24 named items: s04-X34a, X34b, X34c, X35a, X35b, X35c, X36a, X36b, X36c, X37b, X40a, X40b, X40c, X40d, X40e, E1, E1b, E2, E2c, E2d, E2b, E3, E3b, E4. Reader: a new Claude agent that had not worked on this unit. Directions file: none. Open points: none given.

Solved cold: 24 of 24. Every answer matched its key in substance. Unsolved: none. Exposed: none.

## Exposure

None. The packet listed no printed pages and held back no pages. reveal.md lists no withheld pages. The response-rows page says where each art display card sits on the strip (E2, E2c, E2d). That is the picture the child sees, so it is not an exposure.

Files opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv. Through `keyread.py view`:
- u04-1/cards-exit-34-36.md (for X34a to X36c)
- u04-2/cards-exit-37-38.md (for X37b)
- u04-2/cards-day40.md (for X40a to X40e)
- u04-2/d039.md (for E1 to E4, X40d and X40e; it showed only the student page, "My change" and a sketch box)
- u04-2/pairs-page.md (for E3, E3b, E4, X40d, X40e)
- u04-2/response-rows.md (for E1 to E2b)
- u04-2/sheet-drawings-and-stand-in.md (for E3, E3b, E4)
- u04-2/sheet-then-now-chart.md (with --for none)

I wrote the answers.csv save script to my session scratchpad, outside the repository, not to _scratch/l87/tmp/. That was the only helper file.

After reveal I opened reveal.md and AGENTS.md. I searched for line numbers in cards-exit-34-36.md, cards-day40.md and response-rows.md, searched d039.md and d040.md for "afternoon" and "record" (no hits), and read four rows of data/plans/social-studies-kindergarten/items.csv (lines 98, 116, 117 and 123).

## Invented class records (the job allowed this)

- X40d and X40e: I made up a child who chose Going to School on day 39, so the photograph not chosen is Canned Goods. The key covers both cases (stored food on the shelves, or children walking with lunch pails), so a teacher can mark right and wrong against either choice.
- E3 and E3b: I made up a child who chose Going to School and also answered for Canned Goods. The key covers both pairs.
- E4: I made up a child who drew the refrigerator change. The key's example and its "a claim grounded in the other pair also meets" let a teacher mark either choice. What stayed the same is scored only in E3b, so nothing is scored twice.

## Blocking faults

1. **s04-X40d and s04-X40e: "its record read aloud" can give the clue away.** On day 39 the teacher reads aloud only the maker, the place, and the month and year (pairs-page.md). On day 40 the stem and the card page say to read the photograph's "record" aloud. The record on pairs-page.md includes the title ("Wife of Jim Norris with canned goods", "Farm children walking to one-room schoolhouse with lunch pails"). A teacher who reads the full record names the clue the child must point to (X40d) and what it helps us learn (X40e). Stage: section plan and page.
   - courses/social-studies-kindergarten/u04-2/cards-day40.md line 22: replace "with its record read aloud" with "with only its maker, place, and month and year read aloud, never its title".
   - courses/social-studies-kindergarten/u04-2/cards-day40.md line 33: replace "the photograph not chosen on day 39:" with "the photograph not chosen on day 39, with only its maker, place, and month and year read aloud:".
   - data/plans/social-studies-kindergarten/items.csv line 116 (s04-X40d stem): replace "with its record read aloud" with "with only its maker, place, and month and year read aloud, never its title".
   - items.csv line 117 (s04-X40e stem): replace "The same old photograph and its record." with "The same old photograph, with only its maker, place, and month and year read aloud."

## Small faults

These are listed as small because I am not sure they would change a score. The job said to list an unsure fault as small. The brief says an unsure fault is blocking. I followed the job, and the lead should decide whether 2 and 3 should go to `--bad`.

2. **s04-E2b: the key says "Yesterday afternoon", but nothing on the strip shows afternoon.** The strip has a box for each day and no time of day (response-rows.md line 23), and d039.md and d040.md never say afternoon. A child who says "yesterday" is right. The key lists only "Yesterday afternoon, or before today", and its sample is "Yesterday afternoon.", so a teacher could mark a plain "yesterday" as incomplete. The steps ("a time word that fits the calendar") would let a teacher give credit, which is why I list this as small. Fix in items.csv line 123: answer "Yesterday, or before today: any time word that fits the box just before today's marker."; samples "Yesterday. | Tomorrow."; wrong answer H "Tomorrow." Stage: data.
3. **s04-X34a and s04-X34c: ordering depends on knowing the butterfly life cycle.** Nothing is read aloud for the caterpillar set. A child who can order events but has never learned that the chrysalis comes before the butterfly would be marked "not yet seen". The bean (X36a) and block (X40a) sets each come with a text read aloud. Fix in courses/social-studies-kindergarten/u04-1/cards-exit-34-36.md line 14: after "a caterpillar, a chrysalis and a butterfly." insert "Read aloud once: \"A caterpillar eats and grows. It makes a chrysalis. A butterfly comes out.\"". Make the same insertion in the s04-X34a stem (items.csv line 98). Stage: page and data.
4. **s04-X35c: the question names the answer to X35b.** "How do you know the mat is next week?" tells the answer to X35b if it is asked before all the tokens are down. Fix in cards-exit-34-36.md line 19: before "Spoken, rotating group:" insert "Collect every mark first." Stage: page.
5. **s04-E2c: the class visit could land in the last month part.** It sits "seven boxes before the marker", and the page does not say where in this month today's marker sits. Fix in response-rows.md line 23: replace "today's marker in this month" with "today's marker in the third week of this month". Stage: page.
6. **s04-E3 and s04-X40d: keys and samples name "jars and cans" ("the jars and cans" in E3; "the jars on the shelves" in the X40d sample).** pairs-page.md says not to name jars or cans unless the child can see them. The scored step is "a visible detail", so scoring is safe. Fix: in both keys, replace "the jars and cans" and "the jars" with "the stored food". Stage: data.

## My own errors, rules and what I did not check

- No mismatches came from my own errors. My E2b answer ("Yesterday") and the key differ only on the unsupported "afternoon" (fault 2).
- I never saw the photographs or the card drawings, since the packet showed no pictures. I solved X37b, X40d, X40e, E3, E3b and E4 from the photograph records and the page descriptions. A browser check of the two Library of Congress prints should confirm that the lunch pails, the walking children and the stored food on shelves can be seen at a size a child can use.
- Step 6 (full reads only) was not done, since this is a recheck: no ledger reuse check, no source rows, no check of day pages for early printing.
- I broke no rule. I did not run git, record, settle, accept or the gate, and I edited no course, data or plan file.
