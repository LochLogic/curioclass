STATUS: PASS
Line: section social-studies-grade-2 7.4 (trusted final read)

Read in full: the section plan u07-4.md and its 15 pieces (opener, day 91 order sheet, exit cards and key for days 91 and 93, day 92 sheet and key, day 93 repair cards and written moves, and the day 94 to 96 check 2 packets, keys, repair cards and self-check strip housed in the folder). Judged against s07.md, days.csv rows 90 to 94, items.csv, wrongs.csv, materials.csv, sources.csv rows 92A and 92B, DEFAULTS.md, UNIT-PLAN.md and the scope's 30-minute core path. As found, 3 FIRM. Pip's wrong examples reused the exits' own cases, which breaks UNIT-PLAN rule 4 and the section's own held-back lines. The day 93 group numbers in field 4 did not match the repair cards. Day 91 ran 39 minutes and gave no 30-minute path, which the unit plan and scope both require. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-4.md:44-46; opener.md:23 | FIRM | rule 4, gives exit away | Pip's H line ("what color the paper is") is a pictured distractor on X91. His B line (the flower picture) is X93's distractor. His D line ("People grow pears here") and its frame ("Growing food matters here because") are X93b's wrong sample and answer. All are shown on the exit's own day. | Pip's lines now come from practice cases: H "Is it a good report?" (K91-1), B the Birchwood visitor's note, D "A bus leaves hourly" (repair card). The D frame is now blank. The opener was changed to match. |
| u07-4.md:44-48 | FIRM | contradicts itself | Field 4 sends H to group 2, B to group 3 and D to group 4 at about 3.5 minutes each. cards-repairs-93.md puts C, H and G in group 1, A and B in group 2, and D and F in group 3, and day 93 gives 4, 4, 4 and 3 minutes. | Changed to groups 1, 2 and 3 at about 4 minutes, and line 48 now reads "about 4, 4, 4 and 3 minutes". |
| u07-4.md:71 | FIRM | contradicts layer above, time | Day 91 totals 39 minutes. s07.md gives day 91 as ten, sixteen, two and two (30 minutes), and the scope requires each lesson to hold at 30 minutes. | Added the unit plan's 30-minute path: ten, sixteen (30 × 30 s = 15 min), two and two. A longer turn moves to 89 or 90, and the six are heard on day 92. |
| u07-4.md:33 | SOFT | self | "Marks once in the last 3 minutes" does not match day 91 (the six heard come after the exit) or day 93 (the exit sits inside the fresh task). | Say "in the exit slot". |
| u07-4.md:35; cards-exits-91-93.md:28 | SOFT | data copy | The E91b wrong answer is "it asks about the paper". wrongs.csv for X91b has "It makes the report longer." | Use the data wrong. |
| packet-assessment.md:20 | SOFT | differs from unit plan | The source strip differs from s07.md field 5. The piece matches ledger rows 92A and 92B and the unit plan does not (see layer above). | None here. |
| key-packet-check-2-day-94.md:20 (E2) | SOFT | key breadth, listed only | Two Letter-only details are not credited: "two days of rain" and "nine boats". | For the blind key reader. Items are not edited. |
| cards-day-96-repairs-and-fresh-tasks.md:14 | SOFT | piece | "Say how each writer knew", but Note 1 gives no way of knowing. | Add "Note 1, by a child at the fair". |
| u07-4.md (field 11) | SOFT | coverage | The day 94 to 96 pieces in this folder are not named by the plan. | Name them under "Not in this section". |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above:
- s07.md day 93 evidence row: change "People grow beans here. A weekly stall sells the beans." to the pears wording, which matches items s07-X93 and s07-X93b.
- s07.md line 86: sixteen minutes holds thirty 30-second showings only if the fourteen first entries fit inside 30 seconds. Either say so, or allow up to 19 minutes within the 40-minute day.
- s07.md field 5 Page I source strip: replace it with the ledger-backed text, which is the strip in packet-assessment.md.
- s07.md field 10: drop "methods paragraph". Ledger row 92A says none was found.
For the layers below: d091.md and d093.md were checked and show none of the old Pip lines. Nothing else.

Checked:
- days, kinds, codes, check_min (5+8+8+4+5 = 30) and the day 92 and 93 totals
- item ownership, and E1 to E19, X91, X91b, X93 and X93b against items.csv and wrongs.csv
- held-back rules
- source strips against sources.csv
- safety and sensitivity: no disclosure required, and a child may pass
- the group arithmetic for day 91: 30 × 0.5 + 14 × 0.25 = 18.5 minutes, which fits 19
- the day 94 to 96 keys
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. Pip's H, B and D lines were changed in u07-4.md field 4 and in opener.md.
2. The group numbers and minutes were changed in u07-4.md field 4.
3. The 30-minute path was added to the u07-4.md day 91 total line.
Checks: unitplan.py PASS u07-4.md; plan.py shows no lines naming 7.4; gate.py found 0 new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:7.4": {"courses/social-studies-grade-2/u07-4/blank-order-sheet.md": "9b54d9615249a2db", "courses/social-studies-grade-2/u07-4/blank-self-check-strip-day-96.md": "baa9befa3791bad3", "courses/social-studies-grade-2/u07-4/blank-written-moves-day-93.md": "e783bd089f223e3d", "courses/social-studies-grade-2/u07-4/cards-day-96-repairs-and-fresh-tasks.md": "984bd7c94fe0d373", "courses/social-studies-grade-2/u07-4/cards-exits-91-93.md": "baba8821f512a2c2", "courses/social-studies-grade-2/u07-4/cards-repairs-93.md": "327a5b5fa6376d09", "courses/social-studies-grade-2/u07-4/key-assessment.md": "daa95d2f2faa64cd", "courses/social-studies-grade-2/u07-4/key-exits-91-93.md": "ac4e7b0bd3fe8350", "courses/social-studies-grade-2/u07-4/key-exits-96.md": "beb544c8cdf36b5b", "courses/social-studies-grade-2/u07-4/key-packet-check-2-day-94.md": "1a9815d044308b5c", "courses/social-studies-grade-2/u07-4/key-packet-check-2-day-95.md": "c2bf2db1aa19a4c7", "courses/social-studies-grade-2/u07-4/opener.md": "8a9bd6bb9b7219e1", "courses/social-studies-grade-2/u07-4/packet-assessment.md": "7285b18553ba94f7", "courses/social-studies-grade-2/u07-4/packet-check-2-day-94.md": "bbe9dda42008fc1d", "courses/social-studies-grade-2/u07-4/packet-check-2-day-95.md": "db29e5b2d883a9d0", "docs/courses/social-studies-grade-2/u07-4.md": "4d7840c8adae3bf3"}} -->
