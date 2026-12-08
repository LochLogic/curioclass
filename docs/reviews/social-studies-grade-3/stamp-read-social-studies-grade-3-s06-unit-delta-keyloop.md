STATUS: PASS
RIPPLE: yes (section 6.4, day 133: the exit card and key print E133b as "using a detail from the card", which items.csv s06-E133b already holds)

Small-change read of s06.md (parent diff none). The one change rewords E133b so that it no longer names Detail Y and gives E133 away. It matches items.csv s06-E133b. The parenthetical also claimed that "an E133 miss is not marked twice". items.csv's look-for for E133b is "uses detail Y", so a child who picks X on E133 and builds the claim on X misses both. The ledger does not support that claim, so I cut it. After the fix nothing in the node contradicts the data.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/s06.md:88 | FIRM (fixed) | "an E133 miss is not marked twice" is unsupported once E133b names no detail: the items.csv look-for "uses detail Y" can mark an X choice wrong twice. | Cut the clause; the parenthetical now reads "(E133b names no detail, so it does not give away E133.)" |

For the lower layers: section 6.4 (key-exits for day 133) may want to decide whether a claim built on X counts once against E133 only. That is the section's call in its key.

Fixed and re-checked:
- s06.md:88: clause cut and line re-read. `python -X utf8 scripts/unitplan.py check social-studies-grade-3` PASS (exit 0).

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-3:6": {"docs/courses/social-studies-grade-3/s06.md": "7886cbb887d3f73e"}} -->
