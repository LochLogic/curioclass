STATUS: PASS
Line: days social-studies-kindergarten 62-64

I read course check 2 in full: days 62 and 63 (Check) and 64 (Respond). They are in courses/social-studies-kindergarten/u06-3/ and have no section plan. I also read their pieces: cards-day62-63, key-cards-62-63, cards-day64-fresh-tries and key-cards-64. I judged them against the days.csv rows, the items, wrongs, errors and handbacks rows, sources 42C, 43B, 44C, 62B and 62C, scope-and-sequence "Course-level checks", ENGINES.md and DEFAULTS.md, for one adult and 30 children. As found, days 62 and 63 are sound. Every child builds private picture answers, and every child is heard once (30 x 15 s + 30 s = 8 min, with named work for the others). The content is right: the photograph captions match sources.csv; Veterans Day, Martin Luther King Jr. Day and Memorial Day are correct; and the map, needs and services keys are right. Day 64's exit had one FIRM one-adult fault: the teacher went seat to seat for 9 minutes with no named work for the other children. I fixed it. Verdict as found: FAIL on that one FIRM. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-3/d064.md:47 (Exit ticket) | FIRM | one-adult | The teacher checks each child privately for 30 x 18 s = 9 min, plus a 1-minute scan. Nothing is named for the other 29 children during those 9 minutes. | Fixed. Added "Meanwhile others draw one thing they learned this year on scrap paper." and put scrap paper and a crayon on the per-child materials. (The mat holds loose pieces, so the drawing is not on its back.) |
| u06-3/d064.md:41 (Groups) | SOFT | timing | Four groups x 2 min = 8 min, which leaves 0 s for the teacher to move between groups. In practice each group gets about 1:40. handbacks.csv sets 2 min per group. | none (the change would be to handbacks data) |
| u06-3/d063.md:68 (Credit) | SOFT | other | "the public sources named in the plan": there is no section plan for these days. | Fixed. "Holiday facts follow sources 42C and 43B." |
| u06-3/d064.md:61 (At home) | SOFT | content | "Lay out three familiar class jobs in order." Jobs have no time order, and a family may not know the class jobs. | none. Suggest "three steps of a familiar task, such as getting ready for bed". |
| u06-3/d062.md:28 and d063.md:45 (Picture rows) | SOFT | timing | Three items in 3 minutes, including reading the photograph captions on day 62 and building the funnel's "I think ..., because ..." on day 63. That is about 50 s per child-built answer: tight, but it fits. | none |

Counts: 1 FIRM, 5 SOFT. Day 62: 0 FIRM, 1 SOFT. Day 63: 0 FIRM, 2 SOFT (the credit line and the shared picture-rows SOFT). Day 64: 1 FIRM, 2 SOFT.

Retrofit verdict per day:
- Day 62, check: better than a plain lesson. Private picture answers from every child, and each child is heard once in 8 min with named retell work for the rest.
- Day 63, check: better. It has the same shape, and the clay choice and its reason are kept apart.
- Day 64, respond: better once the exit names the others' work. Return and sort has a real scan and retry, four error-letter groups, solo work at 9/30 = 30% (floor 25%), and every child's fresh try is checked; the year-end record goes to grade 1.

Items whose printed task or key changed: none.

Data fixes for the lead: none.

For the layer above:
- days.csv day 63 goal and scope-and-sequence say needs, wants, goods and services come "from long ago (unit 4's photographs)". But items sc2-E11 and sc2-E13 use invented drawings "in a long-ago style", not unit 4's photographs. Either change the goal to "long-ago cards in the style of unit 4's photographs", or replace the E11 and E13 cards with unit 4 photographs.

Checked / not checked:
- Checked: minutes against days.csv (2/9/12/2 on both check days; day 64 is 30 minutes, within the frame) with the arithmetic redone. Respond engine order, role words, `Show: cards` with a scan and retry, IW share, and an exit every child answers. Tomorrow lines against handbacks.csv: Time (I, J, K, plus B), Maps (E, F, L), Money (M to P), Reasons (B, D, Q). Every key against items.csv: E1 to E17 and X64a to X64h. Facts: Russell Lee 1938 and Ben Shahn 1937 against sources 62B and 62C; holidays against 42C, 43B and 44C; the park and garden map positions. Safety: plastic funnel, kitchen sponge, invented scenes, no money or family disclosure.
- Not checked: printed sides (no Chrome); the photographs themselves (I used the sources.csv rows only).

The read found 1 FIRM. Fixed and re-checked:
1. d064.md Exit ticket: named solo work for the other children during the 9 minutes of private checks; scrap paper and a crayon added to the materials. Teacher prose is 394 words, under the 450 cap at 30 minutes.
SOFT fix also made: d063.md Credit names sources 42C and 43B.

Checks after fixes: clean. lesson.py has 0 FAIL on d062 to d064 and the pieces; the d062 and d063 NOTEs about a respond group are information only. dayshape report and --plans name none of these days.

<!-- read-hashes {"day:social-studies-kindergarten:62": {"courses/social-studies-kindergarten/u06-3/d062.md": "ad47ab0264385ad1"}, "day:social-studies-kindergarten:63": {"courses/social-studies-kindergarten/u06-3/d063.md": "d339b861349d0b02"}, "day:social-studies-kindergarten:64": {"courses/social-studies-kindergarten/u06-3/d064.md": "9ce93fd44ac3fd31"}} -->
