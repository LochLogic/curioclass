# Career education: the standard, made usable

**DRAFT, 2026-11-16. Read cold 2026-11-20 (docs/reviews/prework-career-education-read-2026-11-20.md) and fixed;
second-model read and calibration findings fixed 2026-11-21 (docs/reviews/prework-career-education-fixes-2026-11-20.md).**

Written 2026-11-16 as the subject's pre-work (docs/PRODUCTION-PATH.md, "After the core subjects"; the owed row in
docs/ADOPTION-BAR-SUBJECTS.md, "Before a scope and sequence in this subject"). The model is
docs/courses/social-studies/STANDARD.md. Two courses: Career Exploration (`cte-explore`, one year, typically grade 8) and
Career Pathways (`cte-pathways`, one year, typically grade 10), section 3. Personal finance is not a course: Economics teaches it, lightly
integrated (Cory, 2026-11-14), so it is not planned here.

## The owed row, and where it stands

| Owed | State | Where |
|---|---|---|
| Read the 2024 career-ready practices wording | Done 2026-11-16, from a state's reproduction (the publisher's page was not reachable); described in our own words | data/standards/cte-career-clusters-2024.txt header; section 1 |
| List what a school adds | Done | Section 4 |
| A learner standard for the two courses | Done 2026-11-21: terms read, 130 indicator ids loaded with our own words, each placed (data/plans/later.csv L91) | data/standards/ncdg-2024.txt and ncdg-2024-words.txt; sections 2 and 3 |
| A second state's rubric (the bar's "to firm it") | Owed | docs/ADOPTION-BAR-SUBJECTS.md part 7 |
| Progression gate support | Done 2026-11-21: scripts/progression.py splits ids on the tab, has `cte` in STD_FILES and ANCHOR and requires every learner-goal code through ELECTIVE_FILES; `progression.py check cte` passes (273 rows; 228 after the merge of the grade 10 learner-goal rows, 2026-11-21) | scripts/progression.py; data/progressions/cte.csv |
| Approach page | Approved by Cory 2026-11-21 (Desk q-prework-open-2) | docs/courses/career-education/APPROACH.md |

## 1. The standard and its terms

- **Which:** Advance CTE, Modernized National Career Clusters Framework, 2024 (guidebook June 2025). 14 Career
  Clusters (three cross-cutting: Digital Technology, Management and Entrepreneurship, Marketing and Sales), 72
  Sub-Clusters, and 12 Career Ready Practices, all in data/standards/cte-career-clusters-2024.txt.
- **The practices, 2024:** read 2026-11-16 in North Dakota CTE's copy of the 2024 list (dated 2025-06), because
  careertech.org's PDF is image-only and its practice page did not answer the reader. The twelve, in our words, are
  in the file header: professional contribution, clear communication, critical thinking and persistence, teamwork
  across differences, digital tools and data, resilience, managing time and space, creativity, stewardship of money
  and resources, planning one's own education and career path, environmental and social effects of decisions, and
  applying academic and technical skills. The 2024 list reframes the 2012 practices around the workplace and adds
  example tasks; numbering is by the 2024 order. To do when reachable: check the order against careertech.org itself.
- **Terms:** copyright Advance CTE, no reuse terms on the page (docs/reviews/standards-currency-2026-11-11.md). Cluster
  and practice names may be cited; the practice descriptions are never copied. Pages say "the national career
  clusters" in our own words and never claim alignment approved by anyone.

## 2. What the standard can and cannot do for these courses

The cluster framework says which fields exist and how they group; the practices say what a worker does. Neither says
what a grade 7 student should know or be able to do about planning a career. The bar (part 7) asks for a personal
plan, labor market data, career tasks (resume, interview, portfolio), hands-on work and defended choices.

**The learner goals.** Settled 2026-11-16 (Cory, Desk card q-later-cs-career-library): the National Career
Development Guidelines (National Career Development Association, 2024 revision: three domains, goals and leveled
indicators) are the learner goals, with the clusters and practices as content. Fallback: if its terms bar ids and
our own words, Curio Class writes its own learning goals per course, marked "ours". The fallback is not needed: the
PDF (04/2024, read in text 2026-11-20 and 2026-11-21) has no copyright or reuse notice; NCDA's site legal notice
(read 2026-11-21) reserves all rights in site content and bars reproducing it without written permission, and its
framework page names writing lessons and tracking work by indicator code among the uses. So the ids are kept as
printed and every line about them is ours; no indicator sentence is copied (file headers). The guidelines have
three domains, eleven goals and 228 indicators coded like `CD1.K1`, in three stages (K, A, R) that are not tied to
an age. Its third domain is Social Emotional Learning (four goals, about a third
of the indicators), which the SEL courses already teach. So career education owns the Career Development and the
Academic and Lifelong Learning goals (seven goals), and the Social Emotional Learning goals are leans on the SEL
courses (Cory, 2026-11-21), so their 93 indicators are not in the ids file. The PDF is saved in
S:\CurioClass-sources\career-education\ncdg-2024\ (Cory's yes, 2026-11-21). The 135 Career Development and Academic
and Lifelong Learning indicators are in data/standards/ncdg-2024.txt (130 owned; 5 left out, section 3), with our own
line for each owned one in data/standards/ncdg-2024-words.txt.

## 3. How the standard maps to our courses (recommended, ours)

| Course | Clusters | Practices | Plan and tasks |
|---|---|---|---|
| Career Exploration, typically grade 8 | All 14 clusters surveyed, with a sub-cluster in each studied through real jobs and data | All 12 introduced, each practiced in a task | An interest and strengths inventory, a first education and career plan, a job study with labor market figures, a short interview practice |
| Career Pathways, typically grade 10 | Three clusters per student on the 96-session path or two on the 64-session path, studied at sub-cluster depth: the shared cluster or clusters chosen by the class and one of the student's own through a self-guided packet, narrowing to one sub-cluster and one named job, with its program of study (courses, training, credentials) | All 12 practiced on field tasks | A study in depth of the student's chosen job, a full plan to its first credential, a resume, a mock interview, a portfolio, an applied project from the chosen job's field defended with data |

Settled 2026-11-16 (Cory, Desk card q-later-cs-career-library): each course is one year (Career Exploration in
grade 7 or 8, Career Pathways in grade 9 or 10), at two or three sessions a week. The typical grades are 8 and 10
(see "Course list"); the frames say how many sessions.

**Pathways' width** (Cory, 2026-11-21: go broad, so students see more of what is open to them, even though it is
harder to keep current; Cory, 2026-11-22, Desk q-prog-cte-1: the class studies two clusters together and each
student adds one of their own). Pathways builds field tasks and a dated data sheet for all 14 clusters. Each student
on the 96-session path meets three: two shared clusters the class chooses together, and one cluster of the student's own, any of the other
twelve clusters on the full path or thirteen on the short path, through a self-guided packet. Any of the 72 sub-clusters stays open through its cluster's field tasks, the
packet and the course's task template. Each data sheet carries its date and a line telling the teacher to check the
figures that year. Each training route on a job card is checked against the federal job outlook handbook's typical
entry level for that school year.

**Broad to narrow** (Cory, 2026-11-22, Desk q-prog-cte-1: students should be able to follow their interests from very
broad to narrow jobs; the path is ours, untested). Every student goes from a cluster, to a sub-cluster, to one named
job studied in depth. From any cluster studied on their path the student picks one sub-cluster, then one named job in it,
the job they choose, and studies its tasks, its training route and its pay and outlook figures (each with its source
and year), with one plan step toward it. The full plan (`g10-all2-full-plan`) narrows to that job's first credential,
and the applied project (`g10-prac-12-academic-skills`) takes its problem from that job's field. No job is the default,
and the plan is scored on its reasoning, never on the job chosen.

**Running it with one teacher** (ours, untested). The two shared clusters are taught whole-class: one room on one
field task with one data sheet on the same day. The own-cluster packet is self-guided: the cluster's dated data
sheet, its sub-clusters' field tasks on the course's task template, and the steps of the job study, each with its
model, so a packet stands alone for each of the 14 clusters. The frame sets packet days, when the whole class works
in its own packets at once, and check-in days within them, when the teacher meets each student briefly (the step
done, one figure, the next step, logged on the packet's check-in line). Skill days (resume, interview, the plan) and
the applied project are whole-class. On the 64-session short path the class studies one shared cluster instead of
two and keeps the own-cluster packet, chosen from the other thirteen. On either path compare at least two jobs, chart their data and select one job from a studied cluster. A frame may change the split with a reason.

**Course list** (settled by the expert reader, 2026-11-20). Two courses: `cte-explore` (grades 6 to 8 in the
catalogue, typical grade 8) and `cte-pathways` (grades 9 to 12, typical grade 10). The catalogue's typical grades are
set to 8 and 10 (Cory, 2026-11-21, Desk q-fix-career-1); a frame may place a course a year earlier with a reason
(section 7). Personal finance is
not a course (Economics, 2026-11-14). The progression file is data/progressions/cte.csv (subject code `cte`). The
catalogue's six personal finance topics sit with Economics (grade 12, strand Personal Finance, ids kept) and the
subject description no longer names personal finance. The five money tool topics tagged to Exploration (three
personal finance, two economics) stay in Exploration as tool topics no Exploration day leans on (Cory, 2026-12-02).

**Ownership** (settled by the expert reader, ours, untested). The progression has one row per owned item. For the gate,
a course's owner grade is its typical grade (Exploration 8, Pathways 10), as health and physical education use the
span's last grade; the frame may place a course a year earlier with a reason. Exploration owns the 14 clusters and 14 named
sub-clusters, one per cluster, fixed in the frame (Cory, 2026-11-21: a smaller number here, as long as breadth is
given somewhere). Pathways gives the breadth: it owns the other 58 sub-clusters, each met through its cluster's field
tasks and data sheet, so no sub-cluster is excluded (Cory, 2026-11-21). Owned here
means the course supplies each sub-cluster's teaching, task and check for the students who meet its cluster, shared
or through the packet; one student meets the sub-clusters of the clusters studied on their path ("Pathways' width"), and the course
page says so. The 12 practices
are owned by Exploration, where each is first taught in a task, and Pathways carries each as a `~` row with the field
task that practices it at higher demand. Placement rule for the learner goals (Cory, 2026-11-21, Desk q-fix-career-1),
the same rule as for the 12 practices: each 2024 National Career Development Guidelines indicator is owned in the course where it is first taught (Exploration, grade 8, or Pathways, grade 10), carried
in Pathways as a `~` row where Exploration owns it, and an indicator written only for adults already at work is left
out with a reason (section 5).

**Units in Exploration** (settled by the expert reader, 2026-11-21, ours, untested). The 14 clusters are grouped into
five cluster units of two to four clusters each, so each unit's closing days (APPROACH.md) are spent once per group,
not once per cluster: cross-cutting (Digital Technology, Management and Entrepreneurship, Marketing and Sales); making
and building (Advanced Manufacturing, Construction, Supply Chain and Transportation); land and energy (Agriculture,
Energy and Natural Resources); serving people (Education, Healthcare and Human Services, Hospitality, Events and
Tourism, Public Service and Safety); money and creative work (Financial Services, Arts, Entertainment and Design). A
frame may regroup with a reason. Each cluster row's study ends with a plan line the cluster changed; the unit's plan
day holds them.

**Learner goal placement** (ours, untested, 2026-11-21; ids in data/standards/ncdg-2024.txt). Of the 135 indicators,
Exploration owns 66, Pathways owns 64 and 5 are left out. The pattern: knowing (K) in Exploration; doing (A) in
Exploration where its tasks do it (the first plan, the job study with dated figures, the short interview practice),
else Pathways; judging (R) in Pathways, except re-examining goals, which Exploration's plan days do.

- **Exploration owns (66):** CD1.K1, A1, K2, A2, K3, R3, K4, K5, A5; CD2.K1, A1, K2, A2, K3, A3, K4, A4, K5, K6, K7,
  K8, K9, A9; CD3.K1, A1, K2, A2, K3, A3, K4, A4, K5, A5, K6; CD4.K1, K2, K3, A3, K4, K5, K6; CD5.K1, K2, K3;
  ALL1.K1, K2, A2, K3, A3, K4, A4, K5, A5, K6, A6, K7, K8; ALL2.K1, K2, K3, A3, K4, A4, K5, K6, K7.
- **Pathways owns (64):** CD1.R1, R2, A3, A4, R4, R5; CD2.R1, R2, R3, R4, A5, R5, A6, R6, A7, R7, A8, R8, R9;
  CD3.R1, R2, R3, R4, R5, A6; CD4.A1, R1, A2, R2, R3, A4, R4, A5, R5, A6, R6, K7, A7; CD5.A1, A2, A3; ALL1.A1, R1,
  R2, R3, R4, R5, R6, A7, R7, A8, R8; ALL2.A1, R1, A2, R2, R3, R4, A5, R5, A6, R6, A7, R7.
- **Carried:** every one of the 66 Exploration indicators is a `~` code in Pathways, on the Pathways row of the same
  goal (one row per goal per grade, with owned and `~` codes together), with the field task or plan step that uses it
  at higher demand; the handoff notes say grade 9 is skipped (as for the practices).
- **Left out, adult-only (5):** CD3.R6 (it judges what holding a job uncommon for one's group has done to a career,
  so it needs someone employed in one); CD4.R7 (it judges how a person has presented themselves inside a workplace
  they already work in); CD5.R1, CD5.R2, CD5.R3 (each judges the results of one's own career management over years
  against social, economic or hiring change, which a student does not yet have). Their A-stage partners stay in
  Pathways as plan work.
- **Notes:** CD2.A6 (experience shaping a choice) is answered from school or work, or for an invented worker, never
  from family circumstances (section 6). ALL1.K4, A4 and R4 name "learning style"; our lines teach the strategies
  and conditions that help a student learn, with no fixed learning-style label.

**Handoffs** (ours, untested). Each Pathways `~` practice row assumes Exploration's row for that practice, each
Pathways sub-cluster row assumes its cluster's row in Exploration, and each Pathways learner-goal row assumes the
Exploration row of the same goal, with the matching `hands_on` at the other end. The
handoff skips grade 9 because no career education course owns there; each such row's notes say so.

**The gate.** scripts/progression.py checks this subject: ids are split on the tab only, the cluster file is the
anchor, and every code in ncdg-2024.txt must be owned by a row.

Data the courses use: the US Bureau of Labor Statistics Occupational Outlook Handbook and wage data (public domain,
credit asked) and the O*NET database (CC BY 4.0, with its required attribution in the credit line only). See the scout.

## 4. What a school adds (quality that lies outside materials)

The course page says this plainly. A school adds:
- **People:** guest speakers, workplace visits, job shadows, internships or other work-based learning, and a counselor
  for one-to-one planning.
- **Its own context:** its state's programs of study, local labor market figures, its state's required plan (many
  states mandate an individual career and academic plan, often in a state system), dual-credit and credential offers.
- **Equipment and safety:** any field lab (tools, kitchens, shops, clinical kits) and the safety training it needs.
  Curio Class supplies simulations and paper tasks, not equipment.
- **Student organizations** for the field, if it has them.
- **Time:** a period or advisory slot the course runs in.

## 5. What is left out, and why

- Technical courses inside one cluster (a welding or nursing course): not on the course list, and the bar's part 7
  notes the framework "would not fit a technical one".
- Personal finance (Economics, 2026-11-14). Economics comes later (grade 12), so practice 9 is taught here as looking
  after an employer's money and materials and comparing a wage with costs, with the grade 7 math leans in section 7,
  and leans on no Economics row.
- The older 16-cluster framework (superseded; noted in the file).
- Learner-goal indicators written only for adults already at work: CD3.R6, CD4.R7, CD5.R1, CD5.R2, CD5.R3, each with
  its reason (section 3, "Learner goal placement"). The guidelines' Social Emotional Learning goals are leans, not
  owned (section 2).
- Sensitive activities a school, family or student 18 or older may leave out (Cory, 2026-11-21, Desk q-fix-career-1), as for SEL, physical education
  and the arts: a session or packet step on a sensitive sub-cluster (Military and National Security, Behavioral and Mental Health,
  Emergency Response, Judicial Systems, Public Safety, Resource Extraction). Every cluster has other sub-clusters, so
  the note goes to the family, or directly to students 18 or older who make their own choice, before the activity. Offer another task in the same cluster and continue the other sessions. The course page and family note
  name the omitted skill ID as unclaimed for the affected student or class. School rules apply.

## 6. Sensitive ground

No task asks a student about their own family income, immigration or work status, a criminal record or their health.
Job models use invented workers drawn from many groups, and a student's own resume uses a school address or none.

- **Pay and background:** pay and job gaps by sex and race are shown with a dated source, never as a verdict on a
  person; real workers from many groups counter stereotypes; first-generation, rural and tribal students, and students
  who care for family or already work, are planned for.
- **Disability at work:** disabled workers shown doing the work, with workplace rights stated plainly.
- **Paths:** no route is the default (apprenticeship, a certificate, two-year or four-year study, starting work, the
  military). The military is one real route with its costs and returns, neither promoted nor condemned, with no
  recruiter material on a student page; a teacher-page note says the school's own policy governs recruiter visits
  (Cory, 2026-11-21).
- **Clusters that touch other subjects:** Behavioral and Mental Health (health's ground), Emergency Response and
  Judicial Systems and Public Safety (violence, force, trauma), Resource Extraction (a live public dispute),
  Entrepreneurship and Regulation (political). Financial Services is taught as a cluster like any other (its jobs,
  training and tasks); only personal finance is Economics'. Environmental Protection is a needed field, not sensitive
  ground, and is taught like any other (Cory, 2026-11-22, Desk q-prog-cte-1).
- **Views on environment and resources** (Cory, 2026-11-22, Desk q-prog-cte-1): students' own views on environmental
  and resource questions are respected; no student is put down or graded for their personal views; tasks judge
  reasoning and evidence, not which side a student takes. The Environmental Protection and Resource Extraction rows
  apply it.
- **If a student tells you something** (Cory, 2026-11-21, Desk q-fix-career-1): every section on Behavioral and
  Mental Health, Emergency Response, Judicial Systems or Public Safety, and every section of the pay-gap unit (the
  unit that holds g8-cd3-6-uncommon-jobs, with g8-cd2-7-stereotypes and g8-cd3-5-open-jobs; in Pathways
  g10-cd3-a6-uncommon-in-plan), carries
  health's steps on its teacher page (docs/courses/health/APPROACH.md, "If a student tells you something"), as SEL,
  physical education and the arts do.
- **The family note's question** (Cory, 2026-11-21, Desk q-fix-career-1): the question about a person's own work may
  be asked of a family member or instead of any trusted adult, answered for an invented worker, or answered from a
  public interview or profile, so no student is made to reveal a family's work status (APPROACH.md, unit field 9).
- **Interview and resume tasks:** no question an employer may not lawfully ask, and no mock interview that asks a
  student something private.
- **Hands-on tasks:** on paper or a simulation unless the school adds the lab; the unit's tools line names the safety
  step.

**Reads.** Every unit gets the fresh-agent sensitivity read (docs/pipeline/briefs/sensitivity-read.md, kind
`sensitivity`). Units on the Military and National Security, Behavioral and Mental Health, Judicial Systems, Emergency
Response, Public Safety and Resource Extraction sub-clusters, the pay-gap unit and any unit
that shows disabled workers, name that community or topic in the read's community slot.

## 7. Cross-subject leans

Exploration is placed in grade 8 for the gate, so it may lean on grade 7 and 8 core rows; Pathways is placed in grade
10 and may lean on grade 9 and 10 rows. A frame that places Exploration in grade 7 or Pathways in grade 9 swaps
each later-grade lean for its row of that grade (`e7-informative-writing`, `e7-revise-purpose-audience`,
`e7-present-salient`, `e7-collab-discussion`; `e9-w-informative`, `e9-sl-presentation`) and treats the grade 7 math
rows as taught alongside, not before. A resume or a cover letter is informative writing aimed at a reader, not one
of the writing standards' own text types.

- **ELA:** `e8-informative-writing` and `e8-revise-purpose-audience` (resume lines, an email to an employer),
  `e8-present-reasoning` (an interview answer), `e8-collab-discussion`, `e10-w-informative`, `e10-sl-presentation` (a
  portfolio defense).
- **Math:** `m7-percent-problems` and `m7-unit-rate-fractions` (wages, a budget), `m7-compare-populations` (reading a
  data display); `alg1-data-displays`, `alg1-percent-change-interest` and `alg1-correlation-causation` (Pathways),
  and the grade 7 rows above as prerequisites.
- **Social studies:** `ss8-public-budget` (reading public budget and price data). No grade 8 or grade 10 social studies
  row teaches labor markets (that is grade 12 Economics), so the course teaches what it needs of them from its own
  dated data sheets.
- **Computer science:** for the Digital Technology cluster, `g7-viz-choices`, `g8-relationships` and
  `g8-investigation-summary` (Exploration); `g9-data-dictionary`, `g10-visual-data`, `g9-optimize-procedures`,
  `g10-breach-causes` and `g10-career-skills` (Pathways).
- **Library:** judging a source by lateral reading: `library:g6-lateral-reading` (the method) and
  `library:g8-news-lateral` (Exploration), with `library:g8-research-product` (running a research cycle, for finding information);
  `library:g9-lateral-method`, `library:g9-source-log`, `library:g10-lateral-machine-text`, `library:g10-synthesis-map`
  and `library:g10-database-deep` (Pathways).
- **SEL:** self-knowledge, goals, teamwork and decisions: `sel:g8-sa-what-interests-me`, `g8-sa-my-strengths`,
  `g8-sa-who-i-am`, `g8-sa-i-can-try`, `g8-sa-skills-grow`, `g8-sa-snap-judgments`, `g8-sm-set-goal`,
  `g8-sm-plan-and-tidy`, `g8-sm-stay-on-task`, `g8-rel-teamwork`, `g8-rds-careful-thinking` and
  `g8-rds-who-is-affected` (Exploration); `g10-sa-what-interests-me`, `g10-sa-i-can-try`, `g10-sa-skills-grow`,
  `g10-sa-snap-judgments`, `g10-sm-set-goal`, `g10-sm-plan-and-tidy`, `g10-sm-stay-on-task`, `g10-rel-teamwork`,
  `g10-rel-different-ways`, `g10-rds-careful-thinking` and `g10-rds-who-is-affected` (Pathways).

Every lean in data/progressions/cte.csv was checked 2026-11-21 against its owner grade (52 distinct rows, each taught
at or before the leaning grade; docs/reviews/progression-career-education-2026-11-21.md).
