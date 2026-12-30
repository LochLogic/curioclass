STATUS: PASS

Verdicts are for the text at commit 7553871eb8. No FIRM finding. The eight first-reading SOFT findings are all fixed. One new SOFT finding, made by a trim.

## Nodes

- `prog:arts-and-music:va`: PASS
- `frame:visual-art-kindergarten`: PASS
- `frame:visual-art-grade-1`: PASS
- `frame:visual-art-grade-2`: PASS
- `frame:visual-art-grade-3`: PASS
- `frame:visual-art-grade-4`: PASS
- `frame:visual-art-grade-5`: PASS
- `frame:art-studio-1`: PASS
- `frame:art-studio-2`: PASS
- `frame:art-studio-3`: PASS
- `frame:art-1`: PASS
- `frame:looking-at-art`: PASS
- `frame:drawing-and-painting`: PASS
- `frame:sculpture-and-mixed-media`: PASS
- `frame:design`: PASS
- `frame:art-2`: PASS

## Findings, first reading

Line numbers and old text are from the text before the fixes.

| # | File | Level | What is wrong | Old text | New text |
|---|---|---|---|---|---|
| 1 | drawing-and-painting/frame.md, line 11 | SOFT | A broken line left by an edit stands alone just above the real "Cut short" bullet | `- **Cut` (line 11, the whole line) | Delete the line |
| 2 | drawing-and-painting/frame.md, mid-course check | SOFT | The 35 minutes are all given out ("ten for a drawing", "the rest" for the painting), so the reading sentence has no time | `Each student writes one sentence reading a small work not studied. The respond lesson is a second try at the part marked "not yet"` | `The respond lesson opens with one sentence reading a small work not studied, then a second try at the part marked "not yet"` |
| 3 | drawing-and-painting/frame.md, For the lead | SOFT | Unstudied works are needed for the unit 3 critique and both course checks, but no materials list names them | After the bullet `- **One point or not.** ...` (add a line) | `- **Materials list.** Works not studied: for the unit 3 critique, the mid-course check and the end check.` |
| 4 | visual-art-grade-3/frame.md, cost bullet, against unit 2 lesson 5 | SOFT | The list gives four stations; lesson 5 runs "five children at a time, three rounds of about eight minutes". With four stations, 14 children need four rounds, 32 minutes of a 28 minute lesson. Lesson 4 (seven rounds of four) still works with five. Fix this one before the unit plan | `four rollers with four smooth trays, so four children print at once` | `five rollers with five smooth trays, so five children print at once` |
| 5 | visual-art-grade-4/frame.md, Handed on to Visual Art, Grade 5 | SOFT | The seam leaves out light and dark, though the row hands `va-g4-light-and-dark` to `va-g5-proportion` and grade 5 picks it up. The teaching itself is sound | After the row for `va-g4-dull-and-bright` (add a row) | `\| Light and dark on a form (`va-g4-light-and-dark`) \| A drawing in three grays (`va-g5-proportion`) \|` |
| 6 | looking-at-art/frame.md and sculpture-and-mixed-media/frame.md, line 38 in each | SOFT | The seam sends `va-h1-ideas` to a step whose row does not assume it. The row hands it to `va-h2-body-of-work` | `Own goals and criteria (`va-h2-self-direct`)` in the `va-h1-ideas` row only | `A body of related work (`va-h2-body-of-work`)` |
| 7 | art-studio-1/frame.md, For the materials list | SOFT | This is an eight week course with an end check, not a year-end check | `one for the year-end check` | `one for the end check` |
| 8 | art-1/frame.md, unit 4 lesson 5 | SOFT | The whole class changes its blocks and pulls a second test in 35 minutes with four rollers, and no rounds are given. It fits only at about five minutes a round, with the first group ready at once | `change the block or the method; second test.` | `change the block or the method; second test, seven rounds of four.` |

## Fixed and rechecked

| # | Now | Note |
|---|---|---|
| 1 | Right | The stray line is gone and "Cut short" is whole |
| 2 | Right | The reading sentence opens the respond lesson, so the 35 minutes hold only drawing and painting |
| 3 | Right | The materials list names new works for the unit 3 critique and both course checks |
| 4 | Right | Five rollers, five trays, five children: 14 children in three rounds fit 28 minutes. Lesson 4's seven rounds of four and the short year still fit |
| 5 | Right | The light and dark row is in the grade 4 seam and matches the rows |
| 6 | Right | Both frames now name `va-h2-body-of-work`, as the row does |
| 7 | Right | "end check" |
| 8 | Right | Seven rounds of four cover 28 students, at five minutes a round. Still tight |

**Other changes read.** No `va` row changed. Grade 3 unit 3: the toy in the picture agrees with the changed `ma-g3-ask-first` row, the camera rules, the look-for and the rule that only objects are photographed until the step is passed; 28 turns of 45 seconds take 21 minutes. Work counts, lesson sums and check lesson numbers still agree.

**New finding, SOFT, from a trim.** drawing-and-painting/frame.md, Days: every unit ends with a respond lesson, and the showing comes just before it, so the new sentence is not exact. The unit rows are right, so no lesson is affected. Same length:

- Old: `Each unit ends with its showing, the end-of-unit assessment.`
- New: `Each unit's days include its showing, the end-of-unit assessment.`

## The points asked about

- **Drawing and light and dark, grade 3 to Drawing and Painting.** Holds. Space in grade 3, light and dark with a gray strip in grade 4, three grays in grade 5. Studio 1 and the high school entry begin from zero. Drawing and Painting teaches one vanishing point before the second.
- **Clay and printing time with 28 students.** Clay has drying time and same-lesson mending where it is needed. Printing fits but is tight in grade 3, Studio 3 and Art 1; see findings 4 and 8, now fixed.
- **`va-h1-habits` in unit 4 of Drawing and Painting.** The move holds. Unit 2 first teaches the habits, unit 4 owns and checks them with three dated notes, and the row and VA:Cn10.1.Ia agree. The cut-short plan without unit 4 moves the check to unit 5.

## Checked

- Recheck: every visual art change in the diff; the grade 3 and Drawing and Painting frames read whole again; in the other changed frames, the changed parts and what they touch, against the first whole reading.
- All 15 frames, the `va` rows, their course rows and the visual art part of COURSES.md, read whole.
- Lesson sums, short forms, check lesson numbers, minutes, counts of works, seams, look-fors, safety, privacy, access, one child at home and no device. By reading and hand arithmetic; no checking script was run.
- Works at two museums, against open data on 2026-12-29: nearly all the works the frames place at the Cleveland Museum of Art and the Art Institute of Chicago. Every one looked up was found there, and no date conflicted.
- The hippopotamus at The Metropolitan Museum of Art: date and material from open data; one original front leg from a search of the museum's pages.
- Two older makers called living (Alex Katz, Margaret Calvert): 2026 activity found and no death reported.

## Not checked

- Works held elsewhere (Tate, Museum of Modern Art, Victoria and Albert Museum, Tokyo National Museum and others), and picture books. The other makers called living were not searched.
- What each picture shows: descriptions were not compared with images.
- A plain word count, which also counts table marks, gives 3,097 to 3,322 words. Thirteen frames are over 3,200 that way, so the project's own count should decide.
- Nothing was tried with children, and no print or clay time was measured.

## After the recheck

The reader's last one-line wording fixes were then put in by the lead exactly as the reader wrote them, and the lead checked
each against the file. Nothing else changed after the recheck.

<!-- read-hashes {"prog:arts-and-music:va": {"data/progressions/arts.csv#strand=va": "7d65a3d66ed96ca4"}, "frame:visual-art-kindergarten": {"docs/courses/visual-art-kindergarten/frame.md": "0bd7b60455a655af"}, "frame:visual-art-grade-1": {"docs/courses/visual-art-grade-1/frame.md": "3d7ea2b57dc92d13"}, "frame:visual-art-grade-2": {"docs/courses/visual-art-grade-2/frame.md": "8a1558b937efca6a"}, "frame:visual-art-grade-3": {"docs/courses/visual-art-grade-3/frame.md": "b9604de3e58649c6"}, "frame:visual-art-grade-4": {"docs/courses/visual-art-grade-4/frame.md": "5e12a33055418fdf"}, "frame:visual-art-grade-5": {"docs/courses/visual-art-grade-5/frame.md": "e6dc1826298dbea5"}, "frame:art-studio-1": {"docs/courses/art-studio-1/frame.md": "aa9eaee5abb45889"}, "frame:art-studio-2": {"docs/courses/art-studio-2/frame.md": "ed20b99e4d2c5d9b"}, "frame:art-studio-3": {"docs/courses/art-studio-3/frame.md": "971633e17dd8b014"}, "frame:art-1": {"docs/courses/art-1/frame.md": "36d3bd07a2cd1edf"}, "frame:looking-at-art": {"docs/courses/looking-at-art/frame.md": "017591f15d4ed21f"}, "frame:drawing-and-painting": {"docs/courses/drawing-and-painting/frame.md": "3de0b1139026112d"}, "frame:sculpture-and-mixed-media": {"docs/courses/sculpture-and-mixed-media/frame.md": "ba879484fc879484"}, "frame:design": {"docs/courses/design/frame.md": "0df97e3c2560f520"}, "frame:art-2": {"docs/courses/art-2/frame.md": "a52604a186e1ccf4"}} -->
