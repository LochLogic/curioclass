# Cold key read: science-grade-7 unit 3, full read

Run: science-grade-7-u03-20261222-1. 27 items, 27 solved cold. One blocking fault (s03-X56). None exposed, none unsolved.

## Exposure

None. Files opened before reveal: the job file, docs/pipeline/briefs/key-read.md, packet.md, answers.csv, one picture (7dc2454eea270477.png), and through `view` the student pages for days 42, 44, 53, 54, 55, 61, 62, 63, 64, 65 and 66. The other pictures were read from the drawing code printed on their pages, not opened as PNGs.

## Rules broken

- Before reveal, the command that read the job file also listed the folder that holds it, `_scratch/push-2026-12-22/science/`. Only file names showed. None named an item's answer.
- Several `view` commands, and later several `ledger.py show` commands, were sent together instead of one at a time. Four `view` outputs were cut short because the packet already printed those pages. The save and the reveal were separate.
- After reveal I used a file name search on the course folder and the plan folder, one text search each in items.csv and scripts/lesson.py, and read a short part of lesson.py to check that the day 62 slip prints a drawing box. It does.

## Blocking fault

**s03-X56 (day 56 exit). The key turns down a right answer.** Part (b) asks how the thick mucus "could affect one other part of the body." A child can truthfully say that more sugar stays inside and moves on to the large intestine. Day 49 taught that what is not taken in goes there, and the large intestine is another part of the body. The scoring step accepts only "links lower delivery by the blood to one named part," and the day 56 sort puts an answer with no link through the blood in "Nearly." The question never says the part must be fed by the blood or lie outside the gut. I found this second answer while solving, before reveal.

- Exact change, stem of s03-X56 in items.csv: replace "(b) Explain how it could affect one other part of the body." with "(b) Explain how it could affect one part of the body outside the gut."
- The key, steps, samples and day 56 sort can stay as they are.
- Stage: data.

## Small faults

None of these can turn a right answer into a wrong one under the day's own sort, so none blocks.

1. **s03-X45, step 2.** It accepts a question about "the water or how the lining works." "What caused the sores?" is also left open by the pair. The day 45 sort accepts any open question, so it earns credit. Change the step to "asks an open question about the water, how the lining works or what caused the damage." Stage: data.
2. **s03-X42, step 1.** It wants a question about something moving or changing in the body. "Does this happen on flat ground too?" is a sensible first question. The day 42 sort does not use the question at all. Change the step to "asks a question about Sam's breathing or about something moving or changing in the body." Stage: data.
3. **s03-X66, step 4.** "Keeps atoms apart from energy" is not asked for, and the day 66 sort leaves it out. Change it to "does not turn food atoms into energy," so silence is not a fault. Stage: data.
4. **s03-X50, step 2.** Both test changes are needed, but the stem only asks what the record shows. Add "Use both tests" to the end of the stem. Stage: data.
5. **s03-X51.** The stem does not mention water, and the key counts it. The teacher says and works this on day 51, so a child can do it, and an answer of 6, 10 and 5 leaves out taught matter. No change needed. Stage: none.
6. **s03-E1, facts.** No row in sources.csv covers hydrogen peroxide (2 hydrogen, 2 oxygen) or diamond (each carbon joined to four others). The day 54 row, U3E, covers table salt. Both facts are right. Add one row for each. Stage: data.
7. **Directions file.** It leaves out two spoken lines that students hear with the slip: "fiber is a part of plant food" (day 49) and what mucus is (day 56). Add both before the reread. Stage: directions.

## Comparison with the key

The other 26 items match my answers. Checked numbers: X49 leaves 8 of 44 grams, 6 of them fiber. X51 is 6, 10, 5 plus water, or 6, 12, 6. X52 is 12, 24, 12 on both sides. X59 is 40 grams before and after. X60 is 5 carbon and 10 oxygen, or 5 carbon dioxide molecules. E1 is 400 x 6 = 2,400. E2 is 900 x 6 = 5,400. No listed wrong answer can earn full credit. I made no errors against the key.

The four scored items (E1, E2, E3, E4) ask for every part that is scored, and no part is scored twice. Each fits its day goal and standard.

## Full read checks

- **Reuse.** Ledger searches, science before grade 7: fox, diamond, silicon, methane, goat, rabbit, intestine, peroxide, fructose, mucus, cellulose, sealed tank, stairs. No reused case, story or picture. Foxes, goats and rabbits appear in earlier grades in different cases. Hydrogen peroxide was in a day 20 assessment in this course, with a different task. Not searched: dog, nut, salt and protein, bread crumbs.
- **Sources.** I read the unit's rows in sources.csv. I opened no outside source. All facts were judged from knowledge, and I found none wrong.
- **Held cases.** I read all 25 day pages. No held case is printed or read before its check. Cases used again (the nut on day 60, the dog on day 62, the blood sugar record on days 55 to 63) come after their exits. The day 64 slip is handed out after item 4 is collected.
- **Pages held back or shown with an answer.** None listed.

## Not checked

Printed PDFs, the class record page, the section openers, the printed answer key pages, and how the figures look.
