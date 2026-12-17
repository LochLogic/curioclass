# Job: clear three gate faults in math-grade-1 unit 2 data (writer job, not a read)

Repository /home/user/curioclass (cloud, Linux, `python -X utf8`). Never run git. Helpers only in /tmp/g1/fix-u2/.
The course gate (`python -X utf8 scripts/gate.py --course math-grade-1`) fails:
- s02-P21c and s02-P26b have the same stem; s02-Ret37 and s02-P26d have the same stem; s02-P39a and s02-P26e have the
  same stem. The P26 rows were added today when day 26 was rebuilt. Reword the three s02-P26 stems so each asks its own
  question in its own words (keep what it tests and its key; raise `version`), with scripts/rows.py upsert (dry run
  first), and make courses/math-grade-1/u02-2/d026.md and any piece that prints them match.
- materials.csv: day 24 names "imagined animal picture cards" in its materials, print line or Before class, but no row
  lists day 24. Read courses/math-grade-1/u02-2/d024.md: either add 24 to the right row's used_days (rows.py) or, if the
  day means another row's material, fix the day's wording to that row's name.
Touch nothing else (other agents rebuild unit 3 days and refresh unit 1 key directions now). Re-run the gate and
`python -X utf8 /tmp/m1/daycheck.py 2.2`; report the new failing lines left. Last message under 80 words.
