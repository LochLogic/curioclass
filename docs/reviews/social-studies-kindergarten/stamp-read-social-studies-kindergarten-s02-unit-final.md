STATUS: PASS
Line: unit social-studies-kindergarten 02 (trusted final read)

Read docs/courses/social-studies-kindergarten/s02.md in full against the frame's unit 2 row, informed-action and seam lines, the scope's unit 2 section, days.csv days 11 to 19 (with day 41 between 14 and 15), the progression rows ssk-jobs-helping, ssk-story-characters and ssk-class-decision, and the codes named. Header (school days 25 to 32 and 36 to 45), sections, kinds, goals, codes, the day 11 retrieval, the informed action (class-named problem, reasons, agreement, block vote, action, look back about a week on), the K.CC.B.5 bridge and the home-jobs and dignity controls all agree with the layers above. Minutes fit on the twenty-minute route (day 14: 20; day 17: 20; day 18: 20; day 19: 20). The plan had two unsupported claims: it said the local Massachusetts paraphrase of MA.K.T1.3 drops "justice" (the local line names it), and it said Tennessee was "compared through" STANDARD.md, which holds no Tennessee kindergarten content. Both fixed, with the exit-rotation sentence, which claimed each child is heard "about once a week" (six a lesson at two lessons a week is twelve a week).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:23 | FIRM | false claim | "the local paraphrase drops it": data/standards/ma-hss-2018.txt MA.K.T1.3 names justice; it is the progression row that leaves it out | "the progression row ssk-story-characters leaves it out, so this unit teaches it." |
| s02.md:135 | FIRM | unsupported claim | Tennessee "Compared through docs/courses/social-studies/STANDARD.md"; that page holds no Tennessee kindergarten content | "Not yet compared; STANDARD.md names the 2024 revision but holds none of its kindergarten content. No Tennessee coverage is claimed; source to check." |
| s02.md:68 | SOFT | exit | Day 13 exit asks two things (circle the real problem; what should the puppets do before choosing) | One ask |
| s02.md:71 | SOFT | exit | Day 16 exit asks four questions | Keep the in-charge and did-what-they-said asks; move the rule moments to day 19 |
| s02.md:50 | SOFT | assessment | Day 17's "did it help" practice gets written feedback for all thirty, but only fifteen are heard in day 17 conversations; the route for the other fifteen's practice is the exit mark | Say the day 17 exit mark carries the feedback for those not heard |
| s02.md:23 | SOFT | layer above | Progression row ssk-story-characters omits "justice", which MA.K.T1.3 names | For the row's own read |
| s02.md:129 | SOFT | source | read.gov Aesop links: confirm the pages still resolve (Library of Congress site changes) | Link check at the days |
| s02.md:63 | FIRM | arithmetic | "six children a day ... so each child is heard about once a week": at two lessons a week that is twelve a week; thirty children take five lessons | "about once every five lessons" |

Counts: 3 FIRM, 5 SOFT.

For the layer above: progression row ssk-story-characters (data/progressions/social-studies.csv): add "just" to "a character who is fair, caring or responsible", so the row carries all of MA.K.T1.3. Not needed for this plan to pass.
For the layers below: days.csv `check_min` for day 18 (Story 3; Picture responses 8; Revise 3; Conversations 11; Wonder wall 2 = 27) does not match the plan's day 18 minutes (2, 6, 10, 2 on the twenty-minute route) and has no "revise" part in the plan; the day writer should reconcile it.

Checked:
- Header, sections, kinds, goals and codes against days.csv.
- Retrieval (day 11) in field 4; no readiness check needed.
- Informed action against the frame (choice is the class's; plant vote warm-up only; look back about a week on).
- Every end-of-unit item against code parts (MA.K.T1.2, MA.K.T1.3, D2.Civ.7, D2.Civ.11, D4.8); scored only after teaching and feedback.
- Exits fresh and matched to goals; minutes for 30 children.
- Fable source (The Lion and the Mouse, 1919 edition, moral "A kindness is never wasted"); safety and sensitivity flags.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s02.md field 2: justice sentence corrected.
2. s02.md field 10: Tennessee row made honest.
3. s02.md field 5 daily exits paragraph: rotation sentence corrected ("about once every five lessons").
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-kindergarten:2": {"docs/courses/social-studies-kindergarten/s02.md": "78f8625d96ce8a30"}} -->
