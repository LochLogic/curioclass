STATUS: PASS
Line: unit media-arts-grades-6-to-8 08 (trusted final re-check of the fixed text)

The first reader's fixes (drift 0.05, small-change read) rewrote the two works' lines (Smith: England, released November 1910, produced by Charles Urban, early two-color process, public domain in the US and UK with the reasoning given, film record at silentera.com, open copy "to be named" with a description-and-printed-stills fallback; Edgerton: made at his MIT laboratory on January 10, 1957, rights held, described and linked to the MIT Museum object page HEE-NC-57001), dropped the BFI mention from the hook and the day 113 practice shape, named Muybridge's *The Horse in Motion* (1878) as the example unseen work with "never his later human studies", re-split the day 126 response minutes (3+5+22+7+3 = 40), and pointed the Sources line at the works' lines. Every changed fact checks out on the web, the timings fit 40 minutes, and nothing contradicts frame, scope or days.csv in a way that stops teaching. Verdict: PASS, no FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
| --- | --- | --- | --- |
| docs/courses/media-arts-grades-6-to-8/s08.md:15, 75 | SOFT | frame.md (unit 8 row) and days.csv day 113 note ask for "a film archive's open copy"; the plan honestly records none was found and falls back to a description and printed stills, but does not say where the printed stills come from | When an open copy is found, name it on line 15 and drop the fallback; until then add the stills' source (for example a film-history page with frame grabs) to the "Not seen / still to make" line |
| docs/courses/media-arts-grades-6-to-8/s08.md:117 | SOFT | the open copy of *The Birth of a Flower* is listed as still to name on line 115 but not in the "Not seen / still to make" list | add "an open copy of *The Birth of a Flower* (or its printed stills)" to line 117 |

Counts: 0 FIRM, 2 SOFT.
For the layer above: frame.md unit 8 row and days.csv day 113 note say "a film archive's open copy"; none was found on 17 December 2026 (BFI Player's free Smith titles do not include it). Consider allowing "or its description and printed stills" until one is named.
For the layers below: day 113 section/day plans must use the description-and-stills path until an open copy is named; the day 125 unseen work example (*The Horse in Motion*, 1878) must stay with the horse plates only.
Checked:
- Read s08.md in full, plan facts, frame.md unit 8 row and progression rows, scope-and-sequence unit 8 lines, days.csv days 113 to 126 (all columns); Day list matches days.csv.
- Web: *The Birth of a Flower* directed by F. Percy Smith, produced by Charles Urban (Kineto), UK release 11 November 1910, Kinemacolor two-color, time-lapse of flowers opening (silentera.com record); Smith 1880 to 1945 (UK life+70 expired 2015); no free BFI Player copy found (BFI Player free Smith films are other titles).
- Web: *Milk Drop Coronet*, Edgerton, January 10, 1957, MIT Museum object HEE-NC-57001 exists and matches; Edgerton 1903 to 1990; stroboscopic flash.
- Muybridge *The Horse in Motion* 1878, public domain; the "never his later human studies" guard is sound.
- Timing: day 126 3+5+22+7+3 = 40; day 124 5+25+5 = 35 and day 125 5+25+5 = 35, inside 40.
Fixed and re-checked: none. unitplan.py check: 0 failures (s08.md PASS).

<!-- read-hashes {"unit:media-arts-grades-6-to-8:8": {"docs/courses/media-arts-grades-6-to-8/s08.md": "27079ef46647d629"}} -->
