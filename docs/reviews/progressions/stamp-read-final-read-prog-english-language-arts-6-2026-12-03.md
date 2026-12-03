STATUS: PASS
Line: prog english-language-arts 6
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 29 grade 6 rows in full, with the grade 5 rows they grow from, the grade 7 rows their limits name and e2-rhythm-and-meaning; the grade 6 Common Core ELA list; `progression.py check ela` (0 failures); the latest Codex read v107.

Verdict: Every grade 6 row has one unit owner, prerequisites and handoffs resolve both ways, and the rows sit at grade 6 depth. Three rows carry imprecise wording, none of which would make a teacher leave out or misteach a grade 6 standard: the narrative row says "a narrator and characters" where W.6.3a says "and/or", and two limits describe grade 7 loosely (sound devices, less common roots). The rest of v107 is course work.

Earlier findings: v107 listed 9 FIRM. Three are row wording and are SOFT below. Six are course items: the P4 scoring row that drops comparison, the day 145 gate key, a parent standing in for a discussion group, the day 10, 20 and 30 observation cohorts, one shared device for a full typing sitting, and the frame's "one line per point" handoff.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/ela.csv:199 | e6-narrative-writing | SOFT | standards | "introduce a narrator and characters"; W.6.3a reads "a narrator and/or characters", so a third-person scene that orients through its characters also meets it | "introduce a narrator and/or characters (W.6.3a)"; limit: "the narrator or characters are introduced; establishing a point of view on purpose is grade 7" | frame; s01.md:119 key |
| data/progressions/ela.csv:183 | e6-word-meaning-lit | SOFT | ladder | the limit puts rhyme and alliteration in grade 7, but grade 2 already teaches them (e2-rhythm-and-meaning); RL.7.4 adds analysing their impact | "Limit: tone is named and supported from words; analysing the impact of rhyme and repeated sounds on a stanza or section is grade 7 (RL.7.4)." | s05.md:32 already defers that analysis |
| data/progressions/ela.csv:208 | e6-word-strategies | SOFT | ladder | "less common roots ... are grade 7"; L.7.4b also asks for common, grade-appropriate roots; specialised references are the grade 7 change | "Limit: common grade-appropriate roots; specialised reference materials are grade 7 (L.7.4c)." | none |

For the lower layers:
- docs/courses/english-language-arts-grade-6/s03.md:85, :95, s04.md:29 | the P4 row must credit a well-organised comparison, which the project allows (s03.md:78) and the row lists.
- docs/courses/english-language-arts-grade-6/s06.md:280 | E145 key: ask what the two closed-gate low-water trials can answer, not the open-gate case.
- docs/courses/english-language-arts-grade-6/s01.md:151, :420 | at home, a parent switching roles is not a group discussion (DEFAULTS.md:7); give the home room a recorded or family-group route.
- docs/courses/english-language-arts-grade-6/s01.md:125, :315, days.csv:31 | P7 cohorts: one instruction for which 15 pupils are observed on days 10, 20 and 30.
- docs/courses/english-language-arts-grade-6/frame.md:67, scope-and-sequence.md:56, s03.md:209 | one shared device cannot give 30 pupils a 50-minute typing sitting on day 78; owner call on the access window.
- docs/courses/english-language-arts-grade-6/frame.md:116 | the grade 7 handoff should say "evidence chosen for each point", as the row allows more than one line.

Counts: FIRM 0. SOFT 3. Lower-layer items 6.

<!-- read-hashes {"prog:english-language-arts:6": {"data/progressions/ela.csv#6": "3d271c7d85fd62ef"}} -->
