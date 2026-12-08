STATUS: PASS
Line: section social-studies-grade-4 5.2 (trusted final read)

I read the section plan docs/courses/social-studies-grade-4/u05-2.md in full, along with every piece in courses/social-studies-grade-4/u05-2/ except the day files: branches, cards-084 to 086, exit-084 to 086 with their stimulus and sources pages, opener, practice-084 to 086 and teacher-key. I also looked at the exit image exit84-rail.svg. I judged them against s05.md, the days.csv rows for days 84 to 86, and the items.csv and wrongs.csv rows for s05-X84 to X86 and P84 to P86. The plan agrees with the unit plan on days, kinds, codes, exits, owned items (Q1 railways, Q3, Q8), errors C, L, D, H, O and R, the 86 warm-up trail recall, and the teaching rules (no Whitman or Haun before Q3, Spalding and Taylor as different trail evidence). Minutes come to 40 on every day. As found, the read was a FAIL with 2 FIRM, and both are fixed: the plan's E85 second-part wrong answer carried a gender-stereotype letter (D) that the data does not give, and the opener gave a day 102 marking time that contradicts days.csv.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u05-2.md:27 | FIRM | plan contradicts data; wrong diagnosis | E85 part 2 wrong answer "The wagons never needed supplies." is labeled (D), gender determines motive. wrongs.csv for s05-X85-2 gives error x (misreads the printed detail). The D label is wrong content and would route the child to the wrong repair. | Now reads "(x, misreads the caption; no register letter)." (fixed) |
| courses/social-studies-grade-4/u05-2/opener.md:39 | FIRM | contradicts days.csv and s05 | "Day 102 marking takes about sixty minutes for thirty". days.csv says 120 for thirty. | Now reads "about four minutes a child, 120 minutes for thirty, untested." (fixed) |
| docs/courses/social-studies-grade-4/u05-2.md:37 | SOFT | stale note | Asks to align "s05's contradictory reserved-packet paragraph", but s05's packet C already uses the Hauns. | Delete the clause. |
| docs/courses/social-studies-grade-4/u05-2.md:66; cards-084.md:10 | SOFT | plan and piece wording | The plan says judge a "months-to-days statement". The card gives a made-up nine-day versus three-day trip. | Make one match the other: either "days" in the plan or a months figure on the card. |
| courses/social-studies-grade-4/u05-2/exit-085.md:11-13 | SOFT | exit passable by copying | The captions print both purposes and the load detail almost word for word as the answers. This is a retrieval-style exit by design, so it is a weaker exit. | None required; the unit plan sets this design. |
| courses/social-studies-grade-4/u05-2/cards-086.md:10 | SOFT | practice given away | The card prints "request for clothing, then exchange", which is the P86-1 answer. It is ungraded practice. | Print the two actions unordered. |
| courses/social-studies-grade-4/u05-2/opener.md:43-45 | SOFT | print list | The print list omits exit-084-stimulus.md, the separate railway source card. | Add it to the day 84 line. |
| courses/social-studies-grade-4/u05-2/cards-085.md | SOFT | practice stimulus | P85-3's key names an "ox-team evidence strip" that no piece prints. The card lists only the task names. | Add a one-line ox-team strip to cards-085. |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: none (the plan line only; no piece stem or key changed).
For the layer above: none
For the layers below: day files for 84 to 86 should show the s05-X85-2 wrong as error x, not D, wherever they copy the plan line (not opened).

Checked:
- Header, days 84 to 86, kinds, codes and owned items against s05 and days.csv.
- E84 to E86 stems, answers and wrongs against items.csv and wrongs.csv, and the built key block.
- E84 diagram: grain arrow east to the market, passengers west to the town, matching the key.
- E86 card: the Oregon Trail promise and farmland reason, matching s05.
- Facts: Spalding was a missionary who learned Nez Perce; Taylor reported on the gold rush; transcontinental railway; Chinese and Irish builders named without companies.
- Minutes: each day 40; 15 pairs x 90 s.
- Error repair routes into 85, 86 and 87.
- Sensitivity: faith attributed, not devotional; no journey simulation; named living nations.

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u05-2.md field 3: the E85 part 2 wrong answer is now labeled x, as wrongs.csv has it.
2. opener.md: the day 102 marking time now matches days.csv.

Checks: unitplan.py PASS for u05-2.md. plan.py shows no FAIL line naming days 84 to 86 or u05-2. printday.py and keypages.py checks are clean. gate.py: 0 failing findings against baseline, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:5.2": {"courses/social-studies-grade-4/u05-2/branches.md": "694da6a9126d2b00", "courses/social-studies-grade-4/u05-2/cards-084.md": "b557bbeba0954cfa", "courses/social-studies-grade-4/u05-2/cards-085.md": "689a460b436ea8f3", "courses/social-studies-grade-4/u05-2/cards-086.md": "cdcb8957372e4244", "courses/social-studies-grade-4/u05-2/exit-084-sources.md": "94dfcc91ec9c6d3e", "courses/social-studies-grade-4/u05-2/exit-084-stimulus.md": "7d92c6e9a5bb129c", "courses/social-studies-grade-4/u05-2/exit-084.md": "e39f35e7ecbc124c", "courses/social-studies-grade-4/u05-2/exit-085-sources.md": "963da600bc92f815", "courses/social-studies-grade-4/u05-2/exit-085.md": "b8ac190d54c45429", "courses/social-studies-grade-4/u05-2/exit-086-sources.md": "63c12e05ed2d6fa1", "courses/social-studies-grade-4/u05-2/exit-086.md": "0f13c244f3d614fd", "courses/social-studies-grade-4/u05-2/opener.md": "7cf463c135fb27d8", "courses/social-studies-grade-4/u05-2/practice-084.md": "5929a02997e639b9", "courses/social-studies-grade-4/u05-2/practice-085.md": "78f32f2ccb67e45f", "courses/social-studies-grade-4/u05-2/practice-086.md": "4abcb7b17fc42e4b", "courses/social-studies-grade-4/u05-2/teacher-key.md": "0af20cf0ce2d6826", "docs/courses/social-studies-grade-4/u05-2.md": "504ca9e8ce51e06e"}} -->
