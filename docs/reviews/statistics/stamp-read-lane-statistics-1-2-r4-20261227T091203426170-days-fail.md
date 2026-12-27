STATUS: FAIL
Line: days statistics 5-9

I read days 5 through 9 in order, including the teacher, student and home versions, every associated practice and exit row, and the incoming day 4 and outgoing day 10 hand-offs. The five lessons have the required engine structure, usable independent work and fresh exit cases. Two specific discrepancies need repair before final read. The day 5 partner task lacks its required question and key record, and the day 9 opening checks a different distribution from the one the section plan promises.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d005.md:48,56,104-112`, `items.csv:73-77` | FIRM | lost | `LESSON-DAY.md:54-56,291-294` requires every question students answer to have an item row and key. The section plan at `u01-2.md:114` requires a defense of different bin widths. Students compare widths 10 and 20 and revise their explanation in writing, but none of the five practice rows asks for this comparison. P5-5 asks about seasonal display choice instead. | Add `s01-P5-6` for the park-width comparison with the key below. Reference it during the paired inspection and Partners, and print it after P5-5. Mark the written defense as the part omitted when Partners is dropped. Preserve P5-5 and its day 9 hand-off. |
| `d009.md:36,68-69`, `items.csv:93-94` | FIRM | handoff | `u01-2.md:193` specifies a fresh strip followed by verification of **its** upper quartile. P9-1 gives fences 4 and 38 and final observations 33, 35, 39. P9-2 instead asks for the upper quartile of 6, 10, 14, 18. The first strip's fences imply IQR 8.5 and Q3 25.25, so the folded answer 16 cannot verify that strip. | Use one complete list for both attempts, with the revisions below. Keep five minutes for error E and one for the independent quartile check. Change the home question to ask which two values are in the middle of the upper half. Update `feedback.md:14` with the same list. |
| `d005.md:44-46`, `items.csv:75` | SOFT | engine | The board check uses two readings of 25, both strictly inside the twenties bin. It gives little evidence for the proposed response to double-counting an endpoint. The teacher still checks every board. | After tracing the repeated 25s, have everyone place a recorded 10 on the adjoining intervals and mark which edge includes it. Include that request and its answer in P5-3. |
| `d006.md:44-50` | SOFT | timing | The first five solo minutes return to P6-3 immediately after students have finished its four squares together. Students outside the error D group have little additional work specified for those five minutes. | Have them independently reconstruct the mean, four squares and divisor from a clean copy, then explain why the final unit returns to meters and verify the computation by the raw-squares method. |
| `d009.md:48,71`, `items.csv:96` | SOFT | content | The teacher and home versions ask students to compare seasonal medians and shapes. P9-4 and its key explicitly cover middle spans, flags and divisors. P9-3 supplies a possible median comparison, but the full seasonal interpretation is scattered across the versions. | Consolidate the comparison in P9-4. Add a request for the medians and a supported shape comparison, accepting equivalent descriptions grounded in the dots. Retain the existing spread, flag and divisor questions. |

Counts: 2 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 5 | 1 | 1 |
| 6 | 0 | 1 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 1 | 1 |
| **Total** | **2** | **3** |

**Data fixes for the lead:**

- **Add `items.csv` row `s01-P5-6`.** Use `stretch=1`, `unit=1.2`, `day=5`, `check=practice`, `n=6`, `code=CUR-ST.2`, `part=2a`, `judged=teacher`, `skill=stat-quantitative-distributions`. Stem “Compare park-visit bins of width 10 and 20 starting at zero. Which width would you defend for showing the tail? Explain.” Key and look-fors “Width 20 gives counts 47, 11, 4, 0, 0, 0, 1. Both widths retain the isolated high park. Width 10 preserves more detail. Accept either width with evidence.” Add a matching `wrongs.csv` row with `error=x` for claiming that wider bins remove the high observation.
- **Revise `items.csv:93`, `s01-P9-1`.** Stem “Invented for practice. The ordered readings are 2, 6, 10, 12, 13, 14, 18, 39. The fences are −4 and 28. Mark the last eligible dot.” Key “18 is the highest observed value within the fences. Flag 39.” Change `wrongs.csv:88` from 38 to 28, retaining E.
- **Revise `items.csv:94`, `s01-P9-2`.** Stem “Find the upper quartile of the same eight readings.” Key “The upper half is 13, 14, 18, 39. Its middle pair averages 16.” Keep the wrong answer 14. Match `feedback.md:14` to the eight readings. I independently verified Q1 = 8, Q3 = 16, IQR = 8 and fences −4 and 28.
- For the optional improvements, extend `s01-P5-3` with the boundary reading and `s01-P9-4` with the seasonal comparison. Update the corresponding answer, steps and samples. Retain existing IDs and advance revised item and day versions under `LESSON-DAY.md:320-321`.

**For the layer above:** The protected opening minutes and elective-code lookup need the changes described in the section report. No change to the day goals, assessment reservations or error letters is needed.

**Checked / not checked:**

- Both verbose dayshape checks reported zero mismatches. The filtered non-rendering lesson check reported zero failures for days 5-9. Its five notes concern the kit number 21. The initial temporary-directory failure prevented rendered print checks.
- All five days use explicit instruction. The Warm-ups require visible retrieval. Together contains `Show: boards` and a teacher response on each day. The independent work blocks meet the 13-minute floor. Each student receives an independent exit and a named next-day response.
- Checked the complete timing arithmetic, including the 45-minute route actually written. The five-minute Partners part consists of two simultaneous one-minute turns across 15 pairs and three minutes of revision. All home routes total 35 minutes.

| Day | Full lesson arithmetic | Without Partners | Independent block | Incoming repair |
|---|---|---:|---:|---|
| 5 | 8 + 6 + 10 + 16 + 5 + 5 = 50 | 45 | 16 | C, five minutes during solo work |
| 6 | 8 + 6 + 10 + 16 + 5 + 5 = 50 | 45 | 16 | D, five minutes during solo work |
| 7 | 6 + 6 + 9 + 15 + 5 + 9 = 50 | 45 | 15 | F, five minutes in the opening |
| 8 | 6 + 14 + 16 + 5 + 9 = 50 | 45 | 16 | E in the opening and G during solo work, five minutes each |
| 9 | 6 + 15 + 15 + 5 + 9 = 50 | 45 | 15 | E in the opening and F during solo work, five minutes each |

- Preparation is budgeted at 4 + 3 + 2 = 9 minutes. Sorting 30 slips at 20 seconds each takes 600 seconds, or ten minutes. The proposed one-adult routine uses simultaneous written responses. No sequential hearing of all 30 students is required. These are desk calculations, with no classroom timing trial.
- Used `lesson.words()` to count the student frame, questions, slips and associated sheets. Conservative totals including complete reference sheets for days 5-8 are 210, 300, 302 and 279 words. Day 9 requires separating the retained references from the material actually read independently. Its student text, exit, seasonal sheet, varnish plots, day 9 feedback directions and relevant state headings and rows total about 278 words. The teacher reads the exclusions and uncertainty information aloud. The section's 320-word target is workable.
- Checked seated distribution, dry hands, cords, private returns and the prohibition on personal travel or household disclosures. No safety FIRM found.

**Scored-question audit**

| Item | Where taught | Where checked for a supplied answer | Result |
|---|---|---|---|
| X5, three displays and description | `d005.md:36,40,44-52,84` | Tile retrieval, park displays, home example, `strip.md:14-32`, exit stem | The strip grid supplies scales and empty work spaces. No completed strip display or caption is supplied. |
| X6, two summary rows and spread meanings | `d006.md:36,40,44-50,82` | Spool and four-length examples, station output, `pins.md:12-33`, `roots.md`, exit stem | The frequencies and raw totals support calculation. The requested summaries and interpretations remain unanswered. |
| X7, modified box and defended pair | `d007.md:40,44-50,54` | Hand model, moving-maximum work, park and station records, home example, exit stem | The new run requires identifying the zero-length upper whisker and defending resistance. The supplied shape is context for that choice. |
| X8, annotated box and population summaries | `d006.md:40-50`, `d007.md:40-46`, `d008.md:40-46` | Saved model, `audit.md:10-26`, root strip, home example, exit stem | The fold-back outputs concern park lists. The stamp data require a fresh calculation. Recomputed population deviation is approximately 14.59. |
| X9, four-feature comparison | `d005.md:44,84`, `d006.md:40-44`, `d007.md:40-46`, `d009.md:40-52` | Station and seasonal records, state tables, feedback strip, `varnish.md:15-23`, exit stem | The aligned dots are the data to interpret. Neither the comparison nor its statistics are printed. The medians are 44 and 48 minutes, both IQRs are 2 minutes, and only 68 is flagged. |

- Checked incoming day 4 error C and outgoing day 10 error G against the adjacent Tomorrow and Warm-up text. The day 10 opening receives the delayed-value repair.
- Checked the practice calculations where a transcription, convention or plot discrepancy was plausible. The source verification and its limits are recorded in the section report. No separate blind key read, classroom trial or rendered-image quality review was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:statistics:5": {"courses/statistics/u01-2/d005.md": "3747957afd4095f9"}, "day:statistics:6": {"courses/statistics/u01-2/d006.md": "734992e6744dc394"}, "day:statistics:7": {"courses/statistics/u01-2/d007.md": "1530dac32ee5a61c"}, "day:statistics:8": {"courses/statistics/u01-2/d008.md": "f364d2fd69380180"}, "day:statistics:9": {"courses/statistics/u01-2/d009.md": "3b8c05790a530900"}} -->
