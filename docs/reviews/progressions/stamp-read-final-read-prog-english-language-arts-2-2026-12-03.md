STATUS: PASS
Line: prog english-language-arts 2
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 30 grade 2 rows in full, with the grade 1 rows they build on and the grade 3 and 4 rows their boundaries name; the grade 2 Common Core ELA list; `progression.py check ela` (0 failures); the latest Codex read v33 and the row fixes merged since (PR 396).

Verdict: All grade 2 codes have an owner, each row has one home, and the grade 1 retrievals and grade 3 handoffs agree. The row-level FIRM items in v33 are fixed on main: the root-word handoff now matches e2-word-strategies (L.2.4c in grade 2), the informative boundary puts headings in grade 4, the text-structure boundary puts overall structure in grade 4, research hands grade 3 teacher-selected sources, the wh-questions boundary lets SL.2.2 answers be recounted without a print citation, and the vowel-team row now retrieves grade 1 ou and oo instead of calling them new. The phonics, fluency, comprehension, writing and language rows sit at grade 2 depth.

Earlier findings: v33 listed 14 FIRM. The six that sat in row text are fixed (above). The rest are course items, listed below for the lower layers: the lizard play's cultural label, three-syllable words in cycle 25 and the reader, `puddle` before consonant-le, affix decoding scored by explanation, the frame calling grade 1 spellings and compounds new, day 83's prerequisite claim, the RL.2.9 version pairs, and where the recorded story sits.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/ela.csv | e2-two-syllable-words | SOFT | boundary | the row names -cal as a late base-text ending, but most -cal words (medical, logical, comical) have three syllables, which its own boundary sends to grade 3 | "The base text adds -cle and the two-syllable -cal word (local), with -ous and -us as late endings" | s04.md:217 cycle 25 word list |
| data/progressions/ela.csv | e2-tell-and-record | SOFT | wording | the row still says "module 4" for the live reading while naming "unit 3" for the recording; one naming scheme | use "unit" throughout | none |

For the lower layers:
- docs/courses/english-language-arts-grade-2/scope-and-sequence.md:29, s04.md:356 | day 124: the lizard play is invented (texts/g2-u4-04.md:15); do not call it Mexican, or pick a sourced tale.
- docs/courses/english-language-arts-grade-2/s04.md:217 and the cycle 25 reader | `medical`, `obstacle`, `comical`, `logical` are three-syllable words; the row keeps grade 2 to two syllables.
- docs/courses/english-language-arts-grade-2/s02.md:125 | cycle 10 probe asks for `puddle` before consonant-le is taught on day 78.
- docs/courses/english-language-arts-grade-2/s03.md:243, items.csv:277-278 | RF.2.3d credit must come from the child decoding the affixed word, not explaining a word the teacher read aloud.
- docs/courses/english-language-arts-grade-2/frame.md:127, :129 | ou, both oo values, the three -ed sounds and compounds are grade 1 retrieval, not new teaching.
- docs/courses/english-language-arts-grade-2/s03.md:201 | day 83 claims unit 2 taught re- and -ful decoding; unit 2 defers it and re- starts day 88.
- docs/courses/english-language-arts-grade-2/s04.md:145, :71, :123, :151-153 | RL.2.9 checks need two versions by different authors or cultures, not staff-written near-copies.
- docs/courses/english-language-arts-grade-2/s04.md:326 | the story recording sits in unit 3 (s03.md:166); unit 4 need not add a second videobook.

Counts: FIRM 0. SOFT 2. Lower-layer items 8.

<!-- read-hashes {"prog:english-language-arts:2": {"data/progressions/ela.csv#2": "5ec0d7f4276dcd03"}} -->
