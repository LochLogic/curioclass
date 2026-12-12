STATUS: PASS
Line: unit physical-education-grades-6-to-8 15

Lead correction after the trusted re-check of this unit's final-read fixes. The final read moved goal setting from day 194 to day 196 to free day 194's minutes, but the 64-session path omits day 196 (days.csv; scope line 427; s15.md:184), so on that path no day set the fitness goal that items 1 and 3 on day 239 assess. The short-paths line now reads "Set the fitness goal from the baseline and practice one FITT change in a circuit on 200." Day 200 is kept on every path. unitplan.py check: 0 failures on s15.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/physical-education-grades-6-to-8/s15.md:184 | FIRM (fixed) | ladder gap | 64-session path dropped the only goal-setting day | Goal setting placed on day 200 in that path |

Counts: 1 FIRM (fixed), 0 SOFT.

For the layer above: none
For the layers below: section plans for the 64-session path set the goal on day 200.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:15": {"docs/courses/physical-education-grades-6-to-8/s15.md": "971c424366436985"}} -->
