STATUS: PASS
Line: unit visual-arts-grades-9-to-12 14

**This is a confirming read of the last swaps only.** Read: my own diff of the live s14.md against `tmp/r2-read2-va14/before-fix3.md` (three lines changed: 120, 154 and 212) and every line they touch. The swaps are right and agree with both paths, the leave-out table and the owed table. Three small wording points are worth taking.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:119 | SOFT | key | Everyone now judges the film on day 412. Line 151 holds the key to Abara's film until the judgment is in, but nothing says the same of the class's film key, which sits in day 411's card line. Line 110 holds a key only "until the exit is in." | "**Key, the film** (kept by the teacher until day 412's judgment is in)**:** set 1, partly ..." |
| s14.md:139 | SOFT | leaving a work out | The column is headed "the wallpaper and the film." A student who leaves out only the film could once judge the wallpaper; now this column is their only task on day 412, so it should say so. | "Leaving out the wallpaper, the film or both" |
| s14.md:119 | SOFT | leaving a work out | The same point: only "a student who leaves out the wallpaper" gets the *Gull Sound* sets. | "a student who leaves out the wallpaper, the film or both has the *Gull Sound* sets on theirs" |

Counts: 0 FIRM, 3 SOFT.

All three are in `tmp/r2-read2-va14/fix4.py <in> <out>`, run on a copy: each old text found once, unitplan.py passes.

For the layer above: none (days.csv, day 412, says "Reihana's work or the wallpaper"; judging her work meets it).
For the layers below: none

Checked:
- **The new sample (120), piece by piece against the film's card (114):** a long painted shore; people clash; real performers from many Pacific communities; Aboriginal people brought forward; their own songs and dances. All are on the card, and the verdicts match the film's key: partly, does well, does well. It has three verdicts, each with something seen, one agreement and one difference. "Would spoil a quiet dinner" is given as the wallpaper company's test, not as the student's view of the film, and nothing speaks for a people.
- **Copying:** day 411 tries only the wallpaper, and its exit asks for a guess about the film. The answer to day 412 is not given there.
- **Leaving out (145, 146):** the mural on day 411, Abara's film on day 412, mended on 415 and revised on 428. The prompt is now the same shape as the class's.
- **Shorter path (226 to 228, 234):** already judged the film; homework holds the wallpaper reading and its key, which does not judge the film.
- **Day 479 (154):** the card "printed with the *Gull Sound* sets" keeps the sentence frame and names neither left-out work. It agrees with lines 119 and 200.
- **Step 8 (212):** agrees with the day 438 groups (195) and line 199. Clock 5 + 35 + 2 + 3 = 45. The judgment is unscored and is rightly not in the owed table.

Pages opened: none new. The sample adds no outside fact; the card's sources were not reopened for this read.

Not checked: the rest of the plan (read in small2).

unitplan.py check: 0 failures on s14.md.

<!-- read-hashes {"unit:visual-arts-grades-9-to-12:14": {"docs/courses/visual-arts-grades-9-to-12/s14.md": "80d3486b810d6f5c"}} -->
