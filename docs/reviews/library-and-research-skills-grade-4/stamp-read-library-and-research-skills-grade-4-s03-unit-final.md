STATUS: FAIL
Line: unit library-and-research-skills-grade-4 3

Read docs/courses/library-and-research-skills-grade-4/s03.md in full with its facts from data (plan_facts.py), against the frame's unit 3 row, seams (g3-research-team), models carried, course-level checks and safety lines, the scope's unit 3 section, days.csv days 16 to 21, the progression rows g4-class-survey and g4-asking-others with one hop (g3-research-team, g5-group-inquiry), APPROACH.md (Sensitive ground item 8), UNIT-PLAN.md, the lens, and AASL.V.C.2, II.D.2, III.D.1 and II.A.1 in aasl-words.txt. Verdict as found: FAIL on one FIRM. The error register gave progression rows and the day 20 item as the sources of its error predictions (A to D, F); those rows and that item state the checks, not any observed student errors, so the source claims were unsupported and the predictions were not marked from memory (UNIT-PLAN rule 16). Everything else holds: the day list matches days.csv, the card moves match, the survey and interview rules match APPROACH item 8 and the frame, every timed day sums to 35 minutes, and the day 20 sitting fits its 28 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:75-78, 80 | FIRM | unsupported source claim | Errors A, B, C, F cite `g4-class-survey` or `g4-asking-others` and D cites "Day 20 exchange" as their source; neither names these errors, so the predictions rest on memory and are not marked so. | Source cells now read "from memory, against the `g4-class-survey` check", "from memory, against the `g4-asking-others` check" (B, C, F) and "from memory, against the day 20 exchange in days.csv" (D). Done. |
| s03.md:43 | SOFT | time | 15 pairs at 70 seconds is 17 minutes 30 seconds of the 18, leaving about 2 seconds per pair change; it works only if pairs sit in turn order beside the teacher. | Say "seat pairs in turn order beside the teacher before the observed part begins; the last 4 minutes absorb any overrun." |
| s03.md:43 | SOFT | time | Each 35-second turn holds ask, answer, say-back, follow-up and reply: tight for grade 4, though it is what days.csv sets. | none in the plan (days.csv sets 70 seconds a pair). |
| s03.md:48 | SOFT | item | Item 2's "Nobody has kept a record" and "each day this week" both point to an observation, so the kind is partly given; the first step still has to be produced. | Optional: drop "each day this week" to "this week". |
| s03.md:88 | SOFT | wording | "rewrite it using the actual count and the group observed" is unclear. | "rewrite it using the actual count and what the group observed". |
| s03.md:7 | SOFT | hook | The day 16 hook drops days.csv's line "No book can tell us." | Add "No book can tell us." after "which story they want to hear again." |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none.

For the layers below: none.

Checked:
- Day span 16 to 21, section 3.1, header kinds (two understanding, two application, one check, one respond), goals, codes, assessed day 20, respond day 21: match days.csv; day list word for word (unitplan.py).
- Retrieval only: day 17 g3-research-team and day 18 g4-narrow-and-plan match days.csv `retrieves`, the frame (unit 3 day 2) and the scope; no readiness check on day 16.
- Card: teacher day 16, pairs day 17, withdrawn day 18 (first inquiry day), check unaided. Research cycle carried as the frame's models table says.
- Host: science grade 4 unit 4, changing land (weeks 15 to 19), id `s4-weathering-erosion` confirmed in data/progressions/science.csv; stand-alone read-aloud survey; home branch with the printed picture sequence.
- Items 1 to 7: one ask each, kind matches the verb, taught on days 16 to 19 before day 20, teacher-judged with look-fors plus meets and miss; V.C.2 (items 1, 2), II.D.2 (3, 4, 6, 7), II.A.1 (5); three exchange results recorded separately as days.csv sets.
- Minutes (35 a day): day 16 3+5+20+5+2=35; day 17 3+5+10+10+5+2=35; day 18 3+2+9+4+11+4+2=35; day 19 3+7+3+7+6+5+4=35; day 20 3+(4+2+4)+18+4=35, written 10 and observed 18 as days.csv; day 21 3+4+10+9+6+3=35. No re-timing was changed, so the sums stand.
- Safety and sensitivity: neutral teacher-checked questions with the APPROACH item 8 exclusions, class-only anonymous ballots, any school adult inside school, role-only records, voluntary participation with a consenting alternative partner, window or one dry stable place at three teacher-selected spots with the picture fallback and the frost or puddle fallback, no accounts, recordings or photos of people, stop rule, disclosure steps, whose voices by role (C12).
- Sources: the AASL chart link matches the one in aasl-words.txt; continuum link marked browser check; originals named as Curio Class materials; no tracking parameters in any link.
- APPROACH fields 2 to 10 present, including the bilingual family note with V.C.2 and II.D.2 as not claimed and the logic model line.
- House rules: no em dashes, US spelling, "Curio Class" in full, no product names.
- unitplan.py check: PASS on s03.md before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md field 6, error register: the source cells of A, B, C, D and F now say "from memory" and name the check or item they are set against; E keeps its APPROACH and frame source.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

Late leans
- None of the listed leans fall in unit 3 (the six named leans are units 1 and 2).

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:library-and-research-skills-grade-4:3": {"docs/courses/library-and-research-skills-grade-4/s03.md": "3309d1c315125d3d"}} -->
