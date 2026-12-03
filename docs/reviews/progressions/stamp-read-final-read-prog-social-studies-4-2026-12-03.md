STATUS: PASS
Line: prog social-studies 4
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 17 grade 4 rows in full, with the grade 3 rows they grow from and the grade 5 rows that receive them; the C3 3-5 indicators and the Massachusetts grade 4 codes; `progression.py check social-studies` (0 failures); the latest Codex read v48 and the fixes merged since (PR 401).

Verdict: Every grade 4 Massachusetts code has one owner and every skill has one home unit. The content faults v48 found in the rows are fixed on main: only part of Colorado lay in Mexico, Beringia can be part of either southward route, the statehood timeline labels ratification and admission apart, and the exploration, westward, regional-cultures, trade and state-map rows now carry the parts of their indicators that were missing. Four rows still leave out a named part of an indicator they own; those are SOFT.

Earlier findings: v48 listed 14 FIRM. Ten were row text and are fixed. Four are row omissions and are SOFT below. The proposal-delivery and audience-and-purpose items are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:100 | ss4-regions-resources | SOFT | standards | D2.Geo.8.3-5 asks how people's movement as well as settlement relates to resources; the row traces towns, industry and trade only | add: "Explain one documented move of people toward a resource (mill workers to a river town)." | s06.md:94, :161 credit goods shipments for the movement point |
| data/progressions/social-studies.csv:97 | ss4-states-and-statehood | SOFT | standards | MA.4.T4b.1 includes locating Washington, D.C., on the political map; no row assigns it | add: "Locate Washington, D.C., on the political map." | s06.md:62, :84 already assess it |
| data/progressions/social-studies.csv:87 | ss4-map-scale | SOFT | standards | D2.Geo.3.3-5 asks for the locations of cultural and environmental features at different scales; the row locates physical features only | add: "On maps at three scales, describe where one cultural feature and one environmental feature sit." | unit 1 |
| data/progressions/social-studies.csv:90 | ss4-first-peoples-evidence | SOFT | standards | MA.4.T2.3 includes how archaeologists work together to build explanations; the row does not ask it | add: "Show how specialists combine dig, artifact and climate findings into one explanation." | unit 3 already teaches it |

For the lower layers:
- docs/courses/social-studies-grade-4/frame.md:125, day 87 | keep the row's partial-Colorado wording.
- docs/courses/social-studies-grade-4/s07.md:305, days.csv:158 | day 157 makes sending the proposal a goal while the note makes delivery optional; keep the classroom-only route.
- docs/courses/social-studies-grade-4/frame.md:64, :108, s01.md:17 | audience and purpose were taught in grade 3; grade 4 retrieves them, as the row now says.
- docs/courses/social-studies-grade-4/s06.md (key) | the unit says the local standards file omits exploration; MA.4.T4d.5 includes it, and the row now does.

Counts: FIRM 0. SOFT 4. Lower-layer items 4.

<!-- read-hashes {"prog:social-studies:4": {"data/progressions/social-studies.csv#4": "7751b636b52a9466"}} -->
