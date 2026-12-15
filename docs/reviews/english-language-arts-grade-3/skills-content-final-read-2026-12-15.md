STATUS: PASS
Line: skills english-language-arts-grade-3

Verdict. The grade 3 skills content is sound and close to the spec. I read the whole sequence (100 rows, one for each Understanding or Application day, none for Check or Respond days). It opens with the six syllable types and grade 2's un-, re- and dis-. It then teaches pre-, mis-, -ful, -less, -ness, -ly and -able in unit 1, the Latin suffixes -tion, -sion, -ment and -ous in unit 2, multisyllable division in unit 3, and spelling changes and irregular vowels in unit 4, which matches e3-long-words and the frame. The week numbers, units, skill ids (all grade 3 ids), warm-up ids (always earlier ids), the Tuesday and Thursday combining pattern, the dictation limits and spacing (every pattern returns in a warm-up within 10 and within 30 course days) all check by script. Every transfer word and every combining sentence was found in the named unit text. Each pattern starts on a Monday, or on the first skills day after a Check or Respond Monday, with a note. Words are real and fit the age. I found twelve FIRM errors in the sequence: one exit_split was not a real word, two exit_spell cells were off the row's pattern, and nine exit_split answers split doubling or y-to-i words by syllable, which hides the ending the row teaches and breaks the file's own famil|ies, stud|ies and skat|ing pattern. The catch-up map had one FIRM error, an encoding fault. All are fixed. The 32 fluency passages are 159 to 244 words, on the unit topic, with matching student and teacher copies and sensible phrase marks. 31 are word-exact excerpts of unit texts whose rights are `ours` or CC BY 4.0 with attribution, and one is an original frog poem. The 12 cold reads are originals of 201 to 220 words, half stories and half explanations. Every running count is exact in all 12 files. Difficulty is even within each season and rises from fall through winter to spring (rough FK: fall 1.5 to 2.3, winter 2.2 to 2.9, spring 3.0 to 3.5). The flags are correct: 73, 87 and 102 WCPM, ten below the Hasbrouck and Tindal 2017 grade 3 medians of 83, 97 and 112, cited and not copied. The survey's real and made-up words check, and its stop rule matches the spec. Every catch-up cycle and reader exists and teaches what the map says, checked against the grade 1 and 2 section plans and ela-texts.csv. The routine cards are usable by one teacher with 30 children. Grade 3 to 5 skills section plans can be built on this content.

## Findings

| File:line | Severity | What | Exact fix |
|---|---|---|---|
| data/plans/english-language-arts-grade-3/skills-sequence.csv:4 (day 3) | FIRM | exit_split `game|time`: "gametime" is not a standard word (it is "game time") | `sun|rise: the time the sun comes up` (FIXED) |
| skills-sequence.csv:39 (day 55) | FIRM | exit_spell `motion` is not on the row's pattern (-ment) | `shipment; pavement` (FIXED) |
| skills-sequence.csv:50 (day 70) | FIRM | exit_spell `station` is not on the row's pattern (change final y) | `cried; pennies` (FIXED) |
| skills-sequence.csv:44, 46, 74, 77, 93 (days 62, 64, 111, 120, 142) | FIRM | Doubling rows split by syllable (`hum|ming`, `tug|ging`, `nod|ding`, `clap|ped`, `slip|ped`), which shows no base and no ending | `hum|m|ing`, `tug|g|ing`, `nod|d|ing`, `clap|p|ed`, `slip|p|ed`, meanings kept (FIXED) |
| skills-sequence.csv:47, 49, 50, 94 (days 67, 69, 70, 143) | FIRM | y-to-i rows split by syllable (`pup|pies`, `hur|ries`, `emp|ties`, `par|ties`), inconsistent with the file's `famil|ies`, `stud|ies`, `tid|ied` | `pupp|ies`, `hurr|ies`, `empt|ies`, `part|ies` (FIXED) |
| courses/english-language-arts-grade-3/skills/catch-up-map.md:59 | FIRM | Encoding fault: `try ?We are running on the track.? Keep` | Curly quotes: `try “We are running on the track.” Keep` (FIXED) |
| skills-sequence.csv (days 137 to 140) | SOFT | Irregular words (RF.3.3d) are taught as a pattern only in week 28. The frame says "throughout"; routine-long-words.md covers it only with one irregular word a week from the current reading | In the section plans, name the week's irregular word, or spread g3-p28 words over the Friday reviews |
| skills-sequence.csv:2 (day 1) | SOFT | warmup is `parts: ` with no ids (none exist yet) | Leave it, or write `parts: grade 2 short vowels`. The routine card already covers day 1 |
| skills-sequence.csv:8 and 12 (days 7, 11) | SOFT | Teach sentences recall careful, careless, helpful and helpless on syllable-type and un-/re- rows, a month before g3-p06 | Trim to the row's own pattern |
| skills-sequence.csv:61 (day 94) | SOFT | prearrange, mismanage, miscalculate and preselect are a stretch for grade 3. The teach wording "restore mis-" is unclear | Use misbehave, preheat, misread and preschool, and say "add mis-" |
| skills-sequence.csv:15, 57, 42, 63 (days 16, 88, 58, 96) | SOFT | Weak glosses or splits: `dis|able: turn off a function`, `tri|cy|cle: a ride with three wheels`, `jeal|ous` (no free base), `grate|ful` (the base is not "grate") | For example: "make something stop working", "a bike with three wheels". Pick exit words with a free base |
| skills-sequence.csv (pattern ids) | SOFT | g3-p16 is never used (the week 16 gap), and g3-p21 is reused on days 151 and 155 | Harmless. Note it for the section data job |
| catch-up-map.md:19 | SOFT | Group 7 (old, ind, ild) returns to g3-p28, which holds could, touch, said and great, not these families | Say "no grade 3 row; use g3-p28's mapping routine" |
| catch-up-map.md:59 | SOFT | "On days 15 and 30 revisit the fall gap" does not say what days 15 and 30 count from | "After 15 and 30 catch-up sessions" or the like |
| oral-reading-record.md:24 | SOFT | Hearing every child every two weeks needs about 16 cold passages per child a year. The 12 built forms do not cover that, so the teacher must find matched passages (the file says so) | Consider a reserve set of cold reads per grade |
| texts/g3-orf-f3.md:23 | SOFT | "We just moved in" sits oddly with a dog that has sung in the building daily | "We moved in last month" |

Counts: FIRM 13 (12 cells in 11 sequence rows, plus 1 encoding fault), all fixed. By kind: 1 non-word, 2 exit words off the pattern, 9 wrong splits, 1 encoding fault. SOFT 10.

## Fixed and re-checked

- skills-sequence.csv: 12 cells on the 11 rows for days 3, 55, 62, 64, 67, 69, 70, 111, 120, 142 and 143, rewritten with the Python csv module (column order, LF endings and quoting kept; the diff shows only those 11 rows). After the fix I re-ran the structure, transfer, combining-sentence and spacing scripts: no failures. No exit_spell word is in its row's together_words. sunrise is not used earlier.
- catch-up-map.md:59: the quotes are fixed and the file has no other non-ASCII faults.
- `python -X utf8 scripts/skills.py check english-language-arts-grade-3`: 0 failures, 1 `-` gap. Note that this script checks items.csv, not skills-sequence.csv.
- `scripts/gate.py --course english-language-arts-grade-3`: it reports no baseline because the job's files are uncommitted, so it cannot tell new lines from old. None of its failing lines name a skills, fluency or cold-read file. The lead should re-run it after committing.

## Checked / not checked

Checked:
- All 100 sequence rows read in full, including every exit_split and every pattern's spelling.
- The day set, week, unit and weekday rules, skill ids, warm-up ids, spacing and dictation limits, by script.
- Every transfer word and every combining sentence against the named text.
- All 32 fluency passages: word counts, that the student and teacher copies match, and that each excerpt is word for word in its source. Seven passages read in full for fact and tone (fl08, 12, 13, 15, 25, 26, 28, 32; the freshwater shares and the USGS 80 to 100 gallons figure are correct).
- All 12 cold reads: read in full, and every running count verified exactly in all 12 files.
- The flags against Hasbrouck and Tindal 2017.
- Every survey word: the made-up words are not real words, and the groups match the e2 rows.
- Every catch-up cycle against the grade 1 and grade 2 plans and ela-texts.csv.
- The three routine cards.

Not checked:
- _scratch/l87/texts-out (out of bounds), so I could not confirm the ela-texts.csv row for the original g3-fl08.
- The facts inside the unit texts the fluency passages excerpt (owned by the unit text reads).
- The rest of the fluency passages beyond word counts and fidelity to their source.
- The gate's new-line comparison (it needs a commit).
