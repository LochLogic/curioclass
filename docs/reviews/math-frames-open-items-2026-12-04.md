# Math frames run: open items (2026-12-04)

All 15 math frames are green. Nothing here fails a frame. These are the items the run left for other layers, for
the owner, or accepted as they stand. Each frame's Claude final read is in docs/reviews/<course>/stamp-read-<course>-frame-final.md.

## For other layers (handle at that layer's read)

- **Grade 2 social studies frame** says no grade 2 row leans on same-year math, but ss2-make-map uses picture graphs
  (m2-picture-bar-graphs). Fix at the social studies grade 2 frame's next read.
- **Grade 1, t130#1** and **kindergarten, t133#2**: findings about lower layers, logged by the Codex triage. Check at
  each course's scope read.
- **Grade 2** stopped before its round 3 fix because the fix reached into another course; **grade 8**'s last align
  finding was mixed with data/plans. Both frames passed Claude's final read; the out-of-home parts wait for the scope reads.
- **Statistics** frame.md:13 (base-text credit line lacks authors and license link; "archived" against BASE-TEXTS.md
  "live") and :158 (unit 10's cell does not list its section 1.5 reading; unit 3's list omits 6.3). Fix at the scope.
- **Calculus** frame.md:88 (student privacy) and :192 (source attribution) were raised by Codex in every read; the
  final read found both sound. No action.
- **Plan data** (data/plans/<course>/) findings from all frames are logged in the Codex reports, archived on the PC in
  S:\CurioClass-archive\codex-night-2026-12-01to04\, for the scope reads. The home rule kept frame fixes inside
  docs/courses/<course>/.

## Owner calls taken during the run (Lemay's notes-only OK)

Progression notes corrected, each with a delta stamp: m3-add-sub-1000, m4-factors-multiples, m4-unit-conversion,
m4-symmetry, m8-rigid-motions, m6-gcf-lcm, six grade 7 IM lesson ranges, m8-transformations-coordinates,
alg1-vertex-form-max-min (t145#4), three Algebra II "added to" notes, pc-sequences-series-binomial (a finite table
cannot show divergence), calc-related-rates and calc-mean-value-extrema (last-use corrections). No row's requirements
changed. CUR-PC.14 was judged sound and left as is.

## Accepted as they stand (SOFT)

Recurring style notes across frames were accepted without fixes, as planned. Worth a look at the scope layer:

- Algebra II frame.md:8 timing calls (final read passed).
- Statistics yearly budget about $478 against "about $450"; unit 1 counts the $360 calculator set.
- Statistics and calculus allow 600 words of student reading a day; DEFAULTS.md caps it at 450.
- Unit 9 (statistics) chi-square tests need commuting categories combined so expected counts reach 5.
- Calculus line 112 and calc-separable-models could name the time of fastest growth (CUR-CA.20).

## Lessons for the next subject

- Codex hit its 3-round cap on nearly every frame; Claude's final read still failed 5 of 15 on hard faults (day 1
  and mid-unit timing overflows, self-contradictions, a wrong citation, a health prompt). Keep the final read.
- High school final reads cost about 130 to 150K subagent tokens each; K-8 about 100 to 125K.
- The PC's Claude session idles after each turn: every run step must live in the scheduled driver.
