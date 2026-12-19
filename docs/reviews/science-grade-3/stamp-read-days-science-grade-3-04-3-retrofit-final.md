STATUS: PASS
Line: days science-grade-3 69-73

I read days 69 to 73 (courses/science-grade-3/u04-3/d069.md to d073.md) in full and in order. I judged them against the section plan, s04.md, the days.csv rows (all columns), items.csv, handbacks.csv, DEFAULTS.md and ENGINES.md. Every day carries `version: retrofit draft 2026-12-15`, keeps its days.csv goal, items, exit, sources and hand-offs both ways (68 to 69 through 73 to 74), and runs the investigation engine in substance. Each day has:
- a retrieval warm-up every child does on paper;
- a `Show:` line (boards; mark the page on day 73) with a check of every sheet and a named reteach, before pair or group work;
- On your own at the daily floor or above, with the last exit's group named;
- an exit every child answers on paper before Clean-up.

Two FIRMs were found and both are fixed:
- Day 71: the On your own part did not fit its 22 minutes.
- Day 73: the 3-minute warm-up was overpacked.
The arithmetic is in the table. The day 73 outdoor inventory fits: 3 min out, 3 back, 5 two-minute entries and 2 min of wipes is 18 min, with 5 children at 15 seconds per tub and six tubs at once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/science-grade-3/u04-3/d071.md:48 | FIRM | timing | The 22 min On your own part holds 10 min P71-3 + about 0.5 min to hand out the item H cards + about 1 min to read the four pond cards aloud + 12 min item H = 23.5 min. | Fixed: 8 min for P71-3, then "hand out and read the four invented pond cards once (2 minutes)", then 12 min item H (8 + 2 + 12 = 22). The plan line is changed too. The days.csv goal ("Argue how cactus needs fit a desert and fail in a bog") and the plan line ("Draw both settings, label the cause arrows 'so' and cross the missing link") test the same thing as before. |
| courses/science-grade-3/u04-3/d073.md:18,28 | FIRM | timing | The 3-min Warm-up was to hand back 5 returned items to 30 children (about 45 s), review the grade 2 inventory (about 30 s), have everyone sketch a sign and scan it (about 30 s) and run a 2-min repair: about 3.75 min. | Fixed: Before class now says "Put day 72's returned pages and tickets on each desk", which leaves 30 s review + 30 s sketch and scan + 2 min repair = 3 min. Minutes are unchanged, so lesson.py's opens_min check (4 = Launch) still holds. |
| d069.md:19, d070.md:18, d071.md:18, d072.md:18 | SOFT | timing | The same warm-up load in a milder form: handing back the returned pages and tickets in class leaves about a minute for the retrieval jot ahead of the 2-minute repair. | Fixed: each Before class now puts the returned pages and tickets (day 69: and the item V draft with its checklist) on desks before class. |
| d069.md:87 | SOFT | lost | The days.csv day 69 note "Link to ELA frogs" (plan field 1: "the same frog words, no shared text assumed") did not appear on the day. | Fixed: Words and supports adds "Link to ELA frogs: use the same frog words; no shared text is assumed." |
| d069.md:29 | SOFT | engine | The retrieval prompt "jots one count with its outcome" is vague for a teacher (it means one item V count, for example 8 of 10 deeper-rooted plants survived). | Later: "jots one count from the day 68 records with what happened (for example, 8 of 10 deeper-rooted plants lived)". |
| d070.md:54 | SOFT | other | The exit is 4 min (two parts), while the s04.md timing table gives day 70 closing 3 and teaching 32. The day has teaching 31. Within a minute. | none needed. The lead may align the s04 table. |
| d072.md:40,48 | SOFT | other | Garbled "one sign for each sign", and P72-3 had no writing moment before it was checked. | Fixed: "one sign of doing well and one of doing poorly for P72-2"; and "Everyone writes [[s04-P72-3]]." |
| d072.md:58 | SOFT | other | Clean-up keeps "sheets on clipboards", but day 72's materials list no clipboards. | Later: "Keep each group's sheet with the chosen spot and recording order." |
| d073.md:22 | SOFT | one-adult | "Bring allergy medicine and a trained adult" and "an adult front and rear" assume a second adult that s04 field 8 does not name. With one adult the day falls to the photo inventory ("short an adult"), which is a valid one-adult route. | Later: "A second adult walks at the rear; with one adult, use the photo inventory. Bring any child's prescribed allergy medicine." |

Counts: 2 FIRM, 7 SOFT. Per day: d069 0 FIRM, 3 SOFT; d070 0 FIRM, 2 SOFT; d071 1 FIRM, 1 SOFT; d072 0 FIRM, 3 SOFT; d073 1 FIRM, 1 SOFT. The warm-up hand-back SOFT is counted on days 69 to 72.

Retrofit verdict per day:
- Day 69, investigation (engage): better. The hare Teach now ends with every board checked and a reteach before the pair sort, and 11 minutes alone carry the day 68 exit group.
- Day 70, investigation (explore): better. Every child shows the hare outcome before the pairs sort, and 12 minutes of solo claims carry the day 69 exit group.
- Day 71, investigation (apply): better (after the fix). The desert claim is shown before the bog pair talk, and item H stays a true 12 minutes alone.
- Day 72, investigation (apply): better. The condition mark is checked before groups choose spots, and the revision of item H alone and the exit group are in a named part.
- Day 73, investigation (evaluate): better. Each child commits a prediction ("mark the page") before the walk. The solo part is thin (5 min) but at the floor, with the day 72 exit group named.

Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: see the section report (DEFAULTS On your own wording, s04 day 72 shows row, s04 field 8 wipes).
Checked / not checked:
- Checked: all five days in full; the part arithmetic for one adult and 30 children on every part (Teach 3-min Show checks, Together checks of every sheet at about 5 s a child, Groups visits 6 x 1 min in 8, the walk, wipes, exits, marking time); keys of X69 to X73, P69 to P73 and item H look-fors; hand-offs against handbacks.csv; safety (no touching of organisms or water, closed shoes, sun, ice, allergies, photo fallback); version headers.
- Not checked: printed side counts (lesson.py: no Chrome); day 74 beyond its warm-up hand-off.
The read found 2 FIRM. Fixed and re-checked:
1. d071.md:48 (and u04-3.md:102): On your own split 8 + 2 + 12.
2. d073.md:18: returned pages put on desks before class, so the 3-minute warm-up holds review, sketch and the 2-minute repair.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose: no line names days 69 to 73; lesson.py check: 0 failures on d069 to d073 and on every piece).

<!-- read-hashes {"day:science-grade-3:69": {"courses/science-grade-3/u04-3/d069.md": "30eafe73fbd9315b"}, "day:science-grade-3:70": {"courses/science-grade-3/u04-3/d070.md": "f8add73264d44c1d"}, "day:science-grade-3:71": {"courses/science-grade-3/u04-3/d071.md": "1c2f98cfd02c5709"}, "day:science-grade-3:72": {"courses/science-grade-3/u04-3/d072.md": "4b7aa84fd6c61b39"}, "day:science-grade-3:73": {"courses/science-grade-3/u04-3/d073.md": "fbe812b8a5477058"}} -->
