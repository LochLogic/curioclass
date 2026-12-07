STATUS: PASS
Line: unit english-language-arts-grade-5 03 (trusted final read)

Read docs/courses/english-language-arts-grade-5/s03.md in full against the frame's unit 3 row, seams, models, checks and cross-subject lines, the scope and sequence's unit 3 section, text record, writing ledger, weekly word sequence and evidence key, days.csv days 84 to 123, the filed texts g5-u3-01 to 06 and the unit 3 companions, and the context files. Day span, sections, kinds (13, 16, 11), assessed days and codes, word lists, foundational sequence, check-day minutes and sensitivity controls agree with the layers above, and every teaching-exit key checked against the filed texts holds. As found, the plan failed on seven FIRMs: three closing-coverage anchors that do not match the items they reuse, a stale "to write" status for texts that are filed and that the plan's own exits quote, a false "complete in field 5" claim for 02, a cold-check text that differs from the filed one, and a non-US spelling in a model answer. All seven are fixed in s03.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:299 | FIRM | wrong key | L.5.2b reuses the day 100 edit, but its Meets anchor ("After the opening, readers discussed the text.") is not the day 100 sentence ("When the game ended readers still had questions.") | Meets: "When the game ended, readers still had questions." |
| s03.md:300 | FIRM | wrong key | L.5.2d anchor marks "Opening the Archive"; the day 100 item's title is *Looking Back at 1947* | "italicize or underline Looking Back at 1947" |
| s03.md:283 | FIRM | wrong key | L.5.4a reuses the day 94 exit, but its anchor judges "interschool", a word from the separate exercise issued after the exit; the exit asks about interaction | Meets: visitors pooling contributions to support jailed activists clarifies interaction as actions between people that affect one another |
| s03.md:234, 398, 406 | FIRM | contradiction with the layer above and with itself | Field 10 and the day 99 talk call 01, 03 to 06, the talk, the model and the word card "proposed, to write" and say originals "remain unseen", but ela-texts.csv and the scope list them as written/on file, and the plan's exits cite their lines | Status changed to written and filed, with actual word counts (15,079; 615; 591; 896, 892, 879; 592; talk 191; model 194; card 174); "Unfinished" now lists measures, expert complexity reads and the key read |
| s03.md:400 | FIRM | claim not supported | "02 ... complete in field 5", but field 5 prints only an earlier wording of 02's first section; day 99's exit uses the second section (02:30, 32) | "filed whole, 319 words, as g5-u3-02 (field 5 prints only an earlier wording of its first section; the filed text governs)" |
| s03.md:216 | FIRM | contradiction with filed text | C4 and its key say "feeding rota"; the filed g5-u3-check-c says "feeding schedule" (rota is also not US usage) | "feeding schedule" in C4 and in the key |
| s03.md:80 | FIRM | wrong content (US spelling in a model answer) | 88E Meets reads "They practised yesterday" | "They practiced yesterday" |
| s03.md:242 to 270 | SOFT | references | Every "NN, line" reference sits three lines before the filed line (06, 32 is file line 35; 01, 92 is file line 95); consistent across the plan and u03-1 | Confirm the numbering convention (or the renderer) once for the course |
| s03.md:56 to 68 | SOFT | retrieval | The "Earlier rows this unit assumes" table is empty, and the retrieval table names no task for days.csv `retrieves` on days 111 to 123 (e4-informative, e4-fluency, e4-discussion, e4-writing-process, e4-writing-tasks, same-year e5 rows) | Add one short task each inside existing minutes (most already sit in partner rereading, word study and discussion) |
| s03.md:321 | SOFT | exit fit | Day 98 goal map says match/recognize reasons to points, but the day 98 exit asks about the two accounts (RI.5.6) | Add one reason-to-point match from 02 to the exit, or change the goal-map row |
| s03.md:243, 248, 251 | SOFT | one ask | Several exits ask four or five questions | Keep one ask, move the rest to the lesson |
| s03.md:276 to 301 | SOFT | assessed days | Closing coverage records 24 codes on day 122 that days.csv day 122 does not list (record-only reuse); the scope says a code absent from the day row is not assessed that day. s02 uses the same pattern | Label them as reused earlier scores dated to their source days, or have the scope state the convention |
| s03.md:226, 303, 386 | SOFT | setting | A home-setting paragraph (parent as lead judge, co-op listener, "one child") sits inside a 30-child classroom plan | Mark it as the home variant |
| s03.md:27 | SOFT | wording | Text set says 02 is read on day 101; day 101 uses the cold set C | "02 on days 97 to 99" |

Counts: 7 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: u03-1 and later sections use the same three-line-short text references (for example sidebar A as 01:472, file line 475); sections 3.6 to 3.9 should carry the short retrieval tasks for the days.csv `retrieves` on days 111 to 123.

Checked:
- Day span 84 to 123, sections and their days, kinds and counts, assessed days and codes against days.csv
- Check-day minutes against days.csv check_min (88, 95, 101, 108, 110, 116, 117, 118, 121, 122, 123), with item minutes adding up
- Word lists weeks 17 to 25, foundational sequence and pattern-check days 90, 105, 120 against the scope
- Writing products P6 and P7, formal discussion days 93, 103, 120, and the scope's unit 3 assessment and closing design
- Every teaching-exit key against the filed g5-u3-01 to 06 lines, and C, D, sidebars A, B, B2 against their filed texts
- Facts: Robinson's tryout, Jersey City game, 1947 debut, Doby, Jethroe, Green 1959, Campanella and Newcombe, 1949 testimony and player count (checked against the cited ECU page), Army training, court-martial, Hall of Fame 1962, the bank, Frank Robinson 1975; Clemente, Rudolph and Abbott dates and awards
- Sensitivity: no slurs, no role play, own identity terms, segregation previewed, family note; text-dependence arithmetic (80 of 98)
- unitplan.py check

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:299, L.5.2b anchor now matches the day 100 sentence.
2. s03.md:300, L.5.2d anchor now names *Looking Back at 1947*.
3. s03.md:283, L.5.4a anchor now judges interaction from the day 94 exit.
4. s03.md:234, 398, 406, text status changed to written and filed, with actual word counts; "Unfinished" narrowed to measures and reads.
5. s03.md:400, 02 now points to the filed whole text and says the field 5 copy is an earlier first-section wording.
6. s03.md:216, C4 and its key now say "feeding schedule", as the filed text does.
7. s03.md:80, "practised" changed to "practiced".
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-5:3": {"docs/courses/english-language-arts-grade-5/s03.md": "396678192d78082c"}} -->
