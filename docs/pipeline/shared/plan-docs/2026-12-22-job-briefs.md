# Job briefs for the push (2026-12-22)

One brief per job of the [forward plan](2026-12-22-forward-plan.md). The lead starts each agent with: "Read AGENTS.md,
then do job J1 of docs/pipeline/shared/plan-docs/2026-12-22-job-briefs.md." Each brief stands on its own.

## Start order (13:00 MST)

1. **Lead, first ten minutes:** read docs/HANDOFF.md, check the kit 21 pull request is on main, list open pull
   requests, make one worktree per job.
2. **At once, side by side:** J1, J2, J3, J4, J5, T1, T3, and the kit 21 pilots D1 and D2 (one section each).
3. **When J4 lands math and ELA:** pilots D4 and D3. **When J1 lands:** C2. **When a pilot passes its first read:**
   widen that course, up to three sections waiting for a read. **After T1 and T3:** T2, T4, then T5 to T7.
4. J7 starts when three agents or more are free.

## Rules for every job

- Work in your own worktree and branch, `lead/<job>-<word>` or `unit/<course>-uNN`. Commit and push after each finished
  piece. One pull request per job unless the brief says otherwise; `gate` lands it.
- Run the checks your files need before you push. A test you add is first shown failing on the old behavior.
- Not yours: sending anything outside, spending, account settings, making a course public, changing a standard,
  building or reshaping a tool, and the pages of math grade 2 unit 1 (later.csv L213). List such a need and go on.
- Public pages say only what is true today. Plain US English, "Curio Class" in full, no em dashes.
- Stop and report when the same step fails three times.
- Final message, under 200 words: what changed, the proof, what is left, pull request number.

## J1 Lesson publishing

**Problem.** `scripts/front_office_docs.py` (about line 64) deletes every double-bracket question mark and keeps the
words around it, so a published page says "Ask. Ask." with no question. This happens at least 1,847 times on 575 days,
and raw layout codes such as `{small}` show on many pages. The project's own printed pages have a related fault: a code
shows where the question should be. In 62 math sheets the shapes of a drawing land outside the picture when the drawing
follows a closing tag on the same line (`build_piece()` in `scripts/lesson.py`).

**Do, in this order.**
1. The 12 test days are saved in `scripts/fixtures/example-days/` with `scripts/example_days.py` (2026-12-21). On that
   day 134 of the 137 questions they name were missing from the published pages, and 30 raw layout codes showed. After
   your fix, read all 12 new pages, run `accept`, and add `check` and `faults` to `scripts/gate.py`. The set covers the
   published pages; add the printed-page and drawing faults to it.
2. Put the question's own words (items.csv `stem`) where each mark stands on teacher pages. The answer shows only
   where the page is the teacher's. A student page never gains an answer.
3. Remove raw layout codes. Fix the drawing fault with a line break in `build_piece()`.
4. From PR 1324 bring over only the print fix, never its unit 1 pages.
5. Add a check to the gate: no "Ask." without a question, no empty bracket, no raw code, no shape outside a picture.
   It fails when it looked at zero pages.

**Done when** all written days build, the check finds 0, the 12 examples match, and the live grade 2 math day 80 shows
its questions.

## J2 Public facts

**Problem.** Some public statements are ahead of the site. The Classrooms page and subject pages count planned tools
as tools there today. The home title promises lessons for every grade.
`docs/pipeline/shared/plan-docs/2026-12-22-forward-plan.md` lists the findings (T1 to T4, P3, S7, G6). `funding.json`
and the research page wording were corrected on 2026-12-21; check them, do not redo them.

**Do.**
1. One function gives the count of live tools (promoted ones). Every page that prints a tool count uses it, written as
   "14 ready, 130 planned" where both matter. Collections with no live tool are hidden until they have one.
2. Home title until a course page is open: "Free classroom tools, worksheets and printables". Change the matching
   description, share text and structured data.
3. Read each sentence of the Privacy, Accessibility and About pages against the live site. Correct what is not so.
   Visitor analytics was turned off on 2026-12-21; add a check of the live page that fails if an outside script returns.
4. Message form: when the sender picks "student", the email field is not shown and not accepted by the server.
5. Children's book credits are J5, not yours.

**Done when** a list in the pull request shows each statement, its proof on the live site, and the change.

## J3 Checks and runner

**Do.**
1. The kid-safety check (`scripts/check_safety.py`) skips built tools it cannot find and then reports all clean.
   Make it build or fetch every tool, print "scanned N of M" and fail when N is short. Keep one bad tool as a permanent
   test. Apply the same rule to each check in `scripts/gate.py`: a check that looked at nothing fails.
2. CSV rows with more cells than the header fail in `scripts/rows.py check`. Fix the 5 known rows by reading each one.
3. Backlog section B in docs/reviews/post-burn-backlog-2026-12-21.md, B1, B2, B3, B6 and B15 are done (2026-12-21); do the rest.
   B1 has a fix on branch `claude/lane-runner-reads` (9af01c5b6): review it first.
4. Move the item-to-plan wording check (backlog E2) and the error-letter check (E9) into `scripts/plan.py` as notes, not
   failures, and report how many each finds.

**Done when** every new rule fails on a planted bad case and passes on main. Never lower a check to make main pass.

## J4 Land the lanes

Open lane pull requests on 2026-12-21, all behind main: math 1833, health 1839, PE 1580, SEL 1859, library 1410, ELA 1652,
ELD 1581. Auto-merge is off on ELA and ELD on purpose.

**Do.** One at a time, math first, then health, PE, SEL, library.
1. Merge main into the lane branch in a worktree. For CSV conflicts keep both sides' rows by full id with
   `scripts/rows.py`; where one row changed on both sides, read both and keep the later read's wording.
2. Rerun the generated files; never hand-edit them. Run the gate for each course touched.
3. Check that reads still count (`scripts/keyread.py status`, the chain stamps). A changed item needs a new read: list it.
4. Land it, then start the next.
5. **ELA:** at least 80 percent of a grade's questions need the text. Grade 4 is at 48 and grade 5 at 60. Rewrite or
   add text-dependent questions, never change the rule (later.csv L224). A fresh agent reads what changed.
6. **ELD:** do the re-checks in later.csv L222, then land.

**Done when** no lane pull request is open. PR 1324 stays open (L213).

## J5 Wrong facts and credits

**Do.**
1. `courses/social-studies-grade-5/u07-2/arrows.md` labels the removal route from Florida "Seminole Tribe of Florida".
   That Tribe descends from people who stayed. Those removed are forebears of the Seminole Nation of Oklahoma. Correct
   the sheet, its related page and the key, and add a "people who stayed" row. Use each nation's own site as the source.
   Hide the section from the public pages until a fresh sensitivity read passes.
2. `courses/science-grade-6/u04-2/case-100.md`: 4 cm a year for 20 years is 80 cm, not 3 m. Change 20 years to 75, and
   check the key and every page that uses the case.
3. Search all courses for the same kinds of error: a nation named for the wrong history, and a rate times a time that
   does not give the stated total. Report the count searched and found.
4. 236 of 237 StoryWeaver books show no author. `scripts/build_site.py` (about line 872) reads the names from a folder
   git ignores. Commit a small table (book, author, illustrator, translator, license, link) and use it. The build fails
   on a blank credit.
5. "Invented for practice" is printed on pages for young children in about 4,485 files. Do not edit the files: have the
   build show it on teacher pages only for K to 2, and list what grades 3 and up need.

**Done when** each fix is on the live page and in the source.

## J6 Better writing rules: written 2026-12-21

Kit 21 is docs/pipeline/kit/voice.txt with `scripts/kit21.py`. What is left is the pilots: D1 to D4, one section each.
A repeated fault in a pilot changes the kit before anything widens.

## J7 Planted-fault test

**Do.**
1. Copy 80 written days (20 each from math, ELA, science, social studies, spread over grades) to a scratch folder.
   Never touch the live files.
2. In 60 of them plant one known fault: a wrong key, a wrong fact, an exit the day never taught, a part that cannot fit
   its minutes, an unsafe step, a missing material, an answer given away, a question above the grade. Leave 20 clean.
   Keep the list where readers cannot see it.
3. Fresh agents read the copies with the standard reader brief and nothing about a test in progress beyond "read these
   days". Score catches, misses and false alarms.

**Done when** one table gives the catch rate per fault type with counts, and the weakest types have a line in the
reader brief.

## D1 to D4: the pilot section, then days

**Coordinator, one per course.** Claim the unit branch. Generate the jobs with `scripts/coursegen.py` for a course in
its subjects (science, social studies, ELA, math). Do all git, own the course's CSV files, and give each writer one
section. World Geography is a high school course: check that a grade note exists before you start.

| Job | Course | Pilot |
|---|---|---|
| D1 | science-grade-7 | Section 2.3: its plan failed its last read, so fix the plan, then write its days |
| D2 | World Geography and Ancient Civilizations I | The first section of unit 5 with no day pages |
| D3 | english-language-arts-grade-6 | The first section of unit 1, after J4 lands ELA |
| D4 | math-grade-4 | The first section plan of unit 1, then its days, after J4 lands math |

1. An older section plan lacks the kit 21 lines. The writer first adds `drop_first` and `look_back` for each day and
   takes out steps until the part and step limits hold. That change is read with the days.
2. A fresh reader reads the plan and its days together. They pass or fail on the standard rubric plus one question:
   "Could a substitute teach this at 7 a.m. from this page alone?"
3. Report tokens for the section, first-read result, preparation and marking minutes, and the reader's faults.

**Done when** the section passes its first read. Then widen with three writers, never with more than three sections
waiting for a read.

## C1 and C2: written courses

- **C1:** backlog section C, one course per agent, only in courses no writer holds. Start with ELA grade 5 unit 4: each
  child has one scored piece and the rest is checked in class. A plan change needs a fresh read of what changed.
- **C2 (after J1):** by script, for every written day: goal, print list and up to five key questions at the top; the
  error's meaning in place of a bare letter; standards and file names at the end. Show ten days before and after, one
  per subject, and have a fresh reader confirm no content changed, before it runs on all of them.

## T1 to T7: the tools study

Read "Phase 3: the tools study" in the forward plan first. Nothing is built, removed or reshaped. No earlier tool rule is firm,
and the current tool list is evidence, not the answer. Output goes in docs/pipeline/shared/tools-study-2026-12/, one
file per job, each ending with "What I am not sure of".

- **T1 Sort.** Open and use all 83 live tools on a laptop size and a phone size, three minutes each at least. Grade 1 to 4
  on: the idea is clear in the first minute, it teaches something print cannot, looks, fun, and works without
  instructions. Note errors of fact and broken controls for the lead. One table, then the 10 that fit any design. List
  the built but unpublished tools by subject and count, with a sample of 30 graded.
- **T2 Need.** Take 120 days: 10 per subject and grade band, chosen by a random draw you record. Read each day **before**
  you look at any tool list. Write the hardest thing to picture, and whether a drawing, a real object, a printed sheet
  or something that moves would serve it best. Add the hard-to-see.csv rows. Report needs by subject and grade with
  the number of days behind each.
- **T3 Teaching.** What does research say about interactive visuals for learners aged 5 to 18, when is a picture or a real
  object as good, and what makes games help or distract? Use the original studies and reviews, opened and cited with
  links. End with a test of five yes-or-no questions a tool must pass.
- **T4 People.** For a teacher with one projector, a parent at home, a homeschooler with two ages, and an after-school
  tutor: what do they want in the first minute, how do they find it, and what makes them leave? One page each, from
  sources and from using the live site as that person. Say which parts are guesses.
- **T5 Structure.** After T1 to T4. Two or three complete designs: how tools are organized and named, how a lesson
  points to one, how one tool serves several lessons, and which parts are shared so a fault is fixed once. Give each the
  number of tools, cost in tokens, what happens to today's tools, and its weakest point. Then one pick.
- **T6 Look and play.** Five drawn mock-ups across subjects for the pick, as flat images. No code.
- **T7 Challenge.** A fresh agent argues against the pick, and the lead answers. The final study is 10 pages or less, with
  the decisions Cory needs to make on page 1.

## S1 to S3: the site and sample packets

- **S1:** a link preview for each page, search that understands grades and everyday words ("times tables", "3rd grade"), and
  a "turn your phone" notice for wide tools. No tool is changed.
- **S2:** replace the 34 filler Sub Day sheets with finished worksheets already on the site that fit the grade.
- **S3:** sample packets, a few pages each: a one-page overview, two or three lesson pages, three quick questions. The
  lead gives you the grades and readers. Ready in early January; Cory sends them.
