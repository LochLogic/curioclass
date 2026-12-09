STATUS: FAIL
Line: unit music-grades-k-to-2 04 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/music-grades-k-to-2/stamp-read-music-grades-k-to-2-s04-unit.md) found 4 FIRM. The fixes were made in the unit plan in the same change and are re-checked in music-grades-k-to-2-s04-unit-final-recheck.md. The full read follows.


Read docs/courses/music-grades-k-to-2/s04.md in full through plan_facts.py, against the frame (unit 4 row, seams, models carried, course-level checks, leave-out and safety rules), the scope and sequence (unit 4 section, end-of-unit and retrieval rules), days.csv days 51 to 64 (every column), the progression rows mu-k-revise and mu-k-perform with their hands-on rows, and the arts context (APPROACH, STANDARD, lens, UNIT-PLAN, plan-arts.md). The Day list matches days.csv word for word; spans, kinds, codes, the critique (day 59) before revision (day 60) and the check (day 63), the concert check timing and the showing all agree with the layers above. As found, the plan had four hard faults: field 4 denied the day 53 retrieval that days.csv and the scope name, the day 64 response time ran to 43 minutes with set-up, the safe-use lines left several singing and playing days without their voice or equipment rules, and Raffi's birthplace read "Cairo, Canada". All four are fixed in s04.md and the plan passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s04.md:32 | FIRM | contradicts layer above | "no retrieval task in its days", but days.csv day 53 `retrieves` = mu-k-invent; mu-k-document, and the scope names "unit 4 day 53 (motifs from unit 3)" | Fixed: "none (days.csv holds no readiness check before this unit; day 53 retrieves unit 3's motifs and picture symbols, mu-k-invent and mu-k-document, as each group takes its motif from the idea bank)" |
| s04.md:88 | FIRM | cannot run in its minutes | Day 64: 15 re-rehearsal + 20 concert + 5 clean-up = 40, with no set-up (3 more = 43), plus "the first 10 minutes of day 64" for any unfinished group on top | Fixed: 3 set-up + 12 re-rehearsal (a group not reached takes its 4-minute turn at its start) + 20 concert + 5 clean-up = 40 |
| s04.md:93 | FIRM | safety | Voice rules listed only for days 52, 54, 56, 62 to 64, equipment only for 51, 55, 57, 63, 64, floor only for 58, 61 to 64; singing and playing days 53, 57, 59, 60, 61 lacked their lines | Fixed: floor "days 57 to 64, whenever groups stand"; voice "every singing day, 52 and 54 to 64"; equipment line adds "no mouth instrument shared" and covers "days 51, 53, 55, and every playing day 57 to 64" |
| s04.md:18 | FIRM | wrong fact | "born 1948 in Cairo, Canada" states a Cairo in Canada | Fixed: "born 1948 in Cairo, Egypt, to an Armenian family, a children's singer in Canada" (as the frame) |
| s04.md:97 | SOFT | clarity | Family note runs leaving out the unit and leaving out singing together, so it reads as if a child who plays a found-sound part has all six ids unclaimed; the plan (line 19) and frame mark that child "the same" | "Families may leave out this unit (then `MU:...` are not claimed this year), or leave out the singing: the child plays a found-sound part or holds the group card and is marked the same." Same in Spanish |
| s04.md:17, 103 | SOFT | product names | Label named ("Folkways / Smithsonian Folkways") in teacher-facing text; the frame says "a folk music archive's label" | Say "a museum archive's label" and keep the link; link the album page https://folkways.si.edu/ella-jenkins/youll-sing-a-song-and-ill-sing-a-song/childrens/music/album/smithsonian instead of the site root |
| s04.md:42, 54 | SOFT | look-for wording | "plays its revised motif cleanly" could be read as neatness | "plays its revised motif from start to finish with the group" |
| s04.md:56 | SOFT | time | Each 4-minute turn holds the performance, five talk items and five table items; tight, but the frame's budget | Keep; section plan should script the talk and table prompts to about 20 seconds each |

Counts: 4 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: section 4.1 should script the day 63 talk and table prompts tightly; the day 53 retrieval needs its 10-minute task written; the self-check sits on day 62 (days.csv), not on the check day as the frame's generic budget says, which is fine.
For the brief: field 4's skeleton line "no retrieval task in its days" is printed even when days.csv carries a same-year retrieval (scripts/unit_skeleton.py ignores same-year `retrieves`): the writer must check days.csv `retrieves` and rewrite the line. Safe-use lines must cover every singing, playing and moving day, not a sample. The respond day's minutes must include set-up.

Checked:
- Day list against days.csv by script (14 rows, every cell).
- Kinds count, day numbers in prose, critique, revision and check order, the concert check in week 32, showing with the family's yes, no child sings alone.
- Ids against the words file lines; each id has a day 63 item; at most two talk items a child.
- Web: Ella Jenkins 1924 to 2024 and the album recorded 1966, added to the National Recording Registry 2007 (folkways.si.edu news page); Raffi born July 8, 1948 in Cairo, Egypt, Armenian family, Companion of the Order of Canada announced December 31, 2025, concert listed at Massey Hall October 2026 (living).
- unitplan.py check: PASS on s04.md.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s04.md:32, field 4 names the day 53 retrieval.
2. s04.md:88, day 64 minutes rebalanced to 3 + 12 + 20 + 5 = 40.
3. s04.md:93, safe-use day lists cover every singing, playing and standing day; no shared mouth instrument added.
4. s04.md:18, Raffi's birthplace corrected.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-k-to-2:4": {"docs/courses/music-grades-k-to-2/s04.md": "9f9865dfa950e732"}} -->
