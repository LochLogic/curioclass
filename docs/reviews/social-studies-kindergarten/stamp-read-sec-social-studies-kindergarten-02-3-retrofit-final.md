STATUS: PASS
Line: section social-studies-kindergarten 2.3

Read cold: docs/courses/social-studies-kindergarten/u02-3.md in full and its six pieces (opener, readaloud-paper-workshop, readaloud-lion-and-mouse, cards-spare-apron, pictures-class-book, key-class-book), against s02.md in full, days.csv rows 15 and 16, items.csv rows s02-X15, s02-X16 to X16d, s02-K15-1, s02-K16-1, s02-P15-1 to P15-3, s02-P16-1 to P16-5, s02-E4, s02-E5, DEFAULTS.md, the frame's unit 2 and course-wide lines, ENGINES.md, LESSON-DAY.md, UNIT-PLAN.md (section fields, rules) and AGENTS.md. The retrofit put both `## Day` blocks on the `sources` engine with role-word parts in order (Warm-up, Teach, Together, On your own, Partners on day 15, Exit ticket), 30 minutes each, a `Show: mark the page` in Together with a scan-and-retry move, On your own at 5 minutes (floor 5) with the small group named from the last exit, and Teach at 7 and 8 minutes (cap 8). Field 3 exits match the unit plan's exit table word for word in substance; the Aesop facts and the 1919 moral are right. One FIRM found in the plan's day 16 exit line (same fault as the day), fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u02-3.md:62 | FIRM | timing, one-adult | Day 16 exit: four marks per child with tokens, recorded before clearing, plus six heard, in 6 minutes. Arithmetic: read 5 captions about 75 s; 4 prompts at about 40 s = 160 s; recording 30 children x 4 token marks = 120 marks at 2 s = 240 s; six heard at 20 s = 120 s; total about 595 s (10 min) for 6 min. | Fixed: "Children circle on their own pages, collected and recorded after class; a token only for a child who cannot circle, recorded at once. Hear six privately." Now about 75 + 160 + 120 = 355 s, inside 6 min. Item stems already say "circle". |
| docs/courses/social-studies-kindergarten/u02-3.md:39; opener.md:29 | SOFT | other | "Two sets of six scene cards (twelve)" for the class, while day 15 prints six scene pictures per child and day 15 Partners needs 15 pair cards. | Say "six scene pictures per child (the day's print line)". |
| docs/courses/social-studies-kindergarten/u02-3.md:9; readaloud-lion-and-mouse.md:52 | SOFT | content | The soft retelling of page 4 says "the lion held her paw" / "held the mouse's paw"; the lion held the mouse under his paw. | "the lion held the mouse under his paw, then let her go". |
| courses/social-studies-kindergarten/u02-3/pictures-class-book.md:21 | SOFT | key | Page 4 caption, read aloud, ends "A rule is made.", which says the answer to s02-X16c before it is asked. Not printed on the child's picture, so SOFT. | Cut "A rule is made." from the caption. |
| courses/social-studies-kindergarten/u02-3/readaloud-paper-workshop.md:24 | SOFT | content | Teo "shares out the extra paper" from other children's piles without asking: the fair act is modeled in a way that brushes error H (taking others' materials without asking). | Add: "'Can we share our extra?' Teo asks. The others say yes." before he shares it out. |

Counts: 1 FIRM, 4 SOFT.
Items whose printed task or key changed: none (s02-X16 to X16d are marked by circling, as their stems already say).
Data fixes for the lead: none.
For the layer above: none.
For the layers below: d016 exit (same timing fault as the plan line, fixed in the day); d016 At home "who decides what to play at recess" is a weak in-charge example (SOFT, days report).
Checked / not checked:
- Checked: every field against UNIT-PLAN's section fields; field 3 against s02 exits 15 and 16; field 4 next-opening actions against the days' warm-ups; field 6 against d015 and d016 part by part (minutes, roles, Show:, small group); rule 4 (apron and class book are new cases); Aesop text and moral against the 1919 edition (from memory of read.gov's text, the plan itself marks it "check the exact lines"); safety (round-tip scissors only in the story; no enactment of the lion's hold; care note for disclosure).
- Not checked: art (not yet made); the sensitivity read (not yet held, as the plan says).
The read found 1 FIRM. Fixed and re-checked:
1. u02-3.md:62, day 16 exit line: tokens recorded before clearing replaced by circles on each child's page, collected and recorded after class; six heard kept.
Checks after fixes: clean (dayshape report and --plans name no day of this section; lesson.py: 0 failures on every u02-3 file).

<!-- read-hashes {"section:social-studies-kindergarten:2.3": {"courses/social-studies-kindergarten/u02-3/cards-spare-apron.md": "5ea1201fbabe23b2", "courses/social-studies-kindergarten/u02-3/key-class-book.md": "3fa8189ab8dfe1fb", "courses/social-studies-kindergarten/u02-3/opener.md": "5d7ff77fd68e2134", "courses/social-studies-kindergarten/u02-3/pictures-class-book.md": "0b46885db2b9678a", "courses/social-studies-kindergarten/u02-3/readaloud-lion-and-mouse.md": "4c40052546e96620", "courses/social-studies-kindergarten/u02-3/readaloud-paper-workshop.md": "d0f2b9da7cfdf35a", "docs/courses/social-studies-kindergarten/u02-3.md": "54122272723d0534"}} -->
