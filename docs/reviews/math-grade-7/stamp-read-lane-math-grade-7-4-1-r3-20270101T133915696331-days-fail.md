STATUS: FAIL
Line: days math-grade-7 47-50

I read days 47 through 50 in full and in order, including the teacher, student, home, shorter-day and Tomorrow instructions, and checked their referenced questions and keys. All four days run the explicit engine in substance. The exit questions have teaching support and require fresh work. Day 47 needs one keyed-question correction before final reading because the preceding enlargement leaves two mathematically valid heights and the key recognizes only one.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d047.md:52-54,121-123`, `items.csv:578-579` | FIRM | key | `s04-P47-4` doubles both dimensions immediately before `s04-P47-5` asks students to divide the rectangle’s shaded area by its shaded width. The keyed answer accepts only the original rectangle’s height, \(4/5\) m. For the just-enlarged rectangle, \((288/125)÷(36/25)=8/5\) m is equally correct. The single keyed value excludes that valid interpretation. This breaks the rule against marking a right answer wrong. The days.csv goal is “Use a fictional geometric banner to connect fractional measurements with rates and percent.” The section plan at line 109 specifies the original calculation \((72/125)÷(18/25)=4/5\) m. | Specify the original rectangle in `s04-P47-5`. Write “Use the original rectangle before doubling. Divide its shaded area by the combined width of its shaded bands. What dimension remains?” Keep the original calculation and units. Make the same distinction in the teacher’s check and home instructions. |
| `d048.md:46,109-115` | SOFT | content | The retry tells students to bracket twenty bands around six shaded ones. The banner they have just subdivided contains twelve shaded pieces out of twenty. The student page provides no separate six-of-twenty drawing. Plain paper makes the reminder possible, but the change of model is easy to miss. | Say “On fresh paper draw twenty equal bands, shade six and bracket all twenty. Leave yesterday’s banner unchanged.” Give this direction in both the teacher and student versions. |
| `d049.md:58,127-129` | SOFT | content | The reverse practice requests the original feed time without identifying which feed. On the full day students have calculated two times per meter. The teacher checks only 24 seconds, although the second case gives 48 seconds. | Specify the first feed, \(11/15\) m. Check \((360/11)(11/15)=24\) seconds, then \(24÷60=2/5\) minute. |
| `items.csv:709`, `d049.md:42` | SOFT | key | `s04-P49-7` explicitly asks students to multiply the rates and explain the result. Its teacher-judged answer and look-fors identify reciprocal rates and canceled units but leave the numerical product implicit. The teacher page correctly states the product. | Include \((3/2)(2/3)=1\) and the cancellation of kg/m with m/kg in the answer, required evidence and meeting sample. |

Counts: 1 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 47 | 1 | 0 |
| 48 | 0 | 1 |
| 49 | 0 | 2 |
| 50 | 0 | 0 |

Data fixes for the lead:

- `items.csv`, `s04-P47-5`, line 579. Set `stem` to “Invented for practice. Use the original rectangle before doubling. Divide its shaded area by the combined width of its shaded bands. What dimension remains?” Update `practice` to the matching `Shape:` description. Keep `compute=(72/125)/(18/25)` and `value=4/5`. Set `version=2` and advance day 47 to draft 4.
- `items.csv`, `s04-P49-7`, line 709, SOFT. Set `answer` and the meeting sample to “The rates are 3/2 kg/m and 2/3 m/kg. Their product is 1 because the numerical factors are reciprocals and the units cancel.” Include those three requirements in `steps`, retain acceptance of equivalent reasoning, and advance the item to version 3 if changed.
- No changes to `days.csv`, `wrongs.csv`, `handbacks.csv` or the standards allocations.

For the layer above: none.

Checked / not checked:

- **Engine and minutes.** Each full day has 5 minutes of retrieval, 15 guided minutes, 20 minutes of On your own, 5 minutes of Partners and 5 minutes of exit work. The guided splits are 5 + 10, 15, 10 + 5 and 5 + 10 respectively. Each individual block retains 13 minutes of independent main work after five minutes of repair and two minutes of feedback. The 45-minute versions total \(1+3+15+5+11+5+5=45\) minutes, with two additional independent retry minutes for students receiving coaching.
- **One adult.** Opening returns and retrieval total \(60+90+90+60=300\) seconds. Opening scans require \(30×3=90\) seconds. Day 47’s two-bracket scan requires \(30×2×3=180\) seconds. Days 48 and 49 allow \(30×5=150\) seconds per specified five-second scan. Day 50’s area-factor scan requires \(30×3=90\) seconds. Students have parallel calculation or verification work. Fifteen simultaneous pairs permit both one-minute turns inside five minutes.
- **Returns and marking.** The ordinary marking allocation is \(30×20=600\) seconds, or ten minutes. Logging first repairs takes up to \(30×10=300\) seconds during independent work. Checking thirty older flags at five seconds each takes 150 seconds of the allocated three minutes. The continuing cases have separate slots. Preparation is budgeted at six plus three minutes. These are desk calculations, not classroom trials.
- **Reading and home.** Using `lesson.words()` on the expanded student text, associated banner sheet where used, and current exit gives 384, 328, 295 and 306 words respectively, including alternative student-page branches. Each home plan totals 38 minutes. The kit 21 lesson checks accepted the teacher prose.
- **Exit 47, `s04-X47`.** Part (a) is supported by `d047.md:40,46,52-54`, which teach fractional division, whole identification and normalization. Part (b) is supported by lines 36, 44, 52-58 and 87. Checked the displayed student prompts, Paper banners, prior plaza work and `ticket-47.md:14-30`. The table supplies the inclusive data. Students must derive \(2/5\) L per liter and 40%, and explain the reference whole. The worked banner does not supply those answers.
- **Exit 48, `s04-X48`.** The two rates and explanation are taught at `d048.md:40-42,48-54`, following `d047.md:52-58`. Checked the returned mixture slip, banner sheet, liquid retry and full practice page. The retry’s \(3/10\) is a calculated liquid rate, not the requested quotient from the exit’s two areas. No preceding answer supplies the exit’s \(1/2\), 50 per hundred and associated explanation.
- **Exit 49, `s04-X49`.** Both directions and their meanings are taught at `d049.md:40-46,52-60,89`. Checked the ribbon, mass-and-length example, double number line, feed comparisons, mosaic retry and ink case. None supplies the cart’s paired calculations or interpretations, \(5/6\) km/h and \(6/5\) h/km.
- **Exit 50, `s04-X50`.** Table construction, area rates and width interpretation are supported by `d050.md:36,40,44-46,50-60`. Comparing normalized rates also draws on `d049.md:52-54`. Checked the square patches, path table and graph, belt retry, tile case and student page. The required fabric table and comparison remain fresh. The first rate is \(3/2\) m²/m and the second is \(5/4\) m²/m.
- **Safety and access.** The paper paths, private folders, supplied contexts, alternatives to public speaking and scribe provisions are present. No personal financial disclosure is required.
- **Mechanical checks.** Both requested day-shape reports returned zero mismatches. The filtered full lesson check stopped because the sandbox had no usable temporary directory. The fallback frame check returned zero failures. Direct read-only `check_day` and `new_day_gates` checks returned no failures for these four files. Day 47 produced one informational NOTE about the section plan’s kit number 21. Actual printed page counts and slip clipping remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:47": {"courses/math-grade-7/u04-1/d047.md": "591469f563bf307c"}, "day:math-grade-7:48": {"courses/math-grade-7/u04-1/d048.md": "cd04f1b765c9a856"}, "day:math-grade-7:49": {"courses/math-grade-7/u04-1/d049.md": "50dcf8aa64c3a8b4"}, "day:math-grade-7:50": {"courses/math-grade-7/u04-1/d050.md": "c227f7ea7cb64403"}} -->
