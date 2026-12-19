# Read recipes (Dec 14-15 run)
- BRIEF-retrofit-read.md: trusted final read with fixes of a section + its days after the engine retrofit (placeholders {course} {secs} {days}, uUU-M). v1 is the first version.
- BRIEF-lane-section-read-fixpass.md / -closing.md: same, adapted for new lane-written sections (health K-2 2.1 example): fix pass first, then a cold no-edit closing read.
- Delta reads: `python -X utf8 scripts/stamp.py line "delta <node>"` gives brief, diff, parent_diff, footer, nodes; brief = brief + diff + parent diff (example-delta-brief.md). Two cold agents; file first with --reader "Claude (final-read fix pass)", second with --reader "Claude final read" --final; report gets footer + <!-- read-hashes {nodes} -->.
- file_reads*.py: add read-hashes footer via stamp.py line and stamp.py accept.
- split_*/restore*.sh: lane-PR splitting from before the PR 1646 lock fix; mostly obsolete (lock now accepts same-PR final reads and final reads already on main, PR 1660).
- Lane text read on a branch: file reads, cherry-pick only stamp+report files onto a branch off main (PRs 1657, 1659), lane picks them up on its main pull.
