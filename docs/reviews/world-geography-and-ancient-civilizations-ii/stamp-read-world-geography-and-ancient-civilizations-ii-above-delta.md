STATUS: PASS
RIPPLE: yes
# Delta fix and read: world-geography-and-ancient-civilizations-ii layer-above notes from the unit reads
## Changed
1. Note: the frame wants Rome compared in words with India, China, Mesopotamia or Egypt in unit 12's end-of-unit assessment (frame.md:37 to 39, "the comparison thread"); s12.md added a three-minute item 4 for it; day 155's goal and the scope's unit 12 test line do not name it. Verdict: real fault (scope and days.csv leave out a part the frame places on that check). The new text follows s12.md's item 4: India, Mesopotamia or Egypt, since Han China is compared on day 153 (scope:131).
   - data/plans/world-geography-and-ancient-civilizations-ii/days.csv:156 (day 155 goal): "End-of-unit assessment: a multi-cause argument on the Western empire's breakup (internal and external causes, and their effects) from unseen sources with the counterclaim named, and the ideas map: how ideas spread by trade, migration, conquest and colonization; and Rome compared in words with India, Mesopotamia or Egypt (the frame's comparison thread; Han China is compared on day 153)"
   - docs/courses/world-geography-and-ancient-civilizations-ii/scope-and-sequence.md:130: "- End-of-unit assessment, day 155: a multi-cause argument with causes and effects and the counterclaim named, the ideas map, and Rome compared in words with India, Mesopotamia or Egypt (the frame's comparison thread; Han China is compared on day 153). Respond day 156."
   - docs/courses/world-geography-and-ancient-civilizations-ii/s12.md:48 and :207: the day 155 goal copies, updated word for word.
## Not changed
- Optional note: day 105 could note the grade 6 research retrieval. Neither the frame nor the scope places that retrieval on day 105: the frame places the grade 6 research rows only at unit level (frame.md:92, 122, 123, "Unit 9 (ss7-research-greek)"), so nothing was added.
- Outside the notes, seen while checking: the same frame line also asks for Greece compared in words at unit 9's end-of-unit assessment, and day 114's goal and the scope's unit 9 test line (scope:95) do not name it either. Not in this brief, so left; the next read of the scope should weigh it.
## For the owner
none
## For the layers below
- Section 12.3's plan and day 155, once written, carry item 4. No section plan or day file exists for them today; the gate shows no new failing line.
## Checks
- `python -X utf8 scripts/frame.py check`: world-geography-and-ancient-civilizations-ii 0 failure(s)
- `python -X utf8 scripts/sequence.py check world-geography-and-ancient-civilizations-ii`: 0 failure(s)
- `python -X utf8 scripts/unitplan.py check world-geography-and-ancient-civilizations-ii`: every unit plan PASS, 0 FAIL lines
- `python -X utf8 scripts/gate.py --course world-geography-and-ancient-civilizations-ii`: 0 failing finding(s), 0 new note line(s), 0 new orphan(s) against the stored baseline, not blocking
## Files changed
data/plans/world-geography-and-ancient-civilizations-ii/days.csv
docs/courses/world-geography-and-ancient-civilizations-ii/scope-and-sequence.md
docs/courses/world-geography-and-ancient-civilizations-ii/s12.md

<!-- read-kind delta -->
<!-- read-hashes {"ss:world-geography-and-ancient-civilizations-ii": {"docs/courses/world-geography-and-ancient-civilizations-ii/scope-and-sequence.md": "3b3c495f2aa45aa4", "data/plans/world-geography-and-ancient-civilizations-ii/days.csv": "905c04056650589d"}, "unit:world-geography-and-ancient-civilizations-ii:12": {"docs/courses/world-geography-and-ancient-civilizations-ii/s12.md": "ed7d49f4f4506817"}} -->
