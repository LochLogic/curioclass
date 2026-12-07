STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-grade-9 layer-above notes from the unit reads
## Changed
1. Note (s08 reader): the scope gives Child 84A as "1882 volume"; it is volume 2, part IV, 1886. data/plans/ela-texts.csv:630 and s08.md:276 already say 1886. Verdict: real fault. docs/courses/english-language-arts-grade-9/scope-and-sequence.md:303 now reads "g9-u8-07, Barbara Allen, Child Ballad 84A, volume 2, part IV (1886), whole version".
2. Note (s08 reader): the Romeo and Juliet count (26,278) is of a copy without the act 1 prologue. library/romeo-juliet/text.md opens at 1.1 and has no "two households" line, and days 131 and 135 teach the prologues. Verdict: real fault (an untrue count description). scope-and-sequence.md:260 now reads "26278 words including speaker/scene labels, counted on a copy without the act 1 prologue (prologue to add from a public-domain text; count excludes it); P;".
3. Note (s08 reader): "the ballad's refrain" does not fit Child 84A, which has repetition but no fixed refrain. Verdict: real fault, fixed top down. frame.md:140 (unit 8 row) now reads "the sonnet's turn and the ballad's repetition (Child 84A has no fixed refrain)." scope-and-sequence.md:145 now says "ballad repetition have reading time", and scope-and-sequence.md:303's last cell now reads "Repetition (no fixed refrain) and tragic choices, same dignity/safe-content controls." data/plans/english-language-arts-grade-9/days.csv:145 (day 144 note) now reads "Read g9-u8-06 whole and g9-u8-07 whole, Child 84A (volume 2, part IV, 1886). Ballad repetition (no fixed refrain)/sonnet turn; ..." (was "Child 84 version still to confirm. Refrain/sonnet turn;"); the scope already fixes the version as 84A. Copied into s08.md:303 (Day list). The 84A text was not refetched: the archive host refused this session's proxy (403). The check rests on the standard 84A text (nine stanzas, no refrain line) and on the s08 reader's finding. The reader's "once the 84A text is confirmed" still applies to the plan's stanza 9 key.
4. Note (s07 reader): the day 127 note gives two ten-minute rotations, which cannot type the rest of an 800 to 1,200 word piece; the unit 7 plan (s07.md:267) now books an in-school lab window before 128. Verdict: real fault. days.csv:128 (day 127 note) now reads "For 30 students, 15 devices give two ten-minute publication rotations; compose on days 124 to 126. An in-school lab window before day 128 types the remainder; the 127 rotations link, share and update. Without that window, W.9-10.6 is recorded unfinished." Copied into s07.md:303 (Day list).
## Not changed
- Gettysburg copy (s05 reader): the scope row g9-u5-04 (scope-and-sequence.md:254) names library/gettysburg/text.md, a poor all-caps etext. The fix is to the library text, and the Bliss transcription the plan prints is itself still "to confirm", so the scope does not yet have a checked source to name. Listed below.
- s07 and s08 optional notes on days 128 and 152 (retained records scored beyond the codes): the unit plans already treat these as retained-record confirmations. The frame and scope do not contradict that, so no change is needed above.
- Week 30 vocabulary keeps "refrain" (scope-and-sequence.md:77) as an analytical term. It no longer claims that 84A has one.
- s01 to s04 and s06 readers: "For the layer above: none". The s02 note on reading rates was a note only.
## For the owner
none
## For the layers below
- library/gettysburg/text.md is a poor etext (all caps, inserted ellipses, "this earth"). Replace it with a checked Bliss copy (Library of Congress transcription, about 272 words). Then update the scope row g9-u5-04 and the day 90 note's word count and source to match.
- library/romeo-juliet/text.md: add the act 1 prologue (and check the act 2 prologue) from a public-domain text before day 131, and refile the count.
- data/plans/ela-texts.csv:630 (g9-u8-07): file the 84A copy, count and stanza 9 key; "Refrain" in its description should read repetition.
- Sections 7.3 (day 127 lab window) and 8.4 (day 144 repetition, not refrain) follow the new notes.
## Checks
- python -X utf8 scripts/frame.py check: 0 failures for every frame.
- python -X utf8 scripts/sequence.py check english-language-arts-grade-9: 0 failure(s).
- python -X utf8 scripts/unitplan.py check english-language-arts-grade-9: PASS for s01 to s08 (one existing note line at s07.md:231, not a failure).
- python -X utf8 scripts/gate.py --course english-language-arts-grade-9: 0 failing finding(s), 0 new note line(s), 0 new orphan(s), not blocking (8 baseline UK-spelling lint lines unchanged).
## Files changed
docs/courses/english-language-arts-grade-9/frame.md
docs/courses/english-language-arts-grade-9/scope-and-sequence.md
data/plans/english-language-arts-grade-9/days.csv
docs/courses/english-language-arts-grade-9/s07.md
docs/courses/english-language-arts-grade-9/s08.md

<!-- read-hashes {"frame:english-language-arts-grade-9": {"docs/courses/english-language-arts-grade-9/frame.md": "3ed5939eec647aea"}, "ss:english-language-arts-grade-9": {"docs/courses/english-language-arts-grade-9/scope-and-sequence.md": "a8771e9368378190", "data/plans/english-language-arts-grade-9/days.csv": "944cee4fa674a28c"}, "unit:english-language-arts-grade-9:1": {"docs/courses/english-language-arts-grade-9/s01.md": "3150cc47cb5f28f3"}, "unit:english-language-arts-grade-9:2": {"docs/courses/english-language-arts-grade-9/s02.md": "a15b0f168470039b"}, "unit:english-language-arts-grade-9:3": {"docs/courses/english-language-arts-grade-9/s03.md": "eec2eb01b24331e4"}, "unit:english-language-arts-grade-9:4": {"docs/courses/english-language-arts-grade-9/s04.md": "2a8028828c1c5814"}, "unit:english-language-arts-grade-9:5": {"docs/courses/english-language-arts-grade-9/s05.md": "4430bd18152bb9d3"}, "unit:english-language-arts-grade-9:6": {"docs/courses/english-language-arts-grade-9/s06.md": "0f485187d192f6f4"}, "unit:english-language-arts-grade-9:7": {"docs/courses/english-language-arts-grade-9/s07.md": "a47be13e2e0c5926"}, "unit:english-language-arts-grade-9:8": {"docs/courses/english-language-arts-grade-9/s08.md": "35a9d5565c13b1bd"}} -->
