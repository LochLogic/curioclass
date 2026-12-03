STATUS: PASS
Line: prog english-language-arts 5
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 30 grade 5 rows in full, with the grade 4 rows they grow from and the grade 6 rows their limits name; the grade 5 Common Core ELA list; `progression.py check ela` (0 failures); the latest Codex read v118.

Verdict: Every grade 5 code and lettered part has an owner, the grade 4 and grade 6 links resolve both ways, and each row has one home. No row states a standard wrongly or contradicts another row. What v118 found in the rows is precision: one clause of SL.5.1a left out, a word-length range that does not match the texts, a speaking product named as a writing-process example, and one essay described more narrowly than the unit sets it. The rest is course work.

Earlier findings: v118 listed 11 FIRM. Four touch row text and are SOFT below. Seven are course items: the bank and grate keys on day 141c, the day 141 rotation that cannot fit a prose reread, the flood story the frame reserves for grade 6, the scope closing works before their last passages, the water-supply fallback, and the anchor count in unit 4.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/ela.csv:176 | e5-discussion | SOFT | standards | 1a stops at "prepared by having read the text"; SL.5.1a also asks students to draw explicitly on that preparation and other information they know | "...prepared, having read the text, and drawing explicitly on that preparation and other information known about the topic (1a)" | keys at s01.md:157, :269; s02.md:218; s03.md:288 |
| data/progressions/ela.csv:159 | e5-several-main-ideas | SOFT | text claim | "1,000 to 2,000 words" does not match the unit 2 rainforest texts (2,714, 363, 843 words; ela-texts.csv:397-399) | "unit 2 rainforest texts of several sections" | none |
| data/progressions/ela.csv:174 | e5-writing-process | SOFT | example | the athlete presentation is a speaking product; the unit 3 written pieces are the athlete opinion and comparison | "the athlete comparison essay" in place of "the athlete presentation" | none |
| data/progressions/ela.csv:171 | e5-informative | SOFT | example | the unit 2 essay is described as one story's sensory language; the unit sets two adventures | "how the two adventure stories' sensory language builds their settings" | frame.md:173 |

For the lower layers:
- docs/courses/english-language-arts-grade-5/s04.md:101 and u04-4.md:39 | day 141c: one L.5.5c key, either bank or grate.
- docs/courses/english-language-arts-grade-5/s04.md:228 | day 141 rotation is full at 20 minutes; move the missing prose reread to its own slot (u04-4.md).
- docs/courses/english-language-arts-grade-5/u02-1.md:138 and day 48 | micro- is taught and scored but not in the grade 5 inventory (ela.csv:168, scope-and-sequence.md:302). Upward: the owner may add micro- to e5-long-words, or the course drops the score.
- docs/courses/english-language-arts-grade-5/frame.md:147 | the frame reserves flood stories for grade 6, but the day 144 story turns on a flood; change the frame line or the story.
- docs/courses/english-language-arts-grade-5/scope-and-sequence.md:51 | close the rainforest pair after day 58 and the biography after day 95.
- docs/courses/english-language-arts-grade-5/frame.md:175, s04.md:236, u04-5.md:22 | the frame requires the class's own water supply; the unit allows the South Rim fallback. Owner call on whether a documented case community meets it.
- docs/courses/english-language-arts-grade-5/s04.md:386 | count the drought-story pair once, as the row does.

Counts: FIRM 0. SOFT 4. Lower-layer items 7.

<!-- read-hashes {"prog:english-language-arts:5": {"data/progressions/ela.csv#5": "8c7dde1e3e68da6c"}} -->
