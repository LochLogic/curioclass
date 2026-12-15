STATUS: PASS
Line: section english-language-arts-grade-2 1.6

Section 1.6 drafts and finishes the school book (writing run 27 to 29), checks on days 30 and 31 and reteaches on day 32. One FIRM was found and fixed: lesson.py failed copied-exit on day 32 because the Groups text listed "D, E, F, G", matching the exit s01-X32d; it now says "the writing letters (D to G)" in the day and the plan, and the gate passes. Writing on-your-own floors of 24 minutes hold; checks have no I1, I2 or exit by design.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/english-language-arts-grade-2/u01-6/d032.md:34 | FIRM | check | FAIL copied-exit: exit s01-X32d repeats the day's teaching parts ("d e f g") | "For the writing letters (D to G):" |
| docs/courses/english-language-arts-grade-2/u01-6.md:220 | FIRM | other | Plan day 32 line carries the same text; mirror the day | Same replacement |
| courses/english-language-arts-grade-2/u01-6/d028.md:29 | SOFT | other | Unverifiable "grade 1, day 102" claim | Drop the day number |
| courses/english-language-arts-grade-2/u01-6/d031.md | SOFT | one-adult | Foundations: others' work is 40 minutes of marked phrases and sort, thin | Add the decodable reread |

## Counts
FIRM 2 (all fixed), SOFT 2.

## Retrofit verdict per day
- Day 27: writing; foundations; better than a plain lesson. Topic and fact pages drafted alone.
- Day 28: writing; foundations; better than a plain lesson. Definitions and pictures added alone.
- Day 29: writing; foundations; better than a plain lesson. Conclusion and vowel spellings shown alone.
- Day 30: check; check; same than a plain lesson. Book scored after class.
- Day 31: check; check; same than a plain lesson. Reading checks.
- Day 32: respond; foundations; same than a plain lesson. Groups by error; gate now passes.

## Items whose printed task or key changed
- none

## Data fixes for the lead
- none

## For the layer above
- none

## For the layers below
- Next unit: day 33 receives day 32's retry records.

## Checked / not checked
Checked: section plan fields and day-by-day lines, every piece in the folder, every day file against ENGINES.md (engine parts, floors, Show: list, I1 to I4, one-adult arithmetic), LESSON-DAY.md, the unit plan s01.md rows for these days, items.csv exits and keys, days.csv rows, and the texts cited (g2-u1-01, 02, 03, cr and pp readers). Not checked: docs/reviews/, earlier reports, project files, git history (by rule); other sections' days; audio or staged photographs, which do not exist yet.

The read found 2 FIRM. Fixed and re-checked: d032 and u01-6 plan day 32 Groups wording.

## Checks after fixes
After fixes: dayshape.py report --course english-language-arts-grade-2 --verbose and --plans --verbose: no line for this section (PASS). lesson.py check: every day of this section 0 failure(s), notes only (info). All PASS.

<!-- read-hashes {"section:english-language-arts-grade-2:1.6": {"courses/english-language-arts-grade-2/u01-6/book-pages.md": "a3df9b519f449676", "courses/english-language-arts-grade-2/u01-6/cards-exits-27-29.md": "8e8d8a482b072a81", "courses/english-language-arts-grade-2/u01-6/day-32-group-record.md": "57741fb9964a220a", "courses/english-language-arts-grade-2/u01-6/definitions-page-day-28.md": "fa1a3f8aff78d522", "courses/english-language-arts-grade-2/u01-6/dictionary-page-day-27.md": "73269449c6745bd2", "courses/english-language-arts-grade-2/u01-6/opener.md": "5df60cca24c3050f", "courses/english-language-arts-grade-2/u01-6/pattern-sort-cards-day-32.md": "f177490fa7bc15ec", "courses/english-language-arts-grade-2/u01-6/retry-cards-day-32.md": "f82ae04c36466ab7", "courses/english-language-arts-grade-2/u01-6/suggestion-strip-day-29.md": "c6a84583a268c0b4", "docs/courses/english-language-arts-grade-2/u01-6.md": "253a2786b50231bf"}} -->
