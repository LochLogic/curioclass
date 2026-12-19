# Picture-unit key reads: EXPOSED triage (2026-12-01)

18 of 24 reports said EXPOSED. None is a child-visible leak: every cue on child material was already filed as a FAIL in the report's table. All 18 are setup artifacts.

Cause 1, runner brief: EXPOSED meant "saw any teacher note". Most hits were print/cut/release directions, credits, blank adult forms or schedule labels. Fixed in night_reads.py (v5, project files): EXPOSED only when adult text gives or narrows an answer or says what is scored; the rest goes under "Adult text seen (no answer)" with STATUS DONE.

Cause 2, answer-bearing text_ref locators (teacher-only, printed only in packets): fixed in PRs #111 (ELA 4 u4), #112 (ELA 5 u1), #113 (ELA 5 u4). No day marks or stamps in those courses.

Cause 3, component scoring rows (s06-F3u, F4settle, F2-se...) printed as packet items cued their parents. Re-read the parents without them.

| Report | Unit | Truly exposed (answer seen) | Rest of report |
|---|---|---|---|
| 149 | SS4 u4 | none | valid |
| 153 | SS4 u6 | none | valid |
| 154 | SS4 u6 | M5b, M5c, M5m, M5w, M5l, M2-we | valid; held (see below) |
| 155 | SS4 u6 | F3d, F4g, F2a, P132-1 | valid |
| 156 | SS4 u6 | none | valid |
| 160 | SS5 u2 | Q3a, Q3b, Q8a, Q8b | valid |
| 161, 162 | SS5 u3 | none | valid |
| 196, 197, 199 | ELA4 u4 | none | valid |
| 198 | ELA4 u4 | E1 set (theme in locator) | valid |
| 201 | ELA5 u1 | none | valid |
| 202 | ELA5 u1 | A22H | valid |
| 204 | ELA5 u1 | A38 set | valid |
| 220 | ELA5 u4 | A141F (look-for on teacher copy); A140A/A141A were the performance the child hears, not exposure | valid |
| 221 | ELA5 u4 | A146A, A146B, A151G | valid |
| 222 | ELA5 u4 | X155, X155B | valid |

Close each report with --exposed set to only the items in column 3.

Was held; renamed in PR #114 (owner approved 2026-12-01) and now re-queued: SS4 u6 M5b/M5c/M5m/M5w/M5l/M2-we. The category names sat in the atlas SVG headings and filenames.

Re-read lines: requeue-picture-exposed-2026-12-01.txt (run after #111-#114 merge and S:\CurioClass is pulled).
