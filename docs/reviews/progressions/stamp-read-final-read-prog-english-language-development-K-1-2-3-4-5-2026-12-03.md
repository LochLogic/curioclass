STATUS: FAIL
Line: prog english-language-development K,1,2,3,4,5
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/eld.csv, the K to 5 rows, with the host rows each one names in science, math, social studies and ELA; the WIDA ELD standards each row owns; data/progressions/eld-edges.md; `progression.py check eld` (0 failures); the latest Codex read v83 and the fixes merged since (PR 434, plus PR 412 from the cross-grade read).

Verdict: All 71 skills have one placement, every applicable standard has one owner, and each handoff is picked up in the next grade. PR 434 fixed most row faults v83 found: the K ball roll is teacher-led under the host's controls and the grade 1 sound and light work is shown by the teacher from host records; the K comparison groups are capped at 10 as the math host is; the grade 3 force explanation now gives both outcomes (balanced, unchanged motion; unbalanced, a change); the grade 2 model sentence is about one tested piece of wood; the grade 5 explanation names multiplication and division as operations and product and quotient as results; and the grade 5 science argument is about plant matter only. One hard fault remains in the rows: the grade 5 math argument offers only "larger or smaller" and gives beginners the cloze "It gets smaller", which is false for a factor of 1 or greater, cases the math host teaches (data/progressions/math.csv:147).

Earlier findings: v83 listed 14 FIRM and 4 SOFT. Seven FIRM were fixed in the rows by PR 434. One FIRM (g5-ma-argue) still stands. Three cited course pages (the grade 4 and 5 family preview, the grade 4 primary-source host, the withdrawal day) and are listed for the lower layers. Three are SOFT under this rubric: the extra thinking step at levels 5 and 6 (a design call on what counts as language demand, not a false or unsafe row), the grade 2 to 3 parity return (the grade 2 row states the condition; grade 3 does not name it) and the K to 2 two-reason demand. Three of the four v83 SOFT still apply to the rows; one (g5-la-inform) is a course item.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/eld.csv:68 | g5-ma-argue | FIRM | content | The task is "larger or smaller" and the levels 1 and 2 cloze is "It gets smaller because ___."; multiplying by a fraction equal to or greater than 1 does not make a positive number smaller, and the host m5-scaling teaches all three cases | In notes, "makes a number larger or smaller" becomes "makes a number larger, smaller or keeps it the same" (both places), and the cloze becomes "It gets [larger/smaller/the same] because ___."; add "the same" to words | grade 5 ELD math unit and its days |
| data/progressions/eld.csv:4,9,11,14,21,22,32,46 | k-si-explain, k-sc-inform, k-ss-inform, g1-si-explain, g1-ss-inform, g1-ss-argue, g2-sc-argue, g3-ss-argue | SOFT | entry points | Levels 5 and 6 get an added thinking step (two reasons, comparing two things, weighing two sources) that the common task does not ask of other levels | owner call: either name the step in the common task for all levels with lighter support below 5, or keep it as the 5 and 6 language stretch and say so in the row | K to 3 ELD frames |
| data/progressions/eld.csv:42 | g3-ma-argue | SOFT | handoff | g2-ma-argue says odd and even return in grade 3 when the host's odd and even unit comes late; the grade 3 row does not name that return | add "When grade 2 argued from comparisons only, odd and even claims return here before fractions." | grade 3 ELD math unit |
| data/progressions/eld.csv:42,55 | g3-ma-argue, g4-ma-argue | SOFT | ladder | both grades justify fraction order or equality with a visual model; the rows say how the language grows but not what changes in the math | name the grade 4 host change (unlike denominators, benchmark fractions) | grade 4 ELD math unit |
| data/progressions/eld.csv:60,61,62 | g5-si-narrate, g5-si-inform, g5-si-explain | SOFT | handoff | grade 5 says the grade 4 picture notes, gestures and step cards are gone for levels 3 and 4, but grade 4 gives those aids to levels 1 and 2 | name the grade 4 level 3 and 4 frames that come off, or say levels 1 and 2 | grade 5 ELD SI units |
| data/progressions/eld.csv:72 | g5-ss-argue | SOFT | models | "Both sources say" can describe two copies of one report; the host separates agreement from independent confirmation | "Two separate sources say ___." | grade 5 ELD SS unit |

For the lower layers:
- Grades 3 to 5 frame:264 and scope: the grade 4 disaster unit gives every child the hazard talk; the row's family preview and regions-host alternative are not carried. The same check applies to grade 5 and the war host.
- Grades 3 to 5 frame:257, 386 and scope:236: the grade 4 argue unit leaves the primary-source host until later and accepts research instead; the row names ss4-primary-source.
- K to 2 frame:90-91 and grades 3 to 5 frame:98-99: the withdrawal day after the first application day does not match K unit 1's application days.
- K to 2 frame:240 and scope:144-145: unit 17 limits the grade 2 material to host data and photos; the row's labeled photos fit.
- K to 2 frame:241, 373 and scope:153: the odd and even host does come late, so grade 3 must schedule the return.
- Grades 3 to 5 frame:267: the g5-la-inform relative-clause wording.
- Grades 3 to 5 frame:271 and scope: the g5-ma-argue cloze is copied there and changes with the row fix.

For the owner: approve the FIRM row fix as written for g5-ma-argue. With it, this slice passes. The levels 5 and 6 thinking step is an owner call either way.

Counts: FIRM 1. SOFT 5. Lower-layer items 7.

<!-- read-hashes {"prog:english-language-development:1": {"data/progressions/eld.csv#1": "8e18a3f1c33add1e"}, "prog:english-language-development:2": {"data/progressions/eld.csv#2": "820a62a2b9eb51db"}, "prog:english-language-development:3": {"data/progressions/eld.csv#3": "421f0a6b9f65dabd"}, "prog:english-language-development:4": {"data/progressions/eld.csv#4": "010c4ec81043c6ab"}, "prog:english-language-development:5": {"data/progressions/eld.csv#5": "6b3a82073bea0272"}, "prog:english-language-development:K": {"data/progressions/eld.csv#K": "365ba53c4054f794"}} -->
