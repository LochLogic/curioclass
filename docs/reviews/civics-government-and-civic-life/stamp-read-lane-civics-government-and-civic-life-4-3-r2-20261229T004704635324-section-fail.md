STATUS: FAIL  
Line: section civics-government-and-civic-life 4.3

I read `u04-3.md` in full, the opener, all three source sheets and all three exit cards against the unit plan, course rules, relevant ledger rows and lesson kit. The section preserves the five election-information forms, distinguishes financial support from demonstrated influence, and reserves fresh exit and assessment cases. One required piece of evidence is missing from the survey exercise. The section needs that repair before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `sources-60.md:22,32–34` | FIRM | lost | `s04.md:198` requires an invented convenience poll with its sample size **and method stated**. `u04-3.md:137` requires partners to compare recruitment methods. The sheet reports agreement among 22 morning market volunteers without stating how organizers selected respondents. The Census note says only that the survey asks about voting. Neither supplies the recruitment information needed for the planned comparison. `s04-P60-6` additionally assumes these volunteers were the only people sampled. | Replace the market sentence with “Organizers asked only the 22 volunteers working at the market that morning. All supported the proposal.” Add to the Census note “The survey uses households selected by probability sampling.” Read both method notes aloud during the existing heading work. Use the [Census Bureau methodology](https://www.census.gov/programs-surveys/cps/technical-documentation/methodology.html) for the new factual statement. |
| `opener.md:10–24` | SOFT | other | `LESSON-DAY.md:32–34` calls for the adult explanation, plain-language error register and supply list in the opener. This opener provides useful procedures and retry IDs, but leaves most conceptual distinctions and supplies to the individual days. | Add a short paragraph distinguishing receipts, expenditures, survey bases and causal claims. Give the seven error letters with their concrete meanings and consolidate the recurring supplies, including calculators on days 59 and 60. |
| `u04-3.md:162` | SOFT | content | The plan still calls the payment definition a source to check. `sources.csv:158` records it as checked, and the linked federal guidance supports the distinction. | Replace the pending-check sentence with a statement that the payment definition was checked against the disbursements guide. Keep the caution about unsupported examples. |

**Counts:** 1 FIRM, 2 SOFT.

**Data fixes for the lead:** Add a `sources.csv` row for the Census methodology used in the first finding. Use the following field values.

| Field | Value |
|---|---|
| `source_id` | `60S` |
| `kind` | `public record` |
| `title` | `Current Population Survey methodology` |
| `author` | `US Census Bureau` |
| `date` | `undated` |
| `citation` | `US Census Bureau, Current Population Survey methodology, probability sample description` |
| `url` | https://www.census.gov/programs-surveys/cps/technical-documentation/methodology.html |
| `rights` | `public domain. Federal text only. Original summary.` |
| `difficulty` | `Short summary with oral glosses` |
| `why` | `Compare probability selection of households with convenience recruitment.` |
| `days` | `60` |
| `use` | `teach` |
| `status` | `checked: 2026-12-28` |
| `note` | `Use the sampling method only. Do not apply current sample counts to historical releases.` |

The existing market case in `ledger.csv:648` and the existing practice questions can remain. The proposed wording supplies the evidence their keys already assume.

**For the layer above:** none.

**For the layers below:** Day 60 needs an explicit route into the repair group for students whose placement error appears only in day 59 practice. See the days report. The receiving day 61 also needs its separate retry allocation reconciled with `handbacks.csv:94`.

**Checked / not checked:**

- Read the prescribed recurring-fault list first, then the section, pieces, unit plan, applicable frame and scope lines, defaults, engine rules, lesson specification, section-plan rules and relevant CSV entries.
- Confirmed MA.8.T4.6 against `data/standards/ma-hss-2018.txt:427` and RH.6-8.7 against `data/standards/ccss-literacy-6-12.txt:18`. The section covers candidate statements, advertising, financing, coverage and turnout.
- Confirmed all three exit stems against `items.csv:500–502` and the corresponding cards against `u04-3.md:27–54`. The reserved assessment's transit case, financial amounts and 2018 survey remain withheld.
- Verified the finance summaries against the Federal Election Commission's [contribution definitions](https://www.fec.gov/help-candidates-and-committees/candidate-taking-receipts/types-contributions/), [receipts guide](https://www.fec.gov/help-candidates-and-committees/candidate-taking-receipts/) and [disbursements guide](https://www.fec.gov/help-candidates-and-committees/making-disbursements/). The cash-only fictional ledgers are appropriately limited.
- Verified the Census [2016 release](https://www.census.gov/data/tables/time-series/demo/voting-and-registration/p20-580.html), [2020 release](https://www.census.gov/data/tables/time-series/demo/voting-and-registration/p20-585.html), [survey description](https://www.census.gov/topics/public-sector/voting/about.html) and [comparison with official results, page 2](https://www.census.gov/content/dam/Census/library/publications/2022/demo/p20-585.pdf#page=2). The release dates and survey limitations agree.
- The web tool could not open the original [2016 workbook](https://www2.census.gov/programs-surveys/cps/tables/p20/580/table02_1.xlsx) or [2020 workbook](https://www2.census.gov/programs-surveys/cps/tables/p20/585/table02_1.xlsx). The [2016 table reproduced in Chart 4](https://www.muw.edu/images/colleges/gordy/merge/vol2/Oswalt-Final.pdf#page=17) corroborates both 2016 rows. The 2020 counts were checked arithmetically and against the unit plan's rates, without independent verification of the original cells.
- Both `dayshape.py` reports identify only `u10-1.md`, day 151, outside this read. `frame.py check` returned zero failures.
- The full filtered `lesson.py check` encountered an unavailable temporary directory. The read-only course-and-day check without printing returned zero failures across all seven pieces and three days. Printed layout and slip fit remain unverified.
- No factual finding rests on reader memory. The plan's anticipated errors remain identified as from memory. Classroom timing remains an estimate.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:4.3": {"courses/civics-government-and-civic-life/u04-3/exit-58.md": "254ff7dc82e75bcd", "courses/civics-government-and-civic-life/u04-3/exit-59.md": "95fc6349dee4807a", "courses/civics-government-and-civic-life/u04-3/exit-60.md": "29478008e4591df4", "courses/civics-government-and-civic-life/u04-3/opener.md": "69829d79bbe940af", "courses/civics-government-and-civic-life/u04-3/sources-58.md": "9eebb350470ba75c", "courses/civics-government-and-civic-life/u04-3/sources-59.md": "3f16ad3189c497e9", "courses/civics-government-and-civic-life/u04-3/sources-60.md": "fcc0fff45b86c2e3", "docs/courses/civics-government-and-civic-life/u04-3.md": "3c670f30694a11dc"}} -->
