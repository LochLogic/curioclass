STATUS: PASS
Line: prog social-studies 5
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 21 grade 5 rows in full, with the grade 3 and 4 rows they build on and the grade 8 rows that receive the U.S. history thread; the C3 3-5 indicators and the Massachusetts grade 5 codes; `progression.py check social-studies` (0 failures); the latest Codex read v49 and the fixes merged since (PR 408).

Verdict: All 21 grade 5 skills have a home and all Massachusetts grade 5 codes have an owner. Every content and standard-match fault v49 found in the rows is fixed on main: the million-person estimate is forced movement, some by sale; Sacagawea's origin accounts are attributed; mill injuries and downstream pollution are told apart and pay is not assumed to rise; the Articles dates read 1777 and March 1781; the two causes of the Revolution are traced separately and local self-government is linked to resistance; the 13th Amendment's exception and the 15th's wording are exact; the Bill of Rights route gives the two-thirds and three-fourths thresholds; and the research, informed-action and abolition rows carry the parts of D1.1, D1.4, D4.7 and D2.His.6 that were missing. The rows are sound.

Earlier findings: v49 listed 15 FIRM. Fourteen were row text and are fixed. One is a course item.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |

For the lower layers:
- docs/courses/social-studies-grade-5/s07.md:256 | the unit still calls the million-person movement a count of people sold; s07.md:237 and the row say forcibly moved.
- docs/courses/social-studies-grade-5/scope-and-sequence.md:14, s01.md:52 | the 151-day route swaps founder research for a reading but still asks for a research finding (MA.5.T1.2). Owner call on keeping the research in the short route.

Counts: FIRM 0. SOFT 0. Lower-layer items 2.

<!-- read-hashes {"prog:social-studies:5": {"data/progressions/social-studies.csv#5": "2543244ede6260c6"}} -->
