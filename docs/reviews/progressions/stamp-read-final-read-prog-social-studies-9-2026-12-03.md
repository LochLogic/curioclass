STATUS: PASS
Line: prog social-studies 9
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 37 grade 9 (World History I) rows in full, with the grade 6 to 8 rows they build on and the grade 10 rows that receive them; the C3 9-12 indicators and the Massachusetts World History I codes; `progression.py check social-studies` (0 failures); the latest Codex read v53 and the fixes merged since (PR 407).

Verdict: All 37 rows have one home unit, and every World History I standard and its lettered parts has a home. The content, sensitive-ground and standards faults v53 found in the rows are fixed on main: Atlantic slavery is compared on scale and on laws tying African ancestry to hereditary status, with an earlier system where status also passed by birth; the Iberian row separates the 1492 expulsion, forced conversion of Muslims and the Morisco expulsion; the sack of Constantinople sits beside the plague for D2.Geo.12; civic virtue is in the philosophies row; the cotton row drops the price claim and evaluates Valencia's land and water rules; the constitution row compares against the Articles and names New Jersey's exception; the geospatial display uses an offline, no-account tool; the historical-argument row asks for a refined claim and counterclaim and a sequenced explanation; and the handoff kinds name the rows that kept skills in use. One bookkeeping item remains, SOFT.

Earlier findings: v53 listed 20 FIRM. Fifteen were row text and are fixed; the double listing of MA.WHI.T5.3 is SOFT below. Five are course items, below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:239 | wh1-atlantic-slave-trade | SOFT | bookkeeping | MA.WHI.T5.3 is in the standard column of both wh1-colonial-americas and this row; the notes say this row carries only the slave-trade part, and frame.md:9 has one owner per code | owner call on how a partial standard is recorded in social studies (other subjects use a ~ prefix): "~MA.WHI.T5.3" on this row | frame.md:128 prints the code twice |

For the lower layers:
- courses/world-history-i/u03-4/sources-45.md:11, :19, :21, :47, words.csv:3 | the student packet repeats a 1929 translator's racial slurs and requires keeping them; s03.md:230 bars slurs. Teacher background or a marked omission.
- docs/courses/world-history-i/s08.md:88, :197, :211, day 111 | an expulsion decree is not Morisco testimony; find a Morisco account or say the gap plainly.
- docs/courses/world-history-i/s02.md:99, :228, :250, frame.md:122 | the row describes Vodun from its communities' published material; unit 2 has none and still offers Vodun as evidence.
- docs/courses/world-history-i/s03.md:30, :90, :251, frame.md:12, :123 | the row offers Axum or the Swahili city-states; the unit scores Swahili only and day 42 still offers both. Owner call on narrowing.
- docs/courses/world-history-i/s03.md and source register | griot tradition is teacher background only; the row asks students to compare it with Arabic accounts.
- docs/courses/world-history-i/frame.md:16, scope-and-sequence.md:36, s01.md:246, :248 | the frame promises every day without a device; the row asks for one display with an offline mapping tool. Owner call on access.
- docs/courses/world-history-i/frame.md:17, s01.md:290, s09.md:94 | WHST.9-10.7 and .8 are reported met by tasks that cover part of each.
- docs/courses/world-history-i/s10.md:43, :57, frame.md:32 | unit 10 says the grade 8 court research skill is not used, while the row assumes it.
- docs/courses/world-history-i/scope-and-sequence.md:70, s04.md:38, :42-43 | the scope calls the research skill idle through grades 7 and 8; the row records it maintained.
- docs/courses/world-history-i/frame.md:24 and row notes "opens its unit" | the first-day check promise does not match where returning content actually opens.

Counts: FIRM 0. SOFT 1. Lower-layer items 10.

<!-- read-hashes {"prog:social-studies:9": {"data/progressions/social-studies.csv#9": "174a4c0b9c8f27fd"}} -->
