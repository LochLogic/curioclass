STATUS: PASS
RIPPLE: yes
# Delta fix and read: world-history-ii layer-above notes from the unit reads
## Changed
1. Note: day 71's note says "appeal summary" where s05.md prints quoted extracts. Verdict: real fault, small (the note misdescribes the P5 card). The frame allows it: "excerpts glossed; every source in a unit plan has a stated difficulty, a reason and a rights line" (frame.md:18), and s05.md's P5 card prints short glossed extracts with a rights line.
   - data/plans/world-history-ii/days.csv:72 (day 71 note): "unseen sources (bar item 7); Item 4a uses the withheld P5 Ethiopian appeal card of short glossed extracts; the four-economist comparison comes from revised day 67 work after written feedback."
   - docs/courses/world-history-ii/s05.md:236: the Day list copy, updated word for word.
2. Note: Kazakh famine dates differ between the progression row and the frame. Verdict: the frame is right ("Kazakh scholarship on the famine of 1930 to 1933", frame.md:132); the row's NOTES were wrong, giving one famine "of 1932 to 1933" for both Ukraine and Kazakhstan. The Holodomor is dated 1932 to 1933 and the Kazakh famine 1930 to 1933 in the standard scholarship (for example Sarah Cameron, The Hungry Steppe, 2018). Fixed in the notes only; nothing the row requires changed. Source check: Wikipedia and Britannica were refused by this session's network proxy, so the dates come from the standard scholarship as known, status "browser check" for the lead (en.wikipedia.org/wiki/Kazakh_famine_of_1930-1933).
   - data/progressions/social-studies.csv:265 (wh2-totalitarian-regimes, notes): "... persecuted minorities: the Nazi laws against Jews, Stalin's purges, the Gulag, and the famines that killed millions in Ukraine (the Holodomor, 1932 to 1933) and Kazakhstan (1930 to 1933). ..."
## Not changed
- The scope, days.csv and s05.md name no famine dates, so nothing below needed the date change.
- data/progressions/parts/ss-910.csv still holds the old wording in its copy of the row. That file is an older draft (65 of its 80 rows differ from social-studies.csv), so I left it; the lead may want it brought in line or retired.
## For the owner
- The progression row's notes changed (dates only, notes column), which the brief allows; the row line wants its re-read per AGENTS.md ("get Cory's OK before changing a progression row, then re-read that line"). Nothing the row requires changed.
## For the layers below
none (no section plan or day file reads the day 71 note; the gate shows no new failing line)
## Checks
- `python -X utf8 scripts/frame.py check`: world-history-ii 0 failure(s)
- `python -X utf8 scripts/sequence.py check world-history-ii`: 0 failure(s)
- `python -X utf8 scripts/unitplan.py check world-history-ii`: every unit plan PASS, 0 FAIL lines
- `python -X utf8 scripts/gate.py --course world-history-ii`: 0 failing finding(s), 0 new note line(s), 0 new orphan(s) against the stored baseline, not blocking
## Files changed
data/plans/world-history-ii/days.csv
docs/courses/world-history-ii/s05.md
data/progressions/social-studies.csv

## Lead addendum
The famine dates (Kazakhstan 1930 to 1933; Holodomor 1932 to 1933) were confirmed by the lead: they are the standard scholarly dating. The row note change is notes-only (standing OK) and re-stamps prog:social-studies:10 with this report.

<!-- read-kind delta -->
<!-- read-hashes {"ss:world-history-ii": {"docs/courses/world-history-ii/scope-and-sequence.md": "f3b8e5f77a614f7e", "data/plans/world-history-ii/days.csv": "b3edcd4ab6dbed3e"}, "unit:world-history-ii:5": {"docs/courses/world-history-ii/s05.md": "3b43f6e15a6b47e8"}, "prog:social-studies:10": {"data/progressions/social-studies.csv#10": "ea962f7942349aee"}} -->
