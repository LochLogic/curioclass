STATUS: FAIL
Line: prog social-studies 3
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 27 grade 3 rows in full, with the grade 1 and 2 rows they build on and the grade 4 and 5 rows that receive them; the C3 3-5 indicators and the Massachusetts grade 3 content codes; `progression.py check social-studies` (0 failures); the latest Codex read v47 and the fixes merged since (PR 403).

Verdict: All 27 grade 3 skills have one home unit and every Massachusetts code has an owner or a documented exclusion. PR 403 fixed the early-colonies, claim-evidence, sea-trade and biography rows. Two rows still state something false, and a teacher working from the rows alone would teach it: ss3-founding-ideas says enslaved people "had no rights the law protected", which the course's own Elizabeth Freeman case (1781) contradicts, and ss3-goods-services gives flour as a bakery's natural resource, which the unit itself warns against. Both fixes change meaning and wait for the owner's OK. Several other rows leave out part of an indicator they own; those are SOFT.

Earlier findings: v47 listed 21 FIRM. Four were fixed by PR 403. Two are the FIRM row faults above. Nine are row omissions or loose wording and go SOFT. Six are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:69 | ss3-founding-ideas | FIRM | content | "enslaved people had no rights the law protected"; Elizabeth Freeman won her freedom in a Massachusetts court in 1781, and unit 6 uses her case on day 130 | "the law protected almost none of the rights of enslaved people, though a few, like Elizabeth Freeman in Massachusetts in 1781, won freedom in court" | s06.md:84, :163 already teach it |
| data/progressions/social-studies.csv:70 | ss3-goods-services | FIRM | content | "a bakery's flour, bakers and ovens" names flour, a processed good, as the natural resource | "the wheat grown for a bakery's flour, its bakers and its ovens" | s03.md:194, :262 already use wheat |
| data/progressions/social-studies.csv:69 | ss3-founding-ideas | SOFT | standards | D2.Civ.8.3-5 includes civic virtues; the row stops at what documents and symbols stand for | add: "From a short public record, name a civic virtue a person practised and tell it apart from the principle they invoked." | s06.md:17, :57 |
| data/progressions/social-studies.csv:61 | ss3-globe-grid | SOFT | precision | "the two zero lines that split Earth into hemispheres"; the prime meridian splits east from west only with the 180° line | "the equator, which splits north from south, and the prime meridian, which with the 180° line splits east from west" | s01.md |
| data/progressions/social-studies.csv:60 | ss3-map-skills | SOFT | ladder | the grade 3 product is the grade 2 familiar four-part map; D2.Geo.1.3-5 adds unfamiliar places | add: "Map an unfamiliar place from a description or photographs (a park the class has not visited)." | s01.md:21, :75 already do |
| data/progressions/social-studies.csv:62 | ss3-home-region | SOFT | standards | the owner of D2.Geo.2.3-5 uses political and physical maps only; the indicator adds satellite images and photographs, and the region's capes and bays are left out | add: "Find the same feature on a map, a satellite image and a photograph; include the region's capes and bays." | s01.md:69, :77, :79 |
| data/progressions/social-studies.csv:63 | ss3-land-changes | SOFT | standards | D2.Geo.4.3-5 covers how culture shapes adapting to the environment as well as changing it; every example modifies the land | add one adaptation example: "a community's established way of working with floods or seasons" | s01.md:80 |
| data/progressions/social-studies.csv:64 | ss3-levels-of-government | SOFT | standards, handoff | D2.Civ.1.3-5 asks for comparison across times and places, not in the row; the "dormant" handoff ignores grade 2's use of ss1-elected-leaders in ss2-countries | add: "Compare one official's job today with the same job in an earlier time or another place"; handoff kind: "maintained in grade 2 through ss2-countries" | s02.md:84; ss3-rules-rights and ss3-taking-part handoffs alike |
| data/progressions/social-studies.csv:82 | ss3-community-history | SOFT | standards | the only owner of D4.3.3-5 has print and speech but no digital communication | add: "share the summary in print, speech or a digital form (a class slide or recording made on a school device)" | s07.md:59, :96 |
| data/progressions/social-studies.csv:86 | ss3-informed-action | SOFT | standards | "a regional or world problem" lets one scale drop; D4.7.3-5 names local, regional and global | "...on a regional problem and a world problem (short given cases)" | s07.md day 153, P3 |
| data/progressions/social-studies.csv:73 | ss3-world-trade | SOFT | ladder | the depth line does not say what grade 3 adds to grade 2's imports, exports and reasons for trade | add: "Grade 2 traced goods and why buyers trade; grade 3 names trading partners and how they rely on each other." | grade 4 row's description of grade 3 |

For the lower layers:
- docs/courses/social-studies-grade-3/s05.md:80, :97 | the key says "all the European colonies"; the row is about the thirteen British mainland colonies, and Georgia barred slavery 1735 to 1751.
- docs/courses/social-studies-grade-3/s02.md:142, :259, :285 | day 30 needs the district's official record with an elected and an appointed board example, not one invented committee.
- docs/courses/social-studies-grade-3/scope-and-sequence.md:34 and day 24 form | the four readiness checks the scope names differ from the form.
- docs/courses/social-studies-grade-3/s01.md:68, :76, :95 | card W marks Nairobi in C2; Q3 and items.csv:64-67 ask for Maputo in D2.
- docs/courses/social-studies-grade-3/s02.md:21, :68, :86 | day 41 scores who proposed the First Amendment and why under D2.Civ.3; the row sends real provisions to grade 5.
- docs/courses/social-studies-grade-3/s03.md:114, :141, :263 | day 52's specialization between and within businesses is tagged D2.Eco.3; grade 4 owns specialization.

For the owner: approve the two FIRM row fixes as written (they keep skill ids, standards and units). With them, this slice passes.

Counts: FIRM 2. SOFT 9. Lower-layer items 6.

<!-- read-hashes {"prog:social-studies:3": {"data/progressions/social-studies.csv#3": "42227f455f041bb0"}} -->
