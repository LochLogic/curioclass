STATUS: PASS
Line: days physical-education-grades-k-to-2 126-135

All ten day files were read in full against the plan, the pieces, s12.md and the data rows. Each day adds to 30 minutes, matches its plan part by part, and carries the supplies and safety text of days.csv word for word. The work inside each part fits at the plan's rates on the standard path, often with no spare seconds. The changed lines on days 129, 131, 132 and 133 were read again in the live files and agree with the plan. No hard fault stands.

| file:line | FIRM or SOFT | Kind | What is wrong | The exact fix |
|---|---|---|---|---|
| d126.md:60 to 64 | SOFT | Copying | Everyone points at once, so a child can copy a neighbor. | "Turn away from your partner before you point." |
| d126.md:52 | SOFT | Minutes | The plan now scans "during those 45 seconds". The page still lists the scan after them, and 180 plus 45 plus 18 is 243 of 240. | "Scan each five during those 45 seconds." |
| d127.md:44 | SOFT | Minutes | One minute holds two cards, two sketches, a kick model and a tap model. | Move the across-versus-down sketch to Before class as a drawn card. |
| d129.md:46 to 50 | SOFT | Minutes | Fifteen seconds holds the move, two spoken lines and a ten-second check. | "Say both lines as the runners finish." |
| d131.md:41 to 45 | SOFT | Minutes | Ten seconds, 45 to draw, two spoken lines and the fold pass 60 slightly. | "Allow about 40 seconds for private marks." Change plan line 223 and the item steps with it. |
| d133.md:55 to 57 | SOFT | Minutes | The 28-second turn is full and the cone-gap reveal is not costed. | "Your point is the reveal. Movers face away until called." |
| d134.md:52 to 58 | SOFT | Minutes | Fifteen signs at 3 seconds use all 45. | "Hold your sign until I nod." |
| d135.md:50 | SOFT | Minutes | Matching each slip picture to its cue has no time of its own. | Put it at the end of the three minutes of work alone. |

## Counts

| Day | FIRM | SOFT |
|---|---|---|
| 126 | 0 | 2 |
| 127 | 0 | 1 |
| 128 | 0 | 0 |
| 129 | 0 | 1 |
| 130 | 0 | 0 |
| 131 | 0 | 1 |
| 132 | 0 | 0 |
| 133 | 0 | 1 |
| 134 | 0 | 1 |
| 135 | 0 | 1 |
| All | 0 | 8 |

## Data fixes for the lead
None required. If the 131 drawing time changes, change items.csv s12-X131a and s12-X131b `steps` and u12-1.md with it.

## For the layer above
None.

## For the layers below
None.

## Checked and not checked
- Minutes: every part and visit recounted. The full table is in the section report.
- Agreement by script: day minutes equal plan minutes on all ten days; supplies and safety equal days.csv; every item id on a page exists for that day and none is missing.
- Taught and not copyable, by exit:

| Exit | Taught at | Looked at, gives the answer? |
|---|---|---|
| 126a, 126b | d126:42, 46 | Log picture, goal page, stems. No |
| 127a, 127b | d127:44, 48, 54 | Hidden cards, target, dot. No |
| 128 | d128:40, 44, 50 | Hidden pictures, stem. No |
| 129 | d129:38 | Hidden pulse picture, spoken lines. No |
| 130a, 130b | d130:41, 47, 49 | Covered calendar and slips, story. No |
| 131a, 131b | d126:46, d130:37 | Blank panels. No |
| 132 | d130:41, d131:31, d132:46 | Hidden aids, story. No |
| 133a, b, c and item 8 | d127:44, d128:40, d129:31, 42 | All cues withdrawn, "I will point to each start." No |
| 134 items 1 to 3 | d127:44, d128:40, d129:42 | Cards withdrawn. No |
| 134 items 4, 5 | d126:42, 50, d129:38 | Blank outline, dancer scene. No |
| 134 items 6, 7 | d130:41, d131:31, d132:46 | Blank slips, printed questions, goal page. No |
| 135a to i | d135:40, 42, 46, 48 | Slips closed until all answer. No |

- Not checked: a live timing trial, printed page layout, and rendered art beyond its SVG source and labels.

<!-- read-hashes {"day:physical-education-grades-k-to-2:126": {"courses/physical-education-grades-k-to-2/u12-1/d126.md": "5ccf5cf971f80155"}, "day:physical-education-grades-k-to-2:127": {"courses/physical-education-grades-k-to-2/u12-1/d127.md": "2abc03af4d0ae24d"}, "day:physical-education-grades-k-to-2:128": {"courses/physical-education-grades-k-to-2/u12-1/d128.md": "bffb2487e2751d0d"}, "day:physical-education-grades-k-to-2:129": {"courses/physical-education-grades-k-to-2/u12-1/d129.md": "84336dfee9ec04de"}, "day:physical-education-grades-k-to-2:130": {"courses/physical-education-grades-k-to-2/u12-1/d130.md": "9a74a42d643a847b"}, "day:physical-education-grades-k-to-2:131": {"courses/physical-education-grades-k-to-2/u12-1/d131.md": "3289a18e562ceac6"}, "day:physical-education-grades-k-to-2:132": {"courses/physical-education-grades-k-to-2/u12-1/d132.md": "c97e384b88ff2b36"}, "day:physical-education-grades-k-to-2:133": {"courses/physical-education-grades-k-to-2/u12-1/d133.md": "67f179f3dacf38f1"}, "day:physical-education-grades-k-to-2:134": {"courses/physical-education-grades-k-to-2/u12-1/d134.md": "750ac7cb4a589033"}, "day:physical-education-grades-k-to-2:135": {"courses/physical-education-grades-k-to-2/u12-1/d135.md": "b37df37e2bac8e98"}} -->
