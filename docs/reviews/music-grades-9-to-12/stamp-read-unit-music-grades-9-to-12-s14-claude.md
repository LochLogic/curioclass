STATUS: PASS
Line: unit music-grades-9-to-12 14

The final read (r/u3) failed s14 on one FIRM: the discipline words swapped three of the frame's six words (justify, research, process) for `alto clef` and `tenor clef`. I put the frame's six words in line 27, with the starters the report proposed, and moved alto and tenor clef into the Technique line as step-card terms. I also took two one-line SOFTs that were clearly right: the baseline comparison (day 428 only) and the Takemitsu essay date (the 1989 essay, collected in *Confronting Silence*, with no book year given). The new words pushed the plan over the 1,600-word cap, so I trimmed wording in fields 2, 8 and 10. I removed two source links the plan marked "not opened" (Smithsonian, IRCAM); nothing in the plan rested on them. I re-read the plan in full as contributor reader against frame row 14, the scope's unit 14 entry, days.csv 401 to 436, arts.csv mu-g11-express and mu-g11-revise, APPROACH, STANDARD and UNIT-PLAN, and found no further FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/music-grades-9-to-12/s14.md:27 | FIRM | data-agreement | The words dropped justify, research and process (frame row 14); the clefs were taught as words. | Fixed: justify, defend, reading, research, process, compare, each with its starter; the clefs are step-card terms on line 20. |
| s14.md:90 | SOFT | other | The baseline (revision-trail look-for) was compared with day 417, which scores a different look-for. | Fixed: "compared with day 428 (the draft trail) for growth". |
| s14.md:24 | SOFT | source | The 1989 date was given to *Confronting Silence* (the book). | Fixed: "the 1989 essay ... collected in *Confronting Silence*", with no book year (the book was not opened). |
| s14.md:64, :132 | SOFT | other | Letter C holds two errors, and item 427's "omits clef/dynamic markings" is not in C's text. | Left (not a one-line fix). |
| s14.md:86 | SOFT | other | The day 435 unseen work is still "e.g." | Left (to be named when the score card is made). |
| s14.md:74, day 434 | SOFT | data-agreement | The day 434 goal says "mid-unit marks acted on", but the map had no marks. | Left (days.csv goal; for the lead). |

Counts: 1 FIRM, 5 SOFT.

The read found 1 FIRM. Fixed and re-checked:
1. s14.md:27: the discipline words are now `justify`, `defend`, `reading`, `research`, `process` and `compare`, with the report's starters for the three new words.
2. s14.md:20: Technique step (2) names `alto clef` and `tenor clef` as step-card terms.
3. s14.md:90: the baseline is compared with day 428 only.
4. s14.md:24: the Takemitsu essay is dated 1989 and described as collected in *Confronting Silence*.
5. Word-cap trims, wording only: s14.md:10 (hook), :12 (closing claim: the list of makers is cut; field 2's works still name them), :13 (teaching moves), :26 (showing timing now points to field 5, which holds the same 45 minutes), :146 (supplies), :148 (safe use: the cable rule is stated once, for day 427). In :157 and :159 the unopened Smithsonian and IRCAM links and their browser checks are gone.

Checks after fixes:
- `python -X utf8 scripts/unitplan.py check music-grades-9-to-12`: PASS for all 19 plans.
- `python -X utf8 scripts/plan_facts.py music-grades-9-to-12 s14.md`: runs cleanly. The progression words (mu-g11-express: justify, defend; mu-g11-revise: research, process, compare) are now all taught.
- No days.csv cell changed. No em dashes; US spelling.

<!-- read-hashes {"unit:music-grades-9-to-12:14": {"docs/courses/music-grades-9-to-12/s14.md": "576a8c91f572b21e"}} -->
