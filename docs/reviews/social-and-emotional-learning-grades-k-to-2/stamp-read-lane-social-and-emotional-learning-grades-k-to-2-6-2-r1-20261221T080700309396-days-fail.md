STATUS: FAIL  
Line: days social-and-emotional-learning-grades-k-to-2 57-59

I read days 57 to 59 in full against the section plan, all eight supporting pieces, the unit plan, the relevant course rules and CSV records. All three days substantially run the people-skill engine, teach their assigned goals and provide independent transfer exits. One FIRM remains in day 57's generated answer key. It assigns a specific misconception to an unexplained wrong placement, contradicting the section plan and the teacher's scoring instructions. Days 58 and 59 have no FIRM findings.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/social-and-emotional-learning-grades-k-to-2/wrongs.csv:320` | FIRM | key | The `s06-X57` response `Not.` is coded F. A child who chooses that pile without explanation could be counting movers (J), considering only one beneficiary (F), or simply misplacing the picture. `u06-2.md:21,30`, `d057.md:14` and `items.csv:252` expressly prohibit guessing. `scripts/lesson.py:2312-2321` prints the erroneous F alongside the contradictory note. | Clear the error field for this response and replace its note with the wording below. Preserve the two explained F and J responses. |
| `d057.md:81` | SOFT | handoff | “Day 58 tests both reaches” identifies the next activity but omits the distinction between overlooking one beneficiary and counting who moved the tray. Day 58 does recover both errors. | Replace with “Day 58 contrasts one beneficiary (error F) and one mover (error J).” Trim equivalent prose elsewhere to retain the 300-word cap. |
| `d058.md:77` | SOFT | handoff | “Retries missed repairs” does not identify the observable difference between naming a problem and changing it. Both papers are correctly routed to day 59. | Replace with “Day 59 returns both papers. Retry pointing without repairing (error D).” Trim equivalent prose elsewhere if needed. |
| `d059.md:14,41` | SOFT | other | The page permits a pass but gives only the six-ballot procedure. A table with an abstention needs a clear way to compare the actual ballots without identifying the child or inventing a preference. | Add to the print instructions “If anyone passes, mix only the ballots submitted. Match one copy per ballot. Count only submitted votes.” |

**Counts: 1 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 57 | 1 | 1 |
| 58 | 0 | 1 |
| 59 | 0 | 1 |

**Data fixes for the lead:** In `wrongs.csv`, replace row 320 with the following row, keeping the existing six-column order.

```csv
s06-X57,Not.,,,,Wrong placement. Record without an error letter unless the child gives a clear explanation. Ask privately before choosing a contrast.
```

An empty error field with an explanatory note is supported by `scripts/plan.py:895-898`. Leave rows 318 and 319 unchanged.

**For the layer above:** none.

**Checked / not checked:**

- Read the full section plan, all eight non-day pieces, all three days in order, the complete unit plan, relevant frame and scope lines, DEFAULTS, the named engine and lesson rules, and the applicable CSV records.
- Verified the day headers, school days, supplies, safety wording, dependencies, item references, goals, part order and minutes against their records. Checked the incoming day 56 and outgoing day 60 handoffs.
- I1 through I4 hold in substance. Each day has visible retrieval, an all-student `Show:` with a teacher response, three minutes of individual work with a group drawn from the previous exit, and an independent exit with a subsequent repair.
- Day 57 totals 5 + 3 + 1 + 5 + 3 + 3 = 20 minutes. Partner work uses 30 + 3 × 90 = 300 seconds. Individual work uses 90 + 60 + 30 = 180 seconds.
- Day 58 totals 5 + 2 + 7 + 3 + 3 = 20 minutes. Partner work uses 3 × 90 + 120 + 30 = 420 seconds. Individual work uses 60 + 120 = 180 seconds.
- Day 59 totals 5 + 2 + 3 + 7 + 3 = 20 minutes. Individual work uses 60 + 120 = 180 seconds. Partner work uses 120 + 60 + 2 × 90 + 60 = 420 seconds. The teacher has up to 24 seconds per table during the two-minute comparison to verify the five sets and combine counts. This is tight but feasible with prepared materials and simultaneous partner work.
- Each exit allows 120 seconds of simultaneous work and 60 seconds for collection. Marking 30 slips at 20 seconds each takes 10 minutes after class. Day 58 separately budgets another 10 minutes for the written task. All three home versions total 15 minutes.
- Checked picture content against the tasks, including the two-marker choices, movable pencil obstruction and three-hoop/five-scarf tally. No factual picture contradiction found. Visual quality and rendered print fit were not assessed.
- Safety and privacy provisions cover invented cases, adult-voiced pressure, paper hazards, private responses and disclosure routing. No personal disclosure is required.
- The stories and scenes are recorded as Curio Class originals. The anticipated errors are explicitly identified as from memory in the planning records. No outside source was required for these invented cases. Timing feasibility is a desk estimate, without a classroom trial.
- Both requested `dayshape.py report` commands returned zero findings. `frame.py check` returned zero failures.
- The standard `lesson.py check` stopped because the sandbox had no writable temporary directory. A read-only rerun with browser printing disabled returned zero failures for all three days and all eight pieces. The repository-wide command exited 1 with no in-scope FAIL line. Printed page counts and exit-slip fit remain unchecked.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:57": {"courses/social-and-emotional-learning-grades-k-to-2/u06-2/d057.md": "f2b02b55bcb82762"}, "day:social-and-emotional-learning-grades-k-to-2:58": {"courses/social-and-emotional-learning-grades-k-to-2/u06-2/d058.md": "bb30caa6932bdeb6"}, "day:social-and-emotional-learning-grades-k-to-2:59": {"courses/social-and-emotional-learning-grades-k-to-2/u06-2/d059.md": "a8c852417b38dfbb"}} -->
