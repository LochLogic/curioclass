# Curio Class: open items close-out plan

Dec 8, 2026 · @Lemay

There are 107 open later.csv rows plus the open items in notes, issues and memory. They sort into 16 to close now, 5 quick fixes, 11 decisions for you, 19 parked rows that can be worked now (3 of them just close, 2 are overdue reads), 5 that hang on decision 2, and 50 still waiting on a real trigger. The rest belong to other threads. More kits are needed: the recommendation is one generic, profile-driven kit generator, not 27 hand-built kits. Nothing closes until you approve. Reply "approve" to take every recommendation, or answer the decisions by number.

## Close now

These 16 items are done or superseded. With your OK I mark the later.csv rows done (never deleted), each with its reason.

| Item | Why it can close |
| --- | --- |
| L145, L150, L156: Codex reads of the arts, computer science and after-core scopes | Superseded. Every one of those scopes is green from a Claude final read (Dec 4 to 8). |
| L146: arts structure pass before arts unit plans | Done. The frame asks were fixed in PR 656 and the unit kit landed in PR 657. |
| L159: ELD scope drafts held on the C11 gate | The ELD scopes are final-read green (PR 621). C11 itself stays tracked in L62. |
| L164: did read bundles save tokens | Moot. The lanes are off, and docs/reviews/key-read-efficiency.md now measures this per grade. |
| L176: keep a key-read mark when a small fault is fixed | Done by the per-item stamps and page delta reads (Dec 8). |
| L198: make blind key reads clearer | Done by the SS loop: the blocking bar, `audience: teacher`, keyprep checks and the `choices` note. |
| L112, L113: Tether Drift and Ripple | Duplicates. Issues #116 and #117 own them now. |
| L116: reading-level lint | The report-only script landed (PR 660, scripts/reading\_level.py). A per-band rule can be a new row when the word table has definitions. |
| PR #624: soft reference school year | It never ran its gate or merged, although notes called it built. It is folded into PR 666. |
| Open cards: ELD 6-8 lean timing and SEL 3-5 two-week row notes | Settled in PRs 622 and 623. |
| GREEN-PLAN step 0 and trial (Nov 30 note) | Superseded by the layered chain and the final-read rule. |
| iSAT correction | You declined it. Only a stale note remains. |

## Quick fixes

I can do these in this thread, each small and reversible. They total roughly 0.5M tokens, most of it the six delta reads.

1. **Reopen three courses for unit work.** The health K-2, PE K-2 and SEL 3-5 frames, plus their scopes, were read before progression rows changed under them. That means 6 small delta reads by Claude (about 50K each), and then their unit layers open.
2. **Verify and close (check, then mark done or reword the trigger):**
   - L14: the ELA grade 6 rights list. Its units are already green, so the trigger has passed.
   - L149 and L155: the approved frame sources were due before unit plans. Check that they are in the source store.
   - L72: kindergarten page rendering. SS K pages are built, so check whether the render rules held.
   - L197: student pages that show an answer. Run `keyprep.py` across every course with key reads and log what it finds.
3. **L173:** lesson.py counts CSS inside style blocks as words. This is a one-function fix plus a self-test.
4. **Science grade 3 day 119** (red): the Tucson weather numbers were invented. Replace them with real NOAA normals, then delta-read the day (unit-reads open items).
5. **Memory and notes:** clear stale lines (a declined outreach item still shown as open; Codex status lines) once PR 666 merges, so the records hold the facts.

## Needs Lemay's decision

Each item below has a recommendation. You can answer by number, like "1 yes, 2 retire, 3 hold."

| # | Item | Recommendation |
| --- | --- | --- |
| 1 | **Credits line** (L21, L16). The decided line, "adapted from an openly licensed curriculum", leaves out the base texts' names. CC BY 4.0 requires naming the creator. | Pushback: name the sources (Illustrative Mathematics, OpenSciEd, EL Education) on the credits or about page, even if not on every page. This is a legal risk, not taste. |
| 2 | **Codex draft days** (L105, L127, L161): math K 160, science 4 and 5, SS 4 and 5, and part of ELA 4. They are on main and unread, and paused at your call. | Retire them as drafts. Each grade's section run writes and reads its days fresh through the key loop, and close the review rows. The drafts stay in git for reference. |
| 3 | **Who writes days now** (L63, L147). The trigger, "after all core unit plans," has passed. | Decide at the first science, ELA and math section runs. Close L147 (the local-model pilot), since Claude's runs have replaced it. |
| 4 | **Approach pages for science and SS** (L27), due "before days are written." SS days are being written now. | Write the two short pages now, about 100K tokens, or drop the rule because the lens and rubric already serve. I lean toward writing them. |
| 5 | **Students with disabilities, special education and far-below-grade** (L54), due "after core reaches days." | Foundational, so it's yours. Take it up now, before section runs spread to three more subjects. |
| 6 | **Unit-plan kit for the six other chain subjects** (computer science, health and PE, library, SEL, ELD, CTE). Their unit issues have no brief yet. | Build the generic kit generator now (see "Kits: the robust fix"), beside the pilot, not six hand kits after it. |
| 7 | **Issue #4**, reserved for Abi since Nov 8 with no activity. | Close it with a thank-you, and reopen if Abi returns. |
| 8 | **PC cleanup:** 4 disabled scheduled tasks, held write-ela and write-math worktrees (1 uncommitted file each), and the reports and rubric worktrees. | Remove the tasks and move the worktrees to S:\\CurioClass-archive. The PC needs your typed OK in its thread. |
| 9 | **Rescue branches** lead/ss4-u03-keyread-rescue and lead/sci4-u03-keyread-rescue. | Delete ss4 (grade 4 is green). Keep sci4 until science 4 reaches key reads. |
| 10 | **Answer-key eyeball** (Dec 4: you were to look at a built key before a wider rollout). | Close it. SS K-4 now run on built keys. |
| 11 | **Ideas parked "when Cory raises it"** (L166 culinary arts, L167 Oak National study). | Move them to a ROADMAP ideas line and close the rows. |

## Kits: the robust fix

Yes, more kits are needed, but not more hand-built ones. Build one kit generator driven by a subject profile, and prove it on a small non-core course while the Music K-2 pilot runs.

**Where kits stand.** A kit today is built by hand, per subject and per layer: unit\_skeleton.py carries about 25 `if SUBJ ==` branches in 2,600 lines, unitplan.py has its own subject checks, there is a writer brief per subject, and there are 17 near-copies of read briefs in project files. Unit kits exist for the core four and arts. Section, day and key kits exist for the core only, and only social studies has proven them. Done the old way, the six other chain subjects need 24 hand kits (unit, section, day, key), and arts needs 3 more.

**The fix, in six parts:**

1. **A subject profile as data**, one row per subject: progression file, standards files and code pattern, lens, STANDARD and APPROACH, rubric, extra days.csv columns (tools, supplies, safety), content-note and own-life rules, and the sensitivity list. Every after-core subject already has these files; the profile only points at them.
2. **A generic default in the shared skeleton core.** A subject with no adapter builds from its progression rows and profile, instead of failing as it does now. Adapters shrink to declared hooks where a subject really differs (math numbers, science PEs, arts works). Regression guard: the core subjects' skeletons stay byte-identical (the SS output is the frozen baseline).
3. **Checks as named rules** a profile switches on (minutes add up, codes owned, assessment items written, safety lines, content notes), not per-subject code paths.
4. **One brief template per layer and role** (writer, contributor read, final read, key read, fixer), rendered by `kit.py brief <layer> <course> --role` from the profile plus the common-fault list. This replaces the 17 project-file copies and puts every brief in the repo, where outside workers can see it.
5. **Outside work opens itself.** `chain.BRIEFS` becomes derived: a layer opens to `outside-ok` when `kit.py check <subject> <layer>` passes (profile complete, every course's skeleton builds, the brief renders). No hand entry is needed.
6. **A kit self-test per subject:** build every course's skeleton, run the checks on an empty plan, and render each brief.

**Cost and order.** About 1M to 1.5M tokens of lead work. It pays back on the first subject, since one hand kit (arts units, PR 657) cost a full PR and 27 remain. Build it now, beside the Music K-2 pilot, and prove it on SEL K-2 or library K unit plans, then CS K. Pilot lessons go into the shared templates, not one subject's brief. The section, day and key layers move to the generator after SS grade 5 closes (kit lock).

**Pushback.** A generator carries structure, not subject judgment. That lives in the lenses and STANDARD docs, which exist for every subject, so no new judgment work is hidden here. The real risk is bending a core adapter while generalizing, which is why part 2's byte-identical guard is required, not optional.

## Parked rows, re-adjudicated

All 74 parked rows were reread against today's state. 19 can be worked now (3 of those just close), 5 hang on decision 2, and 50 still wait on a real trigger.

### Work now (19)

| Row | What to do now | Why now |
| --- | --- | --- |
| L122 | Close: `unitplan.py check` passes math K s02 and ELA 4 s01 | Fixed by the unit reads |
| L110 | Close: the Calculus, Precalculus and Statistics unit plans passed; rule-2 notes never block | Moot |
| L13 | Close: grade 4 math is a new course with green units; the old pilot stays retired | Superseded |
| L68 | Sensitivity read of Environmental Science unit 5 (Navajo uranium) | **Overdue**: the unit plan was written and greened without it |
| L104 | Add the practice and crosscutting coverage table to science 5, 6, biology and chemistry scopes, then delta reads | **Overdue**: those scopes went green without it |
| L158 | After-core sensitivity and safety reads (capoeira, cumbia, bhangra, Naadam, PE water rescue and others) | Due before the non-core unit plans, which are next |
| L151, L157 | CS and after-core browser checks | Doable now: the PC browser can open what the cloud cannot |
| L32 | Fill edition and rights for 246 of 750 ELA texts from the green unit plans | Before ELA sections start |
| L58 | Count every "to write" ELA text and plan one writing step | Units are green, so the count is final |
| L142 | Restamp or fix the 82 science K-3 days flagged after sign-off | Needed for the science K-3 go-live |
| L42 | Settle the grade 4 math sub-ready count (9 or 18) from its green units | A doc number fix |
| L200 | One teacher note on Economics day 72 (teach before May 1) | One line plus a delta read |
| L38 | Three modules.csv notes and the ccss-math footnoted limits | Tiny |
| L134, L138 | Lint tightening; the plan facts view shows items.csv exits | Small script fixes; SS days now exist |
| L97 | Check what is left of the after-core follow-ups and close | Most done Nov 21 |
| L124 | Fix the earlier-grade source-day render | Rides with the kit work below |
| L89 | You can be the person who reads the health K body-names row and its family note | Needs a person, not a stranger |

The work-now set is about 1.5M to 2M tokens, mostly L68, L104, L158 and L32. I would run it serially, the overdue reads first.

Status, 2026-12-08: the two overdue reads are open and held for planning, not running. L68 is [issue 697](https://github.com/LochLogic/curioclass/issues/697) and L104 is [issue 698](https://github.com/LochLogic/curioclass/issues/698).

### Hang on decision 2, the Codex draft days (5)

L174, L175, L194, L195 and L196 are about materials and scoring on the drafted days (ELA 4, science 4, math K). If the drafts are retired, these close. If the drafts are kept, they are worked when those days are.

### Still waiting on a real trigger (50)

| Wakes when | Rows |
| --- | --- |
| That course or unit is next edited or run | L6, L8, L17, L52, L55, L132, L136, L137, L163, L169, L172, L177, L180, L183, L190, L191, L192 |
| Gate and script debt, by course as touched | L67, L125, L126, L139 |
| Tool work resumes | L11, L39, L108, L111, L114, L120, L131, L148, L152 |
| Before launch or marketing | L18, L70, L101, L117, L118, L119, L129, L140 |
| A person or reviewer | L48, L60, L62, L77, L170, L171 |
| Shelved world languages | L92, L93 |
| At its own stage or only if wanted | L4, L15, L115, L199 |

Three of these could be done now but buy little yet: L52 and L55 (drawing the maps early) and L183 (gating the 220 exit codes in one sweep instead of per unit). The daily triage check, the student-only packet and counting multi-part tasks as one item also stay on hold.

## Owned by other threads

These are open, but another thread closes them. They're listed so nothing falls between threads.

- **Social studies sections** (thread "Green the social studies K-5 section plans"): docs/reviews/ss-sections-open-items-2026-12-08.md. That covers the browser checks (the 1855 Vermont imprint, the Wolcott photo, the nps.gov photo, the 403 pages) and two owner calls (grade 2 day 91 digital entries; s01-E15/E17 maker and place). It also covers SS K key wording rows L181 and L184 to L188, plus the kit retool (key-read.md still says "if unsure, blocking").
- **Funding**: tracked privately, outside the repo (removed from this export).
- **Layer findings** from the math frames (docs/reviews/math-frames-open-items-2026-12-04.md) and unit reads (unit-reads-open-items-2026-12-07.md) are handled at each course's section run. There are two owner items: the science grade 1 photo sets, and the World Geography I offline map tool a progression row names but nobody has built. Recommendation: reword the row to a paper map unless you want the tool.
- **Science grade 2:** three drawn cards (issue #353, outside-ok). **Science K go-live:** progression re-reads and 369 pictures.
