# Key read recheck: math-grade-2 unit 3, day 57 track and strip items (2026-12-01)

- Run: math-grade-2-u03-20261201-4
- Items: 5 (s03-D, s03-D-length, s03-L-story, s03-D-story, s03-F-D)
- Solved cold: 5. The four track items were solved in full-credit form with the lengths as unknowns L and O, because tracks-D.md gives no length (the tracks are real cardboard objects the child measures). After reveal I took the lengths the unit plan states: docs/courses/math-grade-2/u03-4.md line 38, "The tracks measure 29 and 12 cm", so the difference is 17 cm. The bars on tracks-D.md are drawn 70% and 29% wide, a ratio of about 2.41, which matches 29 to 12 (2.42). s03-L-story: 37 + 26 = 63 cm with an end-to-end drawing.
- Unsolved: none. Exposed: none.
- Result: pass. No blocking fault found.

## Exposure

None. Project files opened before reveal: docs/pipeline/briefs/key-read.md, CLAUDE.md (shown by the session), the run's packet.md and answers.csv, and through `view`: courses/math-grade-2/u03-4/tracks-D.md (--for s03-D,s03-D-length,s03-D-story,s03-F-D), courses/math-grade-2/u03-4/join-L.md (--for s03-L-story), courses/math-grade-2/u03-4/closing-center.md (--for all five ids; it turned out not to be used by any of them, so that link is extra, not missing), courses/math-grade-2/u03-4/station-directions.md and courses/math-grade-2/u03-4/comparison-C.md (--for none). I checked that the helper path _scratch/l87/tmp/math-grade-2-read-u3-r4/ did not exist, then created it for one save script. No page showed an answer.

## Compare, item by item

- **s03-D** (readings). Key judges only the two readings, 29 cm and 12 cm, from zero. My cold answer gave the same form (two readings with unit) without numbers. Match once the plan lengths are used. Error C (30 and 13, counting boundaries) is scored here only; s03-F-D judges against the child's own readings, so C is not scored twice.
- **s03-D-length** (equation). Key judges only that the unknown sits at the difference (12 + □ = 29 or 29 − 12 = □) and not the number. My answer accepted the same two forms. Match.
- **s03-L-story** (join drawing). Key judges only the drawing: both parts end to end, the whole marked. My answer included the sum too, which the key scores in s03-L and s03-F-L (not in this run). Match on the drawing.
- **s03-D-story** (colored part). Key: color just the extra length, error H is coloring the whole long track. Match.
- **s03-F-D** (calculation). Key: 17 cm, accuracy judged against the child's own readings, strategy noted separately. Match.

As one set: readings (s03-D), equation (s03-D-length), colored part (s03-D-story) and calculation (s03-F-D) each score a different part of the D page, and each part has its own box or bar on tracks-D.md. Error C sits only in s03-D and error H only in s03-D-story. No facet scores the same part as another. The withheld-page list is empty, and tracks-D.md and join-L.md are student sheets with no answer printed.

## Faults

All small. Note for the lead: the brief says a fault I am unsure of is blocking, but this job's instructions say to list an unsure fault as small with my reason. I followed the job instructions; fault 2 is the one this choice affects.

1. **Small. tracks-D.md names no unit or tool.** File courses/math-grade-2/u03-4/tracks-D.md line 13. The key judges readings "in centimeters", but the student page never says to measure or in what unit. The teacher cue (docs/courses/math-grade-2/u03-4.md line 38) hands the child a checked centimeter ruler, so a teacher following the plan gets centimeter readings. Change line 13 from "Two cardboard tracks." to "Two cardboard tracks. Measure each one in centimeters." Stage: page.
2. **Small (unsure). s03-F-D reads only the My work box.** File data/plans/math-grade-2/items.csv line 252, steps column. A child who writes the whole subtraction, 29 − 12 = 17, in the Equation box and leaves My work empty could be marked as showing no calculation, although the answer is right. A teacher looking at the whole page would probably see it, so I am not sure it changes a score. Replace "Read the calculation in the My work box on the D page." with "Read the calculation in the My work box or the Equation box on the D page." Stage: data.
3. **Small. Error H says "brackets" but the page says "color".** File data/plans/math-grade-2/wrongs.csv line 205 (and the same words in the s03-D-story samples, items.csv line 251). Replace "Brackets the full longer track." with "Colors or brackets the whole long track." Stage: data.
4. **Small. s03-L-story asks for "the unknown" at the whole.** File data/plans/math-grade-2/items.csv line 250, steps column. A child who labels the whole "63 cm" instead of a ? should still earn credit, and the key's own sample says only "marks the whole". Replace "with the unknown marked at the whole" with "with the whole marked, by a ? or by its total". Stage: data.

## My errors, limits and rules

- My cold answers for the four track items give the method and full-credit form but no numbers, because the lengths come from real objects; the numbers were taken from the unit plan after reveal, as the job allows.
- I linked closing-center.md to all five items before seeing it was not used; that only adds an extra link.
- Not checked: the full unit (this is a recheck of five items), the ledger, sources, and the other day 57 items (s03-L, s03-F-L, the story items). After reveal I opened only reveal.md, AGENTS.md, docs/courses/math-grade-2/u03-4.md lines 30 to 45 and 145 to 160, and grep lines from docs/courses/math-grade-2/ for "track", and from data/plans/math-grade-2/ for three key phrases to find line numbers.
- No rule broken that I know of. No git, no record, settle or accept, no edits outside the run files, the helper folder and this report.
