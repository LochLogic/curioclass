STATUS: FAIL
Line: prog english-language-arts 3
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 28 grade 3 rows in full, with the grade 2 rows they retrieve and the grade 4 rows their limits name; the grade 3 Common Core ELA list (data/standards/ccss-ela-standards-full.txt); `progression.py check ela` (0 failures); the latest Codex read v122.

Verdict: The grade 3 rows are close. Every code has an owner, each skill has one home unit, and the phonics, fluency, writing and speaking rows sit at grade 3 depth. Two rows fail on their own text, and both fixes change meaning, so they wait for the owner's OK (AGENTS.md: progressions need Cory's OK before a row changes). e3-word-strategies lets a child meet L.3.4d with print or online references when the standard asks for both. e3-central-message sends theme to grade 4 while e3-same-author, in the same grade, asks children to compare themes (RL.3.9 names themes). Neither is a course problem; a teacher working from the rows alone would get them wrong.

Earlier findings: v122 listed 11 FIRM. Two are the row faults above. Two more are row precision and go SOFT: the pictures row narrows RL.3.7 to "something the words do not", and the text-connections row adds signal words to RI.3.8. The other seven are course items: the untwist key, the toad and frog key on day 60, the water-plant diagram that skips disinfection, the RF.3.3d label on one-syllable words, the frog egg-clump generalisation, and two retrieval prompts that point at the wrong grade 2 skill.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/ela.csv:106 | e3-word-strategies | FIRM | standards | "a glossary or beginning dictionary in print or online (4d)"; L.3.4d asks for both print and digital | "a glossary or beginning dictionary, both print and digital (4d)" | scope-and-sequence.md:203; s01.md:149, 239, 331 need one digital lookup |
| data/progressions/ela.csv:93 | e3-central-message | FIRM | ladder | the limit sends theme to grade 4, but e3-same-author (RL.3.9) compares themes in grade 3 | add to the limit: "Comparing the themes of two books in one series is grade 3 work on e3-same-author (RL.3.9)." | none; s03.md:108 already does it |
| data/progressions/ela.csv:98 | e3-pictures-and-words | SOFT | standards | "contributes something the words do not" leaves out emphasis, which RL.3.7 names | "asks how the picture adds to or emphasises what the words convey" | s01.md wagon item |
| data/progressions/ela.csv:102 | e3-text-connections | SOFT | standards | finding signal words is a support, not what RI.3.8 asks; a child who describes the link without the signal word meets it | "...names the link between sentences and paragraphs, using signal words where the text has them" | scope-and-sequence.md:223 |

For the lower layers:
- docs/courses/english-language-arts-grade-3/s01.md:25, :30, :243, :249 and the item ledger | un- in `untwist` means reverse, not "not".
- docs/courses/english-language-arts-grade-3/s02.md:217 | day 60 key: both frogs and toads leave the water (g3-u2-06.md:195); key on what they do after.
- courses/english-language-arts-grade-3/texts/g3-u4-03.md:32 | add the germ-killing step between filtration and "to homes", as line 20 says.
- docs/courses/english-language-arts-grade-3/s01.md:250 | day 30 part is RF.3.3c, and `laugh` and `through` are one syllable.
- courses/english-language-arts-grade-3/texts/g3-u2-06.md:191, :193 | egg clumps are not always at the water's edge (line 159); toads are frogs, not cousins outside the group.
- docs/courses/english-language-arts-grade-3/s03.md:58 | day 93 retrieval: e2-compare-texts compares versions of one story, not two series books.
- docs/courses/english-language-arts-grade-3/s03.md:56 | day 82 retrieval: ss2-two-accounts needs two accounts of the same event.

For the owner: approve the two FIRM row fixes as written (both keep skill ids, standards and units). With them, this slice passes.

Counts: FIRM 2. SOFT 2. Lower-layer items 7.

<!-- read-hashes {"prog:english-language-arts:3": {"data/progressions/ela.csv#3": "090851b1eae5ed3b"}} -->
