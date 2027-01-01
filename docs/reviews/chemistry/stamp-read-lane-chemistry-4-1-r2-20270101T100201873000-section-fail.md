STATUS: FAIL
Line: section chemistry 4.1

I read `u04-1.md` in full, all eight non-day pieces, the three day pages, the unit plan, the relevant course rules and data, and the hand-offs on days 41 and 45. The chemistry, progression from boundaries to coefficients, and separation of the assessment case are sound. Two defects need repair before the section is ready for the final read. The plan loses the individual predictions on the live route and promises a gas-mass repair that its guided exercise does not provide.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-1.md:70–72,84` | FIRM | lost | Students record their individual predictions on disposable station grids, leave those grids behind and then must copy their predictions into clean notebooks. The teacher posts the measured readings, but no step preserves each student's predictions where that student can see them after washing. `procedure.md:21` and `materials.csv:137–138` explicitly separate the two records. The clean record cannot reliably reproduce the original predictions. | Before fitting protection, have each student mark the two predicted directions in the clean notebook and close it. During Launch, transfer the predictions to the station grid from memory if needed, keeping the original clean marks as the record. Alternatively, provide a visible, hands-free means of reading each student's own station grid from the clean area. Update the plan, procedure and day 42 together. |
| `docs/courses/chemistry/u04-1.md:35,40,122–123` | FIRM | handoff | Error D requires drawing the gas region and including its mass. The plan promises ten guided minutes for a widespread miss, consistent with `s04.md:172` and `handbacks.csv:103`. Day 44 supplies the jar task for two minutes, then the eight-minute ammonia exercise contains only formulas and atom counts. Neither `frames.md:13–23` nor the guided questions require a gas-mass account. Counting hydrogen atoms cannot establish that the student now includes gas in a mass total. | Keep the jar boundary visible during Together. Give the D group an explicit parallel task that retains the liquid and gas regions, transfers the gas marks across a boundary and checks the resulting mass account. Specify when the teacher checks it during the board rounds, for the whole class when warranted. Preserve the eight-minute coefficient demonstration and the separate independent retry. |
| `docs/courses/chemistry/u04-1.md:69–72` | SOFT | engine | The plan names the return of day 41 work and the counter repair but gives no particular day 41 group to the teacher during independent work. `ENGINES.md:70–71` calls for a flexible group from the last exit. The earlier response work already received a correction and fresh attempt on day 41. | Name students still showing disappearance of matter on the returned response strips. Visit them after placing tickets, using the new gas-path drawing. Leave both scientific-notation repairs on day 45. |
| `courses/chemistry/u04-1/bag-a.md:15–23` | SOFT | other | Three short underscore runs are labeled “Sketch.” The classroom route displays the master, so students can use their own paper, but the home master itself gives little drawing space. | Put a small open drawing box beneath each state or explicitly direct students to draw the three states in separate notebook spaces. Preserve the staged reveals. |
| `courses/chemistry/u04-1/catch.md:32–34` | SOFT | other | A short line for the revision cannot hold the claim, carbon paths, gas evidence and measurement explanation in `s04-P43-4`. The day page supplies a notebook route, which keeps the task runnable. | Replace the short revision line with a direction to write beneath the original notebook claim, or give the revision a full-width writing area. |
| `docs/courses/chemistry/u04-1.md:140` | SOFT | other | The section sets an independent-reading target below 250 words. The day 43 student page, Catch record and ticket alone total 125 + 75 + 51 = 251 words before deducting aloud text or adding a retry. The plan does not specify enough of the reading split to verify that tighter target on every route. | Identify the Catch directions and repair prompts the teacher reads aloud. Specify the same treatment for the longer coefficient-frame directions on day 44. Keep the course's 450-word ceiling. |

**Counts:** 2 FIRM, 4 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s04-P42-4`, `steps`. Replace the particular sample question in the required criteria with “Pose one unresolved particle question.” Put “How many particles escaped?” after `Extra, never required:`. Preserve the requirement to compare all three readings and accept unresolved results.
- `sources.csv`, `C4S8`, `rights`. Use `paraphrase only. CC BY-NC-SA 4.0. Reference only.` to preserve the existing rights description while following the permitted opening language in `lessons.txt:32`.
- If the D repair introduces a fresh numerical question, add its matching practice item, wrong-answer row and ledger entry. The existing `s04-P44-7` jar can instead carry the additional boundary work without a new numerical case.

**For the layer above:**

- `days.csv:43`, day 42 `shows`, attributes the closed/open comparison and question board to `s04-X42`. That ticket concerns an internal transfer in a sealed apparatus. It cannot demonstrate the observed closed/open comparison. Retain the goal and ticket. Map the comparison to `s04-P42-4`, the initial question to `s04-P42-5`, and the boundary prediction to `s04-X42`, using the course's supported evidence notation.
- `days.csv:44`, day 43 `shows`, attributes revision of the lost-mass claim to `s04-X43`. The actual revision uses both records in `s04-P43-4`. The ticket checks an inventory correction and the limits of mass evidence. Correct that attribution without weakening either task.

**For the layers below:**

- Carry the prediction-record and gas-mass repairs into days 42 and 44. These two findings are counted above only.
- Address the day-specific measurement, checking and receiving-page issues in the days report.

**Checked / not checked:**

- Read the complete section, opener, family note, record, readiness follow-up, procedure, Bag A, Catch and coefficient frames. Checked the relevant unit, scope, frame, defaults, engine, lesson and planning rules, including prior retrieval and assessment reservations.
- Verified the bicarbonate reaction and inventory against [ACS, Controlling the Amount of Products in a Chemical Reaction](https://www.acs.org/middleschoolchemistry/lessonplans/chapter6/lesson2.html), and the qualitative buoyancy explanation against [NIST, Applying Air Buoyancy Corrections](https://www.nist.gov/system/files/documents/2019/05/13/sop-2-applying-air-buoyancy-20190506.pdf).
- Checked coefficient and subscript treatment against [Writing and Balancing Chemical Equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations), and general protection and emergency provisions against [ACS secondary-school laboratory safety guidelines](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf).
- The invented readings are clearly distinguished from observations. No source establishes the local trial time, safety of the particular stock or availability of the required washing facilities. Those remain local checks. Anticipated misconceptions are explicitly from memory.
- Both requested dayshape reports ran. No finding named section 4.1 or its days. Eight plan findings concerned other sections. `frame.py check chemistry` reported zero failures.
- The full filtered lesson check stopped because the sandbox provided no usable temporary directory. The scoped non-rendering check reported zero failures in all eight pieces and three days. Printed page fit was not verified.
- An initial CSV filter selected unrelated rows in error. I corrected the filter and checked the relevant rows separately. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:4.1": {"courses/chemistry/u04-1/bag-a.md": "d9b33b34c7d5d3eb", "courses/chemistry/u04-1/catch.md": "507345dab2f6766e", "courses/chemistry/u04-1/family.md": "3e36c36c53face84", "courses/chemistry/u04-1/frames.md": "b45aeb3601839921", "courses/chemistry/u04-1/opener.md": "cad56ac36cb278c5", "courses/chemistry/u04-1/procedure.md": "4c781f780b6254e7", "courses/chemistry/u04-1/readiness.md": "6f79af5955ddee0d", "courses/chemistry/u04-1/record.md": "a701f207594d4bd7", "docs/courses/chemistry/u04-1.md": "40ccca36f124442c"}} -->
