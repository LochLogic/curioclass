STATUS: FAIL
RIPPLE: yes (days 34, 35, 38, 42, 43 and 45, associated retry materials, and the assessment error register)

# Independent read of section 3.1, Making and building

**Course:** Career Exploration, grades 6 to 8  
**Scope:** Days 31 to 45, section plan and all 39 supporting pieces.

The three field tasks form a coherent unit. The numerical assessment keys hold, the occupational figures match their sources, and students have identifiable individual evidence throughout. The failures concern answer disclosure, a missing dependency on the shorter path, inconsistent assessment instructions and incomplete repair coverage.

File references below are relative to `docs/courses/career-exploration-grades-6-to-8/`, `courses/career-exploration-grades-6-to-8/u03-1/` and `data/plans/career-exploration-grades-6-to-8/`, as applicable.

## FIRM faults

### 1. Two supposedly fresh retries disclose their answers beforehand

**Locations:** `u03-1.md` lines 114, 127, 134, 236 and 296. `returns.md` lines 32–33 and 47–48. `keys.md` line 30.

Field 4 instructs the teacher to show the contrast for two minutes, then give a fresh retry.

- The day 38 contrast explicitly supplies the answer to a requirement of 52.1 lengths. The retry gives 47 plus 5.1 feet and asks students to choose between 52 and 53. The calculation and purchasing decision have already been supplied.
- The day 43 contrast supplies studying drafting to learn to read plans. The retry asks for a likely outcome of joining a drafting club. The teacher key repeats reading plans.

Both permit a remembered answer in the very repair intended to establish whether the student can correct the mistake.

**Exact fix:** Retain the contrasts and replace the two retry cases. For day 38, use 46 feet plus 8.4 feet, comparing 54 and 55 feet. Key 55 because 54 falls short of 54.4. For day 43, ask for a likely result of joining an audio editing club. Accept practicing how to cut and join recordings or another plausible outcome. Update the concealed keys and corresponding day references.

### 2. The nine-meeting route lesson depends on a job card students have yet to make

**Locations:** `u03-1.md` lines 273, 332–339. `grid.md` lines 26–36. `shipping.md` lines 20 and 28. `materials.csv` lines 127–128 and 143–144.

Day 41 requires students to read one job card from each cluster and connect its training route to a school result. The grid specifically requires the aircraft mechanic card.

On the nine-meeting path, this work moves to day 35, meeting 3. The aircraft mechanic profile and card are introduced on day 38, meeting 5. The shorter-path instructions move the routes lesson without bringing that evidence forward. The grid supplies the route label itself, so a student can complete its matching exercise without performing the required third job-card reading.

**Exact fix:** In the day 35 shorter-path directions, explicitly issue a preview copy of Dee's aircraft mechanic profile and its partially completed job card alongside the inspector and electrician cards. Require students to locate the training evidence on all three before matching the openings. Retain the full transport comparison on day 38. Identify the preview in the materials instructions.

### 3. The day 45 repair set cannot address two assigned assessment errors as written

**Locations:** `u03-1.md` lines 42, 45, 126–127 and 312–314. `repair.md` lines 25–38 and 50–55. `keys.md` lines 36–40 and 46–50. `items.csv` lines 124 and 127.

The plan requires an independent retry of the missed action on a parallel case. Two assigned priorities lack that opportunity.

- **Item 9, error J.** The assessment requires four distinct next steps with likely results. The Choices repair supplies two alternatives and asks about their costs and the effect of adding one. A student can succeed without generating any new options.
- **Item 6, error I.** The assessment requires carrying a skill from one occupation to another. The Records repair asks how a skill helps in school and at work. That addresses item 5. It does not require the occupational transfer assessed in item 6.

The problem is especially consequential for students assigned one priority, since they receive only their marked row.

**Exact fix:** Add two separately labeled rows to each half of `repair.md`, with corresponding concealed keys.

- For J, use a graduate interested in building maintenance for the group case and a graduate interested in repairing vehicles for the independent case. Require four plausible, distinct next steps and one likely result each.
- For item 6, use an electrician's sequence check transferred to warehouse work, followed by a mechanic's fault-reporting skill transferred to construction. Require the same identifiable skill and a concrete action in the second occupation.

Keep students within the existing four groups and assign only the relevant row. No additional day is needed.

### 4. A confirmed scale misconception has no registered error letter

**Locations:** `u03-1.md` lines 116–134 and 313. `wrongs.csv` line 158. `errors.csv` lines 51–67. `items.csv` line 137.

The wrong answer for `s03-Q2a`, “Each square covers one tile,” is coded `x`. The section register ends at Q. Yet day 45 explicitly routes confirmed scale errors to the Data group.

`scripts/plan.py` lines 881–883 permits `x` for an incidental slip or miscount that sorts to no group. This is a specific misconception with its own assigned repair. It also differs from omitting the waste allowance, error F, and rounding down, error Q.

**Exact fix:** Register a new unit 3 letter, R, for treating one drawing square as one square foot regardless of scale. Add a wrong/right contrast using a fresh scale, such as a square with five-foot sides covering one square foot versus 25 square feet. Give the five-minute action of tracing both real side lengths, multiplying and labeling the area. Assign R to `s03-Q2a` and the day 45 Area repair. Preserve the existing instruction to follow up when an incorrect total provides insufficient evidence to diagnose the base.

The register and wrong-answer changes require the corresponding data owner action.

### 5. The day 42 practice directions contradict the section's own assessment safeguards

**Locations:** `u03-1.md` lines 45, 100–102, 279–285 and 338. `choices.md` lines 18–24.

Field 3 prohibits a four-option practice sheet and a completed four-row model. The supplied practice sheet presents four proposals together, and the teaching directions require assembling and recording the completed class list.

The design context differs from the transport and production checks. The fault is the explicit conflict between the safeguarding instructions and what the section supplies and tells the teacher to do.

**Exact fix:** Separate the design proposals into individual strips before distribution. Present and cover one match at a time. Have students record their matches on the separate strips without assembling a completed four-option class list. Apply this direction to the nine-meeting path too. Retain the independent generation of four transport options on E42 and four production options on item 9.

### 6. Day 34 reallocates the unit plan's protected comparison time

**Locations:** `s03.md` line 175. `u03-1.md` lines 190–197.

The unit plan allocates four minutes to setup and seven to weighing fixes. The section schedules six minutes through setup and five to weighing fixes. Both schedules total 45 minutes, but the section transfers two minutes away from the comparison that supplies practice 3 evidence.

This is a direct discrepancy with the reference allocation. The five-minute comparison also has all five students write, exchange reasons, predict two effects and agree on a test.

**Exact fix:** Use one minute for the opening decision-step retrieval, three minutes for the setup and safety demonstration, three for the setback, five for its diagnosis, seven to weigh fixes, ten to retest, seven to finish individual records and four for E34. Keep the final five minutes for cleanup and collection. Preserve both safety checks and the individual retest evidence.

## SOFT notes

1. **The day 34 retry points toward a successful fix before the group comparison.** `returns.md` line 21 and `keys.md` line 30 identify alignment as the targeted change. Restrict this retry to identifying the continuing bottleneck and explaining why the bin move failed. Leave the comparison of alignment and tray placement to students. Their actual test and recorded result still provide independent evidence, so I have not counted this as a separate failure.

2. **The construction comparison has little duration evidence.** `building.md` lines 24–28 gives a duration for Mira alone. The other entries legitimately remain unknown. A second explicitly invented training duration would make the three-job comparison on day 36 more informative while preserving the distinction between individual offers and occupational norms.

3. **The shorter-path day 35 needs a prepared recording grid.** `u03-1.md` line 336 allows eleven minutes for seven routes, their dates and cost units, and three school links. This is demanding with `grid.md` lines 16–24 completely blank. Preprint route names, sources and dates, leaving students to extract the time, cost or obligation and learning method. I cannot establish that the existing timing is impossible without a classroom trial.

4. **Tighten the four-year tuition example.** `routes.md` line 28 correctly identifies the two published rates. The named program allows remaining lower-level and upper-level coursework to be taken concurrently. Label the assumption that all remaining 60 credits are charged at the higher rate as a simplifying budget assumption. The actual mix depends on prior coursework. See the [tuition schedule](https://www.valenciacollege.edu/students/business-office/tuition-fees.php) and [degree requirements and program length](https://www.valenciacollege.edu/future-students/business-and-organizational-leadership-bs.php).

5. **The day 45 independent Road retry repeats the buying classification.** `repair.md` lines 38 and 55 change the neighboring activity while retaining the same buying task. Change the second worker's action as well, for example to maintaining a delivery vehicle. This would distinguish a fresh branch placement from recall.

6. **The military example could use a more recent primary source.** `routes.md` line 32 accurately identifies its [2008 Army example](https://www.army.mil/article/8351/getting_out_not_so_fast) as historical. The [February 2025 federal enlistment agreement, section 8](https://www.esd.whs.mil/Portals/54/Documents/DD/forms/dd/dd0004.pdf#page=1) supplies a more recent statement of the initial obligation, including qualifications. Retain the distinction between active and reserve time, possible recall, written terms and the [veterans' guidance](https://www.veteransforpeace.org/our-work/truth-recruiting/truth-recruiting-student-information).

## For the layer above

- **Assessment register.** Resolve the unregistered scale misconception in finding 4 across `wrongs.csv`, `errors.csv` and the unit register. The scale skill itself belongs in the assessment and should remain.
- **Item 8 wording.** `s03.md` line 105 asks students to infer years from four full-time semesters. `items.csv` line 126 expressly supplies two semesters per year. Keep that conversion convention in the unit prompt so the student-facing and reference versions agree exactly.
- **Printing estimate.** `frame.md` line 97 estimates approximately 320 pages for 30 students. The lower printing instructions already call for 14 ordinary student pages per learner, totaling 420 page faces before the assessment, exit tickets or supporting pieces. Recalculate the estimate from the intended print layout, distinguishing printed faces from physical sheets. The section accurately labels the inherited estimate provisional.
- **No higher-level change to breadth or standards is necessary.** The three field decisions, four practice attachments, seven training routes and closing assessment can remain.

## For the lower layers

The following are implementation dependencies for the next day-page read. They do not determine this section verdict independently.

- `d034.md` lines 26–60 carries the same timing allocation as the section. Follow the corrected allocation and keep the retest results concealed.
- `d038.md` line 28 and `d043.md` line 49 reproduce the retry answers discussed in finding 1. Change the figures and expected outcome with the revised strips.
- `d042.md` lines 21 and 41 already describe separating the design proposals. Preserve that useful safeguard and make the section and printable directions consistent with it.
- `d045.md` lines 32–44 must distinguish the item 6 transfer and item 9 option-generation repairs and direct confirmed scale errors to their registered letter.
- `d031.md` line 46 and `d046.md` line 25 provide the one-minute private handbacks identified in `handbacks.csv` lines 93 and 135. Preserve these transitions.

I found no discrepancy between the section's full-day minute totals and the corresponding classroom day blocks, or between the day pages' section item IDs and the assigned rows.

## What I checked

### Assessment

I read the 39 named supporting files in the requested order, followed by `u03-1.md`. I compared the section with the unit plan, scope and sequence, frame, day rows, assessment rows, wrong answers, error register, materials, handbacks, standards and source records.

The section has 40 item rows comprising 14 exits, 21 end-of-unit rows including linked scoring cells, and five guided practice items. I also checked the two incoming readiness items. All 19 owned standard codes have end-of-unit evidence. All 14 exit prompts agree substantively with `items.csv`.

| Evidence | Independent result |
|---|---|
| Readiness | 6 of 40 is 15%. The electrician figure supports a dated US annual median. |
| E32 | Folding 0–4, checking 4–7. |
| E33–34 | Improve checking capacity, then distinguish the effect of adding a packer from adding a folder. |
| E37 | 33 × 1.10 = 36.3, requiring 37 boards. |
| E43 | The longer route saves one gallon and arrives on time. |
| Assessment 1 | Helping assembly gives 12, 14 and 18 seconds. Checking limits output at 18. |
| Assessment 2 | 14 drawing squares × 4 square feet = 56 square feet. Add seven tiles for 63. |
| Assessment 3 | Pine takes 42 minutes and four gallons. Oak takes 35 minutes and seven gallons. Choose Pine. |
| Assessment 4 | Two terms at $185 total $370 in 2026. |
| Field tasks | The stock requirement is 138 tiles, requiring the 150 lot. Market first uses 50 minutes and five gallons. Mill first uses 30 minutes and six gallons. |

Items 5–11 have identifiable scoring features. The portfolio choice retains all four practice attachments. The individual slip and retest entries support separate judgments of dependability and problem solving. The original field evidence receives feedback before revision and scoring.

I found no numerical key error in the principal exits or end-of-unit assessment. The day 44 cases remain distinct from the principal worked cases.

### Sequence and classroom feasibility

| Check | Result |
|---|---|
| Full sequence | Days 31–45 in order, eight Understanding, five Application, one Check and one Respond |
| Full minutes | All 15 days total 45 minutes, 675 minutes overall |
| Nine-meeting path | Nine 45-minute meetings, 405 minutes overall |
| 86-session course path | Both combined meetings total 45 minutes, leaving 13 unit meetings |
| Section word cap | 1,451 words outside fields 3, 4 and 6, below 1,600 |
| Supporting pieces | All 39 named pieces have corresponding material entries |

The full course gives the timeline, cases and scheduling instruction before the line runs. The plan preserves a private career plan, three changed lines, written feedback, individual evidence and the unscored unit 3 handoff to day 46.

The paper production work specifies seated cutting away from the body, scissor counts, stopping before handoffs, precut alternatives, inspection or timing roles and five-minute cleanup. The real workplace hazard is discussed without operating machinery. The construction task remains on paper. These controls are consistent with [Talking Safety, page 40](https://archive.cdc.gov/www_cdc_gov/niosh/talkingsafety/states/ne/entireNE.pdf#page=40), [machine guarding guidance](https://www.osha.gov/etools/machine-guarding/introduction/guards), [school science safety guidance](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction) and [cutting-tool hazard guidance](https://myusf.usfca.edu/usf-stages/costume).

The one-adult room can use separate station readings and the labeled simulation. The projector room has equivalent printed tables. Access includes read-aloud, large print, tactile boundaries, high contrast, private oral responses, a scribe and extended time. The nine individual worker descriptions range from 18 to 29 words, well within the reading limit.

### Sensitivity and sources

The bilingual family note offers trusted-adult, invented-worker and public-profile alternatives. Sharing is voluntary. The private plan and planted omissions avoid requiring disclosure of personal finances, family circumstances, health, religious beliefs or employment status. Disabled workers demonstrate the work itself. I found no commercial promotion or prohibited personal disclosure.

The workplace adjustment note agrees with the [Equal Employment Opportunity Commission's guidance](https://www.eeoc.gov/publications/small-employers-and-reasonable-accommodation). The supporting accounts include [Raymond Moya's account](https://www.gatewaycc.edu/success-story/raymond-moya) and [a deaf welding student's experience](https://www.gptc.edu/economic-development-news/deaf-students-at-gptc-thrive-thanks-to-special-services-team).

I verified all nine May 2025 national median wages and 2025–35 outlook figures against the following federal profiles.

| Occupation and source | May 2025 median | Projected change |
|---|---:|---:|
| [Metal and plastic machine workers](https://www.bls.gov/ooh/production/metal-and-plastic-machine-workers.htm) | $47,700 | −7% |
| [Quality control inspectors](https://www.bls.gov/ooh/production/quality-control-inspectors.htm) | $48,570 | +3% |
| [Industrial engineers](https://www.bls.gov/ooh/architecture-and-engineering/industrial-engineers.htm) | $102,440 | +12% |
| [Electricians](https://www.bls.gov/ooh/construction-and-extraction/electricians.htm) | $63,190 | +9% |
| [Carpenters](https://www.bls.gov/ooh/construction-and-extraction/carpenters.htm) | $60,580 | +4% |
| [Construction managers](https://www.bls.gov/ooh/management/construction-managers.htm) | $114,990 | +9% |
| [Heavy and tractor-trailer truck drivers](https://www.bls.gov/ooh/transportation-and-material-moving/heavy-and-tractor-trailer-truck-drivers.htm) | $58,640 | +4% |
| [Logisticians](https://www.bls.gov/ooh/business-and-financial/logisticians.htm) | $82,320 | +18% |
| [Aircraft mechanics and service technicians](https://www.bls.gov/ooh/installation-maintenance-and-repair/aircraft-and-avionics-equipment-mechanics-and-technicians.htm) | $79,870 | +5% |

The branch names agree with the [National Career Clusters Framework guidebook](https://careertech.org/wp-content/uploads/2025/06/Guidebook-National-Career-Clusters-Framework.pdf). The labor data credit is consistent with the [federal copyright guidance](https://www.bls.gov/bls/linksite.htm).

I also verified the apprenticeship duration and book estimate against the [training sponsor](https://www.etajax.org/apply), the two-term $2,665 certificate estimate against the [college's program cost table](https://www.clackamas.edu/academics/degrees-certificates/phlebotomy-certificate), the free 24-hour course against its [eight-week listing](https://www.open.edu/openlearn/money-business/effective-communication-the-workplace/), and the paid training periods against the [Philadelphia fire communications notice](https://www.phila.gov/2026-04-01-faq911dispatcher/). The college degree and military sources are discussed above.

### Gates and limits

- `python -X utf8 scripts/frame.py check career-exploration-grades-6-to-8` passed with zero failures.
- The course-filtered `unitplan.py check` passed, including `s03.md` and `u03-1.md`. The sequence check reported zero failures.
- The full gate writes output and baselines, so I did not run it in the read-only sandbox. The additional course-filtered `plan.py check` stopped on the missing `markdown` dependency.
- I did not conduct a classroom trial, measure actual student completion times, render print pages, perform a separate formal safety read or conduct a blind key read. Day pages were consulted for handoffs and clashes only.
- **From memory:** The section identifies errors E through Q as anticipated misconceptions drawn from memory. I found no independent evidence establishing their frequency. My classroom timing judgments are estimates. The numerical findings and external factual checks above use the supplied records, direct calculation and linked sources.

No files were created, edited or deleted.

<!-- read-hashes {"section:career-exploration-grades-6-to-8:3.1": {"courses/career-exploration-grades-6-to-8/u03-1/backup.md": "602f7668a3635fd7", "courses/career-exploration-grades-6-to-8/u03-1/building.md": "689b3e1ec211b7b5", "courses/career-exploration-grades-6-to-8/u03-1/cards.md": "1a80a5bac2a9e5bf", "courses/career-exploration-grades-6-to-8/u03-1/cases.md": "26327c19e074e6a5", "courses/career-exploration-grades-6-to-8/u03-1/choices.md": "0d6354955658cb79", "courses/career-exploration-grades-6-to-8/u03-1/effects.md": "5e4ce955ce5b552d", "courses/career-exploration-grades-6-to-8/u03-1/failure.md": "5fa78390279dd26e", "courses/career-exploration-grades-6-to-8/u03-1/family.md": "e66e95407f6b18ea", "courses/career-exploration-grades-6-to-8/u03-1/feedback.md": "213e04a242af0ff2", "courses/career-exploration-grades-6-to-8/u03-1/floor.md": "2c4cd159c4bab0d4", "courses/career-exploration-grades-6-to-8/u03-1/fold.md": "77c5636e3426574c", "courses/career-exploration-grades-6-to-8/u03-1/folder.md": "73bfca3aafa9f8e4", "courses/career-exploration-grades-6-to-8/u03-1/grid.md": "f811774887e28e78", "courses/career-exploration-grades-6-to-8/u03-1/keys.md": "912a0a501263dcc7", "courses/career-exploration-grades-6-to-8/u03-1/line.md": "b0f0f7513966e7d2", "courses/career-exploration-grades-6-to-8/u03-1/making-map.md": "874942d00ebbb818", "courses/career-exploration-grades-6-to-8/u03-1/making.md": "d06f21a973501640", "courses/career-exploration-grades-6-to-8/u03-1/market.md": "9b2386c18f123dfa", "courses/career-exploration-grades-6-to-8/u03-1/models.md": "104cec7280418b23", "courses/career-exploration-grades-6-to-8/u03-1/omissions.md": "776221ac00f87dff", "courses/career-exploration-grades-6-to-8/u03-1/opener.md": "1d8be6a75e5281b6", "courses/career-exploration-grades-6-to-8/u03-1/options.md": "b014422f637edbff", "courses/career-exploration-grades-6-to-8/u03-1/plan34.md": "710afae901a9f77c", "courses/career-exploration-grades-6-to-8/u03-1/plan37.md": "159815323b80fb9f", "courses/career-exploration-grades-6-to-8/u03-1/plan40.md": "28e15877f5bef955", "courses/career-exploration-grades-6-to-8/u03-1/readiness.md": "81229b6741d1557f", "courses/career-exploration-grades-6-to-8/u03-1/record.md": "7cee32f8949f8a62", "courses/career-exploration-grades-6-to-8/u03-1/repair.md": "09e883fb09e040a6", "courses/career-exploration-grades-6-to-8/u03-1/returns.md": "b865ef38965a0c7c", "courses/career-exploration-grades-6-to-8/u03-1/role.md": "178126bca3edcf63", "courses/career-exploration-grades-6-to-8/u03-1/routes.md": "1b79831b89651726", "courses/career-exploration-grades-6-to-8/u03-1/shipping-map.md": "41dc47febd754312", "courses/career-exploration-grades-6-to-8/u03-1/shipping.md": "61d20bbe506a97b5", "courses/career-exploration-grades-6-to-8/u03-1/terms.md": "2e5704fe5f45cfb2", "courses/career-exploration-grades-6-to-8/u03-1/time-line.md": "241f4aab5effa8ab", "courses/career-exploration-grades-6-to-8/u03-1/timing.md": "43cc25abef720a10", "courses/career-exploration-grades-6-to-8/u03-1/training-box.md": "1c4a6839a059c442", "courses/career-exploration-grades-6-to-8/u03-1/transfer.md": "9344da833a9d4456", "courses/career-exploration-grades-6-to-8/u03-1/trim.md": "16a7a375e7e52896", "docs/courses/career-exploration-grades-6-to-8/u03-1.md": "d1fcac7a4bd85817"}} -->
