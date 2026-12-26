STATUS: FAIL  
Line: days career-pathways-grades-9-to-12 11

I read Day 11 in full against the section plan, all 68 supporting pieces, the unit plan, the relevant course rules and CSV records, and the earlier instruction and receiving day. The assessment preserves independent work, protects private evidence and carries the results into Day 12. Two FIRM findings remain. The check omits a required response option, and the generated teacher page attributes the wage question to a skill it does not assess.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:25`, `d011.md:97` | FIRM | content | Q10 asks students to distinguish a national wage statistic from a clinic's pay. Its `skill` is `g10-cd2-r2-compare-models`. The generated teacher page consequently recommends Q10 as IEP progress evidence for comparing decision methods. Q10 contains no decision methods. The progression distinguishes these skills at `cte.csv:58,191`. | Change Q10's `skill` to `g8-cd3-2-job-study`, the job-card skill carrying CD3.A2 and the national versus local distinction. Keep its stem, key and scoring unchanged. |
| `d011.md:32,36,79` | FIRM | lost | `scope-and-sequence.md:49` requires a card option on every Check. The day offers large print, reading, scribing and oral responses, but no card option. The opener supplies none for this assessment. | Replace line 32 with “Give out closed folders and the first sheet face down. Hold the second. Put notes, models and definitions away. Only you read responses. Allow invented examples. Offer large print, neutral reading, confidential scribing, private oral answers or blank paper cards for the same fields. Collect cards with sheet one.” Use the available spare paper. |
| `d011.md:63–71,95,103–107` | SOFT | other | The generated home guide says to print the student page. Its two sides are the questions and index. A parent printing them back to back encounters conflicting directions to write answers on the reverse and leave that index blank. The classroom printing instructions resolve this, but the home guide omits them. | Add to **Swap.** “Print the two student sides on separate sheets. On the blank back of the first, copy the six field headings for 11. Use its remaining space for 10.” |
| `d011.md:15,87,95–99` | SOFT | content | The separate assessment master and opener carry the school-year verification reminder. The replacement sheet used in class and at home retains the measurement date and source but loses that reminder. This makes later reuse less reliable against `frame.md:13` and `scope-and-sequence.md:32–33`. | Add “Prepared for the 2026-27 school year. Check these figures this school year.” beside the wage card on Side 1. |

**Counts:** 2 FIRM, 2 SOFT.  
**Day 11:** 2 FIRM, 2 SOFT.

**Data fixes for the lead:** In `data/plans/career-pathways-grades-9-to-12/items.csv`, row `s01-Q10`, change only `skill` from `g10-cd2-r2-compare-models` to `g8-cd3-2-job-study`. The same job-card skill is already used for `s01-R2`. No change to the assessed question or its answer.

**For the layer above:** `frame.md:20` specifies three to five unseen short data items per end-of-unit assessment. Its own Unit 1 candidate at line 140, `days.csv:12`, `s01.md:79–80` and `u01-1.md:327` specify two. The day faithfully implements the two reserved items. Resolve the discrepancy upstream by explicitly stating the Unit 1 two-item exception in the frame's scored-evidence rule if that is the intended allocation. Adding another item would require an upstream assessment and timing decision.

**Checked / not checked:**

- **Engine.** The `check` row of `ENGINES.md` expressly exempts this day from I1, I2 and a separate exit ticket. The independent assessment supplies the evidence. Set-up, unseen work, assembly, private self-check and collection agree with `u01-1.md:322–330`. No instructional small group belongs inside the unseen assessment.
- **Timing.** Classroom minutes total 5 + 20 + 10 + 5 + 5 = 45. The unseen work divides into 7 + 13 minutes. The assembly transition allows 60 ÷ 30 = 2 seconds per returned sheet, feasible with papers passed forward in parallel. That leaves nine minutes for distribution and indexing. The two short keys contain 78 words together. Collection allows 300 ÷ 30 = 10 seconds per folder. Marking allows 30 × 120 seconds = 60 minutes, relying on prior written feedback. Home minutes total 20 + 10 + 10 + 5 = 45. These are feasibility checks, not classroom measurements.
- **Hand-offs.** `d010.md:45–47,75` preserves the revised own decision and closed folders and holds E10. `d011.md:26,44,50,83` protects unfinished assessments and routes results. `d012.md:24–41` receives both sets privately, provides the two practice rounds and assigns independent transfer. `handbacks.csv:33–44` agrees.
- **Safety and privacy.** Clear aisles and secured cables are named. The day permits invented evidence, keeps private plans closed during public checking and requests no personal financial, family or work disclosure.
- **Mechanical checks.** Both verbose `dayshape.py` reports returned zero shape findings. The required course shape command ran. `frame.py check` returned zero failures.
- **Sandbox limitation.** The ordinary filtered `lesson.py check` could not create its temporary print file. The rerun with printing disabled reported zero failures for all 12 section days and all 68 pieces. Physical print fit was not checked. Day 11 measured 673 teacher words, 279 student words and 120 home words.
- **Sources.** The [Bureau of Labor Statistics medical records profile](https://www.bls.gov/ooh/healthcare/medical-records-and-health-information-technicians.htm) confirms the May 2025 national annual median of $51,140. [Occupational projections and worker characteristics, Table 1.2](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.htm) supports the twenty job-card wage and preparation entries. The [National Career Clusters guidebook](https://careertech.org/wp-content/uploads/2025/06/Guidebook-National-Career-Clusters-Framework.pdf) supports the cluster names. No outside factual finding rests on memory.

**Scored questions, teaching and answer exposure**

| Item | Where taught | Where checked for an available answer |
|---|---|---|
| Q1 | `d006.md:31–47`, `d007.md:33–47` | `deck.md`, `map.md`, `sorts.md`, `grouping.md`, `key-sorts.md`. The student supplies the comparison and purpose. The placement key stays with the teacher. |
| Q2 | `d003.md:31–43`, `d009.md:45` | `values.md`, `choice.md`. The broadcast example does not supply the student's actual choice point. |
| Q3 | `d003.md:33–47`, `d004.md:39`, `d009.md:45` | `choice.md` and the broadcast example. The future verdict and reason remain the student's work. |
| Q4 | `d004.md:31–41` | `notes.md`, `timeline.md`. The invented events supply evidence without supplying the required identity interpretation. |
| Q5 | `d004.md:35–41` | `timeline.md` and the editing notes. Both changed beliefs must be inferred. |
| Q6 | `d005.md:31–43`, `d009.md:45`, `d010.md:41` | `log.md`, `week.md`, `key-practice.md`. The week supplies dated observations. The worked ratings remain teacher-only. |
| Q7 | `d005.md:33–41`, `d010.md:39` | `school.md`, `guide.md`. The prerequisite and result are available evidence. The justified revision is not supplied. |
| Q8 | `d008.md:31–51`, `d009.md:33–41`, `d010.md:37–39` | `decision.md`, `job.md`, `deck.md`, `map.md`, `exhibit.md`, `key-decision.md`. The full worked defense remains at the teacher's desk. |
| Q9 | `d002.md:41–49`, `d010.md:39` | `goals.md`, `guide.md`. The single modeled goal is withdrawn. Students supply two completed dated actions and their program links. |
| Q10 | `d001.md:39–51`, `d002.md:29`, `d006.md:47` | `sam.md`, `studio.md`, `assessment.md`, `response.md` and `d011.md:32–44,95–101`. The card gives the national statistic. Students must explain why it cannot establish the clinic's pay. The answer is withheld until collection. |
| Q11 | `d008.md:31–51,110`, `d009.md:41` | `steps.md`, `exhibit.md`, `decision.md`, `assessment.md`, `response.md` and `d011.md:32–44`. No completed Kai record is visible. Education earns 3 × 4 + 1 × 2 = 14. Agriculture earns 1 × 4 + 4 × 2 = 12. The key correctly requires the decision and later check. |

Q1 through Q9 score previously revised work. The index introduces no replacement answers. Q10 and Q11 match the unit plan's stems and keys word for word. I found no same-question answer giveaway or missing teaching step.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:career-pathways-grades-9-to-12:11": {"courses/career-pathways-grades-9-to-12/u01-1/d011.md": "7a656b5034ebb6b0"}} -->
