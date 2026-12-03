STATUS: PASS
Line: prog english-language-arts 12
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 30 grade 12 rows in full, with the grade 11 rows they receive; the grades 11-12 Common Core ELA list; `progression.py check ela` (0 failures); the latest Codex read v43 and the row fixes merged since (PR 394).

Verdict: All 41 band parent standards have one grade 12 owner, the lettered parts are accounted for, and the prerequisites and grade 11 handoffs trace to earlier teaching. The row-level FIRM items in v43 are fixed on main: e12-info-structure treats Black's dissent and the reporter's syllabus as separate from the Tinker majority's structure, e12-reading-band no longer calls every end-of-unit text a cold read, the Hamlet version comparison is one scene, the structure row no longer calls Hamlet and Earnest the standard's own pair, and the unsourced Gatsby reading level is gone. v43 itself says no finding moves, adds or drops a skill or standard.

Earlier findings: v43 listed 14 FIRM. Five were row text and are fixed. Nine are course items, below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |

For the lower layers:
- docs/courses/english-language-arts-grade-12/s08.md:175, :265 | adult students approve their own outside listener and get the note directly.
- docs/courses/english-language-arts-grade-12/s08.md:101, :111, :121, :175 | the day 154 to 156 rubric should accept a talk to less familiar peers, and the home route must stay spoken, not a letter or written pieces.
- docs/courses/english-language-arts-grade-12/scope-and-sequence.md:313, :304, s01.md:283-285 | the 150-meeting route drops day 8 and its ten conferences.
- docs/courses/english-language-arts-grade-12/s01.md:278, s02.md:188 | the row offers Pride and Prejudice first; day 3 should let each learner choose.
- docs/courses/english-language-arts-grade-12/s04.md:54 | day 68 reuses studied texts; keep it apart from the independent checkpoints the row names.
- docs/courses/english-language-arts-grade-12/scope-and-sequence.md:139, s04.md:18, :132, ela-texts.csv:734 | Mena's story is offered as "on file" but is withheld; drop it from the choice set until confirmed.
- docs/courses/english-language-arts-grade-12/s01.md:16 | unit 1 adds eight text words a week on top of the scope's eight; the row sets eight shared words.
- docs/courses/english-language-arts-grade-12/frame.md:40, :106 | word-part instruction starts on day 3 in unit 1, not unit 2.
- docs/courses/english-language-arts-grade-12/frame.md:32 | W.11-12.9 comes through e11-argument and W.11-12.10 through e11-routine-writing.
- docs/courses/english-language-arts-grade-12/frame.md:12 | "no author repeats across grades 11 and 12" is false (Twain, Douglass, Emerson); drop or qualify the line.

Counts: FIRM 0. SOFT 0. Lower-layer items 10.

<!-- read-hashes {"prog:english-language-arts:12": {"data/progressions/ela.csv#12": "1a2375bdfabc4b53"}} -->
