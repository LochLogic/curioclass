STATUS: PASS
Line: section math-kindergarten 6.1

Read cold: ENGINES.md, DEFAULTS.md, UNIT-PLAN.md, AGENTS.md, the unit plan s06.md, section plan docs/courses/math-kindergarten/u06-1.md, and every day (d104, d105, d106, d107) and piece in courses/math-kindergarten/u06-1/, with items.csv rows for every referenced id. Every day's timed parts match the plan's day block and sum to 60; Show: lines match; error-letter routing in plan section 4 matches the days; notation is taught before it is tested; one-adult arithmetic holds for exits, centers and conferences. Verdict as found: the section runs the explicit engine with no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u06-1/d106.md:44 | SOFT | one-adult | The rotating six heard in Counting centers are the same six whose exit gets the closest look that day; sample across the room is uneven | Rotate the center observation set so it does not coincide with the exit-flagged group |
| courses/math-kindergarten/u06-1/practice-106.md:18 | SOFT | mechanical | A full-width space follows '12' before the picture | Replace it with an ordinary space |

Counts: 0 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none. Optional data note (not a fault): days.csv check_min still holds the copied pre-retrofit timings; the brief treats authored blocks as controlling, so no CSV change is required.
For the layer above:
- docs/courses/math-kindergarten/s06.md:182 (U6 Days table, Timed parts column): same pre-retrofit parts (e.g. day 104 lists Retrieval, Hook, Counting, Model, Connected work, Counting centers). Replace with the section plan's engine parts (day 104: 5 Warm-up; 8 Teach; 12 Together; 2 + 20 On your own; 5 Partners; 8 Exit ticket).
- docs/courses/math-kindergarten/s06.md:148 (U3 Exit questions): spoken asks and some keys differ from the items.csv stems the days print: X104, X106a (ask and key), X106b, X108, X110b, X111, X112, X113 (ask and key), X117a, X117b, X118 (e.g. U3 X104 'Show how many bells are here.' vs items.csv 'Mark your count of the bells.'). Align U3 to items.csv, which the days and exits use.
For the layers below: none (no day faults beyond the SOFT rows above)
Checks after fixes: clean
Checked / not checked:
- Checked: plan vs days parts and Show lines, item ids exist, keys vs items.csv and exit/practice pictures, error routing, one-adult timing, dayshape.py report and --plans (no line for these days/plans), lesson.py check (0 failures for these days).
- Not checked: teacher-key mirrors beyond spot checks (generated from items.csv); other sections; anything under docs/reviews, _scratch or history (out of scope).
The read found 0 FIRM. Fixed and re-checked: none
Memory: not consulted; nothing to add.

<!-- read-hashes {"section:math-kindergarten:6.1": {"courses/math-kindergarten/u06-1/counting-mats.md": "ce2c22e075109c6c", "courses/math-kindergarten/u06-1/exit-104.md": "b0554ec17deb91d2", "courses/math-kindergarten/u06-1/exit-105.md": "10e0c595aec895c2", "courses/math-kindergarten/u06-1/exit-106.md": "be6e28a642e96791", "courses/math-kindergarten/u06-1/exit-107.md": "a34099f919adc388", "courses/math-kindergarten/u06-1/family.md": "cd9770f143bee317", "courses/math-kindergarten/u06-1/feedback.md": "ba129cdf6f60a7a3", "courses/math-kindergarten/u06-1/game-record.md": "4b4a4bd98d119c19", "courses/math-kindergarten/u06-1/numeral-cards.md": "1e698e9305b9527f", "courses/math-kindergarten/u06-1/opener.md": "76be102d19a90f26", "courses/math-kindergarten/u06-1/paired-frames.md": "0c460ce5d6af85cb", "courses/math-kindergarten/u06-1/practice-104.md": "5784e1babdcc14db", "courses/math-kindergarten/u06-1/practice-105.md": "b99f9d99f51378c0", "courses/math-kindergarten/u06-1/practice-106.md": "cd05905f4d601777", "courses/math-kindergarten/u06-1/practice-107.md": "05a06132810be41d", "courses/math-kindergarten/u06-1/record.md": "d17926758661708b", "courses/math-kindergarten/u06-1/teacher-key.md": "9d21280477beda12", "courses/math-kindergarten/u06-1/unit5-response-A.md": "c3fde49f8b978573", "courses/math-kindergarten/u06-1/unit5-response-B.md": "f32449865aea24bf", "courses/math-kindergarten/u06-1/unit5-response-C.md": "7aba7ddb864ba129", "courses/math-kindergarten/u06-1/unit5-response-D.md": "2548f5e5b1dceb86", "courses/math-kindergarten/u06-1/unit5-response-E.md": "baba8631cf7b2e50", "courses/math-kindergarten/u06-1/unit5-response-F.md": "3c7cf4b7791f6c5e", "docs/courses/math-kindergarten/u06-1.md": "9ccaf1b58bd7a712"}} -->
