# Unit-plan and data fix: science-grade-4

Job `unitfix`, dated 2026-11-29, finished 2026-11-30. It covers the unit-plan half of the 39 "partly" findings in the two 2026-11-25 plan reads, and what the unit 1 and 2 answer-key reads left open. Nothing here is called read or passed. reads.csv, item-reads.csv and the dated reports were not edited. The starting copy did not include those two CSVs or the course pages, so there is no file comparison for them.

## Result

| Group | Findings | Named plan and item passages agree | Same, but old day work or a choice is still open |
|---|---|---|---|
| FIRM | 9 | 8 | 1 (b2) |
| SOFT | 30 | 23 | 7 (a22, a23, a24, a33, b8, b10, b13) |

"Agree" means the passage the finding names, in the unit plan, the section plan and items.csv. For the items listed as exact, a script found the full stem at the line given. For the rest, the change column says what was synced. It does not mean a whole unit was checked or that day teaching was rewritten. Generated tables and skeletons can still be older.

## Mistakes in this job

1. **I deleted five item rows, against the instruction to keep item ids.** While fixing a22 and a23 I deleted these unit 4 practice rows: `s04-X57-question`, `s04-X59-start`, `s04-X60-cause`, `s04-X62-claim` and `s04-X65-cause`. Their wrong answers, handbacks and key blocks went too, along with one day 57 `shows` entry.
   - **Restored:** all five ids. Right after the restore, the five items, five wrong answers, five handbacks and day 57 `shows` matched the starting copy. Restored rows may now sit in a different place in their files.
   - **Not proven:** the key blocks were in course pages, which had no backup. I rebuilt them from the item rows and the opener Shape lines. A reader must check them.
2. **Three of the restored rows then got new asks.** X60-cause, X62-claim and X65-cause repeated the new exits, and the gate flagged X62-claim and X65-cause as copied exits. They keep their ids and days. X60-cause now plans another pair of trials, X62-claim records both trial 2 distances, and X65-cause plans a test that changes only the cover. Their wrong answers, keys and Shape lines changed to match. No finding asked for these new asks, so the lead should accept or reject them. X57-question and X59-start keep their restored text.
3. **The first gate run stored a baseline.** The course had no uncommitted changes, so `gate.py` stored one itself, before any edit (`build/gates/base-science-grade-4`). None was stored by hand.

## Part a findings

Line numbers are in the current files. "Exact" means the full item stem is at that line. Each stem line in this table and the next is exact unless the row says otherwise.

| # | Grade | Evidence now | Change | Left |
|---|---|---|---|---|
| a1 | FIRM | X18: s02:211, u02-1:38 | Both plans synced to the reflected-sunlight tile. The old written and planned ledger rows are noted as superseded. | None found |
| a6 | FIRM | X4: s01:159, u01-1:31 | s01 U3, Goal map and U6 now use the clay dents | None found |
| a7 | FIRM | X5: s01:160, u01-2:21 | s01 U3, Goal map and U6 now use the spring compression | None found |
| a8 | FIRM | X20-wire s02:214, u02-2:26. X25-build s02:220, u02-3:31. X28-retest s02:224, u02-3:46. Paper X20, X25 and X28 are also exact. | Practical exits and paper diagnostics are kept separate | The practical stems appear word for word on no page. The d028 page calls X28-retest by its token. |
| a9 | SOFT | X1 s01:156, u01-1:23. X3 s01:158, u01-1:28. | U3 and Goal map synced. X3 uses 11 and 13 cm. | None found |
| a10 | SOFT | X7 s01:162, u01-3:23. X9 s01:164, u01-3:28. | U3 and Goal map synced. X9 is 4-PS3-1 only. | None found |
| a11 | SOFT | X11 to X13: s01:166 to 168, u01-4:23, 26 and 29. A2 and A2b: s01:51, u01-4:35. | Separate 2a and 2b asks, with the minutes kept | None found |
| a12 | SOFT | X16: s02:209, u02-1:28 | Model only | None found |
| a13 | SOFT | X23: s02:217, u02-2:41 | One pedal-device model | None found |
| a14 | SOFT | X24 s02:218, u02-3:26. X29 s02:225, u02-3:51. | One ask each | None found |
| a15 | SOFT | X34-graph s02:230, u02-4:56. X35 s02:231, u02-4:51. | The graph is the exit. Practice check X34 is exact at u02-4:46, but s02 does not print its stem. | The old fix note made the claim check the exit. The plans follow items.csv, which has the graph. |
| a16 | SOFT | E2 and E2b: s02:61, u02-5:78 and 82 | 4 and 2 points | None found |
| a17 | SOFT | X42: s03:177, u03-1:26 | The item and card ask for the model only. Day 42 shows `build questions = none`. | None found |
| a18 | SOFT | X44, X45 and X46: s03:179 to 181, u03-1:44, u03-2:27 and 36 | Unit rows synced | None found |
| a19 | SOFT | X48 s03:183, u03-3:26. X50a s03:185, u03-3:40. | Unit rows synced | None found |
| a20 | SOFT | X51, X52, X53 and X54b: s03:186 to 189, u03-4:33, 40, 47 and 58 | Unit rows synced | None found |
| a21 | SOFT | s03:63 (item 2). | Seven asks at 2/2/1/1/2/2/2, total 12. Readiness: D55-codes, D55-picture and R56 prints in u03-4 equal the items, at 12 and 8 minutes in s03. | The day 55 assessment rows are worded differently in u03-4. I left their wording. |
| a22 | SOFT | X57-model s04:182, u04-1:35. X59-plan s04:184, u04-1:43. X60-record s04:185, u04-1:47. | X59-plan stem changed. X60-record stem, key and wrong answers changed. X57-model was not changed. The plans were synced to it. | Extra rows X57-question, X59-start and X60-cause are still Exit-box practice. |
| a23 | SOFT | X62-graph s04:187, X64 s04:189, X65-distance s04:190, X66-model s04:191. Same order in u04-2: 37, 45, 49 and 53. | X62-graph and X65-distance: stem and key. X64: stem. The X62 card has a new six-bar graph. X66-model's item is unchanged. Its key and opener Shape and the plans use the coast sequence, without the diversion, and its planned ledger note says so. | X62-claim, X65-cause, X66-question, XB62-process, four XB64-* rows and XB65-roots are still Exit-box practice. u04-2 says extra exit boxes are removed. |
| a24 | SOFT | X69: s04:194, u04-3:41 | The item, key and day 69 exit no longer ask for a timing limit | Day 69 still teaches the old lake-to-land history |
| a25 | SOFT | E2-limit: s04:70, u04-4:75 | One 2-point judgment in the item, key, record and day 72 | None found |
| a26 | SOFT | The unit plan's unit 3 prints | The bundled model command and the alternatives command are now short sentences | None found |
| a29 | SOFT | s03 U6 day 53 | Dock work is 10 + 25, and the day stays at 45 minutes | None found |
| a30 | SOFT | s01 fields 5, 7, 8 and 10. Goggle rule: s01:118. | Ten look-fors with no points. Marking stays 90 + 60. Everyone present wears fitted impact eye protection, or the records are used. The warming source is named. | Supplies: question 1 |
| a31 | SOFT | s02:70 and 74 | Four sequential adult demonstrations in 45 minutes. One 28-point score after day 38. | The generated day 36 tables may be stale |
| a32 | SOFT | s03:210 and s03 fields 8 and 10 | The plan's own text keeps the full 45-minute day 47. It names `digits-account.md`, with Fallback R. | The generated Day list (s03:160) still offers the fold-in |
| a33 | SOFT | s04 fields 5 and 8, and U6 days 60, 71 and 72 | Day 60 changes only water amount and day 71 only slope. Day 72 uses only the stimulus and the child's own response. Everyone in splash range wears splash goggles, or the records are used. | Pages for days 59 and 60 still teach slope practice, and day 62 a two-bar graph. I did not check that every page carries the new goggle rule. Supplies: question 1. |
| a34 | SOFT | s04:12 and 212 | River Walls R is named as an invented diagram, never a canyon observation | The day 57 page calls its fallback `hook.svg`. I did not check that this is River Walls R. |

## Part b findings

| # | Grade | Evidence now | Change | Left |
|---|---|---|---|---|
| b1 | FIRM | s06:215 | The brain-blocking test is gone, and "Never propose harming or blocking a brain as a test." is in its place. Before the edit, a search of the unit 6 pages, plan CSVs and plans found the suggestion only in s06. | None found |
| b2 | FIRM | C-R76-model: s05:38, u05-1:47 | New separate model item, 3/3/4 minutes. Updated: the day 76 page, its keys and readiness sheet, the day 78 page, the handbacks, both day notes, the day 78 ledger note and s05. s05 no longer says "strong from grade 3". | The scope still says the opposite: question 2. Not updated: the s05 Day list. Day 78's model response has no item of its own. One filtered ledger query found the grade 2 skill and no written grade 3 row. I did no wider search. |
| b3 | FIRM | s06:69 | The unit key says the records do not show that folding protects the leaves. s06-E3's key and u06-5 already did. | None found |
| b4 | FIRM | X97: s06:212, u06-1:38 | The item, Goal map, plans and day 97 use the two-source record. The X97-dark stem and the P97 answer also changed. | I found no use of source row U6-raccoon in the unit 6 course pages, s06 or u06-1. I kept it. A u06-1 skeleton still mentions a raccoon. |
| b5 | FIRM | s06:23 | Grade 3 structure and function is review. Only the processing links are new. | None found |
| b6 | SOFT | All ten item 1 and item 2 stems are exact in s05 and u05-4. Six of them: s05:61 and 62, u05-4:44. | Seven new end rows, 20/18 minutes, 12 + 12 + 4 = 28 points. Synced: assessment pages, keys, opener, handbacks and `shows`. | E1-exception has no wrong-answer row. Its 1 point is half of the volcano-pattern cell. The new readers should check its marking. |
| b7 | SOFT | All ten stems: u06-5:29 to 32. s06:62, 63, 69 and 70 print every ask, but not the exact full stimulus for E1-model, E2-model, E3 or E4. | E1 and E2 were already split. E3 and E4 now ask only for the argument, and each has a new limit row. Minutes are 8/4/5 and 15/3, with 44 points. | None found |
| b8 | SOFT | X94 s06:209, u06-1:29. X104-question s06:219, u06-3:27. | The data already had one ask per row, so no item changed and the plans now match it | The section plans had wanted the model as the only exit. The data has the question as the exit and the model as Exit-box practice (X94-model, X104). The lead decides. |
| b10 | SOFT | X113 s06:228, u06-5:45. X114 s06:229, u06-5:48. | The items already had one ask each, so the plans now match them | X114 lets the child choose an account, but the old fix note wanted a sensing revision. `shows` for days 113 and 114 also list E3 and E4, which I left. |
| b13 | SOFT | s05 field 7, the d093 page and the u05-4 opener | 4/3/3 minutes, with separate illumination and sensing records. The steps of R93a and R93b changed. | Their stems differ from the cases at u05-4:46 and 48 and in s06 field 4. s06-R1 and R2 hold those cases but are marked unused. The lead picks one set. |
| b14 | SOFT | s06:269 | s06 and the day 117 page, opener and repair cards now say 5/10/15/5/10, with a 7.5-minute check | None found |

**Also changed: a5.** This FIRM finding was already marked "applied", so it is not one of the 39. `s04-P73-fresh` still had the old case. It now has two cracks and an unbroken cap (exact at s04:196 and u04-4:81). Its old day 73 ledger row has a superseded note. The cap case has only a planned row, and I did not invent a written one.

**The other section-only findings.** No item changed. I only made the checks listed here.

- **a2:** the day 68 page still has children sharing blunt slicers, not adult-cut stacks. **Safety:** the section plan is the more careful version, so fix this page first.
- **a4:** X49 in items.csv matches.
- **a27:** day 5 has the listening comparison. A search for "water tag" on day 46 found nothing, which does not prove the model is missing.
- **a3 and a28:** not compared with the data or pages.
- **b9:** the plant and animal repairs are separate rows.
- **b11:** not checked.
- **b12:** the day 94 page still teaches "First links", with an arrow, before its exit.

## Key-read leftovers

### Unit 1

| Left open | Evidence now | State |
|---|---|---|
| Plan lines for E3, E7, E9, E12 and E13 | Exact stems at the lines above | Closed here |
| R1 print in u01-4 | The exact s02-R1 stem is in u01-4 | Closed here |
| s01 U3 had old exits | Rebuilt from items.csv | Closed here |
| Day 7 page, and ledger notes for E3, E7 and E9 | Already current when checked | Already closed |
| U1-sunlight date | The row says 2026-11-26. Section plan dates point to sources.csv. | Closed, not backdated |
| Day 120 handback (to_day not later than from_day) | `rows.py check` finds 0 problems, and I found no such failure in the current plan gate output | Already closed |
| Goal notes for days 1, 7, 11 and 13 | The read says day work gathers these | Open for the lead. I added no exit to quiet a note. |
| Full gate with fresh page counts | The gate ran, but I did not certify page counts | Open |
| Fresh cold read | Not done here | Open for the new reader |
| No real student work for A3 and A4 | There is none. Their stems are also not printed in u01-4. | Open |

### Unit 2

| Left open | Evidence now | State |
|---|---|---|
| Ten plan lines (E18, E20, E21, E27, E28 paper and practical, E29, E33, E2, E2b) | The E18, E20, E28, E29, E2 and E2b stems are exact at the lines above. `sync.py` found the E27 stem in u02-3. I synced the listed E21, E27 and E33 key wording earlier in this job. | Closed here |
| s02 had older tasks | U3 (23 rows), Goal map and U6 synced | Closed here |
| X25-build and X28-retest handback notes | Already corrected when checked | Already closed |
| Old E18 and E27 to E29 ledger rows (found here) | E18's written row and the four planned rows now have superseded notes. The written E27 to E29 rows already had them. | Closed here |
| Goal notes for days 16, 22 and 24 | Day 16's note explains its setup. Parts of days 22 and 24 are shown only by s02-E2-portfolio. | Open for the lead |
| Day 36 response-group note | u02-5 day 38 names groups A/B/L, C/D, E/F/I/J/K and G/H. I did not add them to the day 36 page. | Open for the lead |
| Full gate with fresh page counts | The gate ran, but I did not certify page counts | Open |
| Fresh cold read | Not done here | Open for the new reader |
| Classroom feasibility | Never observed | Open |

Found here, outside the leftovers:

- **Day 11, error F:** it is shown only by the s01-Pn11 question notes. I changed the handback note to say so.
- **s02-E38-record:** its stem differs from u02-5. No finding names it, so I left it.

## State of the plan data, units 3 to 6

I used items.csv, the plans, row versions, the day files and the ledger. Days 1 to 120 all have day files and written ledger rows. **I did not open `data/pipeline/jobs.csv`, so "no sign" below does not mean no job ran.** Having rows does not show that they match the fixed plans. I did not compare every wrong answer, handback or material row. The comparison covers exit, end and readiness stems in the section plans.

- **Unit 3:** file changes on 2026-11-26, and row versions that are mostly v2 to v4, suggest a data and day pass ran after the plan fix. That is an inference. All 13 exits match. X42 was the one mismatch found, and it is fixed. The nine day 55 rows (E1, the seven E2 rows and E3) do not match word for word.
- **Unit 4:** versions are blank, and I found no sign of a data job after the plan fix. The data and days came from the older draft. After the named fixes, 10 of 26 stems match. The other 16 are X58, X61, X63, X67, X68, X70 and ten E1 and E2 rows. No finding names those rows, so I left them. The unit needs a data job and a day rewrite.
- **Unit 5:** versions are blank, and I found no sign of a later data job. Most exits match. X77-observe, X80-table, X91-map, E3-portfolio, R93a and R93b do not match. Neither do the unused s06-R1 and R2 on day 93.
- **Unit 6:** versions are blank. Some rows already had split asks, so the data is further along than unit 4's, but I can't say which job did that. X94, X97, X104-question, X113, X114 and all the E1 to E4 rows match. X95, X96, X99 and X100 match except for the "Invented for practice" label. X98, X101 to X103 and X105 to X112 do not match. The unit needs a full data comparison.

## Check items changed

The item lists come from comparing items.csv with the starting copy, plus the page edits.

- **Units 1 and 2:** none.
- **Unit 3:** `s03-X42` (stem, key and card).
- **Unit 4:**
  - Stem and key: `s04-X60-record`, `s04-X62-graph` (with a new card graph), `s04-X65-distance`, `s04-X69`, `s04-E2-limit` and `s04-P73-fresh`.
  - Stem only: `s04-X59-plan` and `s04-X64`.
  - Printed key and opener Shape only, with no item change: `s04-X66-model`.
- **Unit 5:**
  - Stem and key: `s05-E1-account` and `s05-E2`.
  - New: `s05-E1-exception`, `s05-E1-limit`, `s05-E2-compare`, `s05-E2-recommend`, `s05-E2-coverage`, `s05-E2-improve`, `s05-E2-risk` and `C-R76-model`.
  - Scoring steps and printed key only: `s05-R93a`, `s05-R93b` and `C-R76-water`.
  - Order number only: `s05-E3-portfolio`.
- **Unit 6:**
  - Stem and key: `s06-X97`.
  - Stem and scoring steps: `s06-E3` and `s06-E4`. The new order number for `s06-E4` makes room for the limit row.
  - New: `s06-E3-limit` and `s06-E4-limit`.
- **Practice rows, not check items:** `s04-X60-cause`, `s04-X62-claim` and `s04-X65-cause` (stem and key), `s06-X97-dark` (stem) and `s06-P97` (answer). `s04-X57-question` and `s04-X59-start` were deleted and restored, so their rebuilt key blocks need a check.

Where a page uses an item token, it prints the new stem. Ten item rows are new, and no starting item id is missing. In days.csv, only `shows` or `note` changed. Eight ledger notes changed, all through `ledger.py note`. No ledger row was added.

## Gates

| Gate | Before | After |
|---|---|---|
| `unitplan.py check science-grade-4` | exit 0 | exit 0, every line PASS |
| `ledger.py check science` | exit 0 | exit 0, 10,444 rows, 0 problems |
| `gate.py --course science-grade-4` | exit 0, 71 failing lines (this run stored the baseline) | **exit 1**, 59 failing lines, 3 marked FAIL-NEW |

**The course gate does not pass.** Each FAIL-NEW line is an older failure whose printed count went down, so its text no longer matches the baseline:

1. `u04-1/teacher-key.md`, more than two sides: 1,321 words before, 1,291 now, 6 sides both times.
2. `u04-2/teacher-key.md`, more than two sides: 2,139 words and 10 sides before, 2,047 words and 9 sides now.
3. `s01.md`, UK spelling of "centimeter": 3 before, 1 now. The last one is at s01:136, in the generated Day list. days.csv already has the US spelling, so that table needs regenerating.

I did not work around these lines or replace the baseline. The gate also counts 47 new note lines, which do not fail it. They include goal notes for days 60, 84, 89, 91 and 93. Day 60's distance recording is shown by no exit that day, and day 62's graphing is set to `none`. The unit 5 notes I checked now name the new end rows. `index-reports`, `plan-links` and `plan-science-grade-4` exited non-zero both before and after. The plan-links output is the same before and after.

## Questions for Cory

1. **Eye protection supplies.** Unit 1 allows $18, with two goggles. Unit 4 allows about $21 and counts on reusing goggles. Live work now needs protection for everyone at risk. Should the allowances grow, or should classes without enough use the records? I changed no allowance. For now, the plans use the records when there is not enough protection.
2. **Day 76 readiness.** Scope lines 26 and 88 leave the land-water model out of the check. Line 26 cites a lead rule of 2026-11-15. frame.md line 112 and FIRM finding b2 put the model in. The item, pages, day notes and s05 now follow b2. Should the scope change to match, or should the new item come out? I did not edit the scope.
3. **Unit 2 circuits.** Six circuit sets may cost more than the $12 allowance. The plan already had this question open.

## For the lead

- Fix the day 68 slicing first, then the day 94 order.
- Unit 4 needs a data job and a day rewrite. Decide whether its extra Exit-box rows move or retire, and whether the three new practice asks stay.
- Choose one set of day 93 readiness cases. Also decide b8's exit and X114's choice of account.
- Regenerate the Day lists and skeletons. Known stale places are s01 day 3, s02 day 36, s03 days 42, 44, 46 and 47, s05 days 76 and 78, and notes in units 4 to 6.
- Ask the new readers to check every changed item above and the five rebuilt key blocks.

## Where I stopped

I worked through all 39 findings and the key-read leftovers, and the rows above say what is still open. Not done:

- the item mismatches that no finding names, in units 2 to 6
- full day rewrites
- a3, a28 and b11, and proof either way on a27's water-tag model
- page-count certification and the new cold reads

Helper scripts and the starting copies are in `_scratch/l87/tmp/science-grade-4-unitfix/`.

## Lead check, 2026-11-30

The findings above are the fix job's own. This section records what the lead checked or changed afterward. It is not a read, and nothing here marks an item as solved cold.

- **Rebuilt key blocks:** git does hold the starting course pages. Compared with it, the X57-question and X59-start key blocks are unchanged, and X60-cause, X62-claim and X65-cause differ only by their new asks.
- **New practice asks:** accepted. The old asks repeated the exits.
- **Day 62 graph:** the bar heights match the data (4, 5, 8 and 6, 7, 6).
- **Day lists:** refreshed from days.csv with the new `unit_skeleton.py --day-lists` command. This cleared the old spelling line. No note became blank and no day was lost.
- **Gate:** exits 1 with 2 FAIL-NEW lines, both older page-count failures with lower word counts (u04-1 and u04-2 teacher keys).
- **Next:** one data and day job, which fixes the day 68 slicing first.
