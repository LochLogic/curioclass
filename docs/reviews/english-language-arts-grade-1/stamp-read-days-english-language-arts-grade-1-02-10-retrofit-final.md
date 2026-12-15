STATUS: FAIL
Line: days english-language-arts-grade-1 72-75

Read days 72 to 75 in full against the plan, s02.md, days.csv, items.csv and the texts; days 76 to 78 are stretch C and skipped. The days are observation days that teach nothing new, keep the unit plan's minutes and name waiting work during each serial part ("Others reread", "Other groups finish paper pages", "Others read to a partner"). As found, three FIRM: day 72 gave the class one set of movable words where every child builds sentence strips and listed caption card E per class though children copy from it; day 75 had no per-child copies of the tale and article pages that children put stickers and marks on; and items.csv s02-A53 carries look-fors for a sun, moon, stars list though card E's list is bell, rope, pail. The first two are fixed; the third is in a CSV I may not edit, so this read stays FAIL until the lead applies the data fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/english-language-arts-grade-1/u02-10/d072.md:6 | FIRM | other | Setup gives "eight shuffled word banks per child" and the eight-forms part builds and keeps strips, but materials list word cards per class and no strips; caption card E is per class in materials but per child in print (lesson.py NOTE "uses strips") | Per child adds "a shuffled word bank with blank sentence strips, caption card E"; caption card E removed from Per class |
| courses/english-language-arts-grade-1/u02-10/d075.md:8,9 | FIRM | other | Children place face and hand stickers on page 4 words and marks on both page fives privately, but only class large-print pages exist | Per child adds large-print copies of page 4 of each tale, page 5 of the Efik and Ibibio tale and page 5 of Stars in Daylight and Darkness; print adds the four page copies per child |
| data/plans/english-language-arts-grade-1/items.csv s02-A53 | FIRM | key | Look-fors "a comma between sun and moon; a comma between moon and stars" for the answer "My list: bell, rope, pail"; a teacher following them marks a right answer wrong | Not fixable in my files: data fix below |
| courses/english-language-arts-grade-1/u02-10/d072.md:47 | SOFT | other | "Day 68 gaps only", then "30 at 14 seconds"; the 30 is a ceiling, not the plan | none |
| courses/english-language-arts-grade-1/u02-10/d074.md:32 | SOFT | one-adult | Other groups "rehearse softly" for about 20 minutes of the rotation | none |
| courses/english-language-arts-grade-1/u02-10/d075.md:61 | SOFT | engine | Response repair runs four groups at once in five minutes; thin | none |

Counts: 3 FIRM, 3 SOFT. Per day: 72: 2 FIRM, 1 SOFT; 73: 0, 0; 74: 0, 1; 75: 1, 1.

Retrofit verdict per day:

| day | engine | verdict | one line |
|---|---|---|---|
| 72 | check; foundations | better | Eight sentence forms built alone with strips; caption edits on a real card. |
| 73 | check; foundations | better | Device turns timed by group with paper work for the rest; no accounts. |
| 74 | check; foundations | same | Honest rotation, but long soft rehearsal for waiting groups. |
| 75 | check; foundations; respond | better | Observations first, then a fresh retry only after the repair. |

Items whose printed task or key changed: none
Data fixes for the lead: items.csv s02-A53 steps "a comma between sun and moon | a comma between moon and stars" -> "a comma between bell and rope | a comma between rope and pail" (FIRM). s02-A46 steps "a exclamation" -> "an exclamation" (SOFT).
For the layer above: none
Checked / not checked:
- Checked: each day file in full (header, Before class, every part, Other rooms, At home, Tomorrow, Credit, student page), minutes per block, I1 to I4 in substance, Show lines and the move after them, one-adult arithmetic for every serial part, materials against use, item stems and keys against the texts, phonics in warm-ups and dictation.
- Not checked: printed sides (no Chrome), anything under docs/reviews/, earlier reports, git history.
- Not checked: days 76 to 78 (stretch C).

The read found 3 FIRM. Fixed and re-checked:
1. d072:6: per-child word bank, strips and caption card E.
2. d075:8,9: per-child page copies. (s02-A53 look-fors not fixed: CSV.)

Checks after fixes: clean for my files: dayshape report --verbose and --plans --verbose name no day 72 to 75; lesson.py check shows 0 FAIL for d072 to d075 (NOTEs only: d072 respond groups on a check day, d074 and d075 student-page order, d075 "names 40"); plan-versus-day comparison matches. Remaining FIRM: s02-A53 look-fors in items.csv (data fix for the lead).

<!-- read-hashes {"day:english-language-arts-grade-1:72": {"courses/english-language-arts-grade-1/u02-10/d072.md": "98036cff32aa7314"}, "day:english-language-arts-grade-1:73": {"courses/english-language-arts-grade-1/u02-10/d073.md": "7b3280b33dc173dd"}, "day:english-language-arts-grade-1:74": {"courses/english-language-arts-grade-1/u02-10/d074.md": "b3b35aab7e944743"}, "day:english-language-arts-grade-1:75": {"courses/english-language-arts-grade-1/u02-10/d075.md": "571c212cc8aacae8"}} -->
