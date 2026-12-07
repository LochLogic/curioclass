STATUS: PASS
RIPPLE: none
# Delta fix and read: us-history-i layer-above notes from the unit reads
## Changed
1. Note: frame.md "Models carried" table, claim-evidence-reasoning row should list unit 2, since days.csv day 32 names the model. Verdict: real fault. The days.csv notes name the model on day 2 and 11 (unit 1, first use), day 32 (unit 2) and also day 120 (unit 7), which the note missed; the row listed "4, 5, 8, 9" only. Fixed to include both units.
   - docs/courses/us-history-i/frame.md:112: "| claim-evidence-reasoning | Introduced in grade K (ssk-i-think-because); last carried by wh2-research-argument (grade 10) | Unit 1 | 2, 4, 5, 7, 8, 9 |"
   - No scope or unit plan copies this row (the scope does not list models; s02.md and s07.md already name the model on days 32 and 120).
2. Note: "child labour" should be "child labor". Verdict: real fault (US spelling rule).
   - data/plans/us-history-i/days.csv:127 (day 126, goal): "Research one Progressive policy (child labor laws, ..."
   - docs/courses/us-history-i/scope-and-sequence.md:109 (unit 8 topics): "child labor laws"
   - docs/courses/us-history-i/s08.md:209 (Day list row 126): "child labor laws", copied word for word.
## Not changed
- Beyond the notes: days.csv day 57's goal still says "cotton labour", copied in s04.md:273, and s04.md, s05.md and s09.md have other "labour" and "labelled" spellings in unit plan prose. These were outside the notes and the brief allows changes to unit plans only where they copy changed text, so they are left for those units' next edits.
## For the owner
none
## For the layers below
none (no day file or section plan quotes "child labour"; the frame row only now matches what days.csv already says)
## Checks
- python -X utf8 scripts/frame.py check: frame us-history-i: 0 failure(s)
- python -X utf8 scripts/sequence.py check us-history-i: 0 failure(s)
- python -X utf8 scripts/unitplan.py check us-history-i: PASS, s01.md to s10.md
- python -X utf8 scripts/gate.py --course us-history-i: 13 failing lines (8 one-ask, 5 shape-note), all in the baseline; 0 new failing findings, 0 new note lines, 0 new orphans, not blocking
## Files changed
docs/courses/us-history-i/frame.md
data/plans/us-history-i/days.csv
docs/courses/us-history-i/scope-and-sequence.md
docs/courses/us-history-i/s08.md

<!-- read-kind delta -->
<!-- read-hashes {"frame:us-history-i": {"docs/courses/us-history-i/frame.md": "923322e5c66971d6"}, "ss:us-history-i": {"docs/courses/us-history-i/scope-and-sequence.md": "389e3f06fa04d6ee", "data/plans/us-history-i/days.csv": "edf412ab7b535ff4"}, "unit:us-history-i:8": {"docs/courses/us-history-i/s08.md": "52c61d8c9f61960d"}} -->
