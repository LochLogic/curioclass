STATUS: PASS
# Day re-read after the science grades 1 to 3 ripple fixes, 2026-12-07

Each changed day was read whole against its new days.csv row, its section plan and its unit plan. For each: minutes for about 30 children, one exit ask that gives nothing away, keys, and safety against the row. Day 119 (grade 3) was not changed; it is RED and belongs to the day layer (see science-grade-3-ripple.md).

## science-grade-1 day 46 (courses/science-grade-1/u05-2/d046.md)
| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| d046.md:23-45 | FIRM | Parts ran 2/4/18/4/2; the new check_min is 3/18/6/3 | Fixed: plans in the Launch's last 2 minutes; Records 6 (what I saw row 2, then cupboard records); Clean-up 3 |
| d046.md:33 | SOFT | Turn split is 50 s trials, five 24 s accounts, 10 s change; u05-2 says 60/20/20. Both total 3 minutes | Left: within the section plan's 3-minute turn |
| days.csv day 46 opens_min | SOFT | opens_min is still 2 while the Launch is now 3 (the gate does not check opens_min on Check days) | Left: outside the brief's row change |

## science-grade-1 day 60 (courses/science-grade-1/u07-1/d060.md)
| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| d060.md:22-50 | FIRM | Parts ran 1/2/3/19/3/4/2 (34 min); the new check_min is 2/3/18/5/2 | Fixed: marking folded into Read and show; turns of five 33 s + 15 s change; E60c thumbs opens the Plant case |
| d060.md turns | SOFT | Three asks (E60a, E60d, E60e) in 33 s per child is tight; u07-1 asks only E60a in turns | Left: s07 field 5 says "about 30 seconds"; flag for the next grade read |

## science-grade-2 day 43 (courses/science-grade-2/u04-2/d043.md)
| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| items.csv s04-X43; cards-exits-43-44.md:17-19 | FIRM | The exit rendered butter, day 46's assessed case | Fixed: coconut oil in the item, card picture and key, and u04-2.md:70 |
| (none) | | Minutes 45, exit one ask, key right, safety unchanged (pictures only) | |

## science-grade-3 day 1 (courses/science-grade-3/u01-1/d001.md)
| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| d001.md:63 | FIRM | Readiness read s01-R3 (sk-weather-watch), which the new row and the frame leave out | Fixed: R1 and R2 at 4 minutes each, still 10 minutes; readiness.md matches |
| d001.md Tomorrow | FIRM | Promised three repair slots | Fixed: two repair slots and a weather slot |
| items.csv s01-R3 | SOFT | The item is now unused but still listed for day 1 | Left: retire with ids.py (it writes the shared data/ids-retired.csv) |
| sequence.py note | SOFT | Rule-2 note "unit 1: sk-weather-watch (last used grade 1)" | Left: the frame's choice (frame.md:15, :92) governs |

## science-grade-3 day 2 (courses/science-grade-3/u01-1/d002.md; the row is unchanged, the file changed in the ripple)
| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| d002.md:17, :29, :33, slot 3 | FIRM | Sorted weather readiness papers that no longer exist | Fixed: two piles; slot 3 weather is whole class; still 30 minutes, day 45 minutes |

## science-grade-3 day 50 (courses/science-grade-3/u03-3/d050.md)
| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| d050.md:37-43 | FIRM | The flamingo case named by the row and frame was not taught | Fixed: 2-minute told case (zoo page retold, source G13) inside the 16 minutes; four card cases at 3.5 minutes each |
| d050.md:11 title | SOFT | Title is still "Four cases" (four card cases plus one told case) | Left: matches the cards; s03.md:121 already reads "the four short cases and the flamingo diet case" |

## science-grade-3 day 52 (courses/science-grade-3/u03-3/d052.md)
| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| items.csv s03-X52, s03-X52b; cards-exits-47-52.md:35 | FIRM | Cuttings are not offspring | Fixed: seedlings grown from parent M's seeds; the stem was split to keep sentences at 15 words or fewer |
| d052.md | | MATCH: the day renders the items; minutes, keys and safety are unchanged | |

## Files changed
- data/plans/science-grade-1/days.csv
- data/plans/science-grade-1/day-marks.csv
- courses/science-grade-1/u05-2/d046.md
- courses/science-grade-1/u07-1/d060.md
- docs/courses/science-grade-1/u05-2.md
- docs/courses/science-grade-1/u07-1.md
- data/plans/science-grade-2/days.csv
- data/plans/science-grade-2/items.csv
- data/plans/science-grade-2/day-marks.csv
- courses/science-grade-2/u04-2/cards-exits-43-44.md
- docs/courses/science-grade-2/u04-2.md
- data/plans/science-grade-3/days.csv
- data/plans/science-grade-3/items.csv
- data/plans/science-grade-3/wrongs.csv
- data/plans/science-grade-3/handbacks.csv
- data/plans/science-grade-3/ledger.csv
- data/plans/science-grade-3/day-marks.csv
- docs/courses/science-grade-3/s01.md
- docs/courses/science-grade-3/s03.md
- docs/courses/science-grade-3/u01-1.md
- docs/courses/science-grade-3/u03-3.md
- courses/science-grade-3/u01-1/d001.md
- courses/science-grade-3/u01-1/d002.md
- courses/science-grade-3/u01-1/readiness.md
- courses/science-grade-3/u03-3/d050.md
- courses/science-grade-3/u03-3/cards-exits-47-52.md

<!-- read-hashes {"day:science-grade-3:1": {"courses/science-grade-3/u01-1/d001.md": "fa91142a0151144b"}, "day:science-grade-3:2": {"courses/science-grade-3/u01-1/d002.md": "7f0463e705a3b83e"}, "day:science-grade-3:50": {"courses/science-grade-3/u03-3/d050.md": "366c99e463c4a8a4"}} -->
