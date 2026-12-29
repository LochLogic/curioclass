STATUS: FAIL
Line: section biology 7.2

I read `docs/courses/biology/u07-2.md`, all four section pieces, the three day files, the full unit plan, the applicable course rules and the associated data rows. The four-factor explanation, the distinction between inheritance and environmental pressure, and the progression from guided investigations to independent explanations are sound. The section needs a workable arrangement for students returning after a missed exit. The published fish evidence checks out.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-2.md:60`, `opener.md:21,29` | FIRM | timing | The plan promises five private minutes to complete a missed exit before feedback. The receiving days begin the return and guided correction immediately. The opener allocates the full five-minute correction to opening folders, modeling, responding and checking. The seven-minute Warm-up therefore needs 5 minutes for the missed exit + 5 for correction + 2 for retrieval = 12 minutes if the student is to finish before hearing feedback. Running the missed exit concurrently exposes the student to the correction. Neither schedule names a separate supervised sitting. This breaks `lessons.txt` point 12. | Name a supervised five-minute sitting at the teacher's desk before the receiving lesson, with the original covered prompt and a blank numbered slip. For a student arriving too late for that sitting, withhold that student's feedback and arrange a fresh equivalent attempt in a named supervised make-up period. Put the arrangement in the opener and the receiving instructions. Preserve both repair slots and retrieval. |
| `u07-2.md:133` | SOFT | other | “All are planned only” is stale. Days 69, 82 and 84 have written pages, and `ledger.csv:1009–1012` records the corresponding reviews as written. | Replace the sentence with “Retrieve the written comparisons from days 69, 82 and 84.” Keep the more specific section references. |
| `opener.md:23–25` | SOFT | handoff | The opener's error summary omits the two incoming day 98 errors, living ancestors and theory as a guess. The section plan supplies both and day 99 repairs them, so the repairs survive. | Add the two contrasts to the opener. Put both living groups at the tips of a fork. Distinguish an untested prediction from an explanation supported by independent tests. |
| `u07-2.md:107–108,122` | SOFT | engine | The explanation justifies using the explicit engine, but does not say explicitly why Partners comes before individual work. `ENGINES.md:72` requires the reason for this permitted reversal. | Add that the teacher checks transmission or prior variation before students use that distinction to revise their individual fish models. |

Counts: 1 FIRM, 3 SOFT.

Data fixes for the lead: none for the section findings.

For the layer above: Clarify `s07.md:117`. Its statement that other teaching days use notebook evidence instead of additional tickets conflicts with the daily exit map at lines 132–134, `days.csv:100–102` and engine invariant I4. Specify that days 99 and 100 have daily formative tickets and day 101 has the section-closing ticket. Preserve the existing goals and tickets.

For the layers below: Day 101 needs the original two-study record for the transmission repair. Day 102 must receive the two independent retries promised by day 101. Both are detailed in the days report.

Checked / not checked:

- Checked the standards, goals, section checks, wrong-answer letters, materials, supplies, tool, ledger, source and handback rows. All three exit stems match their data apart from the centrally supplied invented-record label.
- Checked the fish cross against [Colosimo and colleagues, 2004, Figure 1 and Results](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109). The 360 fish, 160 marker sites, ten missing readings, three plate patterns, major region and modifier findings are supported. The study does not establish the proposed lake pressure.
- Checked the treatment of scientific theory, mutation, reproductive contribution and selection against [National Academies, Evolution Resources](https://www.nationalacademies.org/evolution-resources). The anticipated misconceptions labeled from memory in the plan and error register remain predictions about student thinking. I did not verify their prevalence.
- Checked the paper fallback, separate invented cross, trios, privacy, public pass and absence of practical hazards. No visual-quality judgment.
- Both verbose day-shape reports ran. No fault named section 7.2 or its days. Other biology sections have findings. `frame.py check biology` returned zero failures.
- The full lesson check encountered a sandbox temporary-directory error. The read-only, rendering-disabled scoped rerun through `lesson_course.py biology 99 101` returned zero failures across the three days and four pieces. Printed page count and slip fit remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:7.2": {"courses/biology/u07-2/cross.md": "be2cc3d0fdc65fc0", "courses/biology/u07-2/opener.md": "0729dfdbe6ae1b0b", "courses/biology/u07-2/runs.md": "6b519dad97307c02", "courses/biology/u07-2/substitute.md": "54c9385952eb0b5d", "docs/courses/biology/u07-2.md": "125646bf8424a15f"}} -->
