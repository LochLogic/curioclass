STATUS: PASS
Line: section english-language-arts-grade-4 2.6

I read the section plan docs/courses/english-language-arts-grade-4/u02-6.md in full. I also read its two pieces (opener.md and component-inspection.md) and the texts the days use: g4-u2-04 whole, g4-u2-03 C and E, A "Looking for relevant evidence", the g4-u2-01 Poison, Camouflage and Mimicry passages the days name, and g4-u2-v. I checked all of this against s02.md, the days.csv rows for 69 to 73, and the items.csv, wrongs.csv, handbacks.csv, materials.csv and skills-sequence.csv rows for those days. The plan agrees with the unit plan on these points: days and kinds (two Understanding, two Application, one Check), codes, the owned D70a to d with the minutes in s02 field 5 (15/10/10/5), the scoring schedule (D70 revised on 71 and scored on 72; branch feedback on 72 and revision on 73 for D74a/b/l and D75k; capital note 71 to 72 for D75j; quotation 64/68/72 for D75l), the fluency and D44l rotation (16 to 20 on 69, 21 to 25 on 72, 26 to 30 on 74), the retrievals and the materials. Every exit key copies its items.csv answer, and each key checks out against its source paragraph. The skunk stamp and tail-raise are in book paragraph 2 under "A warning is not a wall". The den and night activity are in C paragraph 2. "Background matters" is in E, How skin changes appearance, paragraph 3. The pale-ground outline is in 2B, paragraph 1. Both pieces exist, say what the plan says, carry no key, and fit a grade 4 reader. The plan has no FIRM fault of its own. I found four SOFTs and fixed one. Three day-level faults were FIRM, and all three are fixed in the day files (see below).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-4/u02-6.md:86 | SOFT | mechanical | The X73 key says "Size precedes color." The items.csv answer for s02-X73 says "Size comes before color." The copy is not word for word. | Fixed: changed to "Size comes before color." |
| docs/courses/english-language-arts-grade-4/u02-6.md:200 | SOFT | other | skills-sequence day 69 lists two transfer words, detection and observations (g4-u2-01). The plan reads only detection. | Add "and observations" after "Read detection" in the plan and in d069 Together: Word work (left for the lead; it does not affect the exit). |
| docs/courses/english-language-arts-grade-4/u02-6.md:100 | SOFT | rule4 | The plan's rule "Keep all targets out of guided work that day" conflicts with the data's guided lists. Day 71's boards show auditions and auditioning, then exit s02-P71-spell2 asks for audition. Day 73 dictates visit, then exit s02-P73-spell2 asks for visits. | Sent to the lead as data fixes. The plan and days follow the data until it changes. |
| docs/courses/english-language-arts-grade-4/u02-6.md:302 | SOFT | other | Field 10 gives At home as 35 minutes. Day 70's home plan runs 45 minutes (a 40-minute assessment plus 5) and day 73's runs 40. DEFAULTS.md allows 30 to 40. | Write "At home, 35 to 40 minutes (day 70: the 40-minute task and a short note)", or trim day 70's Respond into the 40. |

Counts: 0 FIRM, 4 SOFT.

Items whose printed task or key changed: none

Data fixes for the lead:
1. skills-sequence.csv, day 69, column warmup: change "combine: g4-u2-01, A practice graph paragraph 1: Each group contains eighteen drawings. No living animals take part." to "combine: g4-u2-01, A practice graph paragraph 1: In drawings, an imaginary octopus is placed against two backgrounds. Students count the drawings in which they can locate its outline." This makes it match items.csv s02-K69-join, which the day prints.
2. skills-sequence.csv, day 71, column together_words: change "audibly; auditioning; auditorium; auditoriums; auditions" to "audibly; auditory; auditor; auditorium; auditoriums". As it stands, the exit spelling target audition (s02-P71-spell2) is mapped on the boards as auditions and auditioning the same day. After the change, update u02-6.md line 235 and d071.md line 62 to match.
3. skills-sequence.csv, day 73: change together_words "visible; invisible; visual; visit; visitor" to "visible; invisible; visual; vision; television", and dictation_words "visible; visit" to "visible; vision". As it stands, the day dictates visit and then exits on visits (s02-P73-spell2). Then update the plan's Day 73 Skills lines and d073.md lines 56 to 64.
4. Optional, same pattern, weaker: day 72's together list includes audition and auditioning, and its exit split word is auditioned (s02-P72-parts). Day 71 dictates audibly and its exit spells audible.

For the layer above: none

For the layers below (day faults, all fixed in the day files; see days-2.6.md):
- d069.md:40: "Listen for one component per child" contradicted "Hear six ... other 24 on paper" (FIRM, one-adult).
- d071.md:42: "Listen to one annotation each" contradicted the six-heard and 24-on-paper split (FIRM, one-adult and contradiction).
- d071.md:62: the Skills word list departed from skills-sequence and the plan (FIRM, contradiction).

Checked / not checked:
- Checked: header counts; field 1 verbs and codes against days.csv; the D70 items, minutes and wrong letters against s02 rows 226 to 229 and wrongs.csv; every exit key against its named paragraph; the handbacks rows from 68 to 74; the materials rows; the field 6 part minutes (60 + 30 each day); the retrieval sources named in fields 5 and 8 against the days; the pieces for answer leaks.
- Not checked: the earlier sections' days that hand in to 69 (beyond d068's Tomorrow and Skills lines); the rights records beyond the text front matter; a blind solve of every item.

The read found 0 FIRM in the plan and pieces. Fixed and re-checked:
1. u02-6.md:86: the X73 key copy now matches items.csv word for word (a SOFT, fixed).

daycheck.py after fixes: clean (0 FAIL lines; dayshape.py --days --verbose names no u02-6 day)

<!-- read-hashes {"section:english-language-arts-grade-4:2.6": {"courses/english-language-arts-grade-4/u02-6/component-inspection.md": "bd2219d11a438b51", "courses/english-language-arts-grade-4/u02-6/opener.md": "de12f22d05913cd4", "docs/courses/english-language-arts-grade-4/u02-6.md": "87745061c32dfd67"}} -->
