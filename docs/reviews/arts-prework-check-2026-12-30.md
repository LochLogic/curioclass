# Arts prework: check of the fixes, 2026-12-30

**Verdict: yes, the prework is sound enough to write scopes on, with two frames held.** Do not write the scope for Music grade 4 or for optional Drama and Dance grades 3 to 5 until the two major items below are in. Both are changes to one frame's check schedule. The shared pages, the rows and the other frames can be used now.

Counts: 2 major, 9 minor. Checked: commit 10de8e4e7f. Minutes are arithmetic from the pages, not classroom trials.

Paths: "frame" means `docs/courses/<course>/frame.md`.

## Major

**1. Music grade 4, unit 1: 16 of 28 children are first scored on the chord change in the second-try lesson.** `music-grade-4` frame, line 52 (lessons and check cells), and line 71 ("Fit").
- Wrong: the change is heard from three pairs in lesson 8, three in lesson 9 and eight in lesson 10. Lesson 10 is the respond lesson, so those eight pairs get no second try. APPROACH says every student is marked by the end of the check. (The first read called the same fault minor in drama units 1 and 4. I rank it major because the respond lesson may never be cut.)
- The count of marks is fine as written: 20, 20 and 16. The one-chord song can start earlier, because its note comes in lesson 6.
- Replace in lesson 9 "two rows are scored that day and two in lesson 8, after the note; then the change, in pairs" with: "one row is scored that day, two in lesson 6 after the note and one in lesson 7; then the change, in pairs".
- Replace in the check cell "four rows at 90 seconds; the change in pairs, three pairs in each of lessons 8 and 9 and eight in lesson 10; tuning in the hand-out minutes" with: "four rows at 90 seconds, two scored in lesson 6, one in lesson 7 and one in lesson 9; the change in pairs, seven pairs in lesson 8 after the note and seven in lesson 9 (for thirty, eight and seven); tuning in the hand-out minutes of lessons 2 to 7, five children a lesson".
- Replace in "Fit" "the chord change is then heard over lessons 8 to 10" with: "the chord change is heard over lessons 8 and 9".
- Marks for 28 become 19, 12, 14 and 21 in lessons 6 to 9. For thirty: 21, 12, 16 and 21. Lesson 9 needs about 13 of its 25 working minutes.

**2. Drama and Dance grades 3 to 5: units 7 and 8 still score all 28 live in one lesson.** `drama-and-dance-grades-3-to-5` frame, lines 48 and 49. The fix changed units 1, 3, 4 and 5 only.
- Unit 8: two versions of one arm movement are scored in lesson 2 for everyone. That is 28 live marks, over the limit of 21, on the first full practice and before any note.
- Unit 7: each student says whose dance it is in lesson 5. That is 28 spoken marks, plus the four groups.
- Unit 8, replace "two versions of one arm movement in lesson 2" with: "two versions of one arm movement, half the class in lesson 3 and half in lesson 4, after the partner's guess in lesson 2".
- Unit 7, in lesson 5 replace "each student says whose dance it is and what it is for" with: "each student writes or draws on a slip whose dance it is and what it is for, or tells the teacher". In the check cell replace "the saying in lesson 5" with: "the slip in lesson 5, marked after class".

## Minor

1. **Drama and Dance grades 3 to 5 frame, line 9 ("Days").** It still says "The fullest check is unit 3's showing: 14 pairs, 21 minutes in one lesson, while watchers write." Unit 3 now has seven pairs and about 11 minutes. Replace with: "Unit 3's playing is split: seven pairs in lesson 4 and seven in lesson 5, about 11 minutes each, while watchers write."
2. **Same frame, units 2 and 6 (lines 43 and 47).** Unit 2 hears its sentence "in lessons 5 and 6", so some students are first scored in the respond lesson. Unit 6 has every student name the change in lesson 5. Replace in unit 2 "the sentence in lessons 5 and 6" with: "the sentence on a slip in lesson 5, marked after class". Add to the unit 6 check cell, after "with its before and after": "; the named change goes on a slip, marked after class".
3. **Same frame, unit 5 (line 46), and APPROACH line 130.** It has three watched things (safe start, leading, the run), and APPROACH now allows two in 6 lessons. Add to APPROACH, "Watched items": "The safe start, marked by the shorter list of names, is not counted as one of these." For thirty, lessons 4 and 5 can also reach 22 marks. Add to the unit 5 check cell: "For thirty, six groups of five: four lead in lesson 3 and two in lesson 4; two run in lesson 4 and four in lesson 5."
4. **Seven short plans (line 10 of each frame) still point to a script for the ids** (first read, minor 8). By the rule used in the other 20 frames, replace the last sentence with "Ids that change state: ... go from checked to met in part, until the unit plan's item is shown to cover every part.", filled as follows:
   - `music-grade-1`: MU:Pr4.3.1a, MU:Cr1.1.1a, MU:Pr4.2.1b
   - `music-grade-3`: MU:Cr1.1.3a, MU:Cr1.1.3b, MU:Cr2.1.3b
   - `music-grade-4`: MU:Pr4.2.4b
   - `media-studio-2`: MA:Cn11.1.7b
   - `music-grade-5`, `media-studio-1`, `media-studio-3`: "none; the step moved carries no id in full."
5. **Visual Art grade 4 frame, line 10 ("Short year").** `ma-g4-what-made-it-funny` becomes a check and its row holds MA:Re7.1.4b in full, but the list names only VA:Cr3.1.4a. Unit 3 keeps all 8 lessons, so the claim can stand. Add: "MA:Re7.1.4b stays checked, because unit 3 keeps its 8 lessons and its item."
6. **Visual Art grade 4 frame, line 56 (unit 3).** The check now asks for two clips of different kinds, and the materials list names the second clip. No lesson shows it. Add to the end of lesson 2: "Then one short clip of another kind, moved clay or paper, twice: the same question."
7. **Visual Art grade 3 frame, line 54 (unit 3).** Half the class is scored on deleting in lesson 2, where deleting is first met. Open lesson 2 with: "The adult shows it once: ask, hear a no, delete." The camera turn also carries rules, handling and the choice for 14 children. If these are marked apart, a lesson passes 21 marks. Add to the check cell: "the camera turn is one item with one mark; the reason and the noticing answers are written and marked after class".
8. **Visual Art grade 3 frame, line 52 (unit 1).** In lesson 6 each child explains one tool (28) and half the class names two things (14), all spoken. Replace "each child explains one tool" with: "each child writes one tool on the label, or tells the teacher".
9. **Class size.** `docs/agents/lenses/arts.md`, line 10, still says "28 students". Replace with "28 to 30 students".

## The six questions

**1. The 23 faults.** Major 1, 2 and 4 to 9 are fixed. Major 3 is fixed in APPROACH, Visual Art grade 3 and drama units 1, 3 and 5; what is left is major 1 and 2 above. Minors 1 to 5, 7 and 9 to 14 are fixed, apart from the stale line in minor 1 above. Minor 6 is fixed but for the lens. Minor 8 is fixed in 20 frames and open in seven.
- **MA:Cr3.1.5b holds.** The row and the grade 5 unit 4 look-for now cover clarity, the intended effect and the purpose, with the change made and both versions kept. Lesson 6 gives it time in writing.
- **MA:Cn10.1.5b as part holds.** The row, the standards list and unit 4's owned ids agree, and no other page still claims it in full. The connecting mark still stands.

**2. Minutes and marks (28; thirty in brackets).**

| Unit | Result |
|---|---|
| Visual Art grade 3, unit 3 | Lessons 2 and 3: 14 role plays each, 10.5 minutes of 27 (15, 11.25). Fits. See minor 7 |
| Music grade 4, unit 1 | Marks fit in lessons 8 to 10; the order does not. Major 1 |
| Drama units 1, 3, 4 | 14 marks in each of lessons 4 and 5 (up to 16). Each follows a partner's note. Fits; unit 4, lesson 4 is the fullest |
| Drama unit 5 | 16, 20 and 20 marks in lessons 3 to 5. Fits at 28. See minor 3 |
| Drama unit 8 | Lesson 5's comment is written or signed and fits. Lesson 2 does not. Major 2 |

**3. Ids that change state.** All 20 lists were matched by script and by eye to the steps moved and their full ids. All agree but Visual Art grade 4 (minor 5).

**4. Page limits.** A script found every limit in the rows printed word for word in the frame of each course that holds the step. Every quoted limit comes from a step of that course. I found no contradictions.

**5. Portfolio Year.** COURSES, PROGRAM and the frame give the same entry rule, and APPROACH does not conflict. The list by art names all 15 first courses in COURSES.md, each once and under the right art, and all are in `arts-courses.csv`. A counselor can apply it with no question.

**6. Reminder lines.** All 19 were compared with the handout text. None drops or adds a required action, and all are 14 words or fewer.

## Not covered

I read in full the frames for Visual Art grades 3 to 5, Music grade 4, Drama and Dance grades 3 to 5 and the Portfolio Year. The others I checked by script, by their changed lines and by their short plans. I did not count live marks in those others.
