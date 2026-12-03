STATUS: PASS
Line: prog english-language-arts K
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/ela.csv, the 29 Kindergarten rows in full, with the grade 1 rows they hand on to; the Kindergarten Common Core ELA list (RF, RL, RI, W, SL, L); `progression.py check ela` (374 rows, 0 failures); the latest Codex read v117 and the fixes merged since.

Verdict: Every Kindergarten code has an owner and every row hands on to a grade 1 row that picks it up. The foundational strand follows a sound sequence (print concepts, letter names, phonological awareness to phonemes, letter sounds, CVC decoding, frequent words mapped by sound, emergent readers), with phonemes counted rather than letters and the RF.K.2d boundary kept. Reading, writing, speaking and language rows sit at Kindergarten depth (with prompting and support, drawing and dictating, teacher-chosen sources), and the tree visit has its access and allergy checks. Every hands_on is picked up.

Earlier findings: v117's twelve FIRM rows. Two touch Kindergarten row text and are SOFT below: the digraph rule says every word with a taught digraph has three phonemes (ash has two), and the SL.K.5 clause drops the standard's "as desired". The doubled-final ladder item sits in the grade 1 row (e1-short-vowels says cycle 9 "extends the set" to the same four spellings Kindergarten already teaches) and is listed for that read. The other nine are day, unit and frame items, including the first-reader order, home routes that count adult-only talk as peer work, and Kindergarten ELA scoring how plants make food (a grade 5 science idea).

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/ela.csv | ek-phonemes | SOFT | content precision | "a word with a taught consonant digraph ... is a three-phoneme word" is too broad | "a consonant digraph counts as one phoneme, so ship, chop and with have three phonemes and ash has two" | sound-box items |
| data/progressions/ela.csv | ek-describe-aloud | SOFT | standard wording | SL.K.5's visual is the child's choice | "add drawings or other visuals to a description as the child wishes (SL.K.5)" | s02.md:65, :138 |
| data/progressions/ela.csv | e1-short-vowels (grade 1, for that read) | SOFT | ladder | cycle 9 "extends the set to -ll, -ss, -ff and -zz", the four spellings Kindergarten cycle 22 already teaches | "Cycle 9 reviews the four doubled finals from Kindergarten and adds s-blends" | none |

For the lower layers:
- courses/english-language-arts-kindergarten/u01-5/d021.md:88 | introduce each new frequent word by mapping its sounds first, as the row and s01.md:339 say.
- courses/english-language-arts-kindergarten/u04-7/d151.md:59, :63 | move the mapping block before partner and station reading of the cycle-25 reader.
- docs/courses/english-language-arts-kindergarten/s01.md:466, s02.md:551, s03.md:531, s04.md:471 | home routes with one adult are not evidence of peer discussion or peer publishing; record what was seen and leave the peer part open.
- docs/courses/english-language-arts-kindergarten/s02.md:126, :148, items.csv:147 | an unchanged draft that already answers the peer's question is not AI; follow s04.md:119.
- docs/courses/english-language-arts-kindergarten/s03.md:182 | score W.K.2 on topic and accurate information; source naming is not part of the standard at K.
- docs/courses/english-language-arts-kindergarten/s03.md:409, :411, errors.csv:98 | do not score or reteach how a tree makes food; science places that in grade 5.
- docs/courses/english-language-arts-kindergarten/frame.md:86, :108 | the frame requires a real tree; the row accepts an indoor photograph with an optional visit.

Counts: FIRM 0. SOFT 3. Lower-layer items 7.

<!-- read-hashes {"prog:english-language-arts:K": {"data/progressions/ela.csv#K": "0665f925ef31e98d"}} -->
