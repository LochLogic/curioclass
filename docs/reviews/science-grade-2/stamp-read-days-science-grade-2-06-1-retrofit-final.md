STATUS: PASS
Line: days science-grade-2 60-65

I read days d060 to d065 in full, in order, with the pieces they lean on, against the section plan's Day blocks, the days.csv rows, the items, handbacks and materials rows, ENGINES.md and the course shape. Every day carries `version: retrofit draft 2026-12-15`. Each day agrees with its plan block in parts, minutes, `Show:` and engine and run lines.

The retrofit holds in substance, not just in names:
- Days 60 and 61 (`investigation`) open with real retrieval every child shows (they mark a covering and order design cards; they touch route cards and read a ruler strip).
- Each of those days carries `Show: jot` in the Launch, with a scan of every sketch and a named move.
- They give 8 minutes of solo drawing or recording, with the day 61 small group taken from the X60b arrows.
- Day 62 (`explicit`, the explain day) starts its Teach from the class table. Its `Show: mark the page` has the D rerun behind it, and its 10 minutes alone have the X61b and X61c group.
- Days 60 to 62 each end with an exit every child answers by card, ticket or board, before Clean-up.
- Days 63 and 64 keep the Check shape, with part names and minutes word for word from days.csv check_min.
- Day 65 runs `respond`: a `Show: cards` sort checked against the slips, four 3-minute letter-group turns, 9 minutes of solo bat work and the moth exit.
- No goal, item, source or hand-off was lost. Day 59 to 60 and day 65 to 66 agree with d059 and d066.

The verdict, as found: PASS. I found one SOFT that disagreed with the data (d065 error C) and fixed it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/science-grade-2/u06-1/d060.md:28 | SOFT | timing | Warm-up, 4 minutes: two 2-minute tasks plus asking both questions, reading aloud and modeling the misses is about 30 to 60 s over. | Cut "Ask both questions below without explaining." (the Launch asks them). |
| courses/science-grade-2/u06-1/d060.md:113 | SOFT | other | "Parts: plant, animal, seed, pollen", and line 48 "places the parts", but no picture parts are in materials or print. | List and print four picture parts per child, or say "draw" in place of "places the parts". |
| courses/science-grade-2/u06-1/d062.md:34 | SOFT | timing | Together, 9 minutes: 230 s of 240 s in the seed half without the D rerun (about 30 s more). The dot half is 180 + 60 + 60 = 300 s before the Pip finger check (about 20 s) and any nectar retrace (about 30 s). It runs up to about 1 minute over when D or C is common. | Move the Pip finger check to the start of Partners, or go to Together 10 and Partners 2 here and in the plan. |
| courses/science-grade-2/u06-1/d063.md:43 | SOFT | other | Waiting children "label the sock and flower models on their day 61 and 62 sheets", but those sheets are not in day 63's materials. | Add "their day 61 model sheet and day 62 test and arrow sheet" to the Per child materials. |
| courses/science-grade-2/u06-1/d065.md:27 | SOFT | timing | Returning models, records and tickets to 30 children has no minutes beyond the 3 minutes of reading and the 2 minutes of showing. | In Before class, add "Set each child's model, record and slip at their seat." |
| courses/science-grade-2/u06-1/d065.md:37 | SOFT (fixed) | other | Error C had no whole-class start when many said helping. errors.csv C says "Day 65 repair, whole class for the first 3 minutes". | Fixed: "If many said helping, start here together." added. |
| courses/science-grade-2/u06-1/d065.md:54 | SOFT | engine | "Clean up" is not spelled as the role word `Clean-up`. Respond days may keep their names. | Write `#### 2 min. Clean-up`, and the same in the plan. |

Counts: 0 FIRM, 7 SOFT (1 fixed). Per day: d060 0 FIRM, 2 SOFT; d061 0 FIRM, 0 SOFT; d062 0 FIRM, 1 SOFT; d063 0 FIRM, 1 SOFT; d064 0 FIRM, 0 SOFT; d065 0 FIRM, 3 SOFT (1 fixed).

Retrofit verdict per day:
- d060, investigation (engage): better. The jot guess is scanned and repaired before the lens work, and every child draws both routes alone, then exits.
- d061, investigation (explore): better. There is a repair plus ruler retrieval, a scanned contact sketch, five timed walks a table, and a named small group from X60b.
- d062, explicit (explain): better. The Teach starts from the class table, predictions are scanned, dots are named as pollen only after the trial, and 10 minutes alone have a named group.
- d063, check: same. A clean check, with the window arithmetic shown (5 x 45 s of 240 s).
- d064, check: same. Feedback, revision and windows fit 20 + 12 + 3.
- d065, respond: better. A shown sort of next steps, timed letter groups, 9 minutes of solo transfer, and an exit every child answers.

Items whose printed task or key changed: none

Data fixes for the lead: none

For the layer above:
- s06.md field 4, day 61: the strip is 6 cm there, but 9 cm in materials.csv, the piece and d061. Change the unit plan to 9.
- s06.md U3: exits differ from items.csv, and it has a rotating-six line. Rewrite it from items.csv.
- s06.md U6: pre-retrofit minutes. Update them or defer to the section plan.
- days.csv day 62 note: drop the stale "Fold-in day 62 into day 61" sentence. Say "before the dots are named as pollen", since day 60 already names pollen.

Checked / not checked:
- Checked: every part's minutes (each day sums to 35), the engine order and role words, `Show:` lines and their moves, the IW floors (run 26 of 105 minutes; d062 10 of a 10 floor; d065 9 of 35, at or above 25%), exits against items.csv word for word, keys X60a to X65b and E1 to E12, Tomorrow hand-offs both ways (d059, d066), handbacks.csv slots, safety lines, facts, at-home minutes and the version headers.
- Not checked: the cited sources (not opened); rendered pages (no browser); the Spanish note beyond a skim.

The read found 0 FIRM. Fixed and re-checked: 1 SOFT fix. (1) d065 line 37 and u06-1.md field 4, row C, now match errors.csv (a whole-class C start when many).

Checks after fixes: clean. dayshape report (days and plans, verbose) names none of d060 to d065. lesson.py check shows 0 failures on d060 to d065.

<!-- read-hashes {"day:science-grade-2:60": {"courses/science-grade-2/u06-1/d060.md": "e71fadb1f51931e9"}, "day:science-grade-2:61": {"courses/science-grade-2/u06-1/d061.md": "f0269242a7126abc"}, "day:science-grade-2:62": {"courses/science-grade-2/u06-1/d062.md": "680e38888abfd4f8"}, "day:science-grade-2:63": {"courses/science-grade-2/u06-1/d063.md": "21682bbbc5c95232"}, "day:science-grade-2:64": {"courses/science-grade-2/u06-1/d064.md": "257af00502ffd888"}, "day:science-grade-2:65": {"courses/science-grade-2/u06-1/d065.md": "166501cc6954aa7a"}} -->
