STATUS: PASS
Line: unit library-and-research-skills-grade-3 4

Lead read of Research teams (days 21 to 28, section 4.1). I read s04.md in full with its rendered facts against the frame row, the scope's unit 4 section and course-level checks, the eight days.csv rows, the four owned library rows and their one-hop neighbors, the seven named AASL phrases, APPROACH.md, the lens and UNIT-PLAN.md. I first read the three contributor reports. Their fixes to s04.md text all still hold. The three FIRMs they left open all come from generated lines that scripts/unit_skeleton.py writes into the rendered view, not from s04.md: the "begun here; owned later" label on ~AASL.VI.B.2, the day 23 time line telling the writer to fit the observation into the note's eight minutes, and the partial supply-day list. As found, s04.md did correct the ownership in its own prose, but never spoke to the eight-minute line, so the rendered plan contradicted itself on day 23 timing. I added one sentence for each point in s04.md, so the plan text now settles both, and I list the renderer fix for the layer above. Every other part of the plan holds: the day list matches word for word, the arc runs on a closed pond set with search, comparison and credits, the card is withdrawn before both checks, the items use new cases with keys, look-fors and samples, and the times fit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:19 (with rendered field 2) | FIRM | Standards ownership | The rendered field 2 labels ~AASL.VI.B.2 "begun here; the full expectation is owned and assessed later". The owner is g2-credit-line in grade 2, and the scope calls this review. The plan prose said "reviews grade 2 ownership" but never said the generated label was wrong. | Fixed: "~AASL.VI.B.2 is owned in grade 2 (`g2-credit-line`), not later, and is review here". Renderer fix for the layer above. |
| s04.md:50 (with rendered field 5) | FIRM | Assessment time | The rendered day 23 time line says to fit the 2 items into the note's eight minutes. Seven teams at 3 minutes need 21. The note's 8 are for setup and exit (3 + 21 + 5 = 29). | Fixed: added "The eight minutes the day 23 note names hold setup and the exit only, never the observation." Renderer fix for the layer above. |
| rendered field 8 | SOFT | Mechanical list | "Days whose notes or goals name tools or supplies: 26" is a keyword hit list. Days 21, 23 and 28 also use sheets, cards and covers. Field 8 prose lists them all. | Renderer: label it as keyword hits or drop it. |
| rendered field 5 | SOFT | Layout | Both generated time lines (2 rows and 6 rows) print above the day 23 header, so the day 28 line sits apart from its day. | Renderer: print each time line under its own day header. |
| s04.md:13 | SOFT | Wording | "Luz counted two at the gate" never says what was counted. | "Luz counted two puddles at the gate." |
| s04.md:64 (goal map, day 21) | SOFT | Exit case | The exit (Lu counted, Eli sketched) mirrors the model (Luz counted, Teo sketched). | Give Eli a different contribution, such as comparing the spacing of two tracks. |
| s04.md:15 | SOFT | Teaching before check | Day 28 asks what to do about a copied sentence. Day 24 models "a sentence from notes with credit" but never names a copied line turned into own words. Grade 2 taught own words with credit, so the item is still fair. | "Model a sentence in one's own words from notes, with credit, beside a copied line." |
| s04.md:34 | SOFT | Label | Its column is headed "(days.csv)", but the row's text "g3-key-words and g3-notes-in-boxes" paraphrases the day 22 goal and is not copied from it. | Quote the goal's "notes in boxes and a short search plan as review". |
| s04.md:85 (family note) | SOFT | Field content | The skill's name ("research teams") is not stated in the family note. | Open with "In Research teams, we report...". |

Counts: 2 FIRM, 7 SOFT.

For the layer above: none in frame, scope, days.csv or progression rows. They agree. The shared renderer, scripts/unit_skeleton.py (not a plan layer, and not mine to edit), needs these changes: (1) at about line 1770, when a "~" code's untilded owner row sits in an earlier grade, print "(review; owned in grade N by <row>)" instead of "begun here; the full expectation is owned and assessed later" (here ~AASL.VI.B.2, owned by g2-credit-line). Keep the later-owner text for ~AASL.I.D.4 (g5-search-log-look-back). (2) At about line 2026, do not print "The note budgets its own minutes (...): fit the items to those" when the day's goal itself names the item minutes (day 23 goal: "about 21 minutes"), or say what the note's minutes hold. (3) Make field 8's supply-day line say it is a keyword list. These three caused all three contributor FAILs.
For the layers below: none.

Late leans: none fall in unit 4. The pack flags only units 1 and 3.

Checked:
- Day list against days.csv, word for word (script). Day span, single section 4.1, kinds, goals, codes, check days 23 and 28, respond day 27, retrieval days 22 and 23, item owners.
- Frame and scope: owned codes, VI.B.2 review and I.D.4 begun, host and stand-alone question, card schedule, SEL talk turn, candidates kept, the three-part end assessment, the day 29 class count, the day 30 12/12/5 split, and the scope's 30-minute path (day 23: 2 + 21 + 3 = 26, day 28: 22 + 4 = 26).
- Times at about 30: day 22 (5 + 10 + 9 + 5 = 29), day 23 (3 + 21 + 5, 5-child team 5 x 2 x 15 s + 30 s = 3 min, waiting card 5 + 10 + 3 = 18), day 24 reteach (10 + 4 + 6 + 4 + 5), day 26 (5 + 6 + 12 + 6), day 27 (3 + 17 + 5 + 4), day 28 (8 + 2 + 12 = 22, + 5 + 2 = 29), 60 slips at 15 s = 15 minutes.
- Six invented sources against every sample answer (frog, snail, beetle cases). Spinner key (4 > 2 + 1). Source-list keys in title, author, year, kind order. The display credits in prose, so no model order shows.
- Safety: closed paper set, no open search, stop rule, privacy, disclosure and harm procedure, no predation, teacher-mixed teams, private copying help, screened slips, makers recorded (C12). Every field APPROACH.md names is present. No DEFAULTS.md for this course. No outside facts needed checking, so I made no web fetches.
- unitplan.py check: PASS s04.md before and after. No unit 4 section-file lines.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s04.md:19 (field 2) now states that ~AASL.VI.B.2 is owned in grade 2, not later, and is review here.
2. s04.md:50 (field 5) now states that the day 23 note's eight minutes hold setup and the exit only, and that the observation takes 21.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:library-and-research-skills-grade-3:4": {"docs/courses/library-and-research-skills-grade-3/s04.md": "6b7ef39cc2eabffd"}} -->
