STATUS: PASS
RIPPLE: yes
# Delta fix and read: biology layer-above notes from the unit reads
## Changed
1. The day 11, 23 and 40 notes say "Fold-in day: combine with ... Save 50 minutes", which reads as if each day were removed. In fact the scope's Shorter path (scope-and-sequence.md:237-252) keeps them in the canonical 160 days and folds them only in a shorter year, saving 50 minutes each. Verdict: real fault. data/plans/biology/days.csv notes, now:
   - :12 (day 11): "Consolidation day: reconcile day 10 with the levels model; no new content or assessed product; a shorter path may fold it into day 10, saving 50 minutes."
   - :24 (day 23): "Consolidation day: reconcile the coding and regrowth explanations; no new mechanism or assessed product; a shorter path may fold it into day 22, saving 50 minutes."
   - :41 (day 40): its last sentence is now "A shorter path may fold it into day 39, saving 50 minutes and protecting both oxygen and tracer revisions." The first two sentences are unchanged.
   Copies updated word for word in the Day lists: docs/courses/biology/s01.md:155, s02.md:162 and s03.md:207.
2. US spelling "armour" to "armor". Verdict: real fault (style rule).
   - docs/courses/biology/frame.md:129 (3 places: "bony armor", "lose their armor", "armor-plate").
   - docs/courses/biology/scope-and-sequence.md:111 ("Stickleback armor").
   - data/plans/biology/days.csv:96 (day 95 goal: "propose explanations for armor differences and shared ancestry").
   Copies updated in docs/courses/biology/s07.md:15 (the frame's compelling question, "lose their armor") and s07.md:197 (Day list, day 95 goal).
## Not changed
- The other "armour" uses in s07.md (lines 8, 17, 26, 94, 96, 187) and "favoured" (line 94) are the unit plan's own text, not copies, so this job leaves them. A later unit-plan pass should change them to US spelling.
- The other fold-in notes (days 55, 72, 91, 110, 121, 138, 153) use the same wording but were not in this job's notes. Units 4 to 10 may want the same fix.
## For the owner
none
## For the layers below
none. No u01, u02, u03 or u07 section plans or day pages exist.
## Checks
- frame.py check: biology 0 failures.
- sequence.py check biology: 0 failures (existing notes, days 102 and 126).
- unitplan.py check biology: all PASS.
- gate.py --course biology: 0 failing lines, 0 failing findings, 0 new note lines, 0 new orphans against baseline, not blocking.
## Files changed
data/plans/biology/days.csv
docs/courses/biology/frame.md
docs/courses/biology/scope-and-sequence.md
docs/courses/biology/s01.md
docs/courses/biology/s02.md
docs/courses/biology/s03.md
docs/courses/biology/s07.md

<!-- read-kind delta -->
<!-- read-hashes {"frame:biology": {"docs/courses/biology/frame.md": "a955e51df98b1e25"}, "ss:biology": {"docs/courses/biology/scope-and-sequence.md": "323dc9f47f705746", "data/plans/biology/days.csv": "7fce9f4adddb4630"}, "unit:biology:1": {"docs/courses/biology/s01.md": "932ebae19416bdb0"}, "unit:biology:2": {"docs/courses/biology/s02.md": "0d8867b83a3fc9ad"}, "unit:biology:3": {"docs/courses/biology/s03.md": "c98635b714b3c710"}, "unit:biology:7": {"docs/courses/biology/s07.md": "0e82d2cc7557dfb7"}} -->
