STATUS: PASS

prog:arts-and-music:mu PASS
frame:music-kindergarten PASS
frame:music-grade-1 PASS
frame:music-grade-2 PASS
frame:music-grade-3 PASS
frame:music-grade-4 PASS
frame:music-grade-5 PASS
frame:music-studio-1 PASS
frame:music-studio-2 PASS
frame:music-studio-3 PASS
frame:play-an-instrument PASS
frame:sing-together PASS
frame:songwriting PASS
frame:music-production PASS
frame:how-music-works PASS
frame:music-2 PASS

Verdicts above are for the text after the fixes.

## Fixed and rechecked

Every music change was read in place against its whole frame. No row in `mu` changed. Nothing firm or soft from the first reading stands, and no fix broke anything.

| Finding | Right in the new text? |
|---|---|
| Studio 1, unit 1, FIRM (three edits) | Yes. Lesson 4 now teaches quarters, eighths, halves and rests from sounds the class has played for three lessons, and the marks fall in lessons 5 to 7. "Reading starts with four note signs, then the chart" agrees with it, and the same line in COURSES.md was changed to match |
| Studio 2, unit 1, chords in lesson 4 | Yes. "two or three for others" fits what Studio 1 hands on |
| Kindergarten, unit 3, clips | Yes. "each changing once" matches the look-for and the year-end check, which marks the change |
| Grade 1, short year | Yes. "Lucy Locket" is learned in the openings of unit 3, before or by lesson 3. The dropped words about the pattern are still in units 1 and 5 |
| Grade 4, unit 4, photographs | Yes. C7 photographs are on the list; the tune is still sung and played at two speeds |
| Music 2, unit 1, home note | Yes. "hum it, check a keyboard" matches the row; three songs are still named in the look-for |

**Studio 1, unit 1, the clock (estimates).**
- Lesson 4, no instruments handed out, 39 minutes: note signs and clapping about 18, the chart followed twice about 6, the riff by ear about 12. Full, but it fits.
- Lesson 5, 34 minutes: hold and tune 12, groove 8, reading task 12, with the clap and chart heard in groups of seven.
- Lesson 6: answers about 18, five trios on the riff about 8. Lesson 7: the other five trios about 8, then recording in two places, five turns, and one change, about 20.
- Lesson 8, the showing, was not changed: ten trios, five turns.
- All three marked tasks now come after teaching.

## Findings, first reading

One FIRM, five SOFT. The FIRM finding needs all three of its edits together.

| File | Kind | What is wrong | Exact old text | Exact new text |
|---|---|---|---|---|
| docs/courses/music-studio-1/frame.md, unit 1, What students learn | FIRM (1 of 3) | The course says "nothing is assumed", and `mu-s1-read-chart` promises that a student reads and claps quarters, eighths, halves and rests. No lesson teaches those notes. They first appear in lesson 4 as "three short tasks that show where each student starts", and those same tasks are the marks: "the three reading tasks done once in lessons 4 and 5". A grade 6 newcomer is marked before any teaching, against FRAME-SHAPE ("No one is marked before the lesson that teaches the item"). `mu-s2-syncopation`, `mu-s2-write-it-down` and `mu-s3-sixteenths` all rest on this step | Lesson 4: three short tasks that show where each student starts: clap a line of quarters, eighths, halves and rests; follow a chart while it plays; find a riff by ear. | Lesson 4: the notes for sounds already played: quarters, eighths, halves, rests; clap a line; follow a chart while it plays; find a riff by ear. |
| docs/courses/music-studio-1/frame.md, unit 1, Check set adds | FIRM (2 of 3) | Same finding: the marks must come after the teaching | the three reading tasks done once in lessons 4 and 5, | the three reading tasks done once in lessons 5 to 7, |
| docs/courses/music-studio-1/frame.md, From grade 5 | FIRM (3 of 3) | Same finding: this line says the note values are not taught | Reading starts at the chart, not at the note values. | Reading starts with four note signs, then the chart. |
| docs/courses/music-studio-2/frame.md, unit 1, lesson 4 | SOFT | "three chords for the rest". Studio 1 lets a student finish on a bass line, a riff or two chords, with a third only "if ready". Not marked here, and the new chord is taught in unit 2, so no chain breaks | bass note or one chord for newcomers, three chords for the rest | bass note or one chord for newcomers, two or three for others |
| docs/courses/music-kindergarten/frame.md, unit 3, To record | SOFT | The look-for is "moves at the moment it changes", but the clips made for it are only "pairing loud or quiet with fast or slow". Nothing says a clip changes | pairing loud or quiet with fast or slow | loud or quiet, fast or slow, each changing once |
| docs/courses/music-grade-1/frame.md, Short year | SOFT | Unit 3, lesson 3 uses "Lucy Locket", which is learned in unit 1. The short year leaves unit 1 out and does not say where the song is learned | "Down the Hall", which holds its pattern, is learned in the openings of unit 3 | "Down the Hall" and "Lucy Locket" are learned in the openings of unit 3 |
| docs/courses/music-grade-4/frame.md, unit 4, To record | SOFT | C7 is a new hand shape here and the course promises photographs, but only the earlier chords have them on a list | the tune sung and played, slow and at speed, 40 seconds | the tune sung and played, two speeds, 40 seconds; C7 photographs |
| docs/courses/music-2/frame.md, unit 1, lesson 3 | SOFT | "home, by humming, for three songs" drops half of `mu-h1-read`, which checks the hummed note on a keyboard | Lesson 3: home, by humming, for three songs. | Lesson 3: home: hum it, check a keyboard. |

## The line, kindergarten to high school

- **Chords.** Holds. Grade 4 checks C and A minor; F, then C7, are practice and never marked; grade 5 takes up F and C7 and checks two chords without a stop. Studio 1 starts again from nothing at two chords, Studio 2 adds one chord and a strum, Studio 3 uses three or four. High school starts again. Chords by number come in one key in How Music Works, or in the opening of Music 2, before the second key in `mu-h2-read`. The one weak spot, Studio 2 unit 1, is fixed.
- **Instruments.** One-finger and open-string claims for the ukulele are right (C, A minor, C7 and A7 one finger; open C, E and G fit C). Recorder is kept off chords, wind and string players are told they need written parts, and tone is not claimed.
- **Singing.** From grade 6 no one must sing alone to the class, the range is "today's", and private singing or a recording is always open.
- **Starting late.** A grade 9 beginner can start every first course, and a grade 6 beginner can start Studio 1 now that the FIRM finding is fixed.

## Checked

- PROGRAM, STANDARD, APPROACH, FRAME-SHAPE, the music blocks of COURSES, all music rows of the steps file and the course file, and all 15 frames, whole.
- Lesson totals, short plans, check lesson numbers and minutes, and the time to hear about 28 students in the showings and marked items.
- Skills, claimed ids and look-fors against the rows; works counts, date ranges and countries.
- By search: the death of Dolly Parton on 25 August 2026, so "1946 to 2026" is right in both frames; Kiri Te Kanawa and Joan Tower living; Steve Reich marking his 90th birthday in 2026; a 2026 list of deaths in popular music, which names none of Carol Kaye, Linda Ronstadt, Wendy Carlos, Carole King, Paul McCartney, Stevie Wonder, Sister Nancy, Grandmaster Flash, Angelique Kidjo, Jake Shimabukuro, Ysaye Barnwell, Maria Schneider or Kaki King; the 1759 and 1767 dates of "Haste to the Wedding" (the 1759 printing is under another title, "The Small Pin Cushion", and one source dates that book 1760).

## Not checked

- Most cited pages were not opened again. Facts that looked right were not searched one by one, and other makers marked living were not searched.
- No recording was heard and no arrangement or key was played.
- Whether linked recordings are on a given school's service, and rights outside the United States.
- The repository's check scripts were not run.

## After the recheck

The reader's last one-line wording fixes were then put in by the lead exactly as the reader wrote them, and the lead checked
each against the file. Nothing else changed after the recheck.

<!-- read-hashes {"prog:arts-and-music:mu": {"data/progressions/arts.csv#strand=mu": "37eda182fed81ffc"}, "frame:music-kindergarten": {"docs/courses/music-kindergarten/frame.md": "9a3f4deacd986fae"}, "frame:music-grade-1": {"docs/courses/music-grade-1/frame.md": "5fed909890e8931f"}, "frame:music-grade-2": {"docs/courses/music-grade-2/frame.md": "ce2f482932c7df4d"}, "frame:music-grade-3": {"docs/courses/music-grade-3/frame.md": "88279231cc7c8dc3"}, "frame:music-grade-4": {"docs/courses/music-grade-4/frame.md": "8a7186e7397ac914"}, "frame:music-grade-5": {"docs/courses/music-grade-5/frame.md": "f167b581ce9eb365"}, "frame:music-studio-1": {"docs/courses/music-studio-1/frame.md": "1f1f1bcce15b95f9"}, "frame:music-studio-2": {"docs/courses/music-studio-2/frame.md": "0692295bae9398e8"}, "frame:music-studio-3": {"docs/courses/music-studio-3/frame.md": "d62d0d59bc9fe54f"}, "frame:play-an-instrument": {"docs/courses/play-an-instrument/frame.md": "e241045d156d8143"}, "frame:sing-together": {"docs/courses/sing-together/frame.md": "d0e1444d23893846"}, "frame:songwriting": {"docs/courses/songwriting/frame.md": "80677c435311c7fb"}, "frame:music-production": {"docs/courses/music-production/frame.md": "13a4fcbbc96c4a81"}, "frame:how-music-works": {"docs/courses/how-music-works/frame.md": "9b985b99ec494a7d"}, "frame:music-2": {"docs/courses/music-2/frame.md": "71de60e70503e0e0"}} -->
