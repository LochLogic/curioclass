# Key read: math grade 2, unit 3 (named items), 2026-12-01

Reader: a fresh, blind Claude reader. Brief: docs/pipeline/briefs/key-read.md, Parts 1 and 2.

- Run: math-grade-2-u03-20261201-1
- Items: 55 (named list, not a full read; step 6 checks not done)
- Solved cold: 55. Exposed: 0. Unsolved: 0.

## How the items were solved

Every printed-number item was solved from the packet alone. Items that rest on a physical object the teacher supplies
(X41, X45, X51, the four T and E station items, the four E2 rechecks, P, C, D) give no length on the student page.
As the lead directed, I invented plausible readings for these, marked them "INVENTED" in answers.csv, and judged
whether the key lets a teacher mark right and wrong against them. It does: each key names the verified physical
length, and the teacher notes (frontmatter of each page) tell the adult to supply that object. The keys' lengths
differ from my invented ones only because I could not see the objects, not because of a key error.

Cold answers that match the keys exactly: X39 (11 wide), X40 (7 cm), X42 (about 25 cm), X43 (ruler flat, zero at
the groove start), X44 (31), X45-estimate (about 30), X45 (87, my invented reading happened to equal the key's 28 cm),
X46 (about 13 in), X47 (the 84-mark record), X48 (43), X49 (69), X50 (96), X51-estimate (about 35), X51 (51, my
invented reading equaled the key's 34 cm), X52 (one tassel, 32 cm), X53 (A), X54 (5), C (24 in and 2 ft), L (63),
SD (12), S1 41, S2 34, S3 63, S4 37, S5 22, S6 83, S7 47, S8 (all six pairs), S9 35, S10 46, S11 48, S12 41, S13 32,
and the F and story rows they score from.

## Exposure

None. Before reveal I opened only: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, and these
pages through `view`: u03-4/station-directions.md (--for the eight station items and s03-P), and with `--for none`
u03-4/closing-center.md, revision-record.md, class-plot-comparison.md, yardstick-build.md and join-practice.md. None
of them shows an item's answer. I kept my helper script in the session scratchpad, outside the repository.

After reveal I opened: AGENTS.md (first part), reveal.md, courses/math-grade-2/u03-1/key-exits.md (lines 1 to 20),
docs/courses/math-grade-2/u03-1.md (lines 25 to 40 and 76 to 130, to settle whether the tab and slat are supplied),
the teacher_note lines of the item pages (grep), courses/math-grade-2/u03-4/key-closing.md (lines 1 to 60), and the
five items.csv rows 249 to 253 (grep) to give row numbers.

## Faults

### Blocking

1. **s03-D-length and s03-D-story score the same thing as s03-D (scored three times).** Stage: section plan and data
   (data/plans/math-grade-2/items.csv rows 249 and 251; printed in courses/math-grade-2/u03-4/key-closing.md lines 52
   and 56). All three keys give "29 − 12 = □ or 12 + □ = 29, with □ = 17 cm" and all three watch for error H (29 cm)
   on the one D product. A child who brackets the whole 29 cm track loses three items for one error, and a slip in the
   subtraction is also caught again by s03-F-D. The brief's rule is that nothing is scored twice.
   Change to D-length steps (key-closing.md line 52): "Judge only whether the equation puts the unknown at the
   difference between the two readings. Credit it even if the number found is wrong; accuracy is scored in s03-F-D and
   error H is coded only in s03-D." Change to D-story steps (line 56): "Judge only whether the child marked just the
   extra length of the longer track, matching the word longer. Do not code error H here; it is coded only in s03-D."
2. **s03-L-story repeats s03-L exactly.** Stage: section plan and data (items.csv row 250; key-closing.md line 54).
   Same answer "37 + 26 = □, with □ = 63 cm" and same error G on the same product as s03-L (line 16).
   Change line 54 steps to: "Judge only the drawing: both parts end to end with no overlap and the unknown at the
   whole. Do not code error G here; it is coded only in s03-L." And add to s03-L (line 16): "Score the equation and
   total here; the drawing is scored in s03-L-story."
3. **s03-F-D and s03-F-L score a visible strategy that the pages never ask for.** Stage: page. F-D says "Score
   accuracy and visible independent strategy separately" (key-closing.md line 58, items.csv row 252); F-L looks for
   "a strategy that retains the composed ten" (line 60, row 253). tracks-D.md (line 18) has only Reading A, Reading B
   and Equation boxes; join-L.md (line 18) has only Joined picture and Equation. A child who adds or subtracts in
   their head and writes a correct equation could be marked down. S4 and S9 avoid this with a "My work" box.
   Change: in tracks-D.md line 18 and join-L.md line 18, add after the Equation box the same box stories-4-7.md uses:
   `<div style="box-sizing:border-box;border:1.5px solid black;height:30px;width:100%;padding:3px;margin:4px 0">My work</div>`

### Small

4. **s03-D picture proportions contradict the key.** tracks-D.md line 18 draws the long track at 70% and the other at
   48%, so the pictured extra part is shorter than the short track; the real tracks are 29 cm and 12 cm, so the extra
   (17) is longer than the short track (12). The teacher note says the picture is schematic and the child measures the
   real tracks, so it should not change a score. Change `width:48%` to `width:29%` on the "Other track" bar. Stage: page.
5. **"Known length" box on the station and recheck estimate pages is unclear.** station-cm.md line 18 (and the same
   box on station-ft, station-m, station-in and the four recheck pages). The key means the length of the checked
   benchmark (10 cm, 1 ft, 1 m, 6 in), but a child (and I, cold) can read it as the measured length of the object,
   which is not known yet. Change "Known length" to "Benchmark length". Stage: page.
6. **s03-X39 stem "What tile order will fill this gate opening?"** uses "order" in the buying sense, which a grade 2
   child may read as "which tile comes first". The boxes (Tile size, How many) rescue it. Suggest: "Which tiles, and
   how many, will fill this gate opening?" Stage: unit plan wording.

## My own errors, what I did not check

- I read "Known length" on the E pages as the measured length (see fault 5). Not a scoring difference.
- Station, plot, comparison and track answers rest on invented readings (lead's instruction), not on real objects.
- Not a full read: I did not do step 6 (ledger reuse, source rows, held passages). I did not check other units, the
  wrongs.csv rows beyond what reveal.md shows, or any printed PDF. No rule broken; no git, record, settle or accept
  run; no course, data or plan file edited.
