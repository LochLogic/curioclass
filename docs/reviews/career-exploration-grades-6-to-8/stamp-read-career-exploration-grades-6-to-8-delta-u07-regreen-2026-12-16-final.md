STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:7
RIPPLE: none

Three changes in s07.md:
- The day 91 closing claim now says the task is "in the chosen branch" and that the black-and-white trail map applies to the mapping packet only. This fits days.csv day 91: a task from each student's own sub-cluster.
- The readiness repair now names the second meeting: 86, or 88 on the eight-meeting path.
- The day 93 lead-in adds a teacher procedure for S3 (ALL2.K6). The teacher checks the school and state lists privately against plan jobs, reserves one verified pair for S3, and rehearses on an invented pair when only one pair fits. If no pair fits, S3 stays pending, and missing coverage is never scored as a student error.

The parent diff is empty. The current file matches the JSON's "+" side. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s07.md:36 | SOFT | "the owner rules on documented absence": a teacher reading the page cannot tell who "the owner" is. | Optional: name the role (for example, the school's counselor or course lead). |
| s07.md:36 | SOFT | If only one pair fits, day 86 practice runs on an invented pair with the real headings, a step away from days.csv day 86 ("from the school's and state's own lists"). It is a narrow contingency that keeps S3 unseen, so not a fault. | Watch at the next unit-plan touch. |
| s07.md:32 | SOFT | On the eight-meeting path the repair is on 88, while "others trace a course entry", but there the course-guide work comes later (86 folds into 89). | Optional: name the other work as job-search cards on that path. |
| s07.md:36 | SOFT | The lead-in paragraph is now long and dense for a teacher. | Optional: move the S3 procedure into a short list. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- The two-session path folds 85 into 87 and 86 into 89 (scope "Unit 7 (10 to 8)"; s07 field 3), leaving 87 to 94, so 88 is the second meeting. The 86-session year folds nothing in unit 7, so 86 is second. The 5 + 5 minute repair fits ten minutes, as the days.csv note says.
- The day 91 map wording now agrees with the portfolio rubric's "For the map task print the day 91 counts..." and with days.csv day 91 (a task from the packet's own template). Stairs 5 + missing ramps 4 = 9 of 12, which matches the Meets sample.
- The S3 procedure stops S3 being answered from a practiced pair, so the item cannot be gamed. It scores no student for a list's missing coverage, and it does not change S3's prompt or look-fors (which match days.csv day 93, ALL2.K6).
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:7": {"docs/courses/career-exploration-grades-6-to-8/s07.md": "ce0e9c753ad9b705"}} -->
<!-- read-kind delta -->
