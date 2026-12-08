# Key read, social-studies-grade-3 unit 5, round 2 (Claude, 2026-12-08)

- Run: social-studies-grade-3-u05-20261208-2
- Items: 5 (s05-R4, s05-S1, s05-S5, s05-S7, s05-S8). A recheck of named items, not a full read.
- Solved cold: 5 of 5. R4 was solved with a made-up sample record, labeled "Sample for checking keys only. Not class data."
- Directions file: none. Open points given: none.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: the job file /tmp/ss-sec/g3-key2-u5.md, packet.md and answers.csv of the run, and two
pages through `keyread.py view`: courses/social-studies-grade-3/u05-7/d116.md (student page, `--for s05-R4`) and
courses/social-studies-grade-3/u05-7/cards-days113-116.md (`--for s05-R4`). CLAUDE.md was shown to me by the session, not opened.

Opened after reveal: reveal.md, AGENTS.md, courses/social-studies-grade-3/u05-8/key-day120.md,
docs/courses/social-studies-grade-3/s05.md (lines 1 to 229) and the full courses/social-studies-grade-3/u05-7/d116.md.

## Results by item

| Item | My answer | Key | Match |
|---|---|---|---|
| s05-S1 | Yes; 1690 is inside 1640 to 1700 and after 1670 | Yes; overlapped 1670 to 1700 | yes |
| s05-S5 | No; the barrel maker was hired, came for work | No; the barrel maker came to work | yes |
| s05-S7 | Hard ground to plant in, or no roof yet | They had to farm and build a home at the same time | yes, under the step "a hardship" |
| s05-S8 | No; thirty years later they argued over land | No; later land pressure changed relations | yes |
| s05-R4 | Harbor (calm sheltered water where ships load), workers needed (load, build, sell), trade (market); forced movement named | sea access and trading skills | partial: see fault 1 |

## Faults

### 1. s05-R4: the "skills" step rests on nothing the child is asked or taught. BLOCKING.

- What is wrong: R4 is scored on two steps, "sea access | skills" (sample "Ships arrived by sea and people had
  trading skills"). The day 116 record the child revises gives only the frame "Ships and goods gathered at ports
  because:" and "Some people were also moved by:". The day's student page and the day 113 to 116 cards teach a
  harbor, labor and trade chain (Pike Cove frame "Bay lets ships ___. Workers ___. Market ___."; Tern Landing "harbor,
  work, trade"). "Trading skills" appears only in the teacher's look-for on d116.md and in the unit plan row; no
  student page, card or frame asks for skills. A child who writes the taught answer (calm bay lets ships load,
  workers came for jobs loading and building, the market traded goods) could be scored as missing the second step,
  so a right answer may be marked short. The R4 stem also asks why "goods and workers" gathered while the day 116
  frame asks about "ships and goods", so the record being revised never asked about workers.
- Why blocking: it could change a score (a full taught answer scored 1, not 2), and a scoring step rests on nothing
  the child is told to do. I am not fully sure a teacher would refuse "workers and a market" as "skills", and the
  brief says unsure is blocking.
- Suggested change (items.csv row s05-R4, and the unit plan's D2.Geo.7.3-5 row and the d116 look-for, which it comes
  from): answer "Scored from the revised day 116 record: sea access (a sheltered harbor where ships can load) and the
  work and trade people did there (workers' jobs or skills, or a market)." Steps "sea access | people's work or
  trade". Right sample: "The calm bay let ships load, and workers and traders came for jobs at the wharf and market."
  Keep wrong answer W. Either add a "Workers came because:" line to the day 116 record frame, or reword the R4 stem
  to "Why did ships and goods gather at ports?" so the stem matches the record.
- Stage: unit plan (field 5 row for D2.Geo.7.3-5 and the day 116 exit row name "trading skills"), carried into the
  day 116 page look-for and the item data.
- Smaller, same item: the day 116 record also asks "Some people were also moved by:" and the unit plan's day 116
  answer says "forced movement named", but R4 does not score it. Small: say in the R4 row whether that line is
  scored or only kept.

### 2. s05-S7: key answer narrower than the card. SMALL.

- What is wrong: the card shows several hardships (hard ground, no roof yet, a child doing heavy work). The key
  answer names only "farm and build a home at the same time". The step "a hardship" accepts any one, so a right
  answer is not marked wrong, but a teacher reading only the answer line might. The listed wrong answer "Only men
  faced hardships" does not fit the shape of a one-word strip answer to "Name one hardship", and "naming the boy or
  his mother is a plus" is a plus that the strip's one-word format barely allows.
- Suggested change: answer "Any one hardship the card shows: hard ground to farm, no roof or shelter yet, or farming
  and building at once." Leave the steps as they are.
- Stage: unit plan field 5 row S7, carried into item data.
- Why small: the step already gives credit to every right hardship.

No fault found in S1, S5 or S8. S5 depends on the unit teaching "Pilgrim" as the faith group (day 100 goal: "why a
hired worker is not a Pilgrim"), which the unit plan confirms, so no fault.

## My own errors and rule breaks

- I read my own job file with `cat` rather than the Read tool (it is the job file, not a project file).
- I filled answers.csv with the Write tool in one save rather than the Edit tool. Each answer was solved by hand; no
  helper script was used.
- No other rule broken. No command was refused.

## Unsolved items

None.

## What I did not check

- Step 6 checks (ledger reuse, source rows, held passages), since this is a recheck of named items, not a full read.
- The rest of the unit plan past line 229 (sources section) and the day 119 feedback page, so I did not check what
  written criterion feedback a child gets on the day 116 record before revising it.
- The exit key key-exits-113-116.md and the day 116 exit E116, which use the same "trading skills" answer; they are
  outside this run's items but likely share fault 1.
