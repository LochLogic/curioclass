STATUS: PASS
Line: prog english-language-arts 11
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 30 grade 11 rows in full, with the grade 10 prerequisites and the grade 12 rows that receive them; the grades 11-12 Common Core ELA list; the math and social studies rows named in cross_subject; `progression.py check ela` (0 failures); the latest Codex read v42 and the row fixes merged since (PR 402).

Verdict: Every grade 11 row has one unit owner, a grade 10 prerequisite and a reciprocal grade 12 handoff; the grade starts all 41 band standards. The row-level FIRM items in v42 are fixed on main: the Occom text is now page 13 of the 1772 sermon, the math lean retrieves the reference group on a practice frequency table rather than calling the census exhibit a two-way table, the Chopin note no longer judges the marriage before reading, "The Custom-House" is named as the introductory sketch before chapter I, the informative row no longer presents implications as a grade 11 advance, the contemporary letter is gone from the sources row, and the grade 12 argument row now says grade 11 developed and weighed a counterclaim.

Earlier findings: v42 listed 11 FIRM. Seven were row text and are fixed. Four are course items, below, along with the recorded Douglass reading, where the row and the unit differ.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |

For the lower layers:
- docs/courses/english-language-arts-grade-11/frame.md:122, s01.md | "was Madeline alive?" is settled by the story; ask an open question the text leaves open.
- docs/courses/english-language-arts-grade-11/frame.md:49, s06.md:15 | grade 10 hands on one theme across a whole work (e10-rl-theme), not two in tension.
- docs/courses/english-language-arts-grade-11/frame.md:129 | Sui Sin Far's 1909 essay is retrospective and does not describe a New York ward; frame the pairing as the row now does.
- docs/courses/english-language-arts-grade-11/s05.md:156, :171, frame.md:126 | the row says Douglass is heard in a recorded public-domain reading; the unit uses a teacher reading and no recordings. Owner call on which; the row stands until then.
- docs/courses/english-language-arts-grade-11/scope-and-sequence.md:77, :135, s08.md:88, :148-149 | the scope keeps all Riis and Sui Sin Far reading in class; unit 8 assigns 1,200 words after day 131.
- docs/courses/english-language-arts-grade-11/s03.md:205, scope-and-sequence.md:216 | match the Occom references to the row's sermon page.

Counts: FIRM 0. SOFT 0. Lower-layer items 6.

<!-- read-hashes {"prog:english-language-arts:11": {"data/progressions/ela.csv#11": "ad636c76c74f261c"}} -->
