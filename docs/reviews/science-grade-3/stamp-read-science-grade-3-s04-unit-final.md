STATUS: PASS
Line: unit science-grade-3 04 (trusted final read)

Read cold: docs/courses/science-grade-3/s04.md in full, against the frame (unit 4 row, seams, models, cross-subject, course-level check 2), the scope and sequence (unit 4 section, earlier-grade rows, checks, materials, shorter path), days.csv days 58 to 81, and progression rows s3-animal-groups, s3-variation-advantage, s3-habitat-survival with one hop to s1-parent-offspring, s1-parts-mimic and s2-habitat-diversity. As found, the plan's storyline, timing (every teaching, check and respond day sums to 45), safety controls, sources and assessments were sound, but it failed on four FIRMs: field 4 denied the day 58 readiness check and day 60 support that the frame, scope, progression and days.csv all place, and called s1-parent-offspring "last used grade 2"; the generated day list row 60 no longer matched days.csv; item V's Meets answer named sunflowers for a barley record; and item V's scoring components carried only the day 68 counts while being declared the key for the day 75 fresh work. All four are fixed in s04.md; verdict after fixes PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:40 | FIRM | contradicts layer above | Field 4 said "Retrieval only: days.csv holds no readiness check before this unit", but frame, scope, progression s3-animal-groups and days.csv day 58 (assess = readiness) give unit 4 readiness on s1-parent-offspring in day 58's last ten minutes; no item existed | Replaced with a "Given: day 58" line quoting the days.csv note, one readiness item (new duckling signal/response case, key, serves 4.1 day 60) and a ten-minute administration and use paragraph |
| s04.md:56 | FIRM | contradicts layer above | Day 60 row called the work "Retrieval: s1-parent-offspring (last used grade 2)"; frame and scope: last taught grade 1, day 60 is one-lesson support after readiness | Row now reads "One-lesson support on s1-parent-offspring from day 58 readiness (last taught grade 1)" |
| s04.md:186 | FIRM | data mismatch | Generated day list row 60 note was stale against days.csv | Note replaced by hand with the days.csv text (plan.py tables would also rewrite s03 and s05) |
| s04.md:84 | FIRM | wrong key | Item V is a barley record but the Meets answer said "deeper-rooted sunflowers", and the Does-not answer "The sunflower and bird" | "sunflowers" to "barley plants"; "sunflower" to "barley" |
| s04.md:84 | FIRM | wrong key | Components that "score the day 75 fresh work" named day 68 counts only (eight versus three, seven versus two, six versus one); the day 75 case has seven/two, six/three, five/one | Components now name each record's counts: survival (roots 8 v 3; waxy leaves 7 v 2), mate-finding (plumes 7 v 2; calls 6 v 3), reproduction (6 v 1; 5 v 1) |
| s04.md:18 | SOFT | source | Frame asks for one documented tundra site with its temperature, snow cover and food supply; the plan names no site or record for the winter conditions, and the hare reference is Lepus arcticus (not native to Alaska) while the musk ox references are Alaskan parks | Name one site and its dated public record (source to check) and pick a hare that lives there |
| s04.md:122 | SOFT | layer above wording | Frame and cross-subject row: "Label the invented heron counts out of ten as graph practice"; day 61 practice reads "hunting counts on bar graphs" without naming them invented practice counts | Say "invented heron counts out of ten, labeled practice, beside the qualitative wolf result" |
| s04.md:159 | SOFT | cost | $25 sits at, not under, the frame's "under about 25 dollars" and is five times the scope's planning allocation of 5 | Trim contingency or say why |
| s04.md:155 | SOFT | logistics | Scored unit 4 papers return on course-level respond day 81, three days after the unit 4 response, adding load to a day already full | Return them at day 78's opening or state the day 81 minutes |
| s04.md:80 | SOFT | item | Day 77 stem states each organism's outcome (new leaves, loses leaves, cannot remain), so the three judgments are close to read off | Give observations, not outcome words, for one of the three |

Counts: 5 FIRM, 5 SOFT.

For the layer above: none
For the layers below: s03.md day list row 58 still says "No readiness check today: unit 4's earlier rows were all used in grade 2" (stale against days.csv; s03's own read). Section plans not opened.

Checked:
- Day span 59 to 78, sections, kinds, goals, codes, assessed days 75 to 77, respond day 78, weather days, day 72/73 candidate, against frame, scope and days.csv
- Readiness day 58, support day 60, retrievals 59 and 64, against progression handoffs
- Storyline: tundra anchor, question board grouping, model revisions on days 59, 62, 64, 66, 68, 69, 73, consensus 74
- Every exit and assessment item: one ask, new case, kind matches verb, after teaching; keys and error letters
- Minutes for every day (arithmetic all 45), check_min match
- Safety: camouflage game, outdoor day, weather log, allergies; sensitivity limits
- Sources: wolf group-size result, thorns, house finch, musk ox condition, wood frog, saguaro, penguin, meerkat
- unitplan.py check

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. Field 4: "Retrieval only" line replaced by "Given: day 58" line, readiness item table and ten-minute paragraph (s04.md:40 to 46).
2. Field 4 day 60 row relabeled as one-lesson support from day 58 readiness, last taught grade 1.
3. Day list row 60 note set to the days.csv text.
4. Item V Meets and Does-not answers: sunflower to barley.
5. Item V scoring components carry both records' counts.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-3:4": {"docs/courses/science-grade-3/s04.md": "56b16bf19c60e1b6"}} -->
