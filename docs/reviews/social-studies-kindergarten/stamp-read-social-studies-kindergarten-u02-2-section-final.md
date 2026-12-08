STATUS: PASS
Line: section social-studies-kindergarten 2.2 (trusted final read)

Read in full: docs/courses/social-studies-kindergarten/u02-2.md and its six pieces (cards-class-problem-spots, cards-count-plan-step, cards-cushions-problem, opener, pictures-cushion-puppets, pictures-paper-box-puppets), judged against s02.md, days.csv rows 13 and 14, items/wrongs rows s02-X13, X14, E2, E3, P13-1, K13-1, P13-2, P14-1, the progression row ssk-class-decision, DEFAULTS.md, UNIT-PLAN.md and the lens. The informed action is the class's own choice, safety and access are never put to a vote, and dissent is recorded without blame. The exit cards are new and match their keys. As found, the read had five FIRMs: an error example whose "right" side repeated the error; a wrong-answer letter that contradicted wrongs.csv; a day 14 part where 30 children each speak in 5 minutes; repairs squeezed into 2 and 3 minutes when the unit plan sizes them at 5 to 10; and the opener contradicting the plan on how the problem is chosen and when the class votes. All five are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u02-2.md:37 | FIRM | wrong content | Error J's right example "We picked it, so we are done" says the same as the error | Done: "We picked it; now we have to do it, starting with the first step." |
| docs/courses/social-studies-kindergarten/u02-2.md:27 | FIRM | copy of data differs | E14's wrong answer "circles doing the step before the count" was labeled J; wrongs.csv s02-X14 labels it x, "order of steps; no register letter" | Done: label changed to match wrongs.csv |
| docs/courses/social-studies-kindergarten/u02-2.md:67 | FIRM | cannot run in its minutes | "Each child offers 'I want ___ because ___' through a puppet" inside the 5 minutes that also hold both proposals: 30 children at about 10 seconds each is 300 seconds, the whole part | Done: partners tell each other (a puppet may speak for a child) and the teacher hears three aloud |
| docs/courses/social-studies-kindergarten/u02-2.md:52, 66, 34 to 37 | FIRM | cannot run / contradicts unit plan | The A/H repair ran "inside these 3 minutes" (day 13), the G repair "inside these 2 minutes" (day 14), and the B/J/I repairs inside day 15's 3-minute reopen or "up to 5" minutes. s02 field 6 sets 5 to 10 minutes, and days 13, 14 and 15 are already 30 minutes | Done: the G repair is the 5-minute two-proposals part (puppets give reasons first); the H, B, I and J repairs go to day 19 groups (s02 allows the next opening or day 19); day 17 keeps dissent beside the plan for everyone |
| courses/social-studies-kindergarten/u02-2/opener.md:16 | FIRM | pieces contradict plan | "Children count hands to choose which problem to fix first", but the plan has each child drop a block in a cup; the opener also had every child vote with blocks after the revision, but the plan has no block vote when all accept the revision | Done: the opener now matches the plan (blocks in cups; count hands if everyone accepts, blocks if anyone still disagrees) |
| docs/courses/social-studies-kindergarten/u02-2.md:7 | SOFT | layer wording | "If every child accepts it, no vote is needed: say so and count hands" sits beside s02's "even when confirming agreement". It is allowed by days.csv ("blocks or hands"), but counting hands is itself a vote | Say "confirm it with a show of hands" |
| docs/courses/social-studies-kindergarten/u02-2.md:26 | SOFT | weak exit | E13's mark is passable by elimination: the distractors (a crayon, a ball) are not classroom places, and the cushion story names the problem | A future pass could use a distractor that is a place with nothing wrong |
| docs/courses/social-studies-kindergarten/u02-2.md:66 to 72 | SOFT | differs from unit plan's 20-minute split | The section uses 30 minutes with its own split; s02 field 5 gives a 20-minute split | Both are inside the frame; no action needed |
| courses/social-studies-kindergarten/u02-2/opener.md:12 | SOFT | wording | "votes with blocks" is unconditional | Say "votes with blocks if still apart" |

Counts: 5 FIRM, 4 SOFT.

Items whose printed task or key changed: none
For the layer above: none (s02 field 2's "even when confirming agreement" could say "a show of hands confirms it", so the section's hands route is plainly allowed; this is optional).
For the layers below: d013/d014 not opened. If d013 or d014 print the old 2- or 3-minute repairs or "each child offers ... through a puppet", they should follow the plan. The course-wide shape-note baseline applies.

Checked:
- Days, kinds, goals, codes and items 2 and 3 against days.csv and s02; the K.CC.B.5 bridge as a lean only.
- E13 and E14 stems, keys and wrongs against items.csv and wrongs.csv; the cases are new (cushions; a reading-corner count).
- Pieces: the teaching story (the agree-before-vote path), the cushions exit story, the problem cards (no person shown as the cause), the count/plan/step cards and their key.
- Safety: proposals are checked for safety and access; no vote on rights or safety; no child singled out.
- Minutes: day 13 is 3+5+8+7+3+4 = 30; day 14 is 2+5+4+5+7+1+6 = 30, and every part is now runnable.
- unitplan.py, plan.py and gate.py.
Not checked: day files.

The read found 5 FIRM. Fixed and re-checked: 1. u02-2.md:37, J right example. 2. u02-2.md:27, wrong-answer label. 3. u02-2.md:67, partners plus three heard. 4. u02-2.md:34 to 37, 52 and 66, repairs placed where minutes exist. 5. opener.md:16, problem choice and vote route.
Checks: unitplan.py PASS for u02-2.md. plan.py: only the course-wide shape-note lines for days 13 and 14 (baseline). gate.py: 0 failing, 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:2.2": {"courses/social-studies-kindergarten/u02-2/cards-class-problem-spots.md": "f2deece8907570bd", "courses/social-studies-kindergarten/u02-2/cards-count-plan-step.md": "ef045a7897c69ce7", "courses/social-studies-kindergarten/u02-2/cards-cushions-problem.md": "e2362ccda147058e", "courses/social-studies-kindergarten/u02-2/opener.md": "2f349f6dd07955f4", "courses/social-studies-kindergarten/u02-2/pictures-cushion-puppets.md": "c95bbeab80d3eef8", "courses/social-studies-kindergarten/u02-2/pictures-paper-box-puppets.md": "e376e21b11950cce", "docs/courses/social-studies-kindergarten/u02-2.md": "bac1f00766a8bb16"}} -->
