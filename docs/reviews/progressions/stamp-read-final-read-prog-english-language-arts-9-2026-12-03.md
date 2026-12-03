STATUS: PASS
Line: prog english-language-arts 9
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 24 grade 9 rows in full, with the grade 8 rows they retrieve and the grade 10 rows that receive them; the grades 9-10 Common Core ELA list; science.csv for the cross-subject links; `progression.py check ela` (0 failures); the latest Codex read v40 and the row fixes merged since (PR 395).

Verdict: All 24 grade 9 rows have a home and a grade 10 recipient, and the grades 9-10 band is covered across the two years. The row-level FIRM items in v40 are fixed on main: the theme handoff now gives grade 10 one theme across a whole work, the argument row's grade 9 and 10 split matches, the cross-subject link now names HS-LS4-1 and common ancestry, the mediums row names Keller's memoir and the Deliverance stills, RI.9-10.4 now retrieves grade 8 and adds the effect of paired choices, story lengths match the texts, and the Icarus painting is "attributed to" Bruegel. Two wording items remain, both SOFT.

Earlier findings: v40 listed 15 FIRM. Nine were row text and are fixed (above) or SOFT (below). Six are course items: the day 129 panel load, the home fallback for the research talk, parent approval for adult students, the false Sredni Vashtar notice, the 35-minute route's reading load, and daily exits answered from invented sources.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/ela.csv:284 | e9-w-short-research | SOFT | standards | "each with a student-formulated question narrowed or broadened as sources come in" requires a change; W.9-10.7 says "when appropriate" | "...each with a student-formulated question, narrowed or broadened when the sources call for it" | s04.md:70, :100; s07.md:71 (P1, P128g) |
| data/progressions/ela.csv:266 | e9-rl-evidence | SOFT | handoff | "Grade 8 asked for the single piece that most strongly supports a reading"; grade 8 weighs the strongest evidence and its unit 5 asks for two strong details | "Grade 8 chose the evidence that most strongly supports a reading" | none |

For the lower layers:
- docs/courses/english-language-arts-grade-9/s07.md:113 | day 129: six panels of five in 15 minutes leaves the teacher unable to hear the talks; the scope needs more time or fewer panels at once.
- docs/courses/english-language-arts-grade-9/s07.md:113, s04.md:122 | the home fallback must still be a spoken, ordered presentation with a visual (SL.9-10.4, .5), heard live or recorded.
- docs/courses/english-language-arts-grade-9/s04.md:122, s07.md:113 | add an exception so a student 18 or older approves their own outside listener.
- data/plans/english-language-arts-grade-9/days.csv:22, scope-and-sequence.md | day 21 notice: the child in Sredni Vashtar survives (s01.md:89).
- docs/courses/english-language-arts-grade-9/scope-and-sequence.md:177, :165 | the 35-minute route assigns about 43,600 words on days 23 to 32, more than its minutes allow.
- docs/courses/english-language-arts-grade-9/s07.md:128-133, s06.md:129, :148 | days 122 to 127 and day 102 exits answer from invented source cards and studies; the daily analysis routine needs a real text.
- docs/courses/english-language-arts-grade-9/s01.md:24, :29, :132-134 | the row has Jacobs's words met before, during and after reading; day 9 first teaches `compensation` after the story is read.

Counts: FIRM 0. SOFT 2. Lower-layer items 7.

<!-- read-hashes {"prog:english-language-arts:9": {"data/progressions/ela.csv#9": "8d6dd6a4909d6d9a"}} -->
