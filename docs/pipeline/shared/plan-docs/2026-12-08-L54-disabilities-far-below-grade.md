# Serving students with disabilities and far-below-grade learners: options (L54)

Dec 8, 2026 · @Lemay

## The ask and where Curio Class stands

Curio Class serves students with disabilities well inside the grade-level lesson, but it has nothing for a student whose goal is different from the grade's. Lemay's Desk answer (2026-12-08) puts this ahead of section runs spreading to science, ELA and math, so whatever the plan adds goes into those runs from their first grade. The parked row is later.csv L54: the special needs community, life skills, and students far below grade.

**Already built into every unit and day** (UNIT-PLAN fields 4, 5 and 9; LESSON-DAY):

- A readiness check on what the unit builds on, with a repair for each gap, and the next day's warm-up or small group drawn from the exits.
- Error letters on every key, so a wrong answer names its misconception and its repair.
- Feedback before scoring, and a respond day after every check.
- Field 9 access lines: what changes for a student who cannot see, hear, fold or write small, the reading load and what is read aloud, and accommodations for every check (read aloud, large print, a scribe, an oral answer).
- A large-print student page for every day and check (scripts/lesson.py), print that reads in black and white, and tools that pass keyboard and automated access checks.
- Spoken answers count for write goals in K to 2.

**What is missing:**

1. An intensive (Tier 3) path for a student two or more grade levels behind. UNIT-PLAN field 9 rules out "a different goal for some students".
2. A way for a teacher to line a unit up with a student's IEP goals.
3. Anything for students taught to alternate achievement standards, the small group with the most significant cognitive disabilities, and any answer on whether life skills is a course, a subject or a strand.
4. A named accessibility conformance level (ROADMAP finished-course item 10).

## How schools serve these students

Most of these students learn the grade's own curriculum in the general classroom, so the grade-level course is the main thing Curio Class can offer them. A curriculum only has to fit the systems schools already run. It does not have to run those systems itself.

| Group | Size | Their goal | What a school uses |
| --- | --- | --- | --- |
| Served under IDEA (an IEP) | 7.5 million, 15% of public school students (2022-23); 67% spend 80% or more of the day in general classes | The grade's standards, with accommodations and specially designed instruction | The general curriculum plus IEP goals, services and accommodations ([NCES](https://nces.ed.gov/programs/coe/indicator/cgg/students-with-disabilities/)) |
| Section 504 plan | Not counted by NCES in the same series | The grade's standards | Accommodations only, in the general curriculum |
| Tier 3, intensive intervention | About 5 to 10% of all students, with or without disabilities | The grade's standards, after closing a large gap | 1 to 3 students at a time, more time, and instruction adjusted from progress data ([IRIS Center, Vanderbilt](https://iris.peabody.vanderbilt.edu/module/dbi1/cresource/q1/p01/)) |
| Most significant cognitive disabilities | Capped at about 1% of students tested statewide in each subject | Alternate academic achievement standards, linked to the grade's content but reduced in depth and breadth | An alternate assessment and a functional or life skills program ([Washington OSPI on the 1% threshold](https://ospi.k12.wa.us/index.php/student-success/testing/state-testing/assessment-students-cognitive-disabilities-wa-aim/1-alternate-assessment-threshold)) |

Two outside rules bear on the site:

- **The ADA Title II web rule** requires public schools' web content and the content they use to meet WCAG 2.1 Level AA, by April 26, 2027 for large districts and April 26, 2028 for small ones ([EDUCAUSE](https://er.educause.edu/articles/2026/6/doj-and-hhs-extend-web-accessibility-deadlines-to-2027-2028)). A district can't adopt pages that fall short of that.
- **Universal Design for Learning** (CAST, UDL Guidelines 3.0, 2024) is the design frame districts and adoption reviews name most often for planning access in from the start ([CAST](https://udlguidelines.cast.org/)). Curio Class's field 9 already works this way, but it doesn't use the name.

"Life skills" in schools usually means one of two things. It is either a self-contained program for students on alternate standards (functional reading and math, daily living, community and work skills, self-advocacy), or general courses that every student takes, such as personal finance, health, and career and technical education. Curio Class already has the second kind: health, Economics with personal finance folded in, CTE and SEL. It has nothing of the first kind.

## Options

The options build on each other, from cheapest to largest. Each one keeps every option before it.

| Option | What it adds | Who it reaches | Cost | Fits section runs now? |
| --- | --- | --- | --- | --- |
| A. Name and tighten in-grade access | WCAG 2.1 AA named as the conformance level for pages and print. A UDL line in field 9 (more than one way in, more than one way to show it). An IEP fit line per unit: its goals written as measurable targets a case manager can copy | IEP and 504 students in general classes (most of the 15%) | Small. Rule and template edits, plus one generated line per unit | Yes, from the first grade of each run |
| B. A bridge and a progress probe | Per unit, a generated bridge listing the earlier grades' sections that teach each readiness row, so a teacher can run them as intensive work. A second, parallel form of each readiness check, so it can be given again to track progress | Tier 3 students and students far below grade (about 5 to 10%) | Medium. The bridge comes from the progressions and readiness rows already on file. The parallel forms are new items in items.csv | Yes. The bridge fills in as lower grades get sections |
| C. An alternate-standards strand | Versions of core units for students taught to alternate achievement standards: the same topic, reduced depth and breadth, with symbol-supported and hands-on pages | Students with the most significant cognitive disabilities (about 1%) | Large. A new layer per course. Its standards source needs choosing and a licence check. Its reads need a disability-focused reader | No. It needs its own frame and kit |
| D. Life skills as its own subject | A functional K-12 subject, through the transition years to age 21: daily living, community, work and self-advocacy | The same 1%, plus transition-age students | Largest. A new subject from COURSE-RUN stage 1 | No |

A and B keep UNIT-PLAN's rule that there is no different goal for some students. The bridge uses earlier grades' material toward the same goal; it doesn't set a lower goal. C and D are exactly the different-goal path that rule leaves out, so either one needs its own frame.

## Direction agreed (Lemay, 2026-12-08)

Do option A now, add a skill-id rule now, and park Tier 3 as a skill-keyed intervention overlay with option B folded into it. The overlay will hold short, explicit small-group sequences for each skill, probes with parallel forms, and decision rules. It never edits core lessons. C and D stay parked.

**Now:**

1. **Option A.** WCAG 2.1 AA is named as the conformance level. The UDL line goes once into APPROACH.md and each course's DEFAULTS.md. The IEP fit line is generated onto teacher pages from the Goal map and exits, so it is never stored in the green unit plans.
2. **The skill-id rule.** Every item and every readiness row carries its progression skill id (data/progressions/\*.csv `skill_id`), enforced by the section kits and the gate. The ids live in a new `skill` column of items.csv. The day upstream mark (day\_version.upstream) leaves that column out, and the key-read task hash never read it, so filling it reopens nothing.

**Parked:** the Tier 3 overlay (B folded in), keyed on those skill ids, with a trigger: when the first core grade's days are all green.

## What the now-part reaches (measured 2026-12-08)

| Thing | Count | Already has a skill id | Mechanical fill | Needs judgment |
| --- | --- | --- | --- | --- |
| Items in items.csv, 28 core courses (retired math-4 left out) | 16,863 | 0 (no column yet) | 14,709 (87%): 6,209 from a day with one skill, 8,500 where the item's code matches exactly one of the day's skills | 2,154: 1,488 where no day skill matches the code, 337 where several match, 242 on days with no skill, 87 readiness items |
| Readiness rows in unit plan field 4, 388 core unit plans | 2,074 | 1,303 | 140 by code | 631 |
| Section plans (core) | 705 | Covered through their days' `skills` in days.csv | Nothing to add | None |

**Reopened green work: none,** if the ids go in the items.csv column, the readiness rows get ids through their items as section runs make them, and unit plan text is left alone until each unit's next edit. Writing ids into the 388 green unit plans now would reopen each one for a delta read (about 30K tokens each, about 11M in all), so that is not recommended.

**Cost today, estimated:**

| Part | Tokens |
| --- | --- |
| Fill script, `skill` column, gate check, upstream-hash exclusion, kit rule | 0.2M to 0.25M |
| Judgment rows (about 2,240) by agents, in batches of about 200, plus a spot-check read | 0.9M to 1.1M |
| Option A: WCAG level and a11y config, UDL line, IEP fit line generator in lesson.py | 0.25M to 0.35M |
| **Total** | **about 1.4M to 1.7M** |

## Done: the cheaper path (2026-12-08, PR 702)

- **Skill ids on all 16,863 items.** 16,310 were settled by rule. The rules are sibling items, any skill the course uses that carries the item's code, a test day drawing on its unit's skills, and a readiness item with one candidate. A Sonnet pick run, constrained to each item's candidates, settled 525 more. Opus reviewed every unsure pick and a tenth of the sure ones, and changed 1 of 29 spot checks. 28 items are marked `-` because no skill fits them. They are mostly generic evidence or feedback drills in SS grades 4 and 5, left for those sections' next reads.
- **Nothing reopened.** I ran the changed-day list, `stamp.py status` and `keyread.py status` before and after this change, and each gave identical output.
- **Option A.** Each teacher page has a generated IEP fit line that lists the day's evidence by skill. WCAG 2.1 AA is named in ROADMAP item 10 and APPROACH rule 9. The UDL line was already in APPROACH rule 9, so I didn't copy it into 59 DEFAULTS files.
- **Actual cost:** about 0.9M tokens of subagents (about 0.56M Sonnet picks and 0.33M Opus review), plus this thread's build work. The estimate above was 1.4M to 1.7M.

## Open questions

- [ ] Go ahead with the now-part as costed (about 1.4M to 1.7M tokens, nothing reopened)?
- [ ] The overlay's trigger: when the first core grade's days are all green?

## Sources

- [NCES, Students With Disabilities (Condition of Education)](https://nces.ed.gov/programs/coe/indicator/cgg/students-with-disabilities/)
- [IRIS Center, Vanderbilt: Overview of Intensive Intervention](https://iris.peabody.vanderbilt.edu/module/dbi1/cresource/q1/p01/)
- [Washington OSPI: 1% Alternate Assessment Threshold](https://ospi.k12.wa.us/index.php/student-success/testing/state-testing/assessment-students-cognitive-disabilities-wa-aim/1-alternate-assessment-threshold)
- [EDUCAUSE: DOJ and HHS Extend Web Accessibility Deadlines to 2027-2028](https://er.educause.edu/articles/2026/6/doj-and-hhs-extend-web-accessibility-deadlines-to-2027-2028)
- [CAST: UDL Guidelines](https://udlguidelines.cast.org/)
- Repository: docs/courses/UNIT-PLAN.md fields 4, 5 and 9; data/plans/later.csv L54
