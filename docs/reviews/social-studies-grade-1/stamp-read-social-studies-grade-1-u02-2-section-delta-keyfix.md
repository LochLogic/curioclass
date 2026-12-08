STATUS: PASS
RIPPLE: none

Small-change read of section 2.2 (own diff: day 18 packet item 3, exit cards 15 and 17, section plan E15b, E17a, E19b and day 18 item 3; parent diff: s02 item 3, "first assembly" renamed "bake sale"). The bake sale rename matches across the parent row, the packet and the plan's day 18 line. The dates and order (April 11, September 15, December 8) are unchanged. The new E15b spoken prompt matches card 15. E19b's third kind card (map) matches card b. One hard fault, now fixed: exit card 17 no longer says the recording is "about lessons" (it now reads "a recording of a person who went to Cedar School long ago"), but the plan's E17b answer still gave the reason "because it tells about lessons", a fact the card no longer states. That put the plan's key at odds with its own card. I changed the answer so it rests on what the card says. It now matches the items.csv answer for s02-X17b. The day page d017 already reads the new card wording aloud and prints no answer, so nothing below changes.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/u02-2.md:33 | FIRM | E17b answer "the recording, because it tells about lessons" rests on a fact the revised card 17 no longer gives (it is now only "a person who went to Cedar School long ago"). | Answer: "the recording, because a person who went to Cedar long ago could remember what lessons were like." (done) |
| docs/courses/social-studies-grade-1/u02-2.md:32 | SOFT | E17a's wrong is now "the recording circled (D)". D is the preference or mismatch error, which fits a source that does not match the question, but the J example it replaced was more specific. | None needed. |

For the layer above
- docs/courses/social-studies-grade-1/s02.md:72 (exit row 17) still describes "a former Cedar pupil's recorded account of lessons" and asks "how Cedar School was different long ago". The section's card is now less specific ("went to Cedar long ago") and asks about lessons. This is not a contradiction in scoring (the recording is still the answer for lessons), but the row should catch up with the card's wording.

Fixed and re-checked
- docs/courses/social-studies-grade-1/u02-2.md:33, E17b answer. Re-read against cards-exits-14-19.md lines 32 to 40, d017.md line 55 and items.csv s02-X17b. They now agree, and the surrounding E17a/E17b lines still read correctly. `unitplan.py check social-studies-grade-1`: PASS (every file). `printday.py check social-studies-grade-1`: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-1:2.2": {"courses/social-studies-grade-1/u02-2/cards-day18-packet.md": "7b871a1acaaadffc", "courses/social-studies-grade-1/u02-2/cards-day19-fresh-tries.md": "4a18c635bd181683", "courses/social-studies-grade-1/u02-2/cards-exits-14-19.md": "5fdb9bbb7d14c54b", "courses/social-studies-grade-1/u02-2/cards-kinds.md": "85df681ef2d40a70", "courses/social-studies-grade-1/u02-2/cards-questions-sources.md": "7cda511701bc2521", "courses/social-studies-grade-1/u02-2/cards-repairs.md": "f374dd7221cfc209", "courses/social-studies-grade-1/u02-2/opener.md": "bd28a3fdb19fd4c7", "courses/social-studies-grade-1/u02-2/sheet-source-claim.md": "4b5ad0ccb833ed57", "courses/social-studies-grade-1/u02-2/sheet-then-now-chart.md": "400f334ff6e861fa", "courses/social-studies-grade-1/u02-2/sheet-washing-pair.md": "f570bac3179e82bb", "courses/social-studies-grade-1/u02-2/summary-webster-bus.md": "b46488e12ff8e837", "docs/courses/social-studies-grade-1/u02-2.md": "1d70723d64859caa"}} -->
