STATUS: PASS
Line: prog social-studies 7
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 29 grade 7 rows in full, with the grade 6 rows they build on and the grade 8 rows that receive them; the C3 6-8 indicators, the Massachusetts grade 7 codes and the math rows named for percent; `progression.py check social-studies` (0 failures); the latest Codex read v51 and the fixes merged since (PR 421).

Verdict: All 29 grade 7 rows have one teaching unit and every Massachusetts grade 7 code has an owner. The content and standards faults v51 found in the rows are fixed on main: the Indus span separates the mature urban phase, Ajanta is studied with its Vakataka patron, the 33 CE case is a credit and land-price case, debt bondage is set apart in its Republican setting, Aboriginal and Torres Strait Islander cultures are distinct and named, the Silk Road row drops the grade 6 percent claim and treats competition for guides and buyers, the Republic's emergence from kingship and the Athens-Sparta cross-era comparison are in, the four regional geography rows add map findings to a text, the action stays in class, and the fall of Rome asks for two causes and two effects. Two small items remain, both SOFT.

Earlier findings: v51 listed 17 FIRM. Fifteen were row text and are fixed. Two are SOFT below. The Hindu and Jewish comparison and the grade 8 readiness check are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:174 | ss7-research-greek | SOFT | standards | D2.His.17.6-8 critiques secondary arguments in more than one medium; the row does not name media, and WHST.6-8.7's added question and search terms are not asked | add: "Compare two secondary arguments, at least one not in print (a museum label, a documentary segment); write one further question the research raises and list the search terms used." | s09.md:48, :54, :55, :75, :77; frame.md:68-72 |
| data/progressions/social-studies.csv:179 | ss7-rome-fall | SOFT | prerequisite | "Constantine, then a state religion" is called review of ss6-christianity-origins, but grade 6 teaches persecution and Constantine's support, not establishment as the state religion | "Christianity's growth in the late empire returns as review of ss6-christianity-origins (persecution, Constantine's support); its establishment as the state religion under Theodosius in 380 is new here" | frame.md:150, scope-and-sequence.md:126, days.csv:148 |

For the lower layers:
- docs/courses/social-studies-grade-7/s02.md:17, :83, :197, scope-and-sequence.md:21, :25 | the row sets one Hindu idea beside one Jewish idea from each tradition's texts; day 13 retrieves only the attribution method.
- docs/courses/social-studies-grade-7/frame.md:105 | grade 8 retrieves the move on day 1 and models it on day 12 (grade 8 scope lines 15-16), not a readiness check.
- docs/courses/social-studies-grade-7/s04.md:50, :76 | day 50 asks for a percentage increase before grade 7 math teaches percent change; the row now carries no percent claim.
- docs/courses/social-studies-grade-7/frame.md:40, s08.md:96, :160, days.csv:95 | the action is chosen and carried out in class, as the row now says.
- docs/courses/social-studies-grade-7/s06.md day 71 | use the row's plural, distinct cultures.
- docs/courses/social-studies-grade-7/frame.md:148, day 130 | separate debt bondage from later enslavement, as the row now does.

Counts: FIRM 0. SOFT 2. Lower-layer items 6.

<!-- read-hashes {"prog:social-studies:7": {"data/progressions/social-studies.csv#7": "f168e92c7028fbb9"}} -->
