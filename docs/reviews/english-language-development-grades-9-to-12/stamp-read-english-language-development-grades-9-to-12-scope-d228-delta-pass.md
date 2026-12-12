STATUS: PASS
Small-change read of ss:english-language-development-grades-9-to-12

Read: /tmp/lf/r/eld-above.diff against the unit 14 scope section, the frame's unit 14 row and "Day kinds" line, progression rows g10-si-argue and g10-la-argue (data/progressions/eld.csv), days.csv days 223 to 240, library/julius-caesar/text.md 3.2 (lines 2255 to 2285) and AGENTS.md "What a read fails on". The fact behind the change holds: Antony's "And I must pause till it come back to me" (text.md:2264) has "must"; the citizens' reply (2267 to 2285) has neither "must" nor "clearly". Day 228 still teaches both forms g10-si-argue names ("the adverb clearly and the modal verb must"), now with "clearly" shown in a labeled teacher commentary, so no false claim about the host text remains. Kind (Understanding), skills, codes, assess (blank), school_day 68 and the note are unchanged; days.csv has no minutes column, so minutes are untouched. The scope arc ("day 68 adds ways to strengthen a claim: the adverb clearly and the modal verb must"), the day 77 talk-about-language line, the day 80 respond line and the host-teacher note all still agree. The new "Why this order" wording ("or in a labeled model about it") matches the new day 228 row. Days 223 to 240 are otherwise unaffected.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/plans/english-language-development-grades-9-to-12/days.csv day 228 | SOFT | content | In Antony's pause line, "must" expresses necessity ("I must pause"), not a strengthened claim; only the commentary shows must used to strengthen a claim. This is fine as a place to find the form, but the teacher should name the difference. | Optional, for the section plan: say that the pause line shows the form and the commentary shows its job. |
| docs/courses/english-language-development-grades-9-to-12/frame.md:125 | SOFT | wording | The frame's Understanding gloss reads "(the form shown in the host text, named, explained)". Day 228 shows "must" in the host text and "clearly" only in a labeled model about it. The scope now says this openly; it does not contradict the frame, which glosses the kind and does not require every form word to occur in the host. | Optional, for the frame's owner: "(the form shown in the host text, or in a labeled model about it, named, explained)". |
| days.csv day 228 skills | SOFT | tagging (pre-existing, not in the diff) | "clearly" and "must" are forms of g10-si-argue, but the day is tagged g10-la-argue only. | Optional: add g10-si-argue and ~WIDA.ELD-SI.4-12.Argue to day 228. Not changed here. |

Counts: 0 FIRM, 3 SOFT.

RIPPLE: none (no other file in docs/ or data/ carries the old "in the host text" wording for day 68; no unit 14 section plans exist; s14.md is re-read in full separately)

Fixed and re-checked: none (no FIRM found).

<!-- read-kind delta -->
<!-- read-hashes {"ss:english-language-development-grades-9-to-12": {"data/plans/english-language-development-grades-9-to-12/days.csv": "0e5506cc8c692108", "docs/courses/english-language-development-grades-9-to-12/scope-and-sequence.md": "66d179141a1f0f24"}} -->
