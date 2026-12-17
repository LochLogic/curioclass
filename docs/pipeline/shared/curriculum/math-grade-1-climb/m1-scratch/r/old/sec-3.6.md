STATUS: PASS
Line: section math-grade-1 3.6

Read cold: the section plan docs/courses/math-grade-1/u03-6.md in full and its 19 pieces (stamp line list), against s03.md in full, the days.csv rows 64 to 68, and the items, wrongs, errors, handbacks and materials rows the section uses, DEFAULTS.md and the math lens. The plan's checks, keys, codes, days and minutes agree with days.csv and items.csv, and every printed picture counts right: S64 slip 8+8, 8+7, 8 and 9 crossed, 16; E65 4, 13, 17, 11 and 6 kites; C1 8 in the frame and 5 loose; C2 a ten-strip and 4; ten buttons. As found, the read failed on four FIRMs. daycheck printed a title FAIL on the M3 cards. Plan field 4 held stale retry cases and a puppet on the exit's own case. The day 68 story-turn timing could not be met. All four are fixed in the section's own files.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-1/u03-6/m3-private-cards.md:9 | FIRM | mechanical | daycheck FAIL: title "M3 private fact cards" hides the whole page from readers (keyprep KEYHEAD matches "private") | Title now "# M3 sealed fact cards", as section 3.3 did with "M1 sealed fact cards" |
| docs/courses/math-grade-1/u03-6.md:66,67,69 | FIRM | other (stale data copy, rule4) | Field 4 retries disagree with the items that the days use. I: "Day 66 Practice return ... retry on □ − 5 = 6", but handbacks.csv routes I to the N65 revision and s03-P66n-1 is □ − 2 = 9. F: "retry on 19 − □ = 15" is practice card s03-P65-4 again, not fresh; s03-P66r-1 is 16 − □ = 12. A: "retry on 3 + 8" is deck card s03-Mixed66-2; s03-P67r-1 is 15 + 4 | I row: "Day 66 N65 revision, inside its 4 minutes: ...; retry on □ − 2 = 9." F row: "retry on a fresh story, 16 − □ = 12." A row: "retry on 15 + 4." |
| docs/courses/math-grade-1/u03-6.md:68 | FIRM | rule4 | The L row's puppet is "Rin's kites, □ + 4 = 13, points to all thirteen", which is exit E65a's case. It contradicts the plan's own day 65 block (line 108, "Puppet shows L on □ + 3 = 11") and errors.csv L | "Day 65, puppet: Rin's cards, □ + 3 = 11, points to all eleven at the end. Right: the cards there first, 8." |
| docs/courses/math-grade-1/u03-6.md:154 | FIRM | timing | "about 45 seconds each, up to 14 minutes, then assembles the record". Day 67 can scribe stories only while S67 is drawn: 4 min / 45 s is about 5 children. That leaves 25 x 45 s = 18.75 min, more than 14, and the record cannot also be assembled in the 25 min | "(about 45 seconds each: some five heard on day 67 leave about 25, about 19 minutes), then begins the record in the last six minutes and finishes it after class". handbacks.csv still says 14; see Data fixes |
| docs/courses/math-grade-1/u03-6.md:16 | SOFT | rule4 | The teacher explanation uses the check cases themselves: □ − 4 = 9 (N65d) and 8 + 8 / 8 + 7 (S64a). The opener rightly uses □ − 2 = 7 and 6 + 6 / 6 + 5 instead | Use the opener's cases in field 1 |
| docs/courses/math-grade-1/u03-6.md:38 | SOFT | key | P67's wrong answer, "rings five and six and says ten (D)", is a faithful copy of data. But data computes it as 5+6 = 11 while saying ten, and the unit plan's D for P67 is "Answer ten after dropping six" | Change it after the data fix below, word for word |
| courses/math-grade-1/u03-6/reach-ten-closing-slip.md:11 | SOFT | content | The C2 ten-strip's ten cells are empty, so a child may read the picture as 4, not 14 | Put a mark in each cell when C2 is next touched (printed picture of s03-C2; left unchanged) |
| courses/math-grade-1/u03-6/unknown-equation-sheet.md:11-18 | SOFT | other | Plan and item notes say N65 is "printed one at a time"; the sheet prints all six on one page | Read one at a time, as d065 does; or add a cover card |
| docs/courses/math-grade-1/u03-6.md:81 | SOFT | other | "Every story has one actor, Rin", but S67's tile story (items.csv) has no actor | Say "Rin's stories have one actor; S67 has none" or leave |
| courses/math-grade-1/u03-6/m3-private-cards.md:9 | SOFT | other | The new title differs from the material name "M3 private fact cards" in materials.csv, days.csv supplies and the d066/d067 materials | Optional data rename (below) |

Counts: 4 FIRM, 6 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s03-S67b, samples: "Day 65 models 19 − 12" -> "Day 65 models 17 − 12" (plan line 45 and d065 s03-K65-2 are 17 − 12).
- handbacks.csv row "67,68,s03-S67-story (children not yet heard),Familiar,14": minutes 14 -> 19 (about 25 children x 45 s; day 67 hears about 5).
- errors.csv letter I, if_many: "Day 66 Practice return, 5 minutes:" -> "Day 66 N65 revision, inside its 4 minutes:" (handbacks.csv 65->66 N65 revision carries error I; s03-P66n-1's path is the N65 revision).
- wrongs.csv and items.csv s03-P67: wrong "Rings a five and the six and says ten", compute 5+6, value 11 -> "Rings the two fives, says ten and stops, the six dropped", compute 5+5, value 10, D. Apply the same change to the "Not yet seen" sample. Then plan line 38 copies it.
- Optional: materials.csv "M3 private fact cards" and the days.csv supplies for days 66 and 67 -> "M3 sealed fact cards" (m1 kept its old name; either way works).
For the layer above (s03.md field 5 exit table, which disagrees with items.csv and the section plan):
- s03.md:234 (day 66) "New game cards show 15 - 8 and 4 + 7 ... Seven and eleven" -> "Printed 18 − 5 and 7 + 7, each read aloud; write the number. Thirteen and fourteen. Counting a starting quantity as a new step is A when working confirms it." (items s03-X66a/b).
- s03.md:235 (day 67) "write its equation with an unknown total and mark a ten within the whole" -> "Draw a story for 3 + 6 + 7: three groups and one actor; the total is not required" (items s03-X67; DEFAULTS: one ask per exit).
- s03.md:232 (day 64) "choose a useful subtraction method and mark why" -> "circle the fact that helps find 18 − 9 among 9 + 9, 10 + 8, 9 + 8" (items s03-X64). SOFT.
- s03.md:63 S67b "write the steps you take" vs items "write the number" (s03-S67b). SOFT.
For the layers below: 8 day FIRMs, all fixed in the days. Day 64: day 63 for count up. Day 65: J small group moved off the busy Related stories, and the H repair added to the S64 revision. Day 66: F small group moved off the M3 table, and day 63 for count up. Day 67: A small group given a slot, and a Longer that copied the exit's shape replaced. Day 68: begins the record in class. See days-3.6.md.
Checked / not checked:
- Checked: plan fields 1 to 11 against s03.md and days.csv (days, kinds, goals, codes, exits, owned items, minutes, tools, supplies, safety); every item copy in field 3 against items.csv and wrongs.csv; the field 4 repairs against errors.csv, handbacks.csv and the days; every piece's text, counts and keys; no key on a child's page.
- Not checked: other sections' pieces beyond the leans_on uses; the progression and frame (only the course-wide rules); keys solved blind (left to the key read).
The read found 4 FIRM. Fixed and re-checked:
1. m3-private-cards.md:9 title -> "M3 sealed fact cards"; daycheck clean.
2. u03-6.md field 4 I, F and A retries set to the data items (□ − 2 = 9 at the N65 revision; 16 − □ = 12; 15 + 4).
3. u03-6.md field 4 L puppet -> □ + 3 = 11, the cards, 8.
4. u03-6.md:154 day 68 story turns about 19 minutes; record begun in class, finished after class.
daycheck.py after fixes: clean (NOTE lines only: day 69 not yet written; the Mixed66-4/5 order).
