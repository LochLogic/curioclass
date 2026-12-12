STATUS: PASS
Line: unit health-grades-9-to-12 17

Lead correction after the trusted re-check of this unit's final-read fixes. The re-check found fix 1 incomplete: guide P (s17.md:72) still scored P against the delivery record with error letters H and I, while s18 item 1, which now owns and scores P, has no delivery criterion and uses error A. The day 66 return (s17.md:106) still listed H and I although P is returned by unit 18 on day 70. Guide P is now a pointer to s18 item 1 (look-fors, samples and error letter in s18.md field 5), keeping "Use the actual team file only. Record a missing contribution as pending until demonstrated." The H and I return line is deleted; "For P follow unit 18's return on day 70." stays. The s18 re-check also named s17.md:106: the day 66 re-try now runs "written alone while teams wait to deliver (s18.md day 66), each student starting from the first gap on the record sheet", and the one-student redo happens "after the deliveries". No minutes moved: the re-try stays five minutes inside s18 day 66's 24-minute delivery block (4 + 7 + 5 + 24 + 5 = 45). unitplan.py check: 0 failures on s17.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-9-to-12/s17.md:72 | FIRM (fixed) | unit plans contradict each other (fix incomplete) | Guide P scored P against delivery with errors H and I; s18 item 1 owns P with no delivery criterion and error A. | Replaced the guide P paragraph with "P. Scored on day 68 as unit 18's item 1, with its look-fors, samples and error letter (s18.md field 5). Use the actual team file only. Record a missing contribution as pending until demonstrated." |
| docs/courses/health-grades-9-to-12/s17.md:106 | FIRM (fixed) | error letters for an item owned elsewhere | Day 66 return listed P's letters H and I though P returns with unit 18 on day 70. | Deleted "H, cite a site plan. I, contribute a real correction and complete any missing delivery with the teacher."; kept "For P follow unit 18's return on day 70." |
| docs/courses/health-grades-9-to-12/s17.md:106 | FIRM (fixed) | unit plans contradict each other (named by the s18 re-check) | Re-try run "simultaneously by first gap" with the teacher, but s18 day 66 runs it team by team while the teacher records deliveries. | Now "written alone while teams wait to deliver (s18.md day 66), each student starting from the first gap on the record sheet" and "With one student, redo the missed step together after the deliveries." |

Counts: 3 FIRM (fixed), 0 SOFT.

For the layer above: none
For the layers below: section plans and items follow the revised text where they copy it. P (S8.12.2) is scored and returned only through s18 item 1 and day 70; the day 66 re-try is individual and written during the delivery waits.

<!-- read-hashes {"unit:health-grades-9-to-12:17": {"docs/courses/health-grades-9-to-12/s17.md": "3db9240f50c3bb09"}} -->
