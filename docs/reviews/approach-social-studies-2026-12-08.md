# Cold read: docs/APPROACH-SOCIAL-STUDIES.md (first draft, 2026-12-08)

Reader: the curriculum expert (docs/agents/EXPERT.md), fresh agent, 2026-12-08. Read against the lens, STANDARD.md,
the social studies part of ADOPTION-BAR-SUBJECTS.md, UNIT-PLAN.md, APPROACH.md, all 16 social studies frames, the
days.csv and sources.csv files of the social studies courses, and a sample of unit and section plans (kindergarten
s01, u01-2, u03-2, u04-1, u05-1; grade 1 u05-1; grade 2 frame, s05, u05-4, u06-1, u06-2; grade 3 frame, s05; US
Government and Politics frame and s02; the informed action rows of US History I and II and World History II). Every
outside source the page cites was opened today.

## Verdict

The page is sound in shape and mostly true to the done work: the inquiry arc, sourcing, two accounts, hard history,
family privacy and the paper path are described as the plans actually do them, and the research is reported
honestly, with its limits. The biggest risk is that five of its rules are stated more widely or more narrowly than
the done work keeps them (fluency days, model withdrawal, the sensitivity read, the own-state method, informed
action), so a later reader would fail green plans against this page or let through what the bar forbids. The one
change that matters most: rewrite the "Models carried" rule so it says what the plans do (withdrawal named on the
unit plan, and in a section only where it falls there), since about half the K to 5 section plans would fail it as
written.

## Findings, most serious first

### FIRM

**1. The model rule is one half the K to 5 section plans fail.** FIRM. Confidence: firm.
- Text: "*Rule:* a section plan says which model it carries, who holds it on each day, and the day the help is
  withdrawn (principle 3)."
- Evidence: 93 of the 190 K to 5 section plans mention a withdrawal at all; 97 do not. Kindergarten u03-2 says of
  the perspective routine "it is not withdrawn here"; kindergarten u04-1 and grade 1 u05-1 carry models with no
  withdrawal day. The withdrawal is named on the unit plan instead (kindergarten s01 field 2: "Withdraw
  teacher-supplied reasons on 9"; grade 3 s05: "Withdraw the strip, cause chart and claim frame on 119"). UNIT-PLAN
  rule 12 sets no social studies fill. The rule is copied from APPROACH.md principle 3, but the owner's constraint
  is that this page say what the done work does.
- Cost: a section reader would fail 97 green plans on a rule they were never written to.
- Change: "*Rule:* a section plan names the models it carries and who holds each on each day (field 6, "Who holds
  it"); the unit plan names the day each support is withdrawn (field 2), and a section names it when that day falls
  inside it. A model may run on past its unit when the frame's table carries it on." If the owner wants every
  section to name a withdrawal day, list it under "Open questions", applied to days not yet written.

**2. Fluency days are not only in grades 3 and 4.** FIRM. Confidence: firm.
- Text: "Grades 3 and 4 also mark some days fluency: practice and review of map and other skills already taught."
- Evidence: days.csv rows with kind Fluency: grade 3 (12), grade 4 (10), World Geography and Ancient Civilizations I
  (7), World Geography and Ancient Civilizations II (10), Civics (1, day 65), US History II (3) and Psychology (1).
  They cover timelines drawn to scale, supply and demand, time zones, Latin and Greek roots, the civics test
  questions and review before an assessment, as well as maps.
- Cost: a reader of a grade 6, 7, 8 or 12 plan would flag green fluency days as wrong.
- Change: "Some courses (grades 3, 4, 6, 7 and 8, US History II and Psychology) also mark days fluency: practice and
  review, without time pressure, of skills already taught (maps and location, timelines, supply and demand, word
  roots, review before an assessment)."

**3. The sensitivity read is narrower on the page than in the work.** FIRM. Confidence: firm.
- Text: "Every unit with Native or hard-history content gets the fresh sensitivity agent's read after it studies the
  community's own published voice (FOUNDATION section 7)."
- Evidence: all 16 social studies frames say "Every unit gets the fresh sensitivity agent's read", at the unit plan
  and again at the days; bar item 12 says "the fresh-agent sensitivity read covers every unit" and fails a unit with
  "no sensitivity read on record". The grade 2 frame names what the agent studies for units with no hard history
  (maps, climate and borders, read for accuracy and fairness).
- Cost: a writer would skip the read on a unit about rules, money or maps, which the bar then fails.
- Change: "Every unit gets the fresh sensitivity agent's read, at the unit plan and again at the days; for Native or
  hard-history content the agent first studies the community's own published voice (FOUNDATION section 7; bar
  item 12)." The lens says the narrower thing; list it for the lead so the lens is aligned when next edited.

**4. The own-state rule asks more than kindergarten to grade 2 do.** FIRM. Confidence: firm.
- Text: "Where the anchor names Massachusetts, the course teaches the student's own town, state, region and Native
  nations, with worked examples from several states and a link to the state's own standards (bar item 13)."
- Evidence: bar item 13 asks for several states and a link to the state's standards only where the anchor teaches
  its own state's government ("your state", 8.T6) and in the replaced grade 3 year. The kindergarten and grade 1
  frames use "two or three example states" with no link; the grade 2 frame asks "when families came to this town
  or state" with the student's own region, no several-state examples and no link. Grade 3, Civics and US Government
  carry the links.
- Cost: kindergarten to grade 2 plans fail a rule the bar does not set.
- Change: "No state's history is taught as every student's. Where the anchor names Massachusetts, the course teaches
  the student's own place instead (its town, state, region and Native nations). Where it teaches a state's
  government or history as a topic (the replaced grade 3 year, "your state" in grade 8, and US Government), it
  works examples from several states and links each state's own standards (bar item 13)."

**5. The informed action count drops the bar's civics limit.** FIRM. Confidence: firm.
- Text: "*Rule:* once a year per course, up to three times only where one action cannot teach and check the course's
  action indicators (bar item 8)."
- Evidence: bar item 8 (Cory 2026-11-15, later.csv L44): a second action only where one cannot teach and check the
  indicators, "and a third only in a civics course, where action is the content; never to fill time." Every one of
  the 13 frames with an action runs it once.
- Cost: a scope writer could add a third action to a history course and cite this page for it.
- Change: "*Rule:* once a year per course (every course does so today); a second only where one action cannot teach
  and check the course's action indicators, and a third only in a civics course (bar item 8)."

**6. "A student may record a reasoned choice not to act" is not true of every course.** FIRM. Confidence: firm.
- Text: "A student may record a reasoned choice not to act; no visible change is needed for the action to count."
- Evidence: the choice not to act is written into US History I (frame line 15, s08 day 137), US History II (s12 day
  157) and World History II (frame line 14, s11 day 154). The US Government and Politics frame (unit 9) lets a
  student decline public identification, public speaking or advocacy but says the student "still completes a
  chosen, safe civic action". Kindergarten to grade 5 actions are class actions, chosen and carried out by the class.
- Cost: a Government plan would be failed, or a Government teacher would let a student skip the course's one action.
- Change: "In the history courses of grades 11 and 12 and World History II, a student may record a reasoned choice
  not to act; in US Government a student may decline public speaking or advocacy and still completes a safe chosen
  action; in kindergarten to grade 5 the action is the class's. No visible change is needed for an action to count."

**7. C3 page numbers look one page low, and "page 29" does not hold the quote.** FIRM. Confidence: likely (two reads
of the same PDF text through the fetch tool, footers following each phrase; confirm with pypdf before editing).
- Text: "(C3, pages 6 and 29)"; "(C3, page 16)"; "(C3, page 22)"; "(C3, page 17)" for "not all sources are equal".
- Evidence: in the 2017 PDF (and the district copy, same text), "individual state leadership will be required to
  select appropriate and relevant content" sits on printed page 7, once; the four dimensions open the Inquiry Arc on
  page 17; "Compelling questions focus on enduring issues and concerns" is on page 23; "intellectually honest" is
  on page 17 (correct in the draft); "not all sources are equal" (the full phrase is "not all sources are equal in
  value and use"), "sources do not, by themselves, constitute evidence" and "select to support claims and
  counter-claims" are on page 18. Page 29 is the opening of Dimension 2 and the fetch found no second instance of
  the quote.
- Change: pages 7, 17, 23, 17 and 18, after one pypdf check, written "PDF page (printed page)" as EXPERT.md asks;
  drop "and 29" unless the check finds the sentence there.

**8. Open question 2 rests on a misreading of Guiding Principle 8.** FIRM. Confidence: likely (two targeted reads of
the 2018 PDF).
- Text: "Massachusetts Guiding Principle 8 asks for current events and news literacy in every grade."
- Evidence: Guiding Principle 8 (pages 15 to 16) says history and social science education "incorporates the study
  of current events and news/media literacy"; its only grade reference is to the "News/Media Literacy standards for
  grade 8 and high school". No "every grade", "all grade levels" or early-grades phrase appears in it.
- Cost: the owner would weigh a question on a requirement the anchor does not make.
- Change: "Guiding Principle 8 names current events and news/media literacy as part of the subject and places its
  news literacy standards in grade 8 and high school; it does not say which earlier grades take up current events."
  Keep the question, with the recommendation as written.

### SOFT

**9. The page does not set how social studies practices over time (principle 7).** SOFT, but the first to do.
Confidence: firm.
- APPROACH.md principle 7 says "How (a warm-up, a notebook, a return to a text) is set by the subject page." This
  page is silent. The done work does it four ways: a retrieval task inside a day for a row used the year before or
  earlier that year (days.csv `retrieves`, UNIT-PLAN field 4; grade 3 s05 days 90, 91, 98, 113), the warm-up and
  section field 8, fluency days, and models carried on across units and grades.
- Change: add a short paragraph "**Practice that returns (principle 7).**" naming those four, and that a row last
  used two or more grades back gets a readiness check instead (UNIT-PLAN field 4).

**10. Open public questions are only covered by what not to do.** SOFT. Confidence: firm (Brookings, Massachusetts
page 12, the done work).
- Text: "*Rule:* a class vote or deliberation is on a real class or local choice, never a contested public issue the
  course picks."
- The rule is true of the work (WGAC II and Civics deliberate on class or school questions; US Government s02 uses an
  invented youth-council case). But Pace, Soto-Shed and Washington argue that open controversial questions should be
  taught and discussed as open, and the done work does teach them: US Government unit 4 argues the limited-government
  movement "with equal sources", unit 7 argues a world issue against opposing views, Economics takes "debates from
  economists on more than one side; no party's policy presented as settled", US History I day 152 debates the League
  from period positions. As written, the paragraph cites Brookings for the line on settled questions and leaves out
  its main advice, so a reader may think the page forbids public controversy.
- Change: add "Open public questions (where informed people disagree on values or policy) are taught as open:
  sources from more than one side, the student's position their own, scored on reasoning, not side. Settled
  questions are taught as settled. A class vote is on a class or local choice." Cite the Brookings piece for both
  halves.

**11. Court rulings are not "settled facts".** SOFT. Confidence: likely.
- Text: "The values rule draws the same line: where a court has ruled or backed sources settle a fact, the unit
  teaches it as settled."
- Brookings' "empirically settled" is about empirical questions (its example is climate change). A ruling settles
  what the law is; US Government reads Youngstown "in majority and dissent and argued", and the page itself says the
  student's view stays the student's.
- Change: "Where backed sources settle a fact, the unit teaches it as settled; where a court has ruled, the unit
  teaches the law as the court decided it (values rule a), and students may argue from the opinions whether it was
  right."

**12. Missing pieces of the discipline a reviewer would look for.** SOFT. Confidence: firm (lens, bar items 4 to 6).
- Subject words (bar item 6): the plans teach named words in context ("Teach century, colony, alliance ...", grade 3
  s05). Add one sentence and rule: each unit names its subject words, taught with pictures or in context and used
  again.
- Historical thinking's named parts (lens: causation, continuity and change, perspective, context, chronology) and
  the reasoning of geography and economics (bar item 4): the page gives geography and economics one sentence and
  names historical thinking only through the models list. Add two sentences tying the models to these parts.
- Writing that builds from short to long and short research recurring (bar item 5; lens scope error): add to the
  claims paragraph.

**13. How a social studies day opens (principle 4) is not set.** SOFT. Confidence: likely.
- APPROACH.md principle 4 makes teaching first the default in grades 2 to 5 "unless the subject page says otherwise".
  The plans open each unit's first day with a hook (kindergarten s01 day 1, twelve minutes; grade 3 s05 day 90) and
  teach first on other days (kindergarten u05-1 "Teaching first"). Change: one sentence: a unit's first day opens
  with a short hook that raises the compelling question; other days teach first; section field 6 gives the minutes.

**14. Psychology is not mentioned.** SOFT. Confidence: firm.
- "Social studies has two standards" is true of the core; Psychology (STANDARD.md section 4) runs on APA 2022, and
  the lens adds a psychology error (a study taught without its sample and replication record). Change: one sentence
  naming psychology's standard and that rule, or a line saying the page covers the fifteen core courses and
  psychology follows its frame.

**15. The check set for grades 9 to 12 is incomplete.** SOFT. Confidence: firm.
- Bar item 10 and STANDARD.md section 3 add the college-level course frameworks for grades 9 to 12, with the
  Educating for American Democracy Roadmap, CEE 2010 and Geography for Life as references. Change: add "and for
  grades 9 to 12 the college-level course frameworks", and say the comparison table sits in unit field 10 (where
  kindergarten s01 has it).

**16. Wrong field pointer for supports.** SOFT. Confidence: firm.
- Text: "A student is never moved to a different goal (UNIT-PLAN field 9)." Unit field 9 is the family note; the line
  is section plan field 9 ("Not here: a different goal for some students"). Change: "(section plan field 9)".

**17. The claim-scoring sentence reads wider than field 5.** SOFT. Confidence: likely.
- Text: "the writing is taught, practiced with written feedback, and scored only on a later day (UNIT-PLAN field 5)".
  A busy writer could read this as "no claim is scored on the day it is written", which the end-of-unit assessment
  does. Change: "work from the day a skill is first taught is practice; a part scored from work made on an earlier day
  counts only after written feedback and a chance to revise (UNIT-PLAN field 5)."

**18. Smaller source points.** SOFT. Confidence: firm.
- "Its editors write that simulations 'can harm vulnerable children'": the piece has one byline, Bell, managing
  editor of Teaching Tolerance (the table has it right). Change to "Its managing editor writes".
- "teachers show 'enslaved people resisted'": the source's phrase is "resisted in other ways" (learning to read,
  "jumping the broom"), after a sentence on escape. Quote "resisted in other ways" with that context, or paraphrase.
- Reisman: "the coach was the researcher" is close; the paper says the author designed the materials, trained and
  observed the teachers, and that the design "confounded teacher training and teacher observation with the
  curricular intervention" (page 103). Use those words. The effects (historical thinking, transfer, factual
  knowledge, reading comprehension) are right.
- WWC: the one significant result (MAP reading comprehension subtest) is listed under supplemental findings. Add
  "a supplemental finding".
- Tyner and Kabourek: correct (ECLS-K:2011, time averaged across grades 1 to 5, about 15 percent of a standard
  deviation for 30 minutes a day, page 24; not randomly assigned, page 16). Swap the dev.fordhaminstitute.org
  address for the public fordhaminstitute.org one if it serves the same file. Worth adding that the same study found
  extra ELA time not associated with reading gains, which is why the finding is noticed.
- Massachusetts: the Guiding Principles run pages 13 to 17, not 13 to 16 (the table).
- Library of Congress: the page's order is observe, reflect (with "What questions does it raise?"), then speculate
  about the creator, context, purpose and audience; it implies but never states that observing comes first. Open
  question 3 should say "implies".

**19. House style.** SOFT. Confidence: firm.
- No em dashes, "Curio Class" never shortened, US spelling: all clean. Three lines run well past the page's wrap
  (lines 34, 92 and 117); rewrap. "the owner" and "Cory" are both used; pick one for the page.

## What is right and should not be touched

- The opening contract ("describes ... adds no new rule"; gaps go to the owner) and "Where the social studies
  evidence is thin": honest and correctly sized.
- The reading-comprehension paragraph: the Tyner and Kabourek and WWC claims are reported accurately with their
  limits, and "We do not claim social studies raises reading scores" is the right line.
- The C3 and Massachusetts quotes themselves (all wording checked; only page numbers are off).
- The grade 2 two-witness example and the grade 3 explorer example: both are in the green plans as described
  (grade 2 s05 and u05-4 days 68 to 69; grade 3 frame unit 5 and s05). The 138 unit plans (45 K to 5, 93 grades 6 to
  12) and the 1,858 K to 5 source rows both count out.
- Hard history, personal and family information, and the paper path: match the frames and the sampled plans.
- Open questions 1, 3, 4 and 5: real gaps, correctly framed as owner calls that reopen nothing green.

## What it could not judge

- The C3 page numbers rest on the fetch tool's reading of page footers; a pypdf extraction (no shell in this run)
  would settle them.
- Whether every one of the 1,858 source rows has a filled rights, difficulty and reason cell: spot-checked only; a
  script count would settle it.
- Whether all 93 grade 6 to 12 unit plans keep the field 2 contents the page lists: only US Government s02 was read
  among them.
- No `plan.py defect` rows were logged: this is an approach page, not a course plan, and the run had no shell.

## Sources

- C3 Framework, NCSS, 2013, revised 2017: https://www.socialstudies.org/sites/default/files/c3/c3-framework-for-social-studies-rev0617.pdf
  and the district copy https://www.lacoe.edu/content/dam/lacoeedu/documents/curriculum-instruction/hss/c3-framework/C3%20Framework%20Social%20Studies%202018.pdf
  (quotes and page numbers, findings 7 and 18).
- Massachusetts History and Social Science Framework, 2018: https://www.doe.mass.edu/frameworks/hss/2018-12.pdf
  (Guiding Principles 7 and 8, page 12, Practice Standard 7; finding 8).
- Tyner and Kabourek, Fordham, 2020: https://dev.fordhaminstitute.org/sites/default/files/publication/pdfs/09242020-social-studies-instruction-and-reading-comprehension.pdf (effect, data, caveat).
- WWC review of Kim et al. 2022: https://ies.ed.gov/ncee/wwc/Study/90650 (rating, domains, the one significant
  finding).
- Reisman 2012: https://s3.amazonaws.com/fi-courses/dldl/unit_1/Reisman%202012.pdf (sample, design, limits, page 103).
- Digital Inquiry Group: https://www.inquirygroup.org/history-lessons (the four moves and "central historical
  question"; confirmed).
- Library of Congress: https://loc.gov/programs/teachers/getting-started-with-primary-sources (order of analysis,
  "copyright status").
- Learning for Justice, Teaching Hard History K to 5 introduction:
  https://www.splcenter.org/learning-for-justice/frameworks/teaching-hard-history/k-5-framework-introduction/
  (the three quotes; "too, were enslaved" is a rhetorical question about readers' own schooling).
- Bell, "Another Slavery Simulation": https://learningforjustice.org/magazine/another-slavery-simulation-we-can-and-must-do-better (byline, quote).
- Pace, Soto-Shed and Washington, Brookings, 31 January 2022: https://www.brookings.edu/articles/teaching-controversial-issues
  (both quotes; its advice on open issues, finding 10).

## Confidence

Given on each finding above.

## Settled by the expert

None. No item-level choice was needed.

## For the source list

None of these is in docs/APPROACH-SOURCES.md yet; each opened by automated read on 2026-12-08: the Fordham report
(dev host address works), the WWC study page 90650, the Reisman 2012 course copy, the Library of Congress getting
started page, the Learning for Justice K to 5 introduction (splcenter.org address), the Bell article
(learningforjustice.org address; the splcenter.org copy refused per the draft), the Digital Inquiry Group history
lessons page and the Brookings piece (dated 31 January 2022). The LACOE copy of C3 returns the same text as the
NCSS PDF.

## For the lead

- The lens (docs/agents/lenses/social-studies.md) says the sensitivity read is for "Native and hard-history content";
  the bar and every frame say every unit. Align the lens when it is next edited (finding 3).
