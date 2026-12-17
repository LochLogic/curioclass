# Proposal: a new lesson day shape

Dec 14, 2026 · @Lemay · For Lemay's approval. Nothing in the repo has changed yet.

## The short version

Our days teach, then hand off to pairs. They are missing two steps that the research agrees on: **guided whole-class practice where every child answers** (the "we do") and **a real block of practice alone** (the "you do"). The grade 2 teacher review named exactly this, and Rosenshine's principles of instruction and the explicit-instruction literature back it, so it becomes a **default**. Her exact minutes, the record-sheet style and the SS/ELA pairing are local practice, so they become **ranges, options or notes**.

Recommendation: make the shape binding for **math, K to 12, from grade 1 up now**. Run it **report-only** on every other subject's written days first, then decide subject by subject. Leave **math K's green days alone for now** and retrofit them later. Land all of it **before the next Codex pool opens on Dec 18**, so the lanes don't write another few hundred days on the old shape.

## What is wrong now

The timed parts of every day come from the section plan's `- **N min. Name.**` lines. Writers invent the parts day by day ("Routes", "Piles", "Games"), and nothing in the rules asks for guided or solo practice. Grade 2 math unit 1, day 1 is typical: warm-up 5, retrieval 15, mixed facts 5, **partner practice 28**, exit 7.

A rough count over the section plans (by part name and wording, so treat it as a signal, not a measure):

| Course | Practice alone | Pairs or groups | Return and repair |
| --- | --- | --- | --- |
| Math K | about 7% | about 25% | 11% |
| Math grade 1 | about 6% | about 27% | 16% |
| Math grade 2 | about 12% | about 24% | 11% |
| Math grade 3 | about 6% | about 30% | 22% |
| ELA grade 2 | about 5% | about 32% | 5% |
| Science grade 3 | about 14% | about 27% | 8% |
| SS grade 3 | about 7% | about 31% | 11% |

Her suggested day puts 25 to 35% of the time on solo work. We are at 5 to 14%. "Return and repair" also takes 10 to 22% of math days as its own part, which is where much of the missing time went.

## The new shape

Five slots, in this order, on every teaching day (day kinds understanding, fluency and use). Minutes are ranges scaled to the course's day length in DEFAULTS.md.

| Slot | What happens | Share of the day | 60 min | 45 min | 30 min (K) |
| --- | --- | --- | --- | --- | --- |
| **Warm-up** | Mixed fluency and retrieval from earlier work. May hold one repair of 5 minutes at most. | 10 to 15% | 5 to 10 | 5 | 3 to 5 |
| **Teach and practise together** (I do, we do) | The teacher models in small steps, then the class works problems together. **Every child answers each one on a whiteboard** ("boards up"), and the teacher checks before moving on. | 25 to 35% | 15 to 20 | 12 to 15 | 8 to 10 |
| **On your own** (you do) | Every child works alone on the student page. The teacher circulates, and **pulls the small group yesterday's exits flagged** for a short reteach. | at least 25% | 15 to 20 | 12 to 15 | 6 to 8 |
| **Partners** | Compare answers and explain one, or a short partner game on the same skill. | 5 to 15% | 5 to 8 | 5 | 3 to 5 |
| **Exit ticket** | Same rules as now. | about 10% | 5 | 5 | 3 to 5 |

The parts keep fixed names so the checkers can find them. A day may split a slot (two short "together" rounds) but may not drop the together or the on-your-own slot.

**Order of solo and partner.** Her order is solo, then partners. The classic gradual-release order (Fisher and Frey) is the reverse: "you do together", then "you do alone". I recommend hers: when every child tries alone first, the partner minutes become compare-and-explain instead of one child doing the work for both. A section plan may swap them when a day needs it, and must say why.

**Day kinds that keep their own shape:** assessment, respond, investigation (science), project and discussion days. Each still has to give every child a piece of work done alone, but not a 25% block.

## Each point from the review, sorted

| Point | Kind | Becomes |
| --- | --- | --- |
| I do, we do, you do, with real solo practice | Research-backed (Rosenshine 2012, principles 4 to 6 and 9; explicit instruction in the WWC 2021 math intervention guide) | **Default**, checked |
| Every child answers during the "we do" (whiteboards) | Research-backed (Rosenshine: check every student's answers, not a few volunteers) | **Default**: the together slot names the all-student response |
| Cheap individual whiteboards: a page protector over paper, plus a dry-erase marker | Common practice | **Default material** in every K to 8 math DEFAULTS.md, with the paper path (a scrap sheet held up) |
| Look for low-cost materials in general | Common practice | **Note** in the section-plan brief: the cheapest thing that does the job, with a cost line |
| Daily exits drive flexible small groups | Research-backed in part: daily checks that change teaching help (Black and Wiliam). Grouping evidence is mixed. EEF rates within-class attainment grouping at about +2 months but warns it can hurt lower attainers when groups are fixed. | **Default** for short groups that change every day, picked from yesterday's exit and run inside the on-your-own slot. **Never fixed sets**, which keeps APPROACH-MATH's rule. |
| Exits matter more than the unit test | Her taste, partly backed | **Note**: both stay. The unit test is part of the course design. Tomorrow already acts on the exit. |
| Exact minutes (5-10, 15-20, 15-20, 5-8, 5) | Local practice | **Ranges** by share of the day, as above |
| Record sheets suit only some teachers | Local preference | **Option**: two forms, the full sheet or a simple class list with one mark a day plus notes on just the children who need them |
| SS combined with ELA | Local practice | **Note and option for later**: K to 5 keeps cross-references. A suggested "integrated literacy" pairing list is a separate piece of work, not part of this change. |
| Page bugs (item codes, file names, "invented for practice", exit wording) | Universal | **Out of scope here**. Fixed in the grade 2 fix pass. The "invented for practice" line comes from the K to 2 DEFAULTS rule "the teacher says so aloud", which that pass should reword. |

## What changes in the rules and checkers

**Rules (docs):**

- APPROACH.md principle 3: add guided practice with all-student response and a solo block as a rule. APPROACH-MATH.md: the shape and the flexible-group rule.
- LESSON-DAY.md, "The day": the five slots and their order. Repairs go in the warm-up or the small group, and a standalone "Return and repair" part is kept only on respond days.
- The section-write brief and the kit (section.txt, day.txt, DAY-WRITER.md): plan each teaching day in the five slots and name the whiteboard step and the small group.
- DEFAULTS.md (via scripts/defaults.py): a "Day shape" line with this course's minute ranges, and the whiteboard kit under materials.

**Checkers:**

- plan.py (section plans) and lesson.py (days): each teaching day has a together part and an on-your-own part, at least 25% of the day alone, the exit last, and parts within the DEFAULTS ranges.
- They start **report-only** across all subjects. They turn binding for math once grade 1's first unit passes on the new shape, and for each other subject once Lemay says so for that subject.
- day\_skeleton.py prints the five slots with their ranges, so the writer starts from the shape.
- The record sheet gets a `form: simple` option in the build.

## Impact

| What | State | Impact |
| --- | --- | --- |
| **Math K**: 37 section plans and 161 days green, 166 written | Green on the old shape | **No change now.** K days are 30 minutes and already have hooks, guided pairing and spoken exits. Retrofit later in one pass (re-time the parts, add the on-your-own slot), with delta reads. That costs the green until the re-read, so it waits until grade 1 shows the shape works. |
| **Math grade 1**: 36 section plans, 7 days | Not green; day writing paused | Re-time the section plans to the five slots (a mechanical pass, then a read), then resume day writing. **This is the first real use.** |
| **Math grade 2**: 33 section plans, 19 draft days | Not green; the teacher review draft | Re-time unit 1's days in the planned fix pass with her page bugs. The rest of the grade follows the climb. |
| **Math grade 3 and up** | 8 section plans in grade 3, an older grade 4 pilot | Written on the new shape when the climb reaches them. |
| **SS K to 5**: 190 section plans green, about 575 days written | Days not green | No change until the report-only check shows how far off they are. Then a per-subject call. |
| **ELA K to 3** (640 days), **science K to 5** (about 570 days) | Mostly not green; science K is the go-live pilot | Same: report-only first. **Science K's go-live is not blocked.** |
| **Codex lanes** | Stopped until the Dec 18 pool; the grade 1 math climb is paused | The kit and DEFAULTS change must merge before the lanes restart, or they keep writing the old shape. |

## What I need from you

One approval covers it all: the shape above, math binding from grade 1, other subjects report-only first, math K retrofit later, and solo before partners. Say what to change if any of those is wrong. Once you approve, I'll make the rules, kit and checker changes in one PR (report-only checks), then re-time math grade 1's section plans so grade 1 day writing can resume.

## Sources

- Rosenshine, B. (2012). *Principles of Instruction*. American Educator. [PDF](https://static1.squarespace.com/static/58e151c946c3c418501c2f88/t/5bcad7810d929703affe7abb/1540020098430/Rosenshine+Principles+red.pdf)
- Fuchs, L., et al. (2021). *Assisting Students Struggling with Mathematics*. IES practice guide (already in APPROACH-MATH's sources).
- EEF Teaching and Learning Toolkit: [within-class attainment grouping](https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit/within-class-attainment-grouping)
- Fisher, D. and Frey, N. (2013). *Better Learning Through Structured Teaching* (the gradual release model).
- Black, P. and Wiliam, D. (1998). *Inside the Black Box* (formative assessment).
- The grade 2 teacher review: her feedback doc (linked in the project thread).
