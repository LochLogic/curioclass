# Cold answer-key read: science grade 5, unit 5 (2026-12-22)

Run: `science-grade-5-u05-20261222-1`. Full read, 37 items, all 37 solved cold. Directions file:
`_scratch/keyread/directions-science-grade-5-u05.md`.

**Result: 2 items have a blocking fault (s05-Q2b1 and s05-Q2c1).** It is a print fault. Both keys are right.

## Exposure

None. No line in the packet, the directions or the pages gave me an answer before reveal.

Files opened before reveal: the job file KEY-FULL.md, docs/pipeline/briefs/key-read.md, the packets and pictures of
units 4, 5 and 6, and with `view`: held-profile-86.svg, held-map-90.svg, held-map-92.svg, held-display-93.svg,
held-display-94.svg, held-inset-95.svg, held-evidence-96.md, held-graphs-96.svg, retry-axes.svg, u05-4/d099.md,
u05-1/d085.md, u05-2/tray-record.md. The project CLAUDE.md was loaded by the harness; it holds no answers.

## Blocking faults

### s05-Q2b1 and s05-Q2c1: the axes break in assessment.md

- What is wrong: in courses/science-grade-5/u05-4/assessment.md, the two blank-axis drawings hold web-page tags inside
  the picture's text, such as `<text x="8" y="18"><span class="blank" style="width:3.6em"></span></text>`. That is not
  allowed in an SVG. When the page is drawn, the text falls out of the picture and runs together. I saw
  "0123016871000Whole / units:" for Q2b1 and "00.062.63Whole / units:" for Q2c1. The tick marks have no numbers and
  the label blanks are gone. The student page in d098.md prints the same drawings correctly, with underscores.
- Why blocking: day 98 tells the teacher to "Prepare assessment.md ... as masters". A child given that print cannot
  read the scale to draw bars to 687, 301 and 12, or to 2.6 and 0.06.
- Exact change: in both drawings in assessment.md, replace each `<span class="blank" style="width:3.6em"></span>` with
  `________` and each `<span class="blank" style="width:10.8em"></span>` with `________________________`, as d098.md
  has them. There are seven in all: four in Q2b1 (three bar labels and the whole line) and three in Q2c1 (two bar
  labels and the whole line), so check that none is left. Redraw and look at the page.
- Stage: page.

## Small faults

- **s05-Q2a1:** the wrongs row still says "Endpoints do not match the supplied 975 and 25", from an older two-bar
  version. The item now has three bars: 965.4, 9.6 and 25. Small, because the answer, points and samples are all right.
  Change the row to "the supplied 965.4, 9.6 and 25".
- **s05-Q2b2:** the stem asks where "most freshwater lies". Ice alone (687 of 1,000) is a right answer, but the key
  says "Ice and groundwater dominate". Small, because the not-yet row faults only a child who names no main store.
  Add to the key: "Ice alone also earns the point."
- **s05-R99-distribution:** "remainder labels" can mean the surface-and-other bar (what the key means) or the 51 portions
  outside the drawer (how I read it). Small, because a labeled third bar earns the step either way. Change to "with
  whole and category labels".
- **s05-X97-1:** the look-for "inference limited" is not asked, and the Meets sample states no limit. Small, because a
  teacher would follow the sample. Drop it or add "State one limit."
- **s05-X92:** no fault. The key accepts glacier for A, which settles the doubt I noted while solving.
- **Day 98, two printed forms:** assessment.md and d098.md ask the same questions. Keeping one would have prevented the
  blocking fault.

## Other checks after reveal

- Every total and endpoint was worked again: 42 + 8 = 50, 12 + 6 + 2 = 20, 6 + 2 + 1 = 9, 687 + 301 + 12 = 1,000,
  965.4 + 9.6 + 25 = 1,000. The assessment adds to 24 points as the key page says. Nothing is scored twice.
- UNIT-PLAN.md rule 4: ledger searches for "dune", "watershed" and "island" (`--before science-grade-5`). Dunes appear
  in a grade 2 fence case and in the unit 2 food web, but the wind and roots case is a different one. I found no reused case.
- Sources: unit 5 facts have source rows (S05-water, S05-ice, S05-climate, S05-temperature, S05-life, S05-coast,
  S05-rainshadow, S05-watershed, S05-safe and others). I read the rows and judged the facts; I opened none of the web pages.
  Row S05-D93-table is already marked for a browser check, because the site refused the detailed table.
- Days 85, 97, 98 and 99 print no held case before its check.

## Not checked

The rest of the unit's day pages for early printing of held cases; the live web sources; the ledger beyond the terms above.

## My slips

I used `cat`, `wc` and one `ls` of the job folder (names only) early on, before reading the rule about the Read tool.
Some commands went out several at a time instead of one at a time. No command was denied. I changed nothing except this report.
