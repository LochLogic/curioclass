STATUS: PASS
Line: section english-language-arts-grade-1 3.3

I read the section plan docs/courses/english-language-arts-grade-1/u03-3.md in full, all 9 piece files in courses/english-language-arts-grade-1/u03-3/ (opener, cards-exits-87-89, cycle-13-sample-words, flamingo card, foot sheet, observation sheet, observation grid, question cards, repair note), and the pages the days use: texts g1-u3-01, g1-u3-02 and g1-u3-cr13. I checked them against the s03 unit plan, the days.csv rows 87 to 89, and items.csv, wrongs.csv, handbacks.csv and materials.csv rows for these days. I also checked DEFAULTS.md and ENGINES.md. The plan agrees with the data on days, kinds, goals, exits, owned items and wrong answers. I found 6 FIRM faults in the plan and pieces: one content, one timing, two exit-reuse, two one-adult. All are fixed in place. No FAIL line remains in daycheck or dayshape.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-3.md Day 87 Together: map and blend | FIRM | content | Defines a rabbit word as "two parts ... that are not words". Rabbit (rab-bit) and napkin (nap-kin) have parts that are words, so the definition is false. | Now "that are not two words joined". |
| u03-3.md Day 87 Together: map and blend | FIRM | timing | Six sort cards at about 25 s each is 2.5 min. Four chain words at "about two minutes a word" is 8 min. Adding about 30 s of review gives 11 min in a 10-minute part. | Now "About 90 seconds a word": 2.5 + 6 + 0.5 = 9 min, 1 min of slack. |
| u03-3.md Day 88 Together: print and dictate | FIRM | handoff | The practice sentence "Pat ate a hotdog." is the exit sentence verbatim (s03-X88-F). Its word "ate" is a silent-e word, and the unit plan teaches a_e on day 94. | Practice sentence is now "Dad has a red pen." (P p, D d; a and has are mapped). The exit is unchanged. |
| u03-3.md Day 88 Rotation | FIRM | one-adult | At the table, 15 children wait while one is heard at 30 s each (7.5 min). The waiting 14 had no named work. | Added: waiting children build today's words or whisper-read Pam's Backpack until their turn. |
| u03-3.md Day 89 Groups: return and repair | FIRM | one-adult, timing | Groups not with the teacher had no named work during 4 + 3x2 min of models. Return, match marks (about 2 min), 4, 6 and 8 min of retry came to exactly 20 min, with no time for moving between groups. | Groups seated by letter and notes on desks. Waiting groups say the displayed step to a partner. Retry is 7 min: 2 + 4 + 6 + 7 = 19 min. |
| u03-3.md Day 89 Together: print and dictate; On your own: a fresh case; question-cards-day89.md | FIRM | engine (exit reuse) | (a) The practice sentence "The robot can nod." is the exit sentence verbatim (s03-X89-F). (b) The question card "moving through air" works Wings in Motion, which is the exit's article (s03-X89av2, s03-X89bv2, Round Wings Flap). | (a) Practice sentence is now "The frog can run." (b) Card is now "staying dry" ("Which part helps a duck stay dry?", answered in Feathers for Water). The cards use three articles and Wings in Motion is held for the exit. |
| u03-3.md section 11 | SOFT | other | "Still to make" listed the goose drawing, the kestrel card and the cycle 14 reader pages, none of which any 3.3 day uses. It omitted the umbrella practice case and the question cards. | List rewritten to match the pieces. |
| u03-3.md day 87 to 89 Foundations | SOFT | other | The exit words hilltop, hotdog and robot are also worked in that day's chain or dictation. Dictating a taught word is the unit's "spell a taught word" task, so this is a choice, not a fault. | Not changed. A held-out exit word would be a data change to the X8x-F rows. |

Counts: 6 FIRM (all fixed), 2 SOFT (1 fixed).
Items whose printed task or key changed: none
Data fixes for the lead:
- ledger.csv line 1012 (u03-3, 87, case "umbrella and bicycle practice menus ... new, written"): no page or piece holds them, and no bicycle menu is used. The umbrella menu is now defined in d087 Before class. Change the ledger to "umbrella practice menu" and set its place to the day.
- handbacks.csv has no B row for 87 (X87av2 "webbed feet", X87bv2), 88 (X88a, X88b "it flew away") or 89 (X89bv2). The day Tomorrow lines name B for repair. Add rows if B repair should be routed.
- items.csv s03-X88-F stem "Pat ate a ____": "ate" (a_e) is taught on day 94. It is spoken only and children write hotdog, so no change is needed. A taught-pattern sentence would be cleaner.
For the layer above: docs/courses/english-language-arts-grade-1/s03.md line 307 (U3 daily exits, day 88) gives the card "Lea waited by the window. She saw a bird grip a branch with its toes", with a waiting child and a perched bird. items.csv s03-X88a and s03-X88b (green data) use "A bird took a sip from a puddle and tipped its head up", with pictures of a bird at a puddle, a bird flying away and a cat. The section plan follows the items. Change the unit plan row to the items.csv wording.
For the layers below: none beyond those listed in the days report.
Checked / not checked:
- Checked: the plan against days.csv, items, wrongs and handbacks; every piece; the bird facts in Feet That Help, Wings in Motion, Feathers Protect, Beaks Find Food and Mina at the Window; the Pam's Backpack word lists against the held sample words; the flamingo facts (curved beak, sifts tiny animals).
- Not checked: art, which is out of scope; items whose key I did not need to solve; the text of days 85, 86 and 90 beyond their Tomorrow and Before class lines.
The read found 6 FIRM. Fixed and re-checked:
1. The rabbit-word definition is corrected in the plan and in d087.
2. The Day 87 chain pace is now 90 seconds a word.
3. The Day 88 practice dictation is now "Dad has a red pen."
4. Day 88 now names work for the children waiting at the table.
5. Day 89 groups now have named waiting work, and the retry is 7 min.
6. Day 89 practice dictation is now "The frog can run." The "air" card became "staying dry", and the question-cards piece matches.
Checks after fixes: clean (daycheck u03-3: 0 FAIL; dayshape: no line for these days)

<!-- read-hashes {"section:english-language-arts-grade-1:3.3": {"courses/english-language-arts-grade-1/u03-3/cards-exits-87-89.md": "4baa1ede08930e49", "courses/english-language-arts-grade-1/u03-3/cycle-13-sample-words.md": "d2e455d0dc8fc642", "courses/english-language-arts-grade-1/u03-3/flamingo-card-day89.md": "d63f8b5e36389bea", "courses/english-language-arts-grade-1/u03-3/foot-drawing-sheet-day87.md": "394c890409654937", "courses/english-language-arts-grade-1/u03-3/observation-and-fact-sheet-day88.md": "8060e206714a02ff", "courses/english-language-arts-grade-1/u03-3/observation-grid-day88.md": "2abedcc06fd03ea4", "courses/english-language-arts-grade-1/u03-3/opener.md": "48cc5a90ab1d23f6", "courses/english-language-arts-grade-1/u03-3/question-cards-day89.md": "9c8eee6c7c24e720", "courses/english-language-arts-grade-1/u03-3/repair-note-day89.md": "9bee29423deeda53", "docs/courses/english-language-arts-grade-1/u03-3.md": "cd4494d6cca76ec3"}} -->
