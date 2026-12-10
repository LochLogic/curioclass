STATUS: FAIL
Line: unit theater-grades-k-to-2 02 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/theater-grades-k-to-2/stamp-read-s02-unit-read-gemini.md) found 1 FIRM. The fixes were made in the unit plan in the same change and are re-checked in theater-grades-k-to-2-s02-unit-final-recheck.md. The full read follows.


I read docs/courses/theater-grades-k-to-2/s02.md in full and in the plan_facts view. I checked it against the frame (unit 2 row, Seams, Models carried, year K checks, cross-subject SL.K.6), the scope's unit 2 section, days.csv days 19 to 36 (every column, including day 20's `retrieves` th-k-show), the arts.csv rows th-k-actor and th-k-notice, the four ids' words-file lines, and plan-arts.md "Settled". Days, kinds, ids by day, items, evidence lines, the retrieval prompt and miss, minutes, the troll controls and the showing all agree with the layers above. I found 1 FIRM: the family note, which families read, gave the tale as "Asbjørnsen & Moe, 1859" (Spanish the same). Asbjørnsen and Moe collected it in the 1840s, and 1859 is the date of Dasent's English telling. It is fixed, and the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s02.md:110, 112 | FIRM | wrong fact (family-facing) | "(Asbjørnsen & Moe, 1859, public domain)" dates the Norwegian collectors' tale by Dasent's English edition. | English: "(a Norwegian tale collected by Asbjørnsen and Moe in the 1840s; Dasent's English telling of 1859 is public domain)". The Spanish line was changed to match. |
| s02.md:17, 116, 118 | SOFT | rights page | The rights page is the gutenberg.org home page, plus "browser check". The rights basis is sound. | Name https://gutenberg.org/ebooks/8933 (checked December 10, 2026: "Public domain in the USA", contains "The three billy-goats Gruff", English edition 1859). Drop the browser check from "Still to make". |
| s02.md:106 | SOFT | safe use (hearing) | The pot lid, blocks and stamped hooves have no volume line. The ear-defender and quiet-sound options cover only noise-sensitive children. | Add: "pot lid and blocks tapped softly, never near anyone's ear (days 22, 24, 25, 27 to 34, 36)". |
| s02.md:106 | SOFT | safe use list | The floor line lists days 19, 25 and 28 to 34 and 36. Days 20 to 24, 27 and 32 may stand or stamp for the warm-up and hooves. | Either name those days as seated, or add them to the floor line. |
| s02.md:10 | SOFT | style | "Asbjørnsen & Moe", and slash chains ("big/small", "voice/sound"). | Write them out on the next edit. |
| s02.md:27 | SOFT | builds on | It names `what-if-list` as left by unit 1. That model is not used here, and the frame's Seams row says th-k-actor and th-k-notice start here. | "Starts the th-k-actor and th-k-notice threads (no earlier row); uses unit 1's agreements and freeze signal (retrieved day 20)." |
| s02.md:66 (sample) | SOFT | supplies | The sample "taps two blocks", but the unit's supplies list has no blocks. | Use "taps the pot lid softly". |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: Section 2.1 is 18 days, more than 15. The writer's proposed break into 2.1 (days 19 to 27) and 2.2 (days 28 to 36), which follows days.csv, was a pipeline note in the plan. I removed it and list it here for the lead. Day 35's TH:Re8.1.Ka item asks about the day 26 show nine course days later, as the frame sets. The day rows should show the show again briefly, or keep the day 26 audience card for the child to point to.
For the brief: A work's date in the family note must be the work's own date, not the date of the edition used for its rights.

Checked:
- The Day list against days.csv (word for word); kinds 5/4/6/2/1; ids by day; assessed days 34 and 35; respond day 36.
- The day 20 retrieval, its prompt and its miss; days 40, 56 and 82 retrievals and the day 53 check as named in "Comes back".
- Minutes: 3+5+24+3+4 = 39, 3+24+4 = 31, and 3+5+25+3+4 = 40.
- Web: Project Gutenberg ebook 8933, Popular Tales from the Norse (public domain in the USA, contains the tale, first English edition 1859).

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Field 9: the English and Spanish family note now dates the tale correctly.
2. To stay under the word cap, I removed the "Proposed section breaks" pipeline note (now under "For the layers below").
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.
<!-- read-hashes {"unit:theater-grades-k-to-2:2": {"docs/courses/theater-grades-k-to-2/s02.md": "227b15f18cbc5d0d"}} -->
