STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-grade-4 layer-above notes from the unit reads
## Changed
1. Optional note (s01 report): day 4's skills block (Word work 10; Partner rereading 15; Independent reading 5) names no slot for the last five fall-screen children, while the note also reserves the 15 partner-rereading minutes for a rotating listening group. Verdict: real fault, small fix. data/plans/english-language-arts-grade-4/days.csv day 4 note (line 5), after "total daily allocations 9, 7, 9, 5, no child screened twice.", added: "These last five fall-screen children are heard in Word work; partner rereading reuses their matching fall records and adds no listening group." This is what the day file d004.md already does (Word work: children 26 to 30; Partner rereading: "Reuse matching fall observations rather than adding a listening group"). Copy updated word for word in docs/courses/english-language-arts-grade-4/s01.md:600. The gate reports no "changed upstream" day.
## Not changed
- Burn's House Journal page (s04 report; lead). The frame (line 159) gives pages 94 to 95 with the signed explanation on page 95; sources.csv s04-src-burn-statement and texts/g4-u4-02.md say page 94 from the Tennessee State Museum transcription. The museum PDF (assets.speakcdn.com) could not be fetched (no network route) and no other copy of the 1920 Journal opened, so the frame was left as it stands. Status: browser check.
- Optional: day 75 codes (s02 report). Not a fault: days.csv lists the day's evidence commitments; the plan's L.4.2a, L.4.2b, SL.4.1a to d and RF.4.3a rows are zero-minute audits of retained records. Whether to count them is an owner choice; adding them to this `end` day would also need matching item rows checked in s02.
- s03 report: "For the layer above: none".
## For the owner
- Day 75: whether the retained-record audits (L.4.2a, L.4.2b, SL.4.1a to d, RF.4.3a) count as day 75 evidence. If yes, add the codes to days.csv day 75; if no, the s02 rows can be labeled "retained evidence audit".
## For the layers below
- Burn page: the lead opens https://assets.speakcdn.com/assets/2588/tsm_suffrage_2018_digital.pdf#page=49 (and a Journal scan if one is found). If the explanation is on page 94, the frame's "pages 94 to 95, with his signed explanation on page 95" is wrong and goes to the owner; if on 95, sources.csv s04-src-burn-statement and courses/english-language-arts-grade-4/texts/g4-u4-02.md ("page 94") change.
## Checks
- frame.py check: english-language-arts-grade-4 0 failures.
- sequence.py check english-language-arts-grade-4: 0 failures (notes only).
- unitplan.py check english-language-arts-grade-4: all PASS.
- gate.py --course english-language-arts-grade-4: 0 failing findings against baseline, 4 new note lines (unit prose word counts), 0 new orphans, no day changed upstream.
## Files changed
data/plans/english-language-arts-grade-4/days.csv
docs/courses/english-language-arts-grade-4/s01.md

<!-- read-hashes {"ss:english-language-arts-grade-4": {"docs/courses/english-language-arts-grade-4/scope-and-sequence.md": "e2af89df0526a542", "data/plans/english-language-arts-grade-4/days.csv": "72a8eb747b66c906"}, "unit:english-language-arts-grade-4:1": {"docs/courses/english-language-arts-grade-4/s01.md": "9c8ee912e7e55865"}, "unit:english-language-arts-grade-4:2": {"docs/courses/english-language-arts-grade-4/s02.md": "5a5ee59c14f212d7"}, "unit:english-language-arts-grade-4:3": {"docs/courses/english-language-arts-grade-4/s03.md": "bc779e4ac7f19d38"}, "unit:english-language-arts-grade-4:4": {"docs/courses/english-language-arts-grade-4/s04.md": "2d58b0206323e7a9"}} -->
