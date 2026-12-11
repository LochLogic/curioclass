STATUS: PASS
Line: delta for ss english-language-development-grades-9-to-12 (the grade 9 narrate step raised)

Read cold: all 13 grade 9 rows of data/progressions/eld.csv in full, with g8, g10, g11 and g12 la-narrate, g8 and g10 si-narrate and the g8 and g10 rows of every other strand; ELA rows e8-narrative-writing, e8-dialogue-incidents, e9-rl-structure-time, e9-w-narrative, e10-rl-structure-time; RL.9-10.5, W.9-10.3, W.8.3; the WIDA ids; the ELD lens, STANDARD.md, eld-edges.md; frame.md Seams (190 to 244), models (260), unit 1 (272) and unit 13 (284); the scope's Unit 1; days.csv days 1 to 24, 81, 82. The change (Lemay, 2026-12-11) raises g9-la-narrate from "one time shift" (flat against grade 8's flashback) to an order of events chosen for one named effect (holding back or reordering one event to build suspense), matching RL.9-10.5 and e9-rl-structure-time (one choice, one effect, one text). The row is sound; frame, scope and days agree with it. The step now climbs from grade 8 and leaves grade 10 two texts compared for structure and voice. One hard fault sat in the days: moving reflective "looking back, I" out of the LA days left the SI recount, which still names and assesses it, with no day teaching it; fixed on day 5.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 5 | FIRM | form never taught | reflective "looking back, I" (SI recount, assessed days 22 and 23) no longer taught on any day | day 5 goal shows and tries it, and puts it in the look-for (fixed) |
| eld.csv g9-la-narrate | SOFT | scaffold step | "grade 8 flashback frame is gone for 3 and 4" while the tense-shift frame does the same job | reworded: the effect frame is what grade 9 adds for 3 and 4 (fixed by the lead) |
| eld.csv g9-la-narrate | SOFT | wording | tense does not signal a foreshadowing detail | "the tense changes or details that signal it" (fixed by the lead) |
| eld.csv g9-la-narrate | SOFT | withdrawal year | tense-shift frame named gone in grade 12; g10 already drops it | left; later.csv L202 |
| eld.csv g10-la-narrate | SOFT | neighbor now stale | "compare texts and name an effect": naming an effect is now grade 9's | left for g10's own read; later.csv L202 |
| frame.md:284 | SOFT | stale label | unit 13 retrieves "grade 9's time-shift scene" | "grade 9's held-back or reordered scene" (fixed by the lead) |
| frame.md:272 | SOFT | mismatch | end-of-unit task "holds back one event" | "holds back or reorders" (fixed by the lead) |
| days.csv day 4 | SOFT | note | "nothing new" while foreshadow and suspense first appear as words | accepted |
| days.csv day 6 | SOFT | scaffold never shown | levels 3 and 4 effect frame absent from the days | named on day 6 (fixed by the lead) |

Counts: 1 FIRM, 8 SOFT.

Late leans: g9-la-narrate (unit 1, weeks 1 to 5) leans on ela:e9-w-narrative (ELA grade 9 unit 2, week 7); answered by the unit's "If later" note (day 9, frame.md:272, the scope's "Why this order").

For the layer above: none.
For the layers below: the mid-year check (days 81 and 82) still samples grade 9 narrate as "mark the time shift" and a scene opening: a subset of unit 1, not a contradiction.

Checked: every grade 9 row's ids, assumes and hands_on; g8 -> g9 -> g10 climbs in every strand; g9-la-narrate against RL.9-10.5, W.9-10.3, W.8.3 and the ELA rows; the cognate and the tense claim; frame Seams rows 200, 201, 218, unit 1 and the scope's unit 1 agree with the days; each form taught before practiced and assessed; the days 22 and 23 tasks test what was taught; timings unchanged.

Fixed and re-checked: day 5 (reader); eld.csv two wording fixes, frame.md 272 and 284, days.csv day 6 (lead, SOFT). progression.py check eld 0 failures; frame.py check 0; sequence.py check 0; course gate 0 new failing lines.

RIPPLE: none (no unit plans are written below this course yet)


<!-- read-hashes {"ss:english-language-development-grades-9-to-12": {"data/plans/english-language-development-grades-9-to-12/days.csv": "e4516300c34a5c3a", "docs/courses/english-language-development-grades-9-to-12/scope-and-sequence.md": "cd9a163a53514ddf"}} -->
<!-- read-kind delta -->
