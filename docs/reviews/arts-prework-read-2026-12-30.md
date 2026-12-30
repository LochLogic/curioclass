# Arts pre-work: cold read, 2026-12-30

## Verdict

**No, not yet.** Do not write scopes and sequences on it until the nine major items below are fixed. All nine are small text fixes. None changes the course list, a lesson count or a unit. Two of them (4 and 6) shrink a claim in a progression row, so the owner should agree to those. After the fixes: yes.

Counts: 9 major, 14 minor, and one list of reminder lines to repair. Times below are arithmetic from the pages, not classroom trials.

Paths: APPROACH, STANDARD, PROGRAM, COURSES and FRAME-SHAPE are in `docs/courses/arts/`. "Frame" means that course's `docs/courses/<course>/frame.md`. Rows are lines of `data/progressions/arts.csv`.

## Major

**1. The last lesson of a 4-lesson unit cannot run as written.** APPROACH:74 puts the showing, the check and a 12 to 15 minute second try in lesson 4.
- Wrong: second-try groups come from the record sheet (APPROACH:161), but kept work is marked after class (APPROACH:135). The groups are not known in time. APPROACH:115 also sends readiness timing to UNIT-PLAN.md:177, which takes the last ten minutes of the same day.
- The numbers: 40 minutes, less 3 set-up, 5 clean-up, 15 second try and 10 readiness, leaves 7 for the showing. Without readiness it leaves 17, which is enough.
- Why it matters: at least five units use this length, and short plans add more.
- Fix, add to the 4-lesson row: "Work to be marked is finished in lesson 3 and marked before lesson 4, so the second-try groups are ready. Students watched in lesson 4 join a group as they are marked." Add to APPROACH:115: "After a 4-lesson unit, the next unit's readiness task opens that unit's lesson 1. It is never given in lesson 4."

**2. Watched marks fall before the student has had a note.** APPROACH:65-66 promises that no one scores work without a note and time to act on it.
- Wrong: APPROACH:131-134 marks 9 or 10 students in lesson 2 of a 4-lesson unit, where the critique is lesson 3. In a 6-lesson unit it marks 16 in lessons 2 and 3, where the critique is lesson 4.
- Why it matters: about half a class of thirty is scored on first practice, and the rest on revised work.
- Fix, add after "marks them" (APPROACH:132): "A mark of partly or not yet given before the critique is provisional. The student gets a one-line note and is looked at again by the showing, and the last mark counts."

**3. Several live showings break the limit of 21 marks in one lesson (APPROACH:135).**
- Music grade 4 frame:52, lesson 9: all 28 play and are scored that day, then the chord change in pairs.
- Visual Art grade 3 frame:54, lesson 2: 28 role plays at 45 seconds is 21 of the 27 working minutes. For thirty it is 22.5.
- Drama and dance grades 3 to 5 frame:44, lesson 5: 14 pairs, 28 students, 21 minutes. Frame:46, lesson 5: the whole class. Frame:11: three stops and a pass for all 28 in lesson 1.
- Theater Studio 1 frame:14 already has the answer: half the class is scored that day and half in the lesson before.
- Fix, add to "The showing" in APPROACH: "Where the check is live, score half the class that day and half in the lesson before it. For a safety or asking routine, use the shorter list of names, as in the baseline look." Then change the three frames to match.

**4. `ma-g5-who-is-it-for` does not cover MA:Cn10.1.5b in full (row 305).** The statement asks the child both to examine and to show how media works form three things: meanings, situations and cultural experiences. The row checks who the piece is for, what it leaves out, and what a stranger would believe from two pictures. That is meaning only.
- Fix: write `~MA:Cn10.1.5b` in the row. In the Visual Art grade 5 frame move it to "Met in part" (line 12) and take it out of unit 4's ids (line 55). The connecting mark still stands without an id (STANDARD:107-109).

**5. The grade 4 frame can pass VA:Cr3.1.4a without the peer talk it needs.** The row's check is now right: `va-g4-design` (row 135) has the child tell something a classmate said or asked and what changed because of it. That covers the statement.
- Wrong: the grade 4 frame:57 look-for says "which words or which test led to the change". A child can pass on the test alone.
- Fix: "tells one thing the classmate said or asked and what changed because of it, and what the test showed". The `one_child` cell also needs a line, since "someone at home" is not a classmate: "Met in part at home unless another child takes part."

**6. `ma-g5-one-note-one-change` does not check all of MA:Cr3.1.5b (row 287; grade 5 frame:12 and 55).** The look-for is one change that makes the piece clearer. The statement also asks for effects made on purpose and fit to the purpose.
- Fix: write `~MA:Cr3.1.5b` in the row and frame. Or keep the claim and add to the look-for: "says what the change should make the viewer notice or feel, and why that suits who it is for".

**7. A counselor cannot apply the Portfolio Year entry rule without a question (PROGRAM:110-113; COURSES:905; Portfolio Year frame:7).** The three pages agree on the two-course rule. Two things are open.
- "Everyone also has a short look at three pieces of work" does not say who looks, when, or whether it can keep a student out. STANDARD:127-128 bans a talent test, and the frame does the look in lesson 1, after enrollment.
- No page says which first course belongs to which art. Photography, for example, could be visual art or media.
- Fix, in all three places: "The teacher and student look at three pieces together in lesson 1. It helps plan the work and never keeps a student out." Add one list. Suggested, for the owner to confirm: visual art (Art 1, Drawing and Painting, Design, Sculpture and Mixed Media, Looking at Art); media (Photography, Short Film, Animation); music (Play an Instrument, Songwriting, Music Production, How Music Works); theater (Acting, Putting On a Show); dance (Making Dances).

**8. The grade 3 paper path claims too much (Visual Art grade 3 frame:17).** It says a card frame and role play reach `ma-g3-ask-first` in full. The row (293) and frame:54 check that the child keeps three camera rules, heard as the camera is handed back.
- Fix: "Without a camera the paper path reaches asking and hearing a no, but not keeping the camera rules, so MA:Cn11.1.3b is not claimed." Leave `ma-g3-notice-first` as it is.

**9. A grade 3 child can skip the looking that VA:Cn10.1.3a rests on (Visual Art grade 3 frame:55, lesson 2).** The frame offers "or picture your own". The statement rests on observing surroundings, and the row (`va-g3-art-of-a-place`, 164) has the child go and look.
- Fix: "go and look at a place near school, or look at your own before class".

## Minor

1. **Number of watched items (APPROACH:127).** "One to four" does not fit short units. Eight students on three items is 24 marks; six students on four items is 24. Fix: "at most 1 in 4 lessons, 2 in 6, 3 in 7 to 9, and 4 only where five or fewer are watched a lesson".
2. **Baseline day (APPROACH:117-118).** It says the first practice day, which the layouts make lesson 2. The grade 3, 4 and 5 art frames (lines 52, 54, 52) take it in lesson 1. Fix: "in lesson 1 or the first practice day, before the step is practiced".
3. **Drama and dance grades 3 to 5, units 1 and 4 (frame:42, 45).** Half the class is first scored in lesson 6, the respond lesson, against APPROACH:75 and 133-134. Fix: score the first half in lesson 4.
4. **Drama and dance grades 3 to 5, unit 8 (frame:19, 49).** The check uses a linked outside clip. APPROACH:145-147 allows only a written description, a live demonstration or our own recording. Fix: use one of those three.
5. **Odd unit lengths (APPROACH:72-77).** Layouts exist for 4, 6, 8 and 10 lessons, but many units have 5, 7 or 9. Fix: "An odd length uses the next shorter layout and adds one lesson of practice or making."
6. **Class size.** Thirty in APPROACH:134 and STANDARD:231; 28 in FRAME-SHAPE:55 and 57, the arts lens:10 and the frames. Rounds planned for 28 leave two children out. Fix: use thirty everywhere, or say "28, and one more round for thirty".
7. **Page limits must appear as written (PROGRAM:77-78).** The grade 3 frame:7 leaves out the limit on `ma-g3-photo-on-purpose`. The grade 5 frame:7 rewords the one on `va-g5-proportion`. Fix: paste the row's words. A text search suggests other frames also reword theirs, so run that check on all of them.
8. **Short years do not list the ids that change state.** STANDARD:189 and FRAME-SHAPE:12 ask for them; the frames say "listed by the script". The grade 4 frame:10 also does not say `ma-g4-what-made-it-funny` becomes a check, nor the grade 5 frame:10 `ma-g5-who-is-it-for`. Fix: list them.
9. **Short years do not name the item for each process** when the unit that held it is cut (STANDARD:107-109): grade 3 creating, grade 4 connecting, grade 5 creating. Fix: one line each.
10. **"Checked in full" (line 12 of each art frame)** reads as final. STANDARD:95-97 says a claim is planned until a unit plan passes. Fix: "Checked (planned)".
11. **COURSES:30** says only kindergarten and grade 4 have two making leads and keep both. Grade 5 also has two, and COURSES:116 turns one into a check. Fix: add "in grade 5 one of two becomes a check".
12. **`ma-g3-ask-first`** asks for the reason for one of three rules. That is thin for MA:Cn11.1.3b. Fix: a reason for each rule, in a word or by pointing.
13. **MA:Re7.1.3b and MA:Re7.1.4b** rest on one answer about one choice, but the statements name several forms, methods and styles. Fix: ask about two choices in two works, or mark both part.
14. **Portfolio Year frame.** The cut-short plan sees the outside person once, not twice (lines 11 and 16): say so. Line 12 names steps only, but STANDARD:125 also wants any ids aimed at. COURSES and PROGRAM do not mention a repeat year, which frame:10 allows: add it to the entry rule.

## Reminder lines that drop or add something

File: `data/standards/ncas-performance-standards-words.txt`. I compared every line for grades 3 to 5 in media arts and visual art with the coalition's handouts. Those not listed keep every required action.

Fix first, because the id is claimed in full:

| Line | Id | Problem |
|---|---|---|
| 301 | MA:Cr3.1.5a | drops the purpose |
| 302 | MA:Cr3.1.5b | drops effects made on purpose, and the purpose |
| 394 | MA:Re7.1.3b | drops forms |
| 396 | MA:Re7.1.4b | drops forms |

The rest:

| Line | Id | Problem |
|---|---|---|
| 271 | MA:Cr1.1.4 | narrows the range of methods; brainstorming is lost |
| 297 | MA:Cr3.1.3a | drops order; describing becomes naming |
| 298 | MA:Cr3.1.3b | drops practice |
| 299 | MA:Cr3.1.4a | drops meaning |
| 371 | MA:Pr6.1.4a | adds "publicly" |
| 373 | MA:Pr6.1.5a | drops purposes and processes; "fulfil" should be "fulfill" |
| 398 | MA:Re7.1.5b | drops forms |
| 427 | MA:Re9.1.4 | drops identify (slight) |
| 442 | MA:Cn10.1.3b | drops identify |
| 444 | MA:Cn10.1.4b | drops examine, and situations |
| 469 | MA:Cn11.1.5a | drops show |
| 1028 | VA:Cr1.2.4a | drops the purpose (slight) |
| 1052 | VA:Cr2.2.4a | blurs caring for tools into handling with care |
| 1087 | VA:Pr4.1.3a | drops investigate |
| 1185 | VA:Cn11.1.5a | drops inform |

## Checked and found sound

- **The five named rows.** `va-g4-design` now covers VA:Cr3.1.4a. `va-g5-return-and-change` covers VA:Cr3.1.5a. `ma-g3-photo-on-purpose` covers MA:Pr5.1.3c with a real camera. `ma-g3-ask-first` covers MA:Cn11.1.3b, thinly (minor 12). `ma-g5-who-is-it-for` does not cover its id (major 4).
- **Nothing silent.** A script found every media arts and visual art id for grades 3 to 5 in exactly one state: checked, part or not taught.
- **Lesson counts** add up in the art frames for grades 3, 4 and 5, Music grade 4, Music Studio 2, Theater Studio 1 and the Portfolio Year, with their short plans.
- **Leads, checks and roles** agree across COURSES, `arts-courses.csv` and the art frames for grades 3 to 5.
- **Watching covers thirty students** with one item: three lessons of 10 in a 4-lesson unit, four of 8 in a 6-lesson unit.
- **The live baseline** (three groups, about a minute each, the shorter list of names) is workable for one adult.
- **Year-end check minutes** fit in the frames read. Grade 4 camera turns fit: 28 of 32 minutes.
- **Optional drama and dance:** nothing rests on it, and the pages agree on that.

## What this read did not cover

I read seven full-course frames and the grades 3 to 5 drama and dance frame in full, and COURSES.md in part. The other frames were checked only by script or in single lines. The words file was compared for grades 3 to 5 media arts and visual art only.
