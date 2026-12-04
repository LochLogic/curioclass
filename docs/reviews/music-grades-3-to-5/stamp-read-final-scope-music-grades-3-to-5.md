STATUS: PASS
Line: scope music-grades-3-to-5 (trusted final read, align up)

I read the scope and sequence and all 192 rows of days.csv in full against the green frame, the frames.csv row, the mu grade 3 to 5 progression rows, the arts lens and the named APPROACH sections. Unit order, day counts, check weeks, owned and assessed ids, school days and the teach-before-assess ladder all hold, and I found no hard fault, so this is a PASS with ten soft notes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| data/plans/music-grades-3-to-5/days.csv:30 | SOFT | minutes | Day 29's written card has two excerpts under a minute each, each played twice (up to 4 minutes), plus MU:Re8.1.3a (two differences), MU:Re7.2.3a (three prompts) and MU:Re9.1.3a (checklist and fit), all in the frame's 6 minutes. It can run if students write while they listen, but it is tight for grade 3. The frame sets this load, and scope For the lead item 1 already flags it. The same applies to days 93 and 157. | The lead decides at the structure pass. The unit plan can take the timetable's spare minute for the card (3+7+3+24+3 = 40). |
| docs/courses/music-grades-3-to-5/scope-and-sequence.md:38 | SOFT | self-consistency | The scope says technique is always shown on an Understanding day before an Application day uses it. But MU:Cn10.1.3a, .4a and .5a are first met on Application days 6, 70 and 134, and no Understanding day carries them. This is not a ladder gap, because the frame "I like, I know, I can, so I chose" is taught on those days before the checks on days 15, 79 and 143. | Add a sentence to line 39 saying the Cn10 frame is shown inside the Application day that first uses it. |
| data/plans/music-grades-3-to-5/days.csv:30 | SOFT | tagging | Check and respond days 29, 30, 47, 48, 93, 94, 111, 112, 157, 158, 175 and 176 list the sampled earlier-unit codes (for example MU:Re7.2.3a, MU:Re9.1.3a) without their skill (mu-g3-respond, mu-g3-express) in the skills column. | Add the sampled row's skill id to the skills cell of those twelve rows. |
| docs/courses/music-grades-3-to-5/scope-and-sequence.md:65 | SOFT | table vs days | The four-processes table lists Perform on days 5, 69 and 133, which have no Pr code (the singing there is practice). It also leaves out the check and respond days 29/30, 47/48, 93/94, 111/112, 157/158 and 175/176 that carry those units' codes. | Mark 5, 69 and 133 as "practice" and add the course-check days, or say in a note that course checks are listed under Course-level checks. |
| data/plans/music-grades-3-to-5/days.csv:67 | SOFT | fact to verify | Day 66 says Kidjo's "Agolo" is "sung in Fon". A web search did not confirm the language, and the frame names no language. | The unit plan confirms the lyric language on the artist's or label's page, or the day drops "sung in Fon". |
| docs/courses/music-grades-3-to-5/scope-and-sequence.md:351 | SOFT | frame wording | The scope's MU:Re8 grade 3 item asks for "one loudness and one speed difference", while the frame's unit 2 evidence line says "one loudness or speed difference". The scope asks for more, it is flagged in For the lead item 1, and the id is unchanged. | No scope change. The frame's wording is the lead's call. |
| data/plans/music-grades-3-to-5/days.csv:51 | SOFT | retrieval content | Day 50's retrieval for mu-g2-read is "so, mi and la read on a staff". The frame's unit 4 retrieval for that row is "rhythm and melody patterns read with a rest". | Change the note to "rhythm and melody patterns read with a rest, so, mi and la on a staff". |
| data/plans/music-grades-3-to-5/days.csv:32 | SOFT | typo | Day 31's note runs "printed map Sensitivity: Brazilian music" with no period. | Add ". " after "printed map". |
| docs/courses/music-grades-3-to-5/scope-and-sequence.md:30 | SOFT | wording vs frame | The scope says "five minutes a row" for retrieval, while the frame says a retrieval task takes ten minutes. Day 2 of each unit (two rows) is 10 minutes, which matches. The extra single-row retrievals in the second table are 5 minutes, which the frame does not address. | Add "(the unit's day 2 task, two rows, is the frame's ten minutes)". |
| data/plans/music-grades-3-to-5/days.csv:143 | SOFT | load | Day 142 holds the warm-up (5), the MU:Pr4.2.5c writing alone (10), and finishing the kept card, log page, four-box card, self-check and portfolio reflection in the remaining about 19 minutes. It fits, but it is full. | The unit plan may move the four-box card to day 140, which already adds a tie on the log page. |

Counts: 0 FIRM, 10 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week, 96 weeks. The scope matches (16+12+2+16+2+16 = 64 a year).
- All 63 ids (21 a year) are placed in days.csv in their own grade year. Each unit carries only its owned ids, matching the frame's Units table. Every owned id is assessed on a check day, and every assessed code was taught on an earlier day in the same unit (scripted, then rechecked by hand).
- Every school_day equals ceil(5n/2). Checks fall on days 29, 47, 93, 111, 157 and 175 in week 15 or 24 of their year, and the concert check days fall on days 61/63, 125/127 and 189/191 in weeks 31 and 32. The rehearsal-log takes are on days 181, 184 and 188 in weeks 27, 28 and 30, and day 183 is in week 28, after math grade 5 unit 9.
- The units followed by a course check (2, 3, 6, 7, 10, 11) end with a rehearsal and revision day and a supported practice day, with kept work handed in and scored once, as the frame sets.
- Each critique falls on the second or a later application day, followed by revision and then the showing or check. The baseline look is on each unit's first Fluency day.
- Check-day timetable: 3+6+3+24+3 = 39 minutes.
- Once-a-week path: 8+6+2+7+2+7 = 32 sessions. Check sessions fall in weeks 15 and 24, and the concert check days merge.
- Fold-in days are all Fluency days.
- Cn10 own-taste tasks (days 6, 70, 134 and the check talk items on days 15, 79, 143) carry the invented or public option, marked the same.
- Leans: math 3.NF.A.1, 4.NF.A.1 and 5.NF.A.1, ELA SL.3.1 and W.4.1, with the "if later" lines kept.
- Facts checked: Black Lodge Singers, Diabaté and Sissoko, "Cielito Lindo", "Hine e Hine", "Clair de lune" (1905), Abing (1950 recording), Cotten "Freight Train" (1958), Villa-Lobos (1930), Sweet Honey in the Rock (1973) and Barnwell, AlHaj, Dvořák (1893) and Burleigh, Ulali, Anoushka Shankar, Smetana (1874), Montgomery Starburst (2012), Silkroad Ensemble (1998), Makeba, the Bernstein Berlin 1989 "Freiheit" concert, Márquez Danzón No. 2 (1994), the steelpan, Tate, Liliʻuokalani, "Skip to My Lou", and Ginastera "Malambo" (1941) with the Simón Bolívar orchestra and Dudamel. None was wrong. "Agolo" in Fon is unconfirmed (SOFT above).
- Script runs: frame.py check shows 0 failures and unit days of 60 a year. frame.py calendar, stale.py check and check_safety.py printed no line naming this course.

Not checked:
- unit plans, sections and days pages (below; align up)
- museum or archive pages: the scope and days.csv carry no direct museum link to open

<!-- read-hashes {"ss:music-grades-3-to-5": {"data/plans/music-grades-3-to-5/days.csv": "42df514b4dcb1d7e", "docs/courses/music-grades-3-to-5/scope-and-sequence.md": "6a877a1c414432a8"}} -->
