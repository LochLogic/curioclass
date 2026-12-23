STATUS: PASS
Line: skills english-language-arts-grade-5

The grade 5 skills content (lane job acea83e26, 50 files) is complete and sound in structure. The sequence has 110 rows, one for each Understanding, Application and Fluency day in days.csv (46 + 63 + 1), with no rows for Check or Respond days. Week and unit match each day. Each new pattern starts on its week's first Skills day. Tuesday and Thursday warm-ups are sentence combining, and every other warm-up is `parts:`. Every warm-up ID exists earlier in the file. Every pattern returns in a warm-up within 2 weeks and again within 6. All 46 combining pairs and all 36 transfer words were found in the cited texts. The paragraph locators were checked by counting from the named heading. The order follows e5-long-words. It opens where grade 4 ends (syllables, stress and schwa, then four and five beats) and then adds the grade 5 inventory: -ity, -ian, -ial, prefixes on them, dict, spect, bio, a struct/form retrieval, geo, meter and therm, mit/miss, inter- and trans-, cred, -ive and -ance, compete and competition (base kept), multi-, a scrib/tract/ject retrieval, aqua and hydro, report endings and stress homographs. Every skill value is a grade 5 progression ID. There are 32 fluency passages, one per Skills week (weeks 1 to 15 and 17 to 31) plus reserves for 16 and 32. They run 162 to 243 words and fit their units. Twenty-seven are excerpts of `ours` unit texts and name them; they are word-exact (fl06 and fl11 drop only a code mark and an italic), and the other five are originals. Teacher and student copies match, every sentence end has `//`, and the word_count headers are exact. Spot-checked facts hold: Robinson's 1972 World Series request, the February 10, 1946 wedding by Karl Downs, the April 15, 1947 opener against Boston with the Culler-Jorgensen-Robinson out, and the freshwater shares in fl25. The 12 cold reads are originals of 201 to 227 words, alternating story and explanation. Their running counts are exact. Difficulty is even within each season and rises across seasons (estimated FK: fall 4.6 to 5.2, winter 5.2 to 6.2, spring 5.4 to 6.3). The flags (111 / 123 / 136 WCPM) are 10 below the Hasbrouck and Tindal 2017 grade 5 medians of 121 / 133 / 146, cited without copying the table, and the worked arithmetic is right. Both survey forms have 63 groups (41 grade 4 groups, then 22 grade 5), with 4 real and 2 labelled made-up words each, easiest first, plus a record sheet and the stop rule. All 151 links in the catch-up map resolve, with cycles matched to their units, and the map flags readers that look too young and gives plain substitutes. The FIRM faults were all in the CSV. Exit splits buried the taught ending or root (pe|di|a|tri|cian, fi|nan|cial, ir|ri|ga|tion, pho|to|graph|ic, an|e|mom|e|ter, de|hy|drate) or broke grade 4's double-letter and -ed conventions (per|mit|ted, dis|or|gan|ized). Fifteen exit-spelling pairs carried a word off the day's pattern, mostly on Fridays. All are fixed.

| File:line | Severity | What | Exact fix (FIXED or not) |
|---|---|---|---|
| skills-sequence.csv:15 | FIRM | split cus\|to\|di\|an hides -ian on the -ian row | cus\|tod\|ian FIXED |
| skills-sequence.csv:16 | FIRM | split pe\|di\|a\|tri\|cian buries -ian | pe\|di\|a\|tric\|ian FIXED |
| skills-sequence.csv:17 | FIRM | split math\|e\|ma\|ti\|cian buries -ian | math\|e\|mat\|ic\|ian FIXED |
| skills-sequence.csv:18 | FIRM | split op\|ti\|cian buries -ian | op\|tic\|ian FIXED |
| skills-sequence.csv:20 | FIRM | split fi\|nan\|cial buries -ial | fi\|nanc\|ial FIXED |
| skills-sequence.csv:21 | FIRM | split ter\|ri\|to\|ri\|al joins base letters to the ending | ter\|ri\|tor\|ial FIXED |
| skills-sequence.csv:22 | FIRM | split pres\|i\|den\|tial breaks president and buries -ial | pres\|i\|dent\|ial FIXED |
| skills-sequence.csv:23 | FIRM | split ed\|i\|to\|ri\|al joins base letters to the ending | ed\|i\|tor\|ial FIXED |
| skills-sequence.csv:24 | FIRM | exit partial; equality have no prefix on the prefixes row | impurity; insecurity FIXED |
| skills-sequence.csv:26 | FIRM | exit magician off the prefix pattern | unofficial; inactivity FIXED |
| skills-sequence.csv:27 | FIRM | exit historian; partial off the prefix pattern | inequality; unofficial FIXED |
| skills-sequence.csv:29 | FIRM | split dic\|tat\|ing breaks dict on the dict row | dict\|at\|ing FIXED |
| skills-sequence.csv:31 | FIRM | exit social off the dict pattern | dictate; contradict FIXED |
| skills-sequence.csv:37 | FIRM | exit verdict off the bio pattern | biographer; biological FIXED |
| skills-sequence.csv:41 | FIRM | exit predict off the struct/form pattern | structure; formation FIXED |
| skills-sequence.csv:44 | FIRM | exit biologist off the geo pattern | geometry; geographer FIXED |
| skills-sequence.csv:48 | FIRM | exit geology off the meter/therm pattern; split an\|e\|mom\|e\|ter breaks meter | thermal; thermometer; an\|e\|mo\|meter FIXED |
| skills-sequence.csv:49 | FIRM | split pho\|to\|graph\|ic breaks photo (grade 4 fixed pho\|to\|cop\|ies the same way) | photo\|graph\|ic FIXED |
| skills-sequence.csv:53 | FIRM | split pho\|to\|syn\|the\|sis breaks photo | photo\|syn\|the\|sis FIXED |
| skills-sequence.csv:56 | FIRM | exit formation off the tele/graph/photo pattern | telephone; photocopy FIXED |
| skills-sequence.csv:59 | FIRM | split com\|mer\|cial buries -ial | com\|merc\|ial FIXED |
| skills-sequence.csv:60 | FIRM | split res\|i\|den\|tial buries -ial | res\|i\|dent\|ial FIXED |
| skills-sequence.csv:64 | FIRM | split per\|mit\|ted hides the doubled letter (grade 4 convention skip\|p\|ing) | per\|mit\|t\|ed FIXED |
| skills-sequence.csv:66 | FIRM | exit respect off the mit/miss pattern; split trans\|mit\|ter hides the doubled letter | mission; submission; trans\|mit\|t\|er FIXED |
| skills-sequence.csv:75 | FIRM | exit mission off the cred pattern | credibility; discredit FIXED |
| skills-sequence.csv:79 | FIRM | exit equality off the -ive/-ance pattern | active; effective FIXED |
| skills-sequence.csv:87 | FIRM | exit transport off the multi- pattern | multiday; multicolor FIXED |
| skills-sequence.csv:90 | FIRM | split in\|fra\|struc\|ture breaks struct (grade 4 convention re\|struct\|ur\|ing) | infra\|struct\|ure FIXED |
| skills-sequence.csv:92 | FIRM | split de\|hy\|drate breaks hydr on the hydro row | de\|hydr\|ate FIXED |
| skills-sequence.csv:93 | FIRM | split re\|hy\|drate breaks hydr | re\|hydr\|ate FIXED |
| skills-sequence.csv:95 | FIRM | exit structure off the aqua/hydro pattern | hydration; hydropower FIXED |
| skills-sequence.csv:96 | FIRM | split ir\|ri\|ga\|tion buries -ion (grade 4 convention script\|ion) on the endings row | ir\|ri\|gat\|ion FIXED |
| skills-sequence.csv:98 | FIRM | split pol\|lu\|tion buries -ion | pol\|lut\|ion FIXED |
| skills-sequence.csv:99 | FIRM | split al\|lo\|ca\|tion buries -ion | al\|lo\|cat\|ion FIXED |
| skills-sequence.csv:108 | FIRM | split un\|for\|get\|ta\|ble hides the doubled letter and -able | un\|for\|get\|t\|able FIXED |
| skills-sequence.csv:109 | FIRM | split dis\|or\|gan\|ized lumps -ed (grade 4 fixed vis\|ual\|ized to vis\|ual\|iz\|ed) | dis\|or\|gan\|iz\|ed FIXED |
| skills-sequence.csv:110 | FIRM | exit action; quality have no root and no stress shift on the mixed roots and stress row | transmission; inspection FIXED |
| skills-sequence.csv:19 | SOFT | split vet\|er\|i\|nar\|i\|an splits -ian into two parts, out of step with the -ian rows | vet\|er\|i\|nar\|ian FIXED |
| skills-sequence.csv:25 | SOFT | split un\|re\|al\|i\|ty breaks real and makes re look like the prefix re- | un\|real\|i\|ty FIXED |
| skills-sequence.csv:2 | SOFT | warmup "parts: " is empty on day 1 (grades 3 and 4 do the same) | could cite g4 IDs. Not fixed |
| skills-sequence.csv:2-6 | SOFT | week 1 mixes in two-syllable words with no weak vowel (magnet, robot, rainbow, turtle; exits window, music, speaker) on the schwa row | lean to schwa words. Not fixed |
| skills-sequence.csv:7,9,10,70 | SOFT | splits syllabify non-root bases (dis\|a\|gree\|ment, mis\|un\|der\|stand\|ing, re\|or\|gan\|iz\|ing, trans\|con\|ti\|nen\|tal), as grade 4 left dis\|ap\|point\|ment | Not fixed |
| skills-sequence.csv:17 | SOFT | dictation word Canadian is a proper noun | Not fixed |
| skills-sequence.csv:38 | SOFT | teach sentence names reconstruction, which is not in together | Not fixed |
| skills-sequence.csv:44,48,56,60,95 | SOFT | Friday dictation words come from earlier patterns (structure, photograph and others); acceptable as mixed review | Not fixed |
| skills-sequence.csv:106 | SOFT | exit social only loosely fits the mixed roots and stress row | Not fixed |
| decoding-survey.md Form A | SOFT | six real words repeated within the form (mission 21/52, activity 26/43, transport 34/54, transform 40/54, reconstruction 41/63, thermometer 50/51) | 43 humidity, 51 hypothermia, 52 dismiss, 54 transit and transparent, 63 photosynthesis FIXED |
| decoding-survey.md Form B | SOFT | five real words repeated within the form (ability 26/61, unavailable 41/42, official 45/61, geothermal 49/51, transmit 52/54) | 42 unbelievable, 49 geoscience, 54 translation, 61 community and residential FIXED |
| decoding-survey.md | SOFT | 15 real words appear in both forms (some by design in group 28; also track, permit, project, object) | Not fixed |
| catch-up-map.md row 34 | SOFT | return g5-p18 (mit/miss) does not teach port | Not fixed |
| g5-fl25.md Sources | SOFT | note speaks of a "prose excerpt" though the passage is an original story using the table's numbers | Not fixed |
| g5-orf-s2.md | SOFT | "A number tells the manager how long the final guest waited" reads oddly after a paragraph on averages | Not fixed (a change would shift the running counts) |
| g5-fl01.md | SOFT | the garden-meeting story ties only loosely to unit 1's human-rights topic | Not fixed |
| oral-reading-record.md | SOFT | the scheduling paragraphs (replacement turns, window arithmetic) are long for a teacher page, as in grade 4 | Not fixed |
| texts-out | SOFT | no _scratch/l87/texts-out/english-language-arts-grade-5-skills.csv in this checkout (scratch is not committed), so the ela-texts rows for the 44 new texts could not be checked | lead to confirm. Not fixed |
| gate index-reports | SOFT | 49 orphan lines, one per job-made page and text: no day file leans on them yet, because the skills section plans come after this read | clears when the section plans add leans_on. Not fixed |

Counts by kind
- FIRM 37 rows (39 faults), all fixed. 26 wrong or inconsistent splits: buried -ian/-ial/-ion endings (lines 15, 16, 17, 18, 20, 21, 22, 23, 59, 60, 96, 98, 99), broken roots (29, 48, 49, 53, 90, 92, 93), hidden doubled letters or lumped -ed (64, 66, 108, 109). 15 off-pattern exit words (24, 26, 27, 31, 37, 41, 44, 48, 56, 66, 75, 79, 87, 95, 110). No non-words, misspellings, wrong glosses, wrong facts, wrong flag numbers, broken links, inexact excerpts, wrong running counts, UK spellings, em dashes or unkind content found in the job's files.
- SOFT 19 (4 fixed: lines 19 and 25 splits; the within-form repeats in survey forms A and B).

Fixed and re-checked
- data/plans/english-language-arts-grade-5/skills-sequence.csv (csv module; columns, row order, CRLF line endings and quoting kept; 39 rows changed, nothing else)
- courses/english-language-arts-grade-5/skills/decoding-survey.md (11 words in 9 rows; no real word now repeats within a form)
- Re-run: `scripts/skills.py check english-language-arts-grade-5` gives 0 failures. My own checks are clean: row set against days.csv, weeks, units, warm-up kinds by weekday, earlier IDs, 2- and 6-week spacing, exit words not in together, split word new, sentence length, combining sentences and transfer words found in their texts, fluency and cold-read counts.
- `scripts/gate.py --course english-language-arts-grade-5` (after fixes): 470 failing lines, and no baseline exists for the course. The only lines in the job's files are the 49 index-reports orphan lines above. The rest are in files this job did not touch: 405 other orphans, 6 UK-spelling lines (frame.md, g5-u1-02, rendered s01 to s04), 5 needs_text lines in s04, 4 two-page lines in u02 cold responses, and 1 items.csv text-share line.
