STATUS: PASS
Line: section english-language-arts-grade-3 1.3

Section 1.3 (days 10 to 13) reads the grandmother story, rereads for nonliteral meaning and pictures, explains a credited fable and checks on a fresh tale. Plan checks match s01.md; the fables quoted match g3-u1-04. No FIRM. SOFT: plan form, and the day 11 Skills mark list names dislike, a word on the s01.md day 30 list "no day names".

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-3/u01-3.md:5 | SOFT | plan form | "## Header" empty; planned questions lost their "?". | Lead: restore across unit 1 plans. |
| courses/english-language-arts-grade-3/u01-3/d011.md:24 | SOFT | reserve | dislike is on the day 30 word-record list; it comes from skills-sequence.csv. | Layer above: swap in the CSV (e.g. disagree); not scored, so not FIRM. |

Counts: FIRM 0, SOFT 2.

Retrofit verdict per day: see the days report.

Items whose printed task or key changed: none.

Data fixes for the lead:
- skills-sequence.csv days 11, 13, 15 to 20 use dislike, a day 30 word-record word.

For the layer above: s01.md reserves the word list but the CSV teaches dislike and misplace; reconcile.

For the layers below: none.

Checked / not checked: plan fields 1 to 11, opener and every piece against s01.md, the texts as cited and the skills sequence; minutes; engine shape. Not checked: art files, Chrome sides.

The read found 0 FIRM. Fixed and re-checked: none needed.

Checks after fixes: `python3 -X utf8 scripts/dayshape.py report --course english-language-arts-grade-3 --verbose` and `--plans --verbose` name no unit 1 day or plan. `python3 -X utf8 scripts/lesson.py check` gives 0 failure(s) for every page under u01-3/; NOTEs only (respond groups not named for some end-item errors). Parts re-added to 90 minutes per day; Unit 60 and Skills 30 on teaching days.

<!-- read-hashes {"section:english-language-arts-grade-3:1.3": {"courses/english-language-arts-grade-3/u01-3/bus-event-cards.md": "7055bb3a817dd438", "courses/english-language-arts-grade-3/u01-3/crow-picture-art-spec.md": "ec73b5239a618cb1", "courses/english-language-arts-grade-3/u01-3/dictionary-page-day-11.md": "fd3bf46a7a52719d", "courses/english-language-arts-grade-3/u01-3/opener.md": "f103c8d397f8b324", "courses/english-language-arts-grade-3/u01-3/recount-map-sheet.md": "3c6a1c9c51862a39", "docs/courses/english-language-arts-grade-3/u01-3.md": "279ba8ffa3d443fe"}} -->
