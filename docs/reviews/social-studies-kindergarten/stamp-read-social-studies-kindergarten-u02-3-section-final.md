STATUS: PASS
Line: section social-studies-kindergarten 2.3 (trusted final read)

Read in full: docs/courses/social-studies-kindergarten/u02-3.md and its six pieces (cards-spare-apron, key-class-book, opener, pictures-class-book, readaloud-lion-and-mouse, readaloud-paper-workshop), judged against s02.md, days.csv rows 15 and 16, items/wrongs rows s02-X15, X16, X16b to X16d, K15-1, P15-1, K16-1, P16-1 to P16-4, the progression row ssk-story-characters, DEFAULTS.md, UNIT-PLAN.md and the lens. The stories are original or a credited public-domain fable (Aesop for Children, 1919, read.gov), retold in new words. The lion's threat is told calmly with a care note, strength is kept apart from being in charge, and appearance is never the evidence. As found, the read had three FIRMs: the error D model answer named the wrong child, the apron exit key credited an action that is not in the picture, and both "if many" repairs were sized at 5 to 10 minutes on days that have no free minutes. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u02-3.md:32 | FIRM | wrong content | The right example reads "Pia ... shared her paper with Isa"; in The Paper Workshop (page 2) Pia shares with Nell, and Teo shares with Isa | Done: "with Nell" |
| courses/social-studies-kindergarten/u02-3/cards-spare-apron.md:23 | FIRM | key contradicts its picture | The key credits "the girl's brush held out", but the picture (line 12) shows her hands empty and no brush | Done: sentence removed (the key for s02-X15 changed) |
| docs/courses/social-studies-kindergarten/u02-3.md:32 to 33 | FIRM | cannot run in its minutes | The D repair (5 minutes) and the E repair (5 to 10 minutes) are both set at the "next opening", but day 16 is 30 minutes and day 17 has only 3 spare minutes | Done: D uses day 16's 3-minute warm-up (already on D) and then a day 19 group; E uses day 17's spare minutes and then a day 19 group |
| docs/courses/social-studies-kindergarten/u02-3.md:11 | SOFT | stale note | "from memory, check the exact lines before the retelling is made"; the retelling now exists with a cited source | Drop the clause |
| docs/courses/social-studies-kindergarten/u02-3.md:25 | SOFT | differs from items | E16 calls the agreeing and following questions "spoken"; items X16c and X16d and the piece make them marks | Say "Mark" |
| docs/courses/social-studies-kindergarten/u02-3.md:24 | SOFT | copy of data | The wrong answer "her apron is pretty" does not match wrongs.csv's "her shirt is pretty" | Use the data wording |
| courses/social-studies-kindergarten/u02-3/pictures-class-book.md:21 | SOFT | caption leads | The page 4 caption "The class agrees ... A rule is made" names the answer to X16c when it is read aloud | Drop "A rule is made" at the next item pass |
| courses/social-studies-kindergarten/u02-3/cards-spare-apron.md:19 | SOFT | prompt leads | "Point to what he did" points to the only boy acting | Say "Point to what someone did" |
| courses/social-studies-kindergarten/u02-3/key-class-book.md:14 | SOFT | wording | "Did what Jun said: Jun" | "Did what they said: Jun" |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: s02-X15 (piece key only; one credited extra answer removed, the right answer unchanged)
For the layer above: none
For the layers below: d015/d016 not opened. The course-wide shape-note baseline applies.

Checked:
- Days, kinds, goals, codes and items 4 and 5 against days.csv and s02; the RL.K.3 lean.
- E15 and E16 stems, keys and wrongs against items.csv and wrongs.csv; the cases are new.
- Pieces: the Paper Workshop pages against items K15-1, P15-1, P16-1, P16-3 and P16-4 (page numbers agree); the fable retelling against the 1919 text as I know it (paw, promise, net, gnawing, the moral "A kindness is never wasted"), with credit and rights note; the care note; respectful, mixed portrayal.
- Minutes: day 15 is 3+3+10+5+6+3 = 30; day 16 is 3+2+8+5+9+3 = 30.
- unitplan.py, plan.py and gate.py.
Not checked: day files. The fable lines were not re-fetched.

The read found 3 FIRM. Fixed and re-checked: 1. u02-3.md:32, Isa changed to Nell. 2. cards-spare-apron.md:23, the nonexistent brush credit removed. 3. u02-3.md:32 to 33, repairs placed in existing minutes and day 19.
Checks: unitplan.py PASS for u02-3.md. plan.py: only the course-wide shape-note lines for days 15 and 16 (baseline). gate.py: 0 failing, 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:2.3": {"courses/social-studies-kindergarten/u02-3/cards-spare-apron.md": "5ea1201fbabe23b2", "courses/social-studies-kindergarten/u02-3/key-class-book.md": "3fa8189ab8dfe1fb", "courses/social-studies-kindergarten/u02-3/opener.md": "5d7ff77fd68e2134", "courses/social-studies-kindergarten/u02-3/pictures-class-book.md": "0b46885db2b9678a", "courses/social-studies-kindergarten/u02-3/readaloud-lion-and-mouse.md": "4c40052546e96620", "courses/social-studies-kindergarten/u02-3/readaloud-paper-workshop.md": "d0f2b9da7cfdf35a", "docs/courses/social-studies-kindergarten/u02-3.md": "cac5325f65a1f4eb"}} -->
