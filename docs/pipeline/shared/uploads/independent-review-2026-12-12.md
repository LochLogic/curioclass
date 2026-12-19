# Curio Class | Independent review of the premise, curriculum and implementation

**12 December 2026 · Public snapshot `2df4784` · Decision memo and technical review**

[Vision](https://github.com/LochLogic/curioclass/blob/main/docs/VISION.md) · [Pinned repository](https://github.com/LochLogic/curioclass/tree/2df4784efc5afb3054b9dc375c20a68522cc0a4a) · [Live site](https://curioclass.org/) · [Companion data](Curio-Class-evidence.json)

Reviewed as a work in progress. I judged what is live against what a visitor is promised, drafts against the cost of correcting them later, and the strategy against what would have to be true for it to succeed. No points deducted for an unfinished roadmap.

## Verdict

**Keep building Curio Class. Change the order of proof before you write another large batch of lessons.**

I would recommend selected tools tomorrow and a short pilot once the materials and assessment issues below are fixed. I would decline to recommend a whole course today. More importantly, I would decline even if every remaining day were written to the present specification and every current automated check turned green. The specification leaves too much of the decisive evidence outside the process.

The strongest idea is that **what students do today should shape what the teacher does tomorrow**. A teacher can open a convincing instrument without accounts, shift to paper, notice a specific misunderstanding and find a response already prepared. There is real craft in several links in that chain. The weakness is the handoff between them. The public tool catalog, curriculum system and classroom record each work under a different definition of success.

The sharpest example is kindergarten science. The first unit asks children to make a real comparison, runs a new assessment case, distinguishes help from independence and provides a next-day repair. I like that design. Then it asks one adult to observe five children conducting trials in parallel, offers two indistinguishable groups of scoring columns, and gives the next group seven minutes with no explicit changeover. Two later units lose entire groups of columns when printed. The project can account for the evidence more precisely than an adult can plausibly collect it. That is a design problem at the center of the curriculum.

**My most consequential criticism** is that the project has made the cost of producing drafts much easier to see than the cost of using them. It is optimizing the former first. Every repeatable burden in a daily template will compound across roughly eighteen thousand remaining course meetings. A real teacher encountering a problem on day eight now is worth considerably more than another thousand conforming drafts.

### Six findings that changed my judgment

| Evidence | Why it matters |
|---|---|
| [2,059 day files for 20,119 planned meetings](#2-scale-economics-and-the-order-of-work) | There is still time to change the daily template before most of the cost is incurred. |
| [Sixteen courses have every day number. Six emitted all expected teacher pages in my build.](#9-engineering-and-organization) | File presence, successful rendering and readiness must be separate release decisions. |
| [A kindergarten assessment grid has 114 columns after the student name](#4-kindergarten-science-under-load) | Part of the grid disappears in print. Even a complete grid would be difficult to use in motion. |
| [A third-grade source task rewards an inference the record cannot support](#5-literacy-mathematics-history-and-electives) | Checking that a source exists cannot establish that an answer follows from it. |
| [All 83 local tool builds opened offline. All three sampled public downloads attempted a remote script.](#8-trust-downloads-and-accessibility) | The core architecture works. The final delivery path needs its own test. |
| [None of three promoted searches found a ready interactive tool](#7-the-public-experience) | A teacher can leave without encountering the strongest work. |

For a work list, jump to the [prioritized issues](#prioritized-issue-register). For the most important experiment, start with [day 8 in kindergarten science](#day-8-is-the-highest-value-rehearsal-in-the-repository).

### Decision table

| Decision | My call | What would change it |
|---|---|---|
| Free, open, account-free, local-first | Protect it. This is a strong design constraint and a credible public good. | Evidence of a specific learning need the architecture cannot serve would justify an optional extension, never a mandatory account for basic use. |
| A catalog useful alongside another curriculum | Treat as the primary route into the product. | A tested course that teachers pull colleagues into using could justify reversing the priority. |
| Own a coherent full course | Yes, prove one. The year plan is valuable even for users who borrow one lesson. | If teachers repeatedly retain the instruments and replace the plans, own the instruments and sequences, and partner for more of the underlying course. |
| Produce every subject and grade in parallel | Suspend broad day production while the first representative units are tested. Preserve the planning work. | Two materially different units that teachers can run without author help, plus measured revision cost, would justify reopening lanes. |
| Use AI for writing and review | Keep automation for drafts, reference checking, consistency and adversarial reads. Change who can establish validity. | Calibrated, independently audited performance could support less sampling on low-risk repetitive work. It cannot establish classroom feasibility. |
| State adoption as the quality target | Keep the demanding questions. Stop treating one composite bar as evidence of portability. | A worked jurisdiction-specific audit of a released course, including local exceptions and actual materials. |
| Public promotion | Recruit narrowly now. Hold a broad launch until the public claims and release evidence agree. | A ready search experience, verified downloads, tested units and a correction channel with named responsibility. |

### Read by decision

- [1. Is the premise sound?](#1-is-the-premise-sound)
- [2. Scale, economics and the order of work](#2-scale-economics-and-the-order-of-work)
- [3. Curriculum architecture and alignment](#3-curriculum-architecture-and-alignment)
- [4. Kindergarten science under load](#4-kindergarten-science-under-load)
- [5. Literacy, mathematics, history and electives](#5-literacy-mathematics-history-and-electives)
- [6. Assessment, differentiation and evidence](#6-assessment-differentiation-and-evidence)
- [7. The public experience](#7-the-public-experience)
- [8. Trust, downloads and accessibility](#8-trust-downloads-and-accessibility)
- [9. Engineering and organization](#9-engineering-and-organization)
- [10. Operating model and priorities](#10-operating-model-and-priorities)
- [11. Method, evidence and limits](#11-method-evidence-and-limits)

## 1. Is the premise sound?

### Four propositions deserve four different answers

**A teacher needs an excellent activity with very little friction. Strong.** The problem has an identifiable moment, a buyer of time and an immediate test. It is 9 p.m. The district materials explain equivalence poorly. The teacher needs something that will work at 8 a.m., on equipment they do not control, with no class roster to upload. The value of a downloadable tool with a printable alternative, instructions and a short check is easy to demonstrate in a minute. The [RAND study of teachers’ use and modification of materials](https://www.rand.org/content/dam/rand/pubs/research_reports/RRA100/RRA134-2/RAND_RRA134-2.pdf#page=13) describes supplementation for explanation, gaps and engagement, and adaptations for learners and time. That supports the use case. It does not demonstrate demand for this particular product.

**Those activities become more valuable when they form a coherent sequence. Strong but conditional.** A number line with stable representations, a sequence of progressively harder problems and a teacher explanation of likely errors can save planning time every year. The sequence also makes a borrowed lesson safer to use because the assumptions are visible. The benefit disappears if the teacher has to adopt the surrounding course to decode lesson IDs, locate earlier artifacts or know why a response matters. Every sequence should have an entry point for a teacher arriving halfway through.

**A free course can displace much of what a school purchases. Plausible in some settings, overstated as a general theory.** Price removes an obstacle. A complete school decision also involves whether the materials fit the schedule, whether colleagues can use them the same way, what happens to a struggling reader, whether a new teacher can start in October, who answers a question and how a wrong key is corrected after printing. An individual teacher can choose a 15-minute tool even when nobody in the building can choose a new curriculum. There are two decisions here, made by different people on different calendars.

**One small, heavily automated operation can produce and maintain the full American K–12 experience at that bar. Currently the weakest proposition.** The repo demonstrates large-scale planning and substantial authorship. It has not demonstrated revision after real use, local adaptation at scale, independent subject judgment, or the capacity to service old editions while building new ones. The more consequential the topic and the younger the child, the less comfortable I am treating the output of several similar review processes as independent assurance.

### Where it is actually distinctive

Free materials exist. [Open Up Resources](https://access.openupresources.org/curricula) offers full web curricula and separately offers print and professional learning. [PhET](https://phet.colorado.edu/en/offline-access) distributes individual simulations for offline use. [OpenSciEd](https://openscied.org/curriculum/) pairs open science materials with field testing and adoption support. These are reference points for different parts of the promise. I am not claiming equivalent coverage, licenses or outcomes.

Curio Class has a more interesting opportunity than beating any of them on catalog size. Make the **smallest complete teaching experience** unusually good. A single link should answer these questions in order.

1. What will the student actually do or make?
2. What must they already understand, and what do I need in the room?
3. What should I ask before revealing the answer?
4. What can I collect in two minutes that tells me something useful?
5. What should I do tomorrow if the most likely wrong answer appears?
6. Can I take all of this away today, including the key and a version number?

The existing product owns many of these ingredients. The value is their combination at the point of use. Another generic worksheet, an impressive progress count or a second visual treatment of a topic generally has lower marginal value than completing one of these paths.

### The strongest counterargument to my recommendation

Writing all the progressions first is defensible. Early decisions about what a sixth grader knows constrain five other grades. Late discovery of a repeated prerequisite can waste years of authored work. A small builder also has a genuine reason to use model capacity while it is available. Pausing every kind of production would discard an advantage.

Keep planning across grades while delaying mass production of detailed daily procedures. Keep cross-grade planning, ID maintenance, shared representations and cheap experiments moving. Hold the parts most sensitive to classroom feedback, including adult observation routines, support language, pacing templates and detailed print packs. A broken progression is expensive. So is a perfectly propagated misconception about how much an adult can hear in one minute.

### Who should come first

| Audience | First useful outcome | Main reason they might leave |
|---|---|---|
| Teacher already using required materials | Find a better explanation and leave with a complete short activity | Results include concepts they cannot launch, or the plan assumes yesterday’s artifacts |
| Teacher running the Curio course | Prepare the week, miss a day, recover and know who needs help | A growing pile of materials, observations and manual record keeping |
| Student working alone | Make a meaningful change, understand its effect, keep the work | Too many unexplained controls or a teacher-led action without a solo path |
| Parent teaching one child | See the sequence, find a starting point and recognize a good answer | The home path still assumes someone sent cards, made groups or kept a class record |
| School leader | Verify exactly what is released, reviewed, field-tested and maintainable | Broad claims, unclear review provenance and no way to distinguish editions |

The [foundation](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/FOUNDATION.md#L31-L55) names the teacher first, the parent second and an independent child as a real user. I would keep that order. Require a usable home adaptation for the evidence-bearing task. Make a full second delivery system conditional on demand. A one-child lesson is not proven by deleting partner talk.

### What I would be willing to promise publicly

> Choose a classroom activity, see what students will do, and take the materials with you. The tools are free and require no student account. We are building complete courses in public. Each released unit says what has been checked and what teachers have tried.

Use that last sentence only once that evidence exists. Avoid leading with publisher replacement or universal standards coverage. A practical promise can be bigger than it sounds when it holds every time.

## 2. Scale, economics and the order of work

### A census of the current repository

I joined [course frames](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/frames.csv) to each course’s `days.csv` and the actual `dNNN.md` files. The result independently matches the [Front Office](https://curioclass.org/front-office/) day count. A meeting in a multi-year band counts as one planned day. Counts of meetings are not equivalent to hours, independent lessons of equal difficulty, or percent complete.

| Area | Framed courses | Planned meetings | Matching day files | Courses with all day numbers | Item rows |
|---|---:|---:|---:|---:|---:|
| Math | 15 | 2,400 | 165 | 1 | 3,630 |
| ELA | 13 | 2,080 | 683 | 4 | 5,904 |
| Science | 14 | 1,848 | 574 | 6 | 3,072 |
| Social studies | 16 | 2,176 | 637 | 5 | 4,473 |
| Other framed subjects | 59 | 11,615 | 0 | 0 | 0 |
| **Total** | **117** | **20,119** | **2,059** | **16** | **17,079** |

- The four large subjects account for 8,504 planned meetings, with 2,059 represented on disk, about 24.2%. The broader target has 10.2% represented. **There is no defensible percent-complete figure for the whole product.**
- Twenty-three frame IDs have at least one matching day. An additional 48 day files in the older `math-4` home bring the raw source count to 2,107. The [handoff](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/HANDOFF.md) identifies the old pilot separately. File presence includes probes and material whose current standing needs interpretation.
- The published course route is deliberately closed in [course_pages.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/course_pages.py#L43-L44). A draft reader in the Front Office is available. Calling either of those facts “no curriculum” would misdescribe the work.
- The remaining 18,060 meetings are disproportionately unlike the earliest ones. A high school lab, ensemble project, ELD unit and local history inquiry require different assets and different judgment. Reuse may lower some costs. Subject specificity can raise others.

### The cost of keeping the promise

The [roadmap](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/ROADMAP.md#L18-L40) estimates a day at 0.10–0.15% of a weekly model pool under the measured workflow. Applied mechanically to 18,060 missing day files, that is **18.06–27.09 full weekly pool equivalents for day generation alone**. This is a sensitivity calculation. It says nothing reliable about elapsed time, staffing or future prices. It excludes art, source verification, key reads, rework, printing, training, release and support. The [handoff](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/HANDOFF.md#L45-L68) already recognizes the cost issue.

The more useful planning calculation is what small downstream burdens cost.

| Assumption, for sensitivity only | Consequence |
|---|---:|
| Five extra minutes of author rework per remaining meeting | 1,505 hours |
| Ten minutes of independent human inspection for every planned meeting | About 3,353 hours |
| Five avoidable teacher minutes on each day of one 160-day course | 13 hours 20 minutes per teacher per year |
| A 2% annual revision rate across the eventual inventory | About 402 meetings reopened each year, before shared dependencies |
| One unnecessary single-sided page per child per day for a class of 30 over 160 days | 4,800 additional printed sides |

The lesson is to spend scarce review time **where many downstream decisions inherit it**. A real classroom trial of the five-child observation routine has value across multiple subjects. A specialist's review of a decoding progression has leverage over hundreds of texts. A generic readability pass on every paragraph cannot substitute for either.

### The denominator problem

The [current roadmap](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/ROADMAP.md#L135-L169) sensibly parks several shelves, prioritizes the core subjects and makes day demand the basis for building tools. It also ties marketing to all curriculum being written and tools being more than 75% complete. The latter condition has no stable denominator once the topic catalog is a parts bin.

The live search index contains **800 tool entries, 83 ready**. The [stage ledger](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/tool-stages.csv) has **92 live** entries. The nine live Recess entries in search explain the numerical difference. The [instrument list](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/instruments.csv) has **129 entries**, including 50 paper entries and one with state `built`, a partly fitting collision model. That does not imply the other 128 need programming. These counts answer different questions.

Replace the 75% threshold with a named release cohort. For example, for the first released science unit, count the required teaching actions that have a working route in the room, the number of missing critical materials, complete offline packs and verified correction paths. For the public library, measure whether teachers can find and use a ready resource. A tool can satisfy ten different days. A working physical demonstration can satisfy a day with zero software.

**Do not wait for national breadth to begin recruiting teachers.** Targeted recruitment and a broad launch are different decisions. Delaying both until the denominator is nearly exhausted creates the maximum possible cost of changing a bad assumption.


## 3. Curriculum architecture and alignment

### What I would defend in a skeptical curriculum meeting

The curricular work is more interesting than the number of tools. [The foundation](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/FOUNDATION.md), [teaching approach](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/APPROACH.md), [progressions](https://github.com/LochLogic/curioclass/tree/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/progressions), [calendar](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/courses/CALENDAR.md), frames, unit and section plans, day files and assessment tables form a legible chain. There is a theory of what knowledge is inherited, what a unit changes and what happens when a child misses. Many attractive resource libraries leave those questions to the teacher.

Four design choices deserve protection.

- **Representations persist.** The [math progression](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/progressions/math.csv) distinguishes saying the count sequence from pairing a word with each object. The [science progression](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/progressions/science.csv) carries a cause-and-effect model from observable pushes into later work. These distinctions make intervention more intelligent than replaying the same activity.
- **Standards are decomposed into observable acts.** It is possible to ask whether a lesson requires planning, doing or merely naming. The risk is treating decomposition as sufficient evidence of a coherent performance.
- **The response is scheduled.** A real end-to-end structure exists for returning work. For example, [science handbacks](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/science-kindergarten/handbacks.csv#L2-L10) name both the original item and tomorrow's activity. A score leads to a concrete teaching move.
- **The authors acknowledge uncertainty.** The [approach’s evidence limits](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/APPROACH.md#L185-L200) identify gaps around screen manipulatives, feedback, games and the home setting. The [public research paper](https://curioclass.org/front-office/research/) distinguishes design justification from measured effects. That intellectual honesty should be visible at the individual resource too.

### Where the framework gives false confidence

**1. An alignment code tells you where to look.** A row pointing to a standard can establish where an idea appears. It cannot show that the student did the thinking at the required level, that the source supports the answer, that the observation was independent, or that a week later the child can do it in a different setting. The [goal-test ledger](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/goal-tests.csv) is unusually candid about this. Its December 11 test 13 reports zero missing owned codes under a rule that accepts an end item citing the code, a lettered part or its parent, restricted to 134 units with end items. Valuable join check. Far too weak for the declaration “every owned code assessed” without its qualifier.

I would ask each unit owner to defend one short evidence table. Start with the strongest claim the course wants to make, then name the **weakest acceptable performance** that would support it and a plausible false positive.

| Claim | Tempting false positive | Stronger evidence |
|---|---|---|
| Child understands a fair comparison | Points to a hand touching a ball | Chooses what changes, keeps another condition fixed and describes the observed difference |
| Child can seek clarification | Selects the spoken sentence that sounds like a question | Asks a useful question in a new unclear situation and responds to the reply |
| Student can model a geometric sequence | Computes one correct term after a rule is given | Constructs a rule from a situation, explains the initial index and connects recursive and explicit forms where required |
| Student uses historical evidence | Picks the answer implied by a binary worksheet | States what the record supports, where it is silent and what additional evidence would resolve the question |

**2. The framework can make every learning aim look equally important.** A raw count of semicolon-delimited entries in `codes` gives kindergarten ELA a median of 14 per meeting and a maximum of 28. Kindergarten math has a median of two and science one. These entries include different kinds of alignment. They are not 14 independent lesson objectives. A teacher still needs one answer to “what would make me change tomorrow?” Put one or two assessed targets in the teaching view, secondary practice on a second line and reference coverage behind the standards view. Do not throw away the rich mapping.

**3. The dependence on plans can suppress correction from below.** A model told to align to an approved upper layer can generate an elegant rationale for a difficult schedule. A team waiting for a new read may also postpone a real correction because it invalidates many dependent records. [FINAL-READS](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/pipeline/FINAL-READS.md#L5-L26) already distinguishes feedback upward and downward. Give upward evidence operational force. If a classroom run cannot produce the observations on which a unit depends, reopen that unit’s assessment design and quarantine other uses of that routine. Allow a high-quality day to challenge a green plan.

**4. The adoption bar combines several kinds of judgment.** [ADOPTION-BAR](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/ADOPTION-BAR.md) is a sensible collection of demands. The [science approach](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/APPROACH-SCIENCE.md#L13-L21) distinguishes NGSS expectations, Massachusetts comparisons and Curio-specific elective outcomes. Preserve those distinctions on the public map. A district should be able to select an adopted framework, see the exact version, identify what is taught directly, see equivalences that require local judgment and export a list of gaps. One worked state crosswalk, already in the roadmap, should include at least one deliberate non-match. A system capable only of returning positive alignments cannot honestly demonstrate transfer between jurisdictions.

### Sequence across a real school week

I ran [school_year.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/school_year.py#L1-L32) on the snapshot. Its distinction between a helpful connection and a hard prerequisite is correct. It reported **286 late cross-subject connections and 148 overlaps**. Each flag calls attention to a possible timing issue. The count alone cannot establish how many dependencies are broken. The report-only choice is prudent. What is missing is a small test of whether a nominally optional connection has quietly become a required student action.

For example, Algebra I’s center/spread connection in weeks 1–4 points to a biology skill introduced in week 13. That is fine if the data task explains the biological context and measures the mathematics. It becomes an unfair inference if an incorrect explanation is graded as a mathematics error when it depends on untaught biology. Grade 4 social studies research in weeks 4–8 has analogous links to ELA speaking and research in weeks 7 and 8. Review what the first assignment actually asks students to do.

A useful rule for every cross-subject reference is to **remove the other course from the school**. If success is still possible with the materials provided, label the link enrichment. If the lesson supplies the needed skill in two minutes, print the bridge. If neither is true, name the prerequisite and provide a short alternative. This also protects a teacher borrowing a single unit.

The same script estimates 312 instructional minutes per day in grade 3’s busiest week plus 30 for English learners. Grade 9 reaches 355 plus 45. Grade 8 reaches 322 plus 45. These are modeled daily averages for busy weeks, with lunch, passing and recess excluded. Adding the extra block yields 342, 400 and 367 minutes respectively **if** it is additive. Real schedules may substitute it for something else. The report should say what gets displaced. Otherwise the extra access a learner is promised can only be obtained by missing another subject.

The 160-day clock is a reasonable reference. A fixed five-day week can hide disruption costs. Test a three-day week, a missing specialist, a student entering after four weeks and a school teaching science twice weekly in longer blocks. Label which activities can combine, which evidence must survive, which materials have to be saved and how to restart. A usable compression plan preserves the learning decision when time gets short.

## 4. Kindergarten science under load

I chose this course because the [handoff](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/HANDOFF.md#L68-L75) names it as the first go-live candidate. It has 64 meetings, six units, 357 item rows, a usable local build for all 64 teacher pages and a much stronger internal review history than most drafts. It is the right place to test the quality bar. Its 369 art manifest entries still say `to make`, and all 64 day headers include `not ready`. Those are acknowledged production states. The findings below would survive completion of the art.

### Follow one standard all the way through

[NGSS K-PS2-1](https://www.nextgenscience.org/sites/default/files/evidence_statement/black_white/Kindergarten%20Evidence%20Statements%20June%202015%20asterisks.pdf#page=1) asks children to plan and conduct a comparison of effects on motion. The assessment boundary separates variations in strength and direction. The [unit plan](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/courses/science-kindergarten/s01.md#L53-L65) respects that distinction in separate trials. I found no reason to charge it with combining both variables in one comparison. My concern is the accumulation of valid tasks into one observation event.

| Link | What is there | Judgment |
|---|---|---|
| [Standard parts](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/science-kindergarten/parts.csv#L2-L7) | Plan, carry out, strength, direction, contact and use of evidence | A good audit of the intended performance. Keep the integrated investigation visible above the six pieces. |
| [Day 1](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/science-kindergarten/u01-1/d001.md) | Observe a ball, draw three stages, identify contact in a new cushion case | A sensible first distinction. A correct card choice is limited evidence of recognizing contact. It does not establish that the child can plan a test. |
| [Days 3–4](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/science-kindergarten/u01-1/d004.md) | Compare pulls, change direction, use a path and a contact point | Preserve the physical experience. Exit X4 primarily identifies the thing that touched the ball. The actual two-direction performance must carry the stronger claim. |
| [Item data](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/science-kindergarten/items.csv) | E1 through E6, including E2b, compare trials and use marked evidence | E2b accepts a result close to no difference if that is what happened. This is unusually good elementary science. |
| [Days 8–9](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/science-kindergarten/u01-2/d008.md) | New parcel case, six groups across two meetings, unaided work, feedback and repairs | Preserve the new setting. Reduce concurrent demands and separate observed acts from things the paper can show later. |
| [Response](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/science-kindergarten/u01-2/d009.md) | Repair by the largest error group, alternatives for other groups, fresh unscored cases | Good response logic. A group-level unscored point does not establish individual recovery. Schedule one later small check for unresolved cases. |

A subtle inconsistency appears in [day 1’s planning row](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/science-kindergarten/days.csv#L2). The `shows` mapping refers notices and wonders and the picture chart to X1. The item asks a child to identify a picture of the touch. A teacher can scribe a wonder, but choosing the correct card does not demonstrate asking a question or starting a chart. The chart exists in the activity. Give it an artifact reference or mark the experience unscored. Do not force every verb through an exit ID.

### Day 8 is the highest-value rehearsal in the repository

The [section plan](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/courses/science-kindergarten/u01-2.md#L53) explicitly assumes the teacher can hear the five at once. The day file assigns two minutes to setup and four seven-minute rotations. Day 9 carries the remaining two groups. This is a serious attempt to solve a hard classroom constraint. It also has **zero explicit changeover time** on day 8.

| Task within one group | Seconds | What has to happen |
|---|---:|---|
| E1 | 60 | Five children plan with cards or speech. Teacher distinguishes what changes, what stays and what to observe. |
| E2 and E2b | 105 | Two pushes, reset, marks and a comparison that has to agree with what actually happened. |
| E3 | 75 | Two pulls with a controlled start and an account of the result. |
| E4 | 75 | Two comparable sideways interventions, marked paths and control of the changing variable. |
| E5 | 45 | Reuse the bump evidence, add the no-contact case and mark both. |
| E6 and finish | 60 | Five individual reasons, pointing to the supporting mark, then put equipment away. |

That is 420 seconds. Parallel action can make this fit on the clock. It does not make five transient resets separately observable by one adult. E2 specifically requires watching the reset. E2b requires knowing whether an individual comparison matches the result. E6 also credits keeping evidence even when it conflicts with a guess. A final mat cannot reconstruct everything the teacher missed. The other children draw and wait within sight. An optional second adult helps supervision, but the primary version still needs to work with one.

The plan's ten points, the seven item IDs and the generated record's 28 end subcells are three distinct granularities. Dividing 420 seconds by five children and 28 subcells yields three seconds per potential entry **if** filled during the rotation. Some scoring is properly deferred, and the cells do not all require separate observations. This calculation is a stress indicator. It illustrates why the plan must specify exactly which evidence expires the instant the action ends.

**A smaller assessment I would put in front of teachers for trial**

1. Retain the rich range of trials while teaching. During days 3–7, use a short rotation to collect a dated observation of one controlled comparison per child. Carry evidence forward only if its conditions are clear.
2. Keep an unfamiliar parcel case. Ask each child to identify one thing to vary, one thing to hold fixed and what to observe. Stagger the critical action so the teacher can actually see it. Use the rest of the group for prediction and recording.
3. Mark three immediate decisions per child on a small group card. Did the child plan a comparison, keep the chosen condition stable, and describe what happened? Preserve one short evidence note and any help given. Interpret the marked paths after class. If a separate direction performance is required, allocate an explicit second occasion.
4. Preserve `unobserved` as a distinct state. A blank should schedule another observation. It should not become evidence that the child could not perform.
5. Make a disagreement with the expected motion an allowed response when the child's evidence supports it. E2b does this. E4's scoring language should also tell the teacher how to handle an honest missed target or a weak deflection.
6. On day 9, take one new case after repair and keep the initial result visible. If time runs out, carry forward the exact missing observation. No automatic inference from the loudest group answer.

The smaller assessment is a prototype whose coverage still needs checking. Compare its decisions with those of a second observer using the full rubric before deleting anything.

### A print defect with instructional consequences

I built the hidden course pages and printed the six actual `section-1/print/record.html` files in Chrome. These are the scoring grids a teacher would use. The [generator](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/lesson.py#L3184-L3237) creates a wide table, adds look-fors, fixes the page to landscape Letter and lets the browser lay it out.

| Unit | Columns after student name | End groups in HTML | End groups visible by label on first PDF page | Pages |
|---|---:|---:|---:|---:|
| 1 | 55 | 7 | 7, with two labeled End 2 | 3 |
| 2 | 77 | 10 | 10 | 2 |
| 3 | 80 | 11 | 11 | 2 |
| 4 | 114 | 21 | 9, with the ninth cut at the edge | 2 |
| 5 | 102 | 17 | 7, with the seventh at the edge | 2 |
| 6 | 49 | 5 | 5 | 3 |

**This is a release blocker for these sheets.** In [unit 4](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/science-kindergarten/u04-1/record.md), the grid ends partway through the ninth end group. Later scoring descriptions appear in the text, but there are no corresponding writable columns on a continuation grid. [Unit 5](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/science-kindergarten/u05-1/record.md) loses groups too. Shrinking a 114-column table until it fits creates a different accessibility problem.

[Unit 1](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/science-kindergarten/u01-1/record.md) has a second failure. Item IDs E2 and E2b share `n=2` and the same part label. The output repeats “End 2 (carry, strength)” and repeats the heading for the look-fors. Each group gets four cells despite each item's three listed steps. A second sheet of student rows continues without column headers. Unit 5 has a similar repeated 16 for D2c and D2d. This is where a perfectly good stable ID is lost at the last step.

**Repair the representation.** Give teachers one clipboard view per observation window, with student, task ID, decision, support and a short note. Split groups by lesson or occasion, repeat headers and student names, and move the detailed criteria to a separate reference. Use the unique item suffix and actual scoring decisions. A reminder to record support should not itself become a separately scored learning outcome. Require a printed test that the final expected cell is present, labeled, writable and associated with the right child.

### Print volume and the hidden workday

All 64 ordinary student pages fit one or two sides in the local test, a meaningful success. The distribution was 44 one-sided and 20 two-sided, **84 sides for one copy of each**. Printing every ordinary day sheet for 30 children would mean 2,520 impressions before family notes, cards or replacement copies. Actual use depends on which sheets the teacher prints. Large-print student versions of days 8 and 9 reached four pages each. Check whether a child can still compare and mark the same trials without reconstructing a picture across page turns.

The intermediate `lesson.py` teacher outputs occupied three pages on 62 days and four on two. Home views ranged from one to six pages and keys from two to ten. These are raw build views. [day_pages.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/day_pages.py#L1-L42) intentionally removes some internal metadata when embedding them on the site. I would not infer the exact final teaching-tab page count from the intermediate files. I would use the distribution to ask for a one-page day guide and a distinct reference appendix.

The [course frame](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/courses/science-kindergarten/frame.md#L7-L23) also includes a two-minute weather routine outside the science lesson. At 160 school days that is up to 320 minutes, equivalent to ten full half-hour meetings plus 20 minutes. The routine is pedagogically useful. It belongs in the course budget, including a late-start dataset and explicit instructions for what to do when the first month's observations are missing.

### A readiness label has to survive a change

The day files can be signed off, marked not ready and marked never taught simultaneously. That is intentional in [day_version.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/day_version.py#L9-L24). Its upstream check reports changed inputs on **57 of 64** kindergarten science days, **21 of 68** in grade 1, **2 of 76** in grade 2 and **0 of 120** in grade 3. Those 80 flags indicate differences from the saved marks. They are not 80 proven regressions. Broad schema or wording changes can affect a hash without changing the lesson. The project already has [a status check](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/index.py#L586-L594) for this.

Run a semantic diff before paying to reread everything. Classify edits to prompts, keys, supports, timings and required equipment separately from metadata. Revalidate any affected student-facing evidence. Keep a release stamp covering the exact printable output, its assessment dependency and the approved adaptation. The teacher should be able to tell whether the copy in hand still has the right answer key.

A useful example of stale debt runs the opposite way. The open kindergarten science alignment row in [defects.csv](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/defects.csv) says day 8 item 4 scores pull direction. The present unit table and E4 score sideways pushes. Reconcile the issue with the actual target before changing day 4. An outdated bug report can induce a new curriculum error.

## 5. Literacy, mathematics, history and electives

These are deliberately different tests. A good kindergarten science investigation cannot establish whether an emergent reader can decode a text, whether a historical source warrants a conclusion or whether an algebra task measures generalization. These samples are judgments of the named artifacts. They are not a prevalence estimate.

### A. Kindergarten literacy | The reader works better than the evidence labels

**Keep the distinction between hearing rich language and reading independently.** The [K scope](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/courses/english-language-arts-kindergarten/scope-and-sequence.md#L7-L40) provides two 60-minute blocks, separates topic knowledge from foundational skills, identifies spellings and mapped words and protects shared reading from being counted as independent decoding. The early cycles establish letters and oral work, introduce sh, th and ch on days 80–84, then begin the daily meaningful decodable sequence on day 85.

I followed that sequence into [day 85](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/english-language-arts-kindergarten/u03-2/d085.md) and [Ants at a Mat](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/english-language-arts-kindergarten/texts/gk-u3-cr1.md). The story is short, the adult reads the title, partners attempt the sentence before uncovering the picture, and the reread asks what happened. Words such as “Dash” and “chat” draw on the recently introduced digraphs. That is a credible bridge from sound to print to meaning. I would preserve this level of control over the child-facing material. It is more valuable than a large shelf of nominally leveled stories.

**The decision worth reopening is when children start getting feedback from printed blending.** The scope explicitly considered earlier optional work and retained the base order. Starting the daily reader sequence on day 85 puts it beyond the halfway point of the 160-day year. The first 84 days contain print, letter sounds, high-frequency words and oral blending. The question is whether a child who knows a usable set of correspondences waits too long to discover that those sounds unlock an unfamiliar printed word.

Run a small earlier trial with only taught correspondences, initially a few words and then a meaningful short line. Record substitutions, guessing, successful blending on an unfamiliar word and ability to explain the line. Compare the experience with established routines and monitor which children lose oral-language time. Do not adopt earlier text simply because it looks more advanced. Equally, fidelity to a base program cannot by itself settle which work is effective after a substantial adaptation.

**The schedule allows almost no interruption.** Day 85’s 22-minute rotation hears six children for two minutes each on syllables and five for two minutes each tracking print. That consumes all 22 minutes. It comes after partner reading of ten pages in eight minutes, with the teacher circulating. The timed plan has no allowance for changing children, marking the record, a child needing a second response mode or another pair losing its place. State which observation moves to tomorrow. Test whether the reader being taught appears soon enough in the individual evidence, since partner success can hide who actually decoded.

**An exit can be worthwhile and still be mislabeled.** On [day 1](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/english-language-arts-kindergarten/u01-1/d001.md) children hear a request and a statement, practice questions and take turns. [Item `s01-X1`](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/english-language-arts-kindergarten/items.csv#L2) uses a dot choice to identify a request and carries the `whole` part for SL.K.3. The [standard text](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/standards/ccss-ela-standards-full.txt) calls for asking and answering to obtain help, information or clarification. Recognizing a request is a precursor. The dots add a memory and response-mapping demand. The child who asks naturally and forgets which dots correspond to which utterance is an important false negative.

The later course is better than this isolated example suggests. Item A5 on day 5 asks the child to request help. The day 28 interview asks for a request in context, and later T1gv2 has both asking and answering. Keep X1 as a check of recognition, explicitly limit the interpretation, and use the later spoken or supported exchange for the fuller claim. The sibling X1b and the teaching notes appropriately avoid treating eye contact as the definition of listening. Carry that care into all oral scoring.

### B. Grade 11 ELA | Preserve ambiguity without hiding the task

[Day 2 of the grade 11 sample](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/english-language-arts-grade-11/u01-1/d002.md) asks students to separate what a narrator says from what a reader infers. It permits two defensible interpretations of Brown’s experience, requires exact language and withholds a passage from discussion for the exit. This is genuine disciplinary work. The error model distinguishes an overclaim from an unsupported impression.

The lesson also directs students to get through roughly 860 silent words in six minutes and 1,410 words read aloud in nine within a 16-minute block. That leaves about one minute at the stated pace for switching modes, orienting readers and any interruption. A student missing the earlier reading is told to read it that night. That protects the pacing chart at the expense of today's access to the inference.

Provide a short neutral context bridge immediately, a marked place to reenter the original text, and an audio or supported-reading route that preserves the ambiguity. Ask students to identify a phrase that weakens their preferred reading. Score the relationship between evidence and interpretation rather than whether they reproduce the two possibilities modeled by the teacher. The intellectual ceiling here is high enough to justify protecting discussion time.

### C. Kindergarten math | An unusually good distinction with a burdensome record

The [scope](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/courses/math-kindergarten/scope-and-sequence.md#L5-L14) sets boundaries on numerals, comparisons, operations and fluency. It maps the base lessons, uses centers, reserves time for oral counting and resists adding a digital tool just because one is available. The course goes from moving one object per word, through combinations and representations, to showing teen numbers as a ten and remaining ones. That is coherent at the sampled milestones.

On [day 1](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/math-kindergarten/u01-1/d001.md), four independently moved pieces can supply some evidence of correspondence. They do not tell the teacher which count words the child actually said. The [item record](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/math-kindergarten/items.csv) and teacher instructions explicitly separate the two. Six children are heard, others rotate over the next four days and the plan includes an absence opportunity. **This is a model worth exporting to science.** Evidence that requires hearing is gathered in smaller waves.

The same day budgets 15 minutes after class for private feedback at 30 seconds per set. The eight-minute exit uses one minute for directions, two for simultaneous work, four and a half to hear six children, and half a minute to collect. The arithmetic is exact. Classroom variance is the missing line. A routine repeated across subjects could turn a tidy plan into an exhausting day. Don't assume the 15 minutes repeats daily. Measure actual after-class time for a whole week.

[Day 134](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/math-kindergarten/u07-4/d134.md) reveals a deeper issue. The teacher returns previous work, preserves revisions and uses earlier evidence to close records. The generator reports references such as `s07-G120-1` as belonging to day 120. That is precisely why the author is referring to them. I would inspect each reference, then add a typed relationship for **reviewing retained work**, separate from presenting a new question. A generic same-day constraint can incentivize authors to retype old questions or omit references, both worse outcomes.

### D. Algebra II | The answer is correct. The test can still be weak.

The [day 2 example](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/algebra-ii/u01-1/d002.md) folds paper, builds a doubling table and separates a position from its value. The [corresponding item rows](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/algebra-ii/items.csv) move from one layer at zero folds to a design starting with 12 squares and multiplying by five. The exit's rule is 12 × 5ⁿ. Its third-index value is 1,500. Correct.

The automated `copied-exit` flag sees repeated words about 3, number, position and term. The repeated terminology is appropriate. The context, multiplier and starting value change. I would keep this near-transfer check. I would also resist treating a successful computation as evidence of all of [F-BF.A.2](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/standards/ccss-math-standards.txt), which extends to constructing and translating recursive and explicit descriptions. The [day plan](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/algebra-ii/days.csv#L2-L5) scopes this stage more narrowly, appropriately.

A later test should give an explicit description beginning at stage 1, a recursive one beginning at stage 0 and a short table. Ask which two describe the same sequence and have the student repair the third. Include a perfectly evaluated answer generated by the wrong indexing convention. The teacher learns whether to reteach exponentiation, initial conditions or translation. A numeric checker alone cannot make those distinctions.

### E. Grade 3 social studies | A source cannot establish what it never says

**High priority before children receive this lesson.** [Day 145](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/social-studies-grade-3/u07-1/d145.md) is admirable in several ways. It separates a census count from an estimate, protects children from pressure to disclose family history, names enslavement plainly and makes room for passing. My objection is to the structure of the inference.

- The [local record cards](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/social-studies-grade-3/u07-1/cards-day145.md) establish that Phillis Wheatley was enslaved as a child and that Apollos Rivoire emigrated at thirteen. The teacher note explicitly acknowledges that the page does not say why he came.
- The teacher then asks for one instance of force and one of choice. [Practice item `s07-P145e`](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/social-studies-grade-3/items.csv) asks for a move that was not by force and keys Rivoire. Those are different claims. Silence about force cannot establish a person's freedom to decide. A child can be sent by adults without the circumstances being comparable to enslavement.
- The [National Park Service account](https://www.nps.gov/people/paul-revere.htm) supports the emigration detail. The [Paul Revere House family history](https://www.paulreverehouse.org/ancestry/) says the family sent him. Neither establishes the child's own preference. No inference about equivalence between the two histories is warranted.

**Suggested student prompt**

> Which card tells us a person was forced to move? What words tell you that? What do we know about who decided Apollos would go? What would we need to learn before we could say he wanted to go?

With only the original cards, accept “the record doesn't tell us who decided.” With the additional family source, accept “his family sent him, and we still don't know what he wanted.” If an affirmative example of choice is needed, use a source that states it, or use the explicitly invented bakery example for that distinction. Keep the two historical cases for evaluating evidence. A child refusing to make an unsupported claim should receive the strongest mark.

The next task has a related issue. P145f asks **why** work changed. The card juxtaposes an early practice with a modern employment distribution. Its sample response adds a mill closure and clinic employment absent from those cards. A possible mechanism is a hypothesis. A documented explanation requires evidence linking the periods. Ask for a comparison and one question, or supply one local record that explains a change. Separate “I notice” from “one possible reason” in the rubric.

I also checked the current [source table](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/social-studies-grade-3/sources.csv). U7P, U7Q, U7R and U5X exist. It would be wrong to repeat an older concern that the day simply lacks source rows. The current problem is **what the task infers from them**.

The national portability problem is equally important. Outside Boston, the teacher is expected to locate suitable local records and population figures. The home swap supposes the teacher sent cards. For a teacher elsewhere or a parent working independently, that is original research, source review and lesson writing. Give everyone a complete Boston case named as such. Offer a local replacement template with minimum source criteria, one example of a bad substitution, a default if the record is silent, and scoring guidance that moves with the evidence. If a standard specifically demands the student's own community, label the Boston version practice and leave the local requirement visible.

### F. World history | A positive internal comparison

[World History I, day 44](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/world-history-i/u03-4/d044.md) asks students to use one source to answer another, distinguishes acquiring power from retaining it, identifies an outsider's account and flags missing voices. It explicitly distinguishes what is historically plausible from what a given passage actually establishes. It also keeps the discussion out of role play. This is precisely the discipline I wanted in grade 3.

Transfer the reasoning downward in child language. Three recurring prompts would help here. What does the card tell us? What do we think might have happened? What do we still need to find out? Require the answer key to respect those same limits.

### G. Music and English language development | A uniform pipeline has limits

The [K–2 music opening unit](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/courses/music-grades-k-to-2/s01.md) connects steady beat, voice, dynamics, response and group performance. The hook depends on hearing a specific contrast in Haydn, and the ending asks for a judgment grounded in sound. This is a better justification for a listening activity than inserting a game about note names.

The [first day row](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/music-grades-k-to-2/days.csv#L2) refers to recording rights as checked in the unit plan. The plan itself still asks for verification of the recording, its URL and production of an original unseen piece. The score and a particular recording are distinct dependencies. The planning records disagree about readiness. I drew no conclusion about permission to use a recording. Before expanding this pattern, require an actual usable excerpt, its source record, an offline delivery route and accessible alternatives that preserve the musical decision. Test the performance and judgment in a room. A written summary of a listening lesson cannot demonstrate that a student can hear the contrast.

The [opening ELD row](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/english-language-development-grades-k-to-2/days.csv#L2) uses classroom toys and oral description, coordinated with K ELA discussion. That is a good use of shared material. The risk is that language development becomes either a duplicate of content class or extra minutes the schedule does not contain. Identify the particular change in language production, give two examples of acceptable responses at different support levels, and specify what changes in the next classroom task. A content response in a home language may supply science evidence without supplying the same evidence of English production. Keep both legitimate purposes distinct.

## 6. Assessment, differentiation and evidence

### The dominant technology is the teacher

Of 17,079 item rows across the 117 framed homes, **16,506 (96.6%)** use `judged=teacher`, 554 use `key` and 19 are blank. There are 955 rows with a nonempty `compute` field. These categories overlap. The inventory contains examples, practice, exits, end items and other tasks. It is heavily weighted toward younger grades. It would be inaccurate to claim that every row requires separate hand grading, or that this distribution predicts the mature high school product.

Even with those limits, the design implication is hard to escape. The main operating constraint is the adult deciding what happened. A dashboard would not solve simultaneous observation. Nor will making every exercise auto-markable. The right question is how many **decisions that change instruction** one adult can make from the available evidence.

### A better unit evidence model

| Evidence state | Example | Allowed inference | Next action |
|---|---|---|---|
| Opportunity provided | Watched a demonstration | Exposure only | Invite a response |
| Recognized | Identified the hand that caused motion | Can recognize this case | Ask for a comparison |
| Performed with support | Made the comparison after the teacher narrowed choices | Can act under those supports | Fade the support on a related case |
| Performed independently | Preserved the start point and explained the result | Demonstrated on this occasion | Revisit after a delay |
| Transferred | Used the same reasoning on a new object or representation | Stronger evidence of generalization | Extend or close the targeted gap |
| Unobserved | Absent, missed the child's turn or equipment unavailable | No conclusion about ability | Schedule a replacement observation |

The existing system already contains pieces of this distinction. Keep the teacher's daily interface smaller than the evidence model. In most moments three marks and an exception note may suffice. Derive the detailed report from occasions, conditions and actions. Do not ask a teacher to fill out the audit model.

### The test that matters for formative work

Start with a wrong answer and trace it forward. Can two competent adults identify the likely error, choose the same next move and tell whether it helped? If an item maps “wrong” to several possible explanations, the plan needs a short discriminating question. In the coin example, a student who says 15¢ instead of 10¢ may have misread the price, counted a nickel twice, or confused total paid with change. Have the child show the price, then the payment, then count up. The response determines which support to offer.

Store an illustrative wrong answer as a **hypothesis about thinking**. A teacher needs permission to reject the suggested diagnosis. The [research paper's assessment section](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/RESEARCH-BASIS.md#L156-L170) is strongest when it insists that feedback changes instruction. The associated obligation is to make that change possible at the pace of a normal class.

### Where accessibility enters the inference

- If the target is scientific reasoning, a child who points to a valid comparison can supply important evidence. If the target is oral production, the same action alone cannot establish it. Name the construct and acceptable access modes together.
- The physical fallback matters. Kindergarten science explicitly says photographs cannot demonstrate the act of carrying out an investigation. Keep that honest limit. Record the missing action and supply a later opportunity. Do not let a printed alternative silently inherit the full performance claim.
- A sentence frame is useful when it opens a path into reasoning. It can also supply the causal relationship being assessed. Print the supported version and a later faded version. Tell the teacher which inference each supports.
- Large type is only one adaptation. A four-page response mat can change a spatial comparison. Audio that speaks the answer during independent decoding changes the task. Test the adapted experience with the scoring rule.
- For home use, the same adult may teach, prompt and judge. Include examples of a neutral repeat, a hint that changes the evidence and a response that legitimately uses an accommodation. A parent should know when to write “needed help” without feeling the lesson failed.

### What evidence would earn a stronger public claim

For one released unit, publish an anonymous implementation note with the exact edition, number and type of rooms, activities attempted, time actually used, missing observations, teacher preparation, examples of misinterpretation, corrections and unresolved limitations. Treat this as feasibility evidence. A small volunteer trial does not justify comparative achievement language. If achievement eventually becomes the question, specify outcomes, comparisons, selection and attrition before collecting results and engage someone qualified to evaluate them independently.

Keep student records in the room. A teacher can report aggregate counts, approximate time and where a task broke without transferring named work. The public product can have no student analytics and still learn from teachers.

## 7. The public experience

### The live site has a point of view

The [home page](https://curioclass.org/) feels made by a person. The warm paper palette, serif headline, cabinet illustration, dedication and quick grade routes give it an identity appropriate for educators without treating every visitor like a six-year-old. The visual hierarchy in the desktop view is stronger than most large classroom catalogs. I would preserve the identity and remove some of the work needed to find an immediately useful thing.

At 1366 × 768 a first visitor sees a prominent request for feedback and a large illustration before seeing the ready collection. The illustration communicates breadth but spends valuable space on categories. Give that space one real, rotating example with an explicit action and a stable fallback. Keep feedback available, and ask for it when the teacher has actually tried something. Replace “new tools arrive every week” with a dated release log if the production strategy now favors selective demand.

The language of rooms and shelves helps initial orientation. It becomes work when a teacher has to know whether the thing they want is a tool, a topic, a collection, a worksheet, the Reading Room or the Front Office. Use the same names, but put teacher jobs above internal categories. **Project now, print for tomorrow, plan a lesson, explore a course** would be a good first experiment. Each route should preserve grade, subject and time as users move between shelves.

### Search is currently the product’s most avoidable failure

I downloaded the [public index](https://curioclass.org/search-index.json), reproduced the literal matching logic and used Chrome to check the examples and failure modes. The 4,995 entries include 83 ready tool links and 717 proposals under `/tools/`. Other entries include playable Recess pieces, readings, printables, topic pages and vocabulary. A result marked ready has value, but the [homepage](https://curioclass.org/) explicitly invites a tool search.

| Query | Matches | Ready across all types | Tool proposals plus ready tools | Ready interactive tools |
|---|---:|---:|---:|---:|
| [fractions](https://curioclass.org/search/?q=fractions) | 36 | 15 | 11 | 0 |
| [revolution](https://curioclass.org/search/?q=revolution) | 25 | 13 | 6 | 0 |
| [MS-PS1-4](https://curioclass.org/search/?q=MS-PS1-4) | 4 | 2 | 1 | 0 |
| [grade 4 fractions](https://curioclass.org/search/?q=grade%204%20fractions) | 20 | 8 | 7 | 0 |
| [2.MD.C.8](https://curioclass.org/search/?q=2.MD.C.8) | 4 | 4 | 1 | 1 |
| [grade 2 money](https://curioclass.org/search/?q=grade%202%20money) | 24 | 14 | 7 | 1 |
| [beat lab](https://curioclass.org/search/?q=beat%20lab) | 2 | 1 | 2 | 1 |
| [grade 1](https://curioclass.org/search/?q=grade%201) | 3,048 | 2,000 | 570 | 48 |

**All three suggested searches currently miss the thing the label promises.** The first fractions result was a picture book about lime juice. The first page contains useful vocabulary, family games and printables. The attractive [Fraction Trail](https://curioclass.org/tools/fraction-trail/) and [Particle Party](https://curioclass.org/tools/particle-party/) descriptions lead to pages explicitly marked unbuilt. The destination is honest. A teacher pays the cost of opening it to learn that.

The mechanism is visible in [search.html](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/site/templates/search.html#L18-L42) and the [index builder](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/build_site.py#L1007-L1048).

1. The query is split into terms and every term is matched as a substring of the whole combined record. For “grade 1” the first result in my test was **Hamburger Paragraph, Grade 2**. A digit in a code or description can supply the 1. The grading metadata already exists. Use it.
2. The code widens a missing dotted standard silently. Entering `3.NF.A.99` as a deliberately invalid suffix returned the same three results as `3.NF.A.1`. Widening can help. Show the exact match count, explicitly name the broader cluster and avoid implying leaf-level alignment.
3. The page prints the total and renders only the first 80. I got 3,048 reported and 80 links. Provide visible pagination or a “show more” control, plus facets with counts.
4. After I loaded `?q=grade%201`, subsequent edits changed results while the address still said grade 1. Copying a link after refining the query can send a colleague the wrong search. Update the URL on deliberate submission or provide a share button. Keep the choice of local-only typing explicit.
5. Ready items sort before unavailable items, a useful starting point. Relevance inside the ready set is weak. A ready exact title, a grade-and-topic match and a word buried in a book summary should not tie. Group by action and rank within the group.

**First patch.** Change the examples to verified successes, such as “grade 2 money,” “Beat Lab” and “2.MD.C.8,” while adding variety through another tested subject. Make the default show usable resources. If no interactive tool exists, say so above the print and reading alternatives. Put proposals behind “See planned resources,” with availability on every result and no implication that the old catalog is a delivery commitment.

**Acceptance test.** Maintain a small fixed query set with an expected grade, medium and primary intent. No out-of-band first result for an explicit grade. Every promoted query must launch a usable example. An absent code must show its fallback. Every counted result must be reachable. Back, copy and reopen must preserve the query. This is a better growth measure than indexed entries.

### Two tools that show why the project is worth doing

**[Corner Store](https://curioclass.org/tools/corner-store/).** The snack stand gives the payment, price and change a meaningful relationship. The till and five-minute clock create a shared situation a teacher can interrupt. Counting with the class, removing a coin, hiding values and then making change with physical coins form a convincing progression. I used an actual download offline, counted the first payment and advanced to customer two at 3:05. The introductory order animation takes time before counting is enabled. A short automation timeout would have produced a false bug report.

The [plan](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/tools/corner-store/plan.md#L26-L48) has a strong pair transfer and a useful change question. I would narrow the time claim. The live page lists 2.MD.C.7 as well as the money standard. Watching a clock advance and answering the next time is limited evidence for [telling and writing time in both formats with a.m. and p.m.](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/standards/ccss-math-standards.txt#L84). Ask for a drawn clock and a written closing time with part of day, or label the clock as reinforcement. Do not turn every incidental feature into a full assessment.

On a 390 × 844 page the embedded preview showed the header, part of the counter panel and little of the scene at the initial capture. The full-screen action was visible below. On a narrow screen, lead with a representative static frame and explicit launch, or size the frame to an actual playable layout. A partially visible game is a poor first sample even when the surrounding document has no horizontal overflow.

**[Beat Lab](https://curioclass.org/tools/beat-lab/).** This is the most convincing demonstration of the premise in my sample. A student can go from hearing the starter to changing a pattern, arranging a piece and leaving with a portable artifact. The [lesson plan](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/tools/beat-lab/plan.md#L8-L45) asks for an energy change and asks listeners to locate a choice. The [implementation](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/tools/beat-lab/src.html) uses the same synthesis path to render an offline export. From the actual downloaded file with the network off, I saved a project and exported a stereo 44.1 kHz WAV with 517,173 frames, about 11.7 seconds. I verified the file structure. I did not assess musical quality.

The design challenge is the first 90 seconds. The interface exposes considerable real complexity. Keep the complete instrument. Add one optional entry action that visibly and audibly changes the pattern, with a reliable undo. A student should then be able to compare two versions. The best assessment is a short before/after excerpt plus the student's account of what changed. Mission completion alone is a much weaker measure.

Beat Lab also demonstrates why “no accounts” still requires shared-device design. The [teacher notes](https://curioclass.org/tools/beat-lab/) say work and imported samples persist on the device. The code restores a saved project and keeps sample data locally. That is useful continuity and a classroom handoff risk. Make the previous-work state unmistakable, offer a private start and provide a visible, tested reset that explains what is cleared, including imported media. Put “export before switching devices” where a student will see it.

### Curiosities should stay different

The [vision](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/VISION.md) makes a valuable distinction between a subject a student explores for its own sake and a lesson with a destination. Yet it describes a curiosity filling an anchor topic, while the [foundation](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/FOUNDATION.md#L107-L118) excludes these experiences from standards claims. The foundation wins under the project's own precedence rule. Resolve the tension by assigning claims to the **lesson using the instrument**. The instrument can be discoverable by topic and live on a second shelf without pretending that opening it teaches the standard.

I would make the same distinction for worksheets, books and vocabulary cards. An exact standard search can return a supporting resource, but the label should tell the teacher whether it introduces, practices, assesses or merely provides context. The transfer of full topic codes to an entire shelf is cheap for the generator and expensive for trust.

### The overlooked product is the substitute packet

The [Supply Closet](https://curioclass.org/closet/) displayed 79 Sub Day packets, 762 Word Wall topics, 105 family games and 1,779 ready of 7,137 planned worksheets. The [Reading Room](https://curioclass.org/library/) advertised 753 stories, poems and plays plus additional collections. I took these counts from the shelves and did not inspect every item.

A substitute packet is an excellent quality test because the adult is unfamiliar, preparation time is short and the fallback must be real. Select one packet and have someone outside the project teach from it with no orientation. If that person cannot find the key, explain the first move and continue after disconnecting the network, the same problem is likely to surface in richer lessons. Put those packets closer to the main path. Use the complete-packet idea to finish a few course units before adding more shelves.

## 8. Trust, downloads and accessibility

### Live fix 1 | The delivered bytes contradict two promises

The [privacy page](https://curioclass.org/privacy/) denies analytics scripts and states that loading pages involves only the site's own files. [About](https://curioclass.org/about/) also rules out background telemetry. The [tool contract](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/TOOL-CONTRACT.md) requires inlined code and says the download is the actual self-contained file.

**Observed in fresh Chrome contexts**

- Loading the privacy page itself requested a script from `static.cloudflareinsights.com`. A POST went to the site's `/cdn-cgi/rum` endpoint. I saw page location, a page-load ID, timing and paint measurements and memory-related fields. I observed similar behavior on search and tool pages, including inside a tool frame.
- In the search sample, the location field held the search path without the query. I did not establish that a child's input, work, identity or search terms were sent. This finding concerns the presence of a measurement script and an external request. It is not evidence of behavioral profiling.
- I used the actual Download links for [Corner Store](https://curioclass.org/tools/corner-store/), [Beat Lab](https://curioclass.org/tools/beat-lab/) and [Nonsense Words](https://curioclass.org/tools/nonsense-words/). All three saved HTML files contained the beacon reference. All three attempted to request it from a fresh offline file context. All three started. An attempted request while offline does not mean the request reached a server.
- Locally built copies of the 83 ready tools made zero HTTP(S) requests during the startup test. The discrepancy is consistent with delivery-time injection. I did not inspect the hosting account and cannot attest to a particular switch, retention setting or server-side use.

[Cloudflare describes the beacon](https://developers.cloudflare.com/web-analytics/about/) as a performance-measurement mechanism and describes its analytics as privacy-first. Even a privacy-preserving measurement script contradicts an absolute claim of no analytics scripts. The downloaded copy matters because teachers can redistribute it long after the site has changed.

**My recommendation is to remove the injected script from the public experiences and downloadable files.** If the owner intentionally retains aggregate measurement on selected informational pages, narrow the language and carve the tools, embedded pages and downloads out explicitly. After deployment, verify the final response and actual saved file in a clean browser. A source scan alone cannot answer this question. Publish a dated replacement note for previously saved copies if their behavior changes.

**Regression test.** Compare the built file with downloaded HTML after accounting for encoding and line endings. Fail on an unexplained executable addition. Open the download on a disconnected device, then in a network-observing context that blocks unapproved requests. Exercise a real action, save and restore. Repeat on an embedded copy. Run this after host configuration changes as well as application releases.

### Live fix 2 | Make the privacy explanation precise

The [home form](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/site/templates/home.html#L130-L153) submits a page path as well as message information. The [Worker](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/worker/index.js#L57-L94) stores a timestamp, category, role, message, email and page. It uses a connecting address for rate limiting without inserting that address into the shown message row. Those distinctions matter. The public privacy explanation already acknowledges host logs and voluntary messages, which is better than a bare no-data slogan.

State the stored fields, purpose, retention practice, who can read them and how to request deletion. If the page field is always the home path, consider dropping it. The form labels reply email for adults while offering a student role. Make the student choice remove the email field and ignore the value on receipt. Keep the warning against personal details. I inspected the implementation and did not submit a form.

Remove the categorical statement that schools need no data agreement. Provide a short factual deployment sheet a school can evaluate under its own rules. This is a communication recommendation. I am not making a legal determination about any school's obligations.

### Live fix 3 | Explain who actually checked the material

The [public method page](https://curioclass.org/front-office/show-your-work/) discloses that no working classroom teacher has reviewed the curriculum and no part has yet been taught to students. Give real credit for that. The [research paper](https://curioclass.org/front-office/research/) also limits outcome claims. The important gap is elsewhere.

[front_office.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/front_office.py#L12-L43) intentionally describes the checks while suppressing the identity and type of checker, including language about AI authorship and review. The [foundation](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/FOUNDATION.md#L121-L153) explicitly substitutes fresh agents for several prior human roles, and [final-read instructions](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/pipeline/FINAL-READS.md#L1-L26) reserve green status to a particular model family. An ordinary reader encountering separate readers, experts in the repository and verified approval can easily overestimate the independent professional judgment involved.

I would change this policy before presenting the method to a district. There is no need to list every model or reproduce private job logs. There is a need to distinguish automated checks, AI-assisted review, named human review and actual teaching. Keep each claim scoped to the artifact and edition. The [course production process](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/COURSE-RUN.md) and [handoff](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/HANDOFF.md) describe overlapping production and outstanding work. The public language about closing each layer only when every check passes needs to distinguish the intended process from the state of the current draft.

Suggested concise disclosure for an untested unit, after confirming its record:

> This draft was written and reviewed with AI assistance. Automated checks verify selected references, structure and answers. A classroom teacher has not yet evaluated this edition. Its timing and scoring procedures are estimates. See the review record and known issues.

The correct response to skepticism about AI is evidence a reader can evaluate. A model name is weak evidence of quality in either direction.

### Accessibility findings

**Local test.** Built the files corresponding to all 83 entries on the live ready shelf. Opened each offline in Chrome at 1366 × 768 and scanned its initial state with axe-core 4.14.1 using the project's WCAG 2.0 and 2.1 A/AA tag set. Then resized to 390 × 844. The 45 initially flagged files were rescanned with a longer post-load wait. All 45 had the same sets of rule IDs. This does not establish a full WCAG result for any tool.

| Flag | Tools | Interpretation |
|---|---:|---|
| Color contrast | 27 | Inspect normal, selected, animated and disabled states. Some measured text is genuinely hard to read. |
| Visible label and accessible name mismatch | 15 | Inspect the actual name, including symbols, numbers, music labels and voice-control phrasing. |
| Scrollable region cannot receive focus | 3 | Verify keyboard access to the last content or control. |
| Nested interaction | 2 | Check what the accessibility tree exposes beneath an image or control. |
| Required ARIA attribute | 2 | Verify that values and state changes are announced. |
| Missing required child role | 1 | Check composite navigation and semantics. |
| Prohibited ARIA attribute | 1 | Correct the relationship between the element role and its label. |

Counts overlap. **45 of 83 had at least one automated flag** and 38 had no detected issue in this narrow state. There were no uncaught page errors or top-level horizontal document overflows at the two sampled widths. A fitting document can still clip a panel internally. A clean initial screen can still be impossible to finish from a keyboard.

Four examples warrant hands-on correction.

- [Vanishing Point Studio](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/tools/vanishing-point-studio/src.html) gives the SVG point a slider role and keyboard instructions. The scanned element lacks a current value. Because the point is two-dimensional, consider separate horizontal and vertical controls with intelligible values, alongside the direct manipulation.
- [Melody Maker](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/tools/melody-maker/src.html#L255-L285) creates a grid with direct buttons. The scan flags the missing required grid structure. Either implement the row and cell relationships and navigation together, or present the notes as grouped controls with the beat and pitch in each name.
- [Sound Elevator](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/tools/sound-elevator/src.html) produced eight contrast flags. One example measured 3.62:1 for bold 16-pixel light text on red. Start with the shared palette and inspect every floor label at projector distance.
- [Elements Inspector](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/tools/elements-inspector/elements-inspector.html) had 120 flagged nodes for one accessible-name rule. Start by inspecting the shared component behind those 120 nodes. A chemical symbol and a spoken element name need a deliberate relationship. Have someone try to operate the table by speaking the visible symbol.

The [accessibility page](https://curioclass.org/accessibility/) aims at WCAG 2.2 AA. The [roadmap](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/ROADMAP.md#L75-L95) and [CI scanner](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/a11y/scan.mjs#L1-L16) name 2.1 AA. The [workflow](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/.github/workflows/a11y.yml#L1-L28) runs strict but does not block merging, and the [page selector](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/a11y/scan.mjs#L118-L190) chooses a small set of wrappers and skips direct same-name HTML files in all-page enumeration. A wrapper may expose a frame to the scanner. It does not ensure direct coverage of the 83 downloaded experiences.

Choose one declared target. Add a fast scan of every changed standalone file and a periodic full initial-state run. Require a human or supervised keyboard completion of the main action, reset, error recovery and export in representative tools. Follow with assistive-technology users for the hardest interactions. In a music tool, a usable nonvisual workflow is a product advantage. In a spatial tool, alternative controls are part of the model.

See [the JSON evidence](Curio-Class-evidence.json) for rule IDs, counts, example selectors and first issue excerpts per file. Do not file identical tickets for every cell of a repeated control.

## 9. Engineering and organization

### Architecture worth retaining

The choice of static delivery, small site templates, structured data and standalone HTML tools is appropriate to a classroom. I would push back hard on a proposal to replace it with a conventional cloud application. The offline promise, ease of mirroring, low account burden and ability to store an old edition are structural advantages.

The supporting engineering is deeper than the front page suggests. [CHANGES.md](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/CHANGES.md) specifies durable IDs, impact lookup, dry runs and known ownership. [The bundle script](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/bundle_tool.py#L1-L70) inlines assets, data, voice clips, libraries and shared kit code. [Read stamps](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/stamp.py#L1-L23) tie approval to content. [Blind key preparation](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/keyprep.py#L1-L19) explicitly considers what a student actually sees. I would keep all four mechanisms.

The best argument for the architecture is empirical. All 83 ready-tool counterparts opened locally offline. Their median local bundle was 881,220 bytes, the largest 3,170,878 bytes, and only two exceeded the project's 2 MiB goal. The project has demonstrated that a sophisticated instrument can run without a network service. Optimize the maintenance cost of the source and the reliability of the delivery path before changing the runtime.

### The repository is three overlapping systems

| System | Current strength | Main failure mode |
|---|---|---|
| Curriculum authoring | Rich structured references plus human-readable prose | Several layers can repeat a claim and still disagree at the point of use |
| Publishing | Static rendering, hidden course paths, separate lesson views and local downloads | A successful site build can contain an incomplete draft, and delivery can alter checked files |
| Production management | Scope rules, agent lanes, stamps, detailed review history, work boards | A growing fraction of effort goes into advancing and explaining statuses that do not answer a teacher’s question |

The snapshot tracks 45,413 files. Among them are 12,070 under `docs/`, 8,900 under `docs/reviews/`, 10,259 under `courses/` and 2,473 under `data/`. The Python files under `scripts/` total about 57,965 physical lines. The large modules include [lesson.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/lesson.py) at 3,693 lines, [wordsvg.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/wordsvg.py) at 3,229 and [unit_skeleton.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/unit_skeleton.py) at 2,611. Size alone is not a defect. The problem is the number of different reasons a person must understand a given file before making a safe edit.

In particular, the lesson compiler parses front matter and prose, checks curricular assumptions, interprets timing, expands references, generates views, handles grading forms and invokes browser print checks. The printable record defect and the false-positive timing example below belong to entirely different domains but share a change surface. Split this module first, behind intact command-line behavior and a small set of tested reference outputs.

### What I ran and what passed

| Operation | Snapshot result | Proper interpretation |
|---|---|---|
| Bundle and open live shelf counterparts | 83/83 opened offline with no observed startup HTTP(S) requests or uncaught page errors | Strong startup result, incomplete interaction coverage |
| Repository tool checker | Exit 1, 11 missing same-name HTML files | None of those 11 IDs was on the ready shelf. The problem is classification of idea folders. |
| Lesson build with the Windows-only Chrome probe unavailable | Exit 1, 478 `FAIL` lines, 697 `NOTE` lines, 2,016 teacher HTML files from 2,107 source days | Includes plan, day, piece and heuristic findings. Lines are neither unique bugs nor a severity measure. |
| Site build with Closet and hidden courses | Exit 0, 83 built tools, 717 bench entries, warning about 17 topics absent from sequence data | The site can be assembled from this partial lesson build. Reading Room media were excluded locally. |
| Local site checker | Exit 0, 19,177 pages checked, zero broken internal links and zero external loads counted on upload-eligible pages | Three external load patterns in hidden US History I sheets. The local check does not see production injection. |
| K science printing and standalone axe scans | Specific failures described above | Evidence about actual rendered outputs outside the usual link and structure checks |

The 91 day files without emitted teacher pages were spread across 12 framed courses. Of the 2,016 emitted teacher pages, 48 were legacy math-4 and 1,968 matched the current frames. Six of 117 framed courses had a teacher page for every planned meeting. Kindergarten math produced 142/160, K ELA 145/160 and grade 3 social studies 149/160. All 328 K–3 science teacher pages were produced. The [companion JSON](Curio-Class-evidence.json) gives the exact day numbers. A generated page may still have other failures. Conversely a missing page can be caused by a rule misreading the author's intent.

For a concrete explanation of why these results coexist, see [lesson.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/lesson.py#L3597-L3693), [day_pages.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/day_pages.py#L128-L169) and the [deploy job](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/.github/workflows/site.yml#L218-L230). The lesson command prints failures, builds many unaffected artifacts and returns nonzero. Certain additional findings contribute to the exit count separately from the list controlling whether a day is emitted. The site tracks whether a view is built. The deploy step explicitly tolerates known lesson debt and searches the log for a traceback before continuing.

That separation is rational while courses are hidden. **It is insufficient as the release condition for a named course.** A differential gate answers whether a change adds a recognized failure. A launch gate needs to answer whether every promised artifact for this edition exists, works and remains supported. Keep the first. Implement the second before admitting a slug to [SHOWN_COURSES](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/course_pages.py#L43-L44).

### Four defects in the ways quality is measured

**1. Heuristics can penalize sound teaching.** In [grade 1 ELA day 15](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/english-language-arts-grade-1/u01-4/d015.md), the timing detector says a 15-minute read-aloud totals 21 minutes. The author allocated 4 + 4 + 7. The final seven contains a 1 + 3 + 3 breakdown. The tool appears to count nested detail again. The main allocation is valid even if the teacher needs more time in practice. The Algebra II copied-exit example and the K math retained-evidence example show the same class of problem. Make nested timing, retained work, shared technical terms and new stimulus explicit in the model. Track the proportion of alerts accepted after review. Retire or demote a heuristic whose main effect is changing prose to appease it.

**2. A green comparison can conceal an absolute production shortfall.** The [gate](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/gate.py#L29-L43) deliberately compares failing lines, and the [AGENTS rules](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/AGENTS.md#L9-L28) explain how baselines work. This is useful for a large unfinished repository. A durable failure budget should also show the affected resource, owner, severity, age and whether it blocks the next named release. The 232 open rows I counted in [defects.csv](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/defects.csv) included 118 alignment rows. Forty-four open rows belonged to legacy math-4 alone. Sort debt by current dependency and verify it against the current artifact before paying it down.

**3. The CI environment cannot run some of the checks their names imply.** [lesson.py](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/lesson.py#L51-L59) looks for a specific Windows Chrome executable. The print and [exit-slip fit](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/lesson.py#L2022-L2044) checks depend on its existence. [Site CI](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/.github/workflows/site.yml#L28-L39) uses Ubuntu. The separate accessibility job installing Chromium does not repair this path in the lesson process. Make browser selection explicit, pin a compatible print environment and produce a visible skipped-check count. A required print check must fail as unavailable when its browser is missing. Add horizontal clipping, meaningful header repetition and large-print parity. A two-side count alone would have accepted the broken unit 4 sheet.

**4. The project renders false statements from current code.** [COURSES-STATUS.md](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/COURSES-STATUS.md#L9-L20) says that lessons, print, checks with keys and teacher pages do not yet exist for any course. [The generator](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/course_status.py#L229-L244) hardcodes the statement. Regenerating the report reproduces the error. It also speaks as if science and social studies approach pages are still to come, although [APPROACH.md](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/APPROACH.md#L1-L15) links them. The [roadmap’s layer table](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/ROADMAP.md#L66-L76) contains a related stale claim. Fix generators before generated copy. Unit-test factual sentences against the data that would contradict them.

### A release manifest for each edition

For each edition, generate a small machine-readable manifest from canonical files. A teacher can see a short summary. Release engineering gets exact identifiers. The following example uses fictional data.

```json
{
  "course": "example-course",
  "edition": "pilot-01",
  "scope": ["unit-1"],
  "claims": [
    {
      "skill": "compare-two-trials",
      "evidence": "performance",
      "item": "example-E2b",
      "access_modes": ["spoken", "pointing"],
      "limits": ["requires direct observation"]
    }
  ],
  "checks": {
    "required_views_complete": false,
    "print_round_trip": "pending",
    "human_subject_review": "pending",
    "classroom_runs": 0
  },
  "release": "draft"
}
```

A real manifest also needs source revision, content hashes, expected day and piece IDs, generated files, licenses, review identities by role, exceptions, superseded editions and a route for corrections. Use a state transition test. Intentionally remove a key in a fixture. The course must be ineligible even when the rest of the site builds. Change a picture that supplies the answer to a question. The relevant evidence review must become stale even if the item stem is unchanged.

### Architecture changes I would make in order

1. **Define the publishable object.** A versioned unit or standalone packet has an explicit audience, bill of materials, dependencies, artifact list and claims. A course assembles units. A shelf is a view over those objects. Keep draft exploration separate.
2. **Keep CSV and Markdown as authoring formats.** Introduce a typed read layer for course, meeting, item, source, representation, claim, assessment occasion and printable. Reject duplicates and ambiguous references at ingestion. Preserve stable IDs throughout the rendered output. There is no need for a hosted database just to get these benefits.
3. **Extract pure renderers and typed rules from the lesson command.** Start with record grids, slip layout and timing. Use golden examples for K science, a grade 3 source lesson, an Algebra II computation, a long ELA day and an alternate access path. Compare meaningful fields and final printed pages. A changed output should be intentional and reviewable.
4. **Build and publish immutable outputs.** The [bundler](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/bundle_tool.py) currently writes generated HTML beside the source. The [site builder](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/build_site.py#L1-L36) bundles at module level. Move generated products into an isolated build directory over time. Make import safe and make one tested artifact the input to preview, QA and deployment. Cold rebuilds should have no unexplained differences.
5. **Give external dependencies a durable home.** The [site instructions](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/SITE.md) require a separate media pull for a full Reading Room build. My build excluded that collection. The three external patterns the local checker found are in hidden [US History I day 79](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/us-history-i/u05-2/sources-79.md) and [day 80](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/courses/us-history-i/u05-2/sources-80.md) sheets. Resolve source permissions and provide approved local copies or source-independent alternatives before release. A reserve mirror and periodic restore exercise are more valuable than assuming the current host will always be the archive.
6. **Plan capacity before publishing all the printables.** This particular no-library build had 6,832 upload-eligible files under the project's [checker](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/check_site.py) and another 13,840 files under hidden courses, 12,847 of them beneath print directories. Simply counting both gives 20,672 against the checker's configured 20,000 budget. Current production usage differs because courses are hidden and the library is live. K–3 science alone contributed 2,056 files. One page per section helps, but the file count is dominated by print. Use versioned pack downloads and a manifest-backed file store, as the project already does for other media. Preserve direct classroom links.
7. **Separate deployment evidence from CI evidence.** Smoke-test the public hostname after deployment, including a real download, a search query, a feedback form opened without submission and one public draft. Compare what is served to what was checked. Keep a rollback path to an identified edition.

### Organizing the work for new contributors

The [README](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/README.md) offers useful directions but starts with the worker rulebook. [CONTRIBUTING](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/CONTRIBUTING.md) is precise about scoped issues and boundaries. [AGENTS](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/AGENTS.md) describes several different production modes, and the decision log extends to roughly 2,800 lines. This is navigable for recurrent agents with large context budgets. It is an expensive first 15 minutes for a teacher, a volunteer designer or a new maintainer.

Create four short entry pages, generated where possible.

| Entry | What belongs there |
|---|---|
| Teach or pilot | One tested sample, required materials, edition status, correction route and tested contexts |
| Review curriculum | One worked standard-to-evidence trace, a blank review form, rules for disagreeing and how findings are resolved |
| Build locally | Minimal build, production-equivalent build, data dependencies, fixture build and known expected failures |
| Maintain and release | Ownership, states, role permissions, public manifests, recovery, reproducible checks and current decision log index |

Keep the monorepo for now. A content change often legitimately touches a lesson, an item, a skill and a renderer. Splitting repositories too early would make those relationships harder to verify. Keep historic evidence, but move closed raw job reports out of the default reading path. Index each by edition, claim, reviewer type, disposition and what would invalidate it. The existing [change guide](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/CHANGES.md) already anticipates archiving. Make the concise synthesis the normal route.

The project is open in a licensing and source sense. It is less reproducible as an editorial institution. Some key briefs live in external project files, direction depends heavily on one owner and the final-reader role is coupled to one provider. Publish enough of the actual evaluation instruments and calibration examples for an independent person to reproduce a decision without access to any particular chat. A useful continuity drill is to ask a new maintainer to rebuild one unit, find the authoritative answer, correct it, identify affected editions and prepare a release note using the public repository alone.

### Make the tool contract enforceable without inventing bad coverage

All **83** entries in the ready shelf had `status: beta` in their corresponding `tool.json`. None had a `role` key. The [contract](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/TOOL-CONTRACT.md#L37-L53) already distinguishes teaching, seeing why and practice, and explicitly allows backfilling the older tools. It also defines what the unit must add. This is a good design with practically no presence in the sampled live metadata. The [checker](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/scripts/check_tools.py#L8-L47) verifies other fields but does not make that role part of the required list.

Seventy-nine of the 83 had a `plan.md`. The four without one were Nonsense Words, Sight Words, Elements Inspector and State Quest. Eighty-one are on the [teacher-notes backfill list](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/agents/notes-backfill.txt) and lack the three exact new section headings. They can still contain useful notes. Thirty-eight of the 81 with `src.html` directly reference `kit:curio`. This narrow measure omits other forms of code reuse.

Do not force an open studio to claim that it teaches a whole standard to make this count look better. Add an explicit exploration status, map the role per **tool and lesson use**, and give unmapped entries an honest default such as “available to explore, course fit unverified.” A brief for an instrument should state the student action, the hard idea made visible, the evidence the day still requires, an access route, a paper fallback and where that fallback ceases to be equivalent.

On the engineering side the 11 missing tools reported by the checker each had only `idea.md` at the folder root. The checker recognizes several other early states and falls through to the built-file check here. Teach the checker this state, with a test that a real built tool missing HTML still fails. Otherwise the team learns that a pile of red messages is normal and ignorable.

## 10. Operating model and priorities

### Editorial independence is the binding constraint

The production process has thoughtful defenses against anchoring. Fresh readers, input hashes, blind key solves, named standards, source-first checks, separation of roles and recorded dispositions are meaningful improvements over a single prompt generating a textbook. I would preserve those defenses even if a large professional team joined tomorrow.

The strongest objection is about **independence of evidence**. A fresh model can be independent of the prior conversation while sharing its assumptions about a classroom, the same available web sources, the same template incentives and the same reviewer rubric. Several correct readings of an impossible schedule do not create an extra adult. A code checker cannot decide whether Rivoire chose his journey. The owner can authorize release without supplying evidence of what happened in a classroom.

The [foundation's review policy](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/FOUNDATION.md#L121-L153) explains the lack of outside support. That constraint is real. It should change which claims are made and which risks are accepted. It should not change the meaning of “verified.” Keep AI review as a named kind of review. Replace exclusive dependence on a provider's final approval with a role, a recorded evaluation standard and appropriate human authority for consequential judgments.

[COURSE-RUN](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/COURSE-RUN.md) includes calibration against planted major faults, a sensible start. Add clean cases, ambiguous cases and cases where an apparent defect has already been repaired. Report misses, false accusations, false repairs and disagreements by category. Someone who flags everything can find every planted fault while doing serious damage to good work. Useful fixtures from this review include the nested ELA time block, algebra near transfer, stale science pull finding, unsupported history inference, duplicate scoring headers and clipped record sheet.

### “Pass” currently has too many meanings

The course-run document asks for fewer than one serious fault per day, rare wrong keys and rare cases of reteaching a skill as new. The [pass-mark table](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/data/plans/pass-marks.csv) holds four ten-day science samples from November 22, at 0.9, 1.2, 0.8 and 0.8 serious findings per sampled day for K, 1, 2 and 3. The wrong-key and token columns are empty. The [historical handoff](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/reviews/handoff-history-2026-12-01.md#L55) records follow-up grade 1 work, and there is a [grade 1 repair report](https://github.com/LochLogic/curioclass/blob/2df4784efc5afb3054b9dc375c20a68522cc0a4a/docs/reviews/finish-fix-science-grade-1-2026-11-22.md). These historical **discovery rates** tell us little about remaining errors. It would be unjustified to multiply those rates by all future days or to claim those faults still exist.

Distinguish three measures. How many material problems did review find? How many remain after repair and an independent recheck? How many arise in actual use? A high first number can be a sign of useful review. A single unresolved wrong key on a required assessment may block release even when the average is low. Replace “rare” with a scope, denominator and rule for exceptions. Record the edition, sample selection and follow-up result in the same place.

### If funding is scarce

My order for the first discretionary resources would be teacher time, then independent specialist judgment on the highest-risk material, then print and accessibility testing, then help with curation and corrections. Model capacity and more art come after those unless a specific asset is indispensable to a trial. For kindergarten science some art plainly is indispensable. Finish what the first unit needs rather than the entire art inventory first.

A sustainable free product needs an explicit annual maintenance budget. Track paid and donated hours for source updates, accessibility corrections, lost links, changed standards, broken materials, print QA, user replies and hosting recovery. Estimate the cost to keep one released unit current for a year. Commit to the next release only when someone can service the existing one. A tool that works forever on a USB drive still needs a way to tell its owner that the teacher key changed.

The project can remain free without treating support as costless. Restricted grants for independent review, earmarked printing partnerships, commissioned accessibility work and donated educator review time are possibilities. I assume no revenue from them. Guard against funding that rewards more catalog entries while leaving all obligations with a single owner. If the owner disappears for six months, what remains downloadable, who can publish a correction, and can the next person reconstruct a release? Document that answer before a school relies on a year course.

### Prioritized issue register

**P0** means correct an active trust contradiction or block the named release. **P1** means fix before scaling the affected workflow. **P2** means important after the first release path is stable. Confidence refers to the observation. Effect sizes remain unknown.

| ID | Priority and scope | Finding | Proposed owner and proof of closure |
|---|---|---|---|
| T1 | P0 live, high | Beacon in three actual downloads and on the privacy page | Delivery owner. Verify clean production pages, frames and saved bytes. Reissue affected examples. |
| C1 | P0 K science release, high | Unit 4 and 5 scoring grids cut off, unit 1 headers ambiguous | Print engineer and K teacher. All groups present and uniquely labeled, writable on a real copier. |
| C2 | P0 grade 3 history lesson, high | Required inference outruns the source | History editor. A source-silent response earns full credit and examples introduce no unsupported causal facts. |
| R1 | P0 before a course release, high | Differential gate can coexist with missing teacher views | Release engineer. A missing required artifact in a fixture blocks that edition, independent of baseline. |
| C3 | P1 before expanding K routines, medium-high | Simultaneous observations and scheduled transitions may be infeasible | Teacher lead. Two unaided runs, notes on every missed observation and evidence of a viable retry. |
| C4 | P1 before alignment claims, high | Code, exposure, recognition and independent performance are conflated in some rows | Subject lead. Review weakest acceptable evidence and false positives for each released target. |
| R2 | P1 before sign-off, high | Changed upstream marks and stale defect descriptions | Curriculum maintainer. Every release-relevant change classified and reread or explicitly cleared with a reason. |
| T2 | P1 live, high | Public explanation obscures review type, while method language overstates uniformity | Owner. Visible review roles and current limits on the unit and method pages. |
| U1 | P1 live, high | Search suggestions return zero ready tools, grade parsing and count behavior mislead | Site maintainer. A reproducible intent-based query suite and reachable results. |
| A1 | P1 live, high for flags | 45 initial screens with automated findings, no consistent release target | Accessibility lead. Triage by shared component, verify corrected states and task completion manually. |
| A2 | P1 before print release, high | Windows-only probes silently unavailable in Linux flow | Build maintainer. Pinned headless print on CI with explicit skip and failure reporting. |
| T3 | P1 before wide adoption, high | Shared-device persistence has a different risk profile from server storage | Tool maintainer. Export, switch, clear and reopen in a shared profile without exposing earlier work. |
| G1 | P1 before scaling, high | Role and approval policy ties judgment to model identity | Owner. Reviewer-type labels, a calibration set with clean controls and protected human decision points. |
| D1 | P1 before expanding subjects, high | Tool readiness, old catalog and actual instrument demand count different things | Product lead. Public availability and course fit displayed independently. |
| O1 | P2, high | Stale generated status and redundant sources of current direction | Documentation owner. Status sentences generated from current facts and tested for contradiction. |
| O2 | P2 before multiple releases, high | File budget and restoration depend on publishing structure | Operations. Capacity model for the next release, verified clean restore and stable download links. |

The proposed owners describe responsibilities. One person can hold several. The person who wrote the assessment should not be the sole judge of its validity.

### A practical next cycle

**First, make the existing public promise true.** Resolve T1, revise the categorical privacy text, correct homepage searches and add a review-status explanation. Keep the public tool library available. Isolate inactive idea folders from real build errors. Fix the print grid at the generator and add the unit 4 and 5 regression cases immediately.

**Then finish one continuous unit for someone else to teach.** My choice is kindergarten science days 1–9, with its day 1 setup dependencies, the weather routine, all cards, alternate paths and the record. Include an explicit equipment and copying list, realistic prep times, a substitute route, an absence recovery and one page explaining what evidence counts. Keep it labeled a pilot. Have a qualified local reviewer check the physical activity and materials before children participate. This review is not a safety sign-off.

**Run an independent desk rehearsal first.** Give a teacher the actual packet and a printer, with no author on the call. Time finding the first action, assembling the correct pages, preparing materials, explaining the goal and identifying what to retain. Use staged sample responses, including one that could be a misconception or simply an unobserved action. Ask a second teacher to score the same evidence.

**Then run the classroom test.** Invite two teachers with materially different room conditions if available, one without a second adult. Run the whole sequence through the assessment and response. Ask them to keep an implementation diary with actual start and stop times, preparation, missing observations, after-class minutes, substitutions, which materials they abandoned and what they chose to use again. Include a later unfamiliar comparison. Keep individual work and records under the teacher's control.

**Run one deliberately different second test.** I would choose the grade 3 social studies source sequence surrounding day 145 outside Boston, or the kindergarten ELA transition into independent reading if a literacy specialist is available. The science trial tests material logistics and observation. The second trial should test source inference or decoding. In parallel, test one short public tool-to-paper path such as Corner Store. That establishes which parts of the premise teachers actively pull into their own curriculum.

### Proposed pilot thresholds

These are decision rules to negotiate with the participating teachers before the trial. They are project proposals, with no claim to be established research norms. Use raw counts as well as percentages in small samples.

| Question | Starting decision rule | If it fails |
|---|---|---|
| Can a teacher find something usable? | At least 8 of 10 unfamiliar adults locate a suitable ready item in 90 seconds without help. | Repair retrieval and labeling before adding inventory. |
| Can they prepare the packet independently? | Both pilot teachers assemble all required materials without author intervention. | Correct the pack, assembly order and material list. |
| Does the timing work? | At least 8 of 9 meetings finish the core task and evidence within the stated time, with no systematic loss of the response activity. | Cut or move a task and retest the failed run. |
| Can one adult collect the evidence? | At least 90% of planned individual observations captured on the intended occasion and every missing one given a feasible follow-up. | Reduce simultaneous judgments and revise the sampling plan. |
| Is scoring interpretable? | Two adults agree on the next instructional move for at least 8 of 10 deliberately varied examples. Inspect all disagreements. | Rewrite rubrics and anchors, then test on new examples. |
| Does the fallback preserve the claim? | Each required outcome has a tested alternative or an explicit reduced claim and recovery path. | Narrow the claim, supply the missing materials or postpone release. |
| Do the artifacts survive delivery? | Zero missing keys, ambiguous required item IDs, clipped scoring groups or unexplained remote scripts in the release pack. | Block that edition and retest the delivered files. |
| Would they use it again? | Both teachers can name what they would keep and why. At least one voluntarily uses another activity without author prompting. | Investigate time saved, fit and value before scaling. |

The most informative negative result would be a teacher who loves a tool but declines its lesson. Ask which part they kept, what they replaced, how much time it saved and what the district required. That outcome might validate the library while weakening the full-course thesis. Do not count it as either an unqualified success or a reason to abandon the project.

### What I would stop doing for now

- Turning every planned idea into a public destination that competes with working materials.
- Optimizing day-generation cost in isolation from correction time and teacher minutes.
- Giving every part of a standard its own visible scoring cell as a default.
- Treating a model family's approval as a proxy for a different kind of expertise.
- Adding new status narratives where a generated view of the actual edition could answer the question.
- Making complete national coverage a prerequisite to learning whether a stranger can use the first unit.

**What I would not cut** is the offline file, physical fallback, explicit error response, attention to source boundaries, curiosity-driven instruments, approachable visual identity or ownership of a coherent progression. Those are the reasons the project is worth the effort.

## 11. Method, evidence and limits

### Review boundary

I used a fresh checkout of the linked public repository. At collection, GitHub HEAD and the public `live` tag both resolved to [2df4784efc5afb3054b9dc375c20a68522cc0a4a](https://github.com/LochLogic/curioclass/commit/2df4784efc5afb3054b9dc375c20a68522cc0a4a). Repository links in this report point to that snapshot unless explicitly labeled otherwise. The live links can change.

This was a fresh public-source assessment. I did not use private working trees, previous chat reports or private rollout records as evidence. I read project-authored plans, status records and selected internal reviews **inside the public repository** to understand design intent, avoid repeating obsolete allegations and check historical interpretations. The review was independent and was not formally blinded. No code was changed upstream. No messages were submitted, accounts created, children observed or school records accessed.

The structural inventory covers the full checked-out tree. I sampled content purposively across four major subjects, age bands and selected electives, with the deepest trace on the first proposed science release. I did not read 20,119 planned meeting descriptions individually, solve all assessments, review every printed sheet, verify each historical assertion or independently replicate the entire research bibliography. One demonstrated error is enough to justify a test for that error. It does not establish a system-wide rate.

### Reproduction guide

Use a disposable checkout of the pinned commit with the declared Python packages. Some scripts create or regenerate files. Counts below distinguish my independent checks from repository-reported history.

| Test | How to repeat |
|---|---|
| Course inventory | Read `data/plans/frames.csv`. For each course, take numeric day values in `data/plans/<course>/days.csv` and intersect them with the integer stems of `courses/<course>/*/dNNN.md`. Count item rows separately. The older math-4 folder has no matching frame ID in this join. |
| Live inventory | Open the [ready shelf](https://curioclass.org/tools/) and collect distinct tool detail links. Compare with `/search-index.json` using `u` for path and `b` for availability. Read the matching local `tool.json` independently. |
| Search | Type the query into [search](https://curioclass.org/search/), record total, rendered links, first match and current address. Check literally matched records across title, grade, subject, format, topic, standard codes and description. Test dotted-code widening separately. |
| Download behavior | In a fresh browser profile with network logging, open the privacy and tool pages, click Download, inspect the saved HTML for remote scripts and open that file with the network disabled. Compare with the file produced by `python scripts/bundle_tool.py`. Distinguish attempted requests, completed loads and actual gameplay. |
| Tool checks | Run `python scripts/check_tools.py`. Independently open each corresponding ready HTML file via a local file URL with HTTP(S) unavailable. Record exceptions, attempted requests, document width and initial axe results. The JSON contains parameters and per-tool details. |
| Lesson build | Run `python -X utf8 scripts/lesson.py build` in an environment without the hardcoded Windows Chrome path. I used Python 3.13 on Windows and set only the imported module's Chrome path in memory to an absent path, matching that branch of the Ubuntu workflow. I separately used real Chrome for the printing tests. No tracked source edits. |
| Site and links | In that fresh checkout, run `python -X utf8 scripts/build_site.py --closet --courses`, then `python -X utf8 scripts/check_site.py`. This omits the separately fetched Reading Room art and the `--library` build. The public Reading Room was sampled live. |
| Print | Open `dist/courses/science-kindergarten/unit-N/section-1/print/record.html` for N = 1 through 6. Use Chrome 159.0.8154.58 headless PDF, Letter and preferred CSS page size. Compare HTML headers with the first printed grid. Inspect the far right edge and the next page visually. Also count pages in the 64 sets of intermediate day views. Results may vary across print engines. |
| Change and sequence | Use `python scripts/day_version.py science-kindergarten changed` and the analogous grade 1–3 commands, or the upstream comparison in that module. Run `python scripts/school_year.py check` for the reference schedule and soft timing flags. |
| Cross-checking | Compare the source, item row, intended rubric, teacher directions and generated learner or record view. Where the evidence disagrees, prefer the artifact the user actually receives for a claim about behavior. |

I did not rerun the entire baseline-to-head CI suite or a production deployment. A Chrome startup sample cannot establish 83 successful lessons. I did not complete every tool, listen to every recording, run a screen-reader study, test a managed Chromebook fleet, conduct a physical printer trial or obtain a professional safety, legal, accessibility or adoption certification. External references are linked at the relevant claims. The school and teacher recommendations are judgments and proposals.

### How to use the companion file

[Curio-Class-evidence.json](Curio-Class-evidence.json) is a machine-readable snapshot of the 117 course joins, 20 search probes, 83 tool screens and six kindergarten science grids. The course list includes the day numbers with no generated teacher page, which makes the release concerns actionable. The tool list has one example selector and message per flagged rule. It omits the remaining individual nodes. The PDF entries compare printed labels to actual HTML, including duplicates and out-of-sequence numbers. These are diagnostic observations. Recheck them after repairs.

### Final judgment

The premise survives this review in a more focused form. **A teacher should be able to borrow one excellent experience, understand what it reveals and come back tomorrow for a coherent next step.** If that works reliably, expanding to full courses makes sense. If it fails, filling the remaining calendar amplifies the failure.

My vote is to keep the ambition and change what earns the next expansion. Get a complete unit through a real room. Get a second adult to interpret the evidence. Make the corrected packet travel intact from the public site to a disconnected school device and a copier. Then do it in a subject whose hard problem is different. That would be a much more persuasive milestone than finishing the next thousand days.
