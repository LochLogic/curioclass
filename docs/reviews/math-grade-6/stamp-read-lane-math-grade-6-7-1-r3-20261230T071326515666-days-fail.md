STATUS: FAIL
Line: days math-grade-6 120-123

I read days 120 through 123 in full and in order, including the teacher, home and student text, and checked their items, figures and incoming and outgoing promises. The four lessons use the explicit engine with meaningful retrieval, individual responses and fresh exit evidence. The regular handoffs within the section work. The combined-calendar return and persistent-error follow-ups do not reach the existing receiving pages in section 7.2. I counted that boundary failure once, against day 122, where the combined route begins.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d122.md:96-98`, `d123.md:88,96`, `u07-2/d124.md:35-57`, `u07-2/d125.md:40-44` | FIRM | handoff | `handbacks.csv:137-139,163-164` and `u07-1.md:61,163` promise a combined E122/E123 return and one shared repair, plus separate two-minute follow-ups for persistent misses. Day 124 returns only E123 and names only its ordinary fraction repair. Neither receiving Teach block picks up the promised starred work. The receiving section opener also omits it. A student who still misses the changed try loses the named second opportunity. | On day 124, return both slips in the existing first mixed minute when combined. Give one cue and retain the existing five-minute repair, addressing E122 first when both missed, then using `s07-P124-4`. Within day 124 Teach replace two minutes of repeated movement with `s07-P123-14` on the regular route or the assigned B, P or L reconstruction on the combined route. Within day 125 Teach replace two minutes of retracing with `s07-P123-15` for persistent C. Allow one minute to attempt and one to check each reconstruction. Mirror these substitutions in the receiving plan, opener and home directions. Each Teach remains 8 + 2 = 10 minutes. |
| `d120.md:54-58` | SOFT | engine | On the whole-class repair path, the nominal 15 independent minutes include two guided alignment minutes, one checking minute and the last minute of displayed feedback. The changed attempt and subsequent independent work give 2 + 9 = 11 clearly solo minutes, or 22% of 50. This is inside the five-percentage-point tolerance in `ENGINES.md:81`. | Give a brief alignment cue and have students complete the alignment independently. Make the closing count-back an independent written verification before displaying the answer. Preserve the five-minute repair and secure 13 actual solo minutes. |
| `d121.md:79-82` | SOFT | other | The home directions say to ask the crease question by its identifier. The generated view locates it on the student page, but the parent receives no quoted wording in the Say line as requested by `LESSON-DAY.md:270-271`. | Use “Which mark stays under the crease?” followed by the expected zero response. Keep the existing item reference and replace surrounding directions to stay within 170 words. |
| `d122.md:70` | SOFT | other | The no-printer route says to supply the exit scale without explaining how each child gets a usable scale. The printed route supplies 61 ticks per thermometer. Individually reproducing thirty would require 1,830 ticks before labels. | Specify a single large model on the board and individual blank paper strips prepared during the earlier scale work. State how students transfer equal tenths independently before plotting. Keep both target readings concealed until the exit. |
| `d123.md:48-50` | SOFT | timing | The ordinary second scan allows 50 seconds for ten replacement fractions at five seconds each. The larger-group branch changes to a simpler visual check but does not give its per-student rate. For thirty replacements the available rate is 50 ÷ 30 = 1.67 seconds each. | Require one large dot on a common five-space strip for the replacement scan. Allow 45 seconds at 1.5 seconds per student and five seconds to lower sheets. Keep the earlier unrestricted fraction response. |

Counts: 1 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 120 | 0 | 1 |
| 121 | 0 | 1 |
| 122 | 1 | 1 |
| 123 | 0 | 1 |

Data fixes for the lead: In `materials.csv:241,308`, add day 124 to `used_days` for Exit slip 122 and Exit ticket 122 insert on the combined calendar. Retain the existing regular-calendar uses. `handbacks.csv` already records the intended routes. No exit stem or key change is needed for these four days.

For the layer above: The missing timeline connection and the unit's F2 reservation conflict are recorded in the section report. No further change.

Checked / not checked:

- **Engines and minutes.** Day 120 runs 9 + 8 + 8 + 15 + 5 + 5 = 50. Days 121 and 122 run 5 + 10 + 5 + 20 + 5 + 5 = 50. Day 123 uses two Together parts in those same ten- and five-minute positions. Dropping Partners gives 45 on each. The combined route runs 5 + 8 + 5 + 17 + 5 + 10 = 50, or 45 without Partners. Home totals are 35, 40, 35 and 35 minutes, with 40 on the combined route.
- **One adult.** The hook scan costs 30 × 2 = 60 seconds. Together scans cost 90 seconds on day 120, 60 each on days 121 and 122, and 90 then 150 on day 123. Fifteen desk pairs work concurrently. The ordinary marking budgets give 30 × 20 seconds = 10 minutes or 30 × 30 seconds = 15 minutes. Combined marking takes two ten-minute batches.
- **Reading load.** Using `lesson.words()` with expanded student prompts, inserts and exits, conservative counts were 267, 242, 352 and 272 words. Including the second exit brings combined day 122 to 364. All are below 400.
- **Safety and privacy.** Paper, pencils, folded edges and optional tracing suffice. No student has to disclose personal finances or family circumstances.
- **Mechanical checks.** Both verbose day-shape reports found zero mismatches. `frame.py check math-grade-6` passed. The filtered lesson command stopped at its temporary-directory requirement. Direct in-memory `check_day` and `new_day_gates` checks found no failures. The sole day NOTE concerns the future day 136 factor handoff. Printed fit and an actual classroom trial remain unverified.

**Exit evidence and answer exposure**

| Item | Where the required work is taught | Where I checked for its answer |
|---|---|---|
| E120(a), signed heights and reasons | `d120.md:34,44,48-52,56-58` connects opposite directions to signs and labeled reference levels. | Both student sides, the thermometer and dot scales, teacher examples, practice sheet and `insert-120.md:14`. The sensor labels supply directions without signed answers. |
| E120(b), meaning of zero | `d120.md:44,48,58,62` distinguishes physical references and explains what zero locates. | The same materials and the bridge prompt. Nothing answers the sea-level claim for this bridge. |
| E121(a), four placements | `d121.md:41-45,49-51,57` teaches equal units, both orientations, fractional partitions and decimal positions. | Both student sides, practice and retry strips, teacher examples and `insert-121.md:12,16`. Both exit scales have whole-unit labels only. |
| E121(b), two reflections and fixed zero | `d121.md:41-43,59,63` teaches matched distances, the second reflection and the crease. | The crease question, worked sixths, independent −6.5 example, partner check and blank exit scales. The exit requires a fresh reflection drawing. |
| E122, placement and defended comparison | `d121.md:45,57` and `d122.md:40-48,54-58` establish decimal subdivisions, increasing direction, comparison symbols and positional arguments. | Both student sides, all three practice scales, the retry sheet, teacher demonstrations and `insert-122.md:14`. No supplied figure marks the exit pair. |
| E123, order and all three neighboring comparisons | `d121.md:41-45,57`, `d122.md:40-56` and `d123.md:40-58` teach mixed representations, relative position and placing values inside gaps. Combined students also use `s07-P122-10`. | Both student sides, cards, retry prompts, teacher checks and the combined ordering case. The exit chain and its three positional arguments are fresh. |

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:120": {"courses/math-grade-6/u07-1/d120.md": "990efeaf9b72d08c"}, "day:math-grade-6:121": {"courses/math-grade-6/u07-1/d121.md": "e851a9202abd74f1"}, "day:math-grade-6:122": {"courses/math-grade-6/u07-1/d122.md": "0bd38c172fe6309b"}, "day:math-grade-6:123": {"courses/math-grade-6/u07-1/d123.md": "18e5c0683a2693bd"}} -->
