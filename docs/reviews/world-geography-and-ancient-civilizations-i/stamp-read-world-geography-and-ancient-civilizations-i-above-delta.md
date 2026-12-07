STATUS: PASS
RIPPLE: none
# Delta fix and read: world-geography-and-ancient-civilizations-i layer-above notes from the unit reads
## Changed
1. Note: the frame says no day needs a device and "Unit 9's electronic map has its paper path", while D2.Geo.3.6-8 names digital mapping. Verdict: real gap in the frame's statement; settled by the decision in the brief (Claude, under the standing rule; the frame already chose the paper path).
   - docs/courses/world-geography-and-ancient-civilizations-i/frame.md:66-69 (Paper path bullet), sentence added at its end: "In a room with no device, the paper path meets D2.Geo.3.6-8's digital part by decision; where a device is in the room, the electronic route runs."
   - The scope is not changed: scope-and-sequence.md:104 already says day 121's keyed map is "made on paper, and on an electronic tool where a device is in the room", which agrees.
## Not changed
- Note 2 (the progression row for ss6-africa-geography names a Curio Class single-file map tool that does not exist yet): the row is left as is, per the brief; listed below.
## For the owner
- Tool to build: data/progressions/social-studies.csv line 147 (ss6-africa-geography) names "a Curio Class single-file map tool" (no account, stores nothing off the device) for the student-made electronic map. No such tool exists yet. Either build it or change the row's wording (a progression change, which needs the owner's OK). Until then the row's other option, a web map that needs no sign-in, and the paper path carry the day. Separately, that row spells "coloured" (UK spelling), also a progression row wording.
## For the layers below
none
## Checks
- python -X utf8 scripts/frame.py check: frame world-geography-and-ancient-civilizations-i: 0 failure(s)
- python -X utf8 scripts/sequence.py check world-geography-and-ancient-civilizations-i: 0 failure(s)
- python -X utf8 scripts/unitplan.py check world-geography-and-ancient-civilizations-i: PASS, s01.md to s11.md (four notes, not failures, in s04.md)
- python -X utf8 scripts/gate.py --course world-geography-and-ancient-civilizations-i: 1 failing line (style UK spelling, "centre" in s03.md), in the baseline; 0 new failing findings, 0 new note lines, 0 new orphans, not blocking
## Files changed
docs/courses/world-geography-and-ancient-civilizations-i/frame.md

<!-- read-kind delta -->
<!-- read-hashes {"frame:world-geography-and-ancient-civilizations-i": {"docs/courses/world-geography-and-ancient-civilizations-i/frame.md": "64042a495d246e1d"}} -->
