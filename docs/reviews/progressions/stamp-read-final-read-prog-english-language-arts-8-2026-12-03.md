STATUS: PASS
Line: prog english-language-arts 8
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 29 grade 8 rows in full, with the grade 7 rows they grow from and the grade 9 rows that receive them; the grade 8 Common Core ELA list; `progression.py check ela` (0 failures); the latest Codex read v105.

Verdict: Every grade 8 standard has an owner and each row has one unit. The rows sit at grade 8 depth and hand on to grade 9. Three rows need tightening, none a hard fault: the staging row has no safety note (unit 4 already has the controls), the L.8.6 sentence names the words without a student action, and the informative row makes headings and graphics required where W.8.2a says "when useful". The grade 9 handoff line describes grade 8 as asking for a single piece of evidence; that is the grade 9 row's text and goes to the grade 9 read.

Earlier findings: v105 listed 7 FIRM. Three are row wording and are SOFT below. The discussion-frequency item is a course mismatch with an owner call; the handoff item belongs to e9-rl-evidence; the 150-meeting route and the day 28 packet are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/ela.csv:243 | e8-production-fidelity | SOFT | safety | the class stages two versions, with gesture and placement around furniture and a seizure in the source story, but the row's only teacher note is about recording rights | add: "Teacher note: clear the floor and furniture paths before staging; a seizure is described or suggested, never acted out with falls; a student may direct or narrate instead of acting." | s04.md:319, :333 already do this |
| data/progressions/ela.csv:248 | e8-word-choice-info | SOFT | standards | L.8.6 names the unit's words but no student action | "L.8.6 sits here: students gather and use accurately the unit's general academic and domain words, and look up a word that matters to understanding." | unit 2 checks |
| data/progressions/ela.csv:255 | e8-informative-writing | SOFT | standards | "with headings and graphics" makes both required; W.8.2a uses formatting, graphics and multimedia when useful | "...into broader categories, using headings, graphics or multimedia when they help the reader (W.8.2a)" | none; s01.md:99 and frame.md:146 already say so |

For the lower layers:
- docs/courses/english-language-arts-grade-8/scope-and-sequence.md:15, s02.md:344, s03.md:410, s04.md:360 | the row promises a student-led formal discussion every two weeks; days 40 to 60 and several unit slots are teacher-led. Owner call: keep the row and add a student-led meeting in each affected fortnight, or change the row.
- docs/courses/english-language-arts-grade-8/scope-and-sequence.md:254, s04.md:229, :242 | the 150-meeting route drops day 107, which carries the sustained-claim model that days 120 and 125 return to.
- docs/courses/english-language-arts-grade-8/s01.md:191, :199 | day 28 packet numbers seven paragraphs 1 to 6; the key cites paragraph 7.
- Upward to grade 9: e9-rl-evidence says grade 8 asked for "the single piece"; grade 8 weighs the strength of evidence and unit 5 asks for two strong details. Read in the grade 9 slice.

Counts: FIRM 0. SOFT 3. Lower-layer items 4.

<!-- read-hashes {"prog:english-language-arts:8": {"data/progressions/ela.csv#8": "0b83c5b19db89757"}} -->
