STATUS: PASS
Line: unit psychology 2

I read docs/courses/psychology/s02.md in full, with its facts from data (plan_facts.py), and checked it against the psychology frame (unit 2 row, Cross-subject Biology rows, Models carried, the dated-content and sensitivity lines for unit 2), the scope and sequence (unit 2 section, readiness table), days.csv days 14 to 26, and the progression rows psy-nervous-system and psy-heredity-environment, with their Biology leans. The plan agrees with the layers above. The readiness check is given on day 14, with stations on days 16 and 21, and bio-sources-of-variation is retrieved on day 21 (in the check for grade 11). The sitting on day 24 reads an unseen twin study through the research-design model, with a prompt per target. The respond day 25 holds unit 3's readiness check. The day list matches days.csv word for word. The biology content is accurate. The held-back studies check out against their sources: Mosing and colleagues 2024 (6,471 twins, 1,302 complete pairs, combined-score heritability about 50%, total variance falling with practice while the genetic part held) and Mosing and colleagues 2014. So do the teaching sources: Polderman and colleagues 2015 (17,804 traits, 2,748 publications, 49%) and Leve and colleagues 2022 (344 adopted first graders, reading tracked birth parents' scores yet averaged higher). No FIRM found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/psychology/s02.md:194 (U3 day 19) | SOFT | exit reuses the worked case | The day 19 exit asks about hypothalamus-pituitary-thyroid feedback, the same loop U6 models that day. | Set the exit on a loop not modeled, such as rising blood sugar and insulin, or name the thyroid loop only in the exit and model a different one. |
| docs/courses/psychology/s02.md:100 (item 6) | SOFT | item gives away its answer | The stem's "spatial map of blood oxygen" names what fMRI measures. | Ask "Which method suits millisecond timing, and which suits locating activity, and why?" |
| docs/courses/psychology/s02.md:215 (U6 day 15) | SOFT | tight minutes | Five minutes hold papers, the hook on Barr's account and its sourcing. | Read Barr inside the 15 model minutes. |
| docs/courses/psychology/s02.md:221 (U6 day 21) | SOFT | tight minutes | Twin and adoption studies, heritability, epigenetics, the retrieval and a 10-minute station all fit in 5 + 15 + 21 minutes. | Move epigenetics to the day 22 opening, or treat it as at-home reading. |
| docs/courses/psychology/s02.md:152 | SOFT | tools field | "Tools: None", though the frame names a printed brain and neuron atlas and a twin-study data card reader. They are used as print, with no mark or verdict. This is the course-wide pattern. | Name each as "(light), print, job", or leave it to the lead's course decision. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none.
For the layers below:
- data/plans/psychology/ has no sources.csv. Field 10's sources need rows with rights, difficulty and reason.
- scripts/plan_facts.py does not read apa-hs-psych-2022.txt, so every APA22 code renders as "code not found".
- No section plan exists yet (one-section unit, merged document).

Checked:
- Header counts, weeks and kinds. The day list matches days.csv word for word (scripted comparison).
- The 10 owned codes, BIO.1.1 to BIO.2.3 and IT.C, against the frame and the progression, with parts by verb.
- The compelling question with the hook on day 15 from a published brain-injury account. Supporting questions by day. The closing argument (item 10) from the unseen A and B.
- Readiness item keys and stations against days.csv (days 14, 16, 21). The day 21 retrieval. Unit 3's check on day 25 against the day 25 note.
- Sitting minutes 2+4+13+3+11+7+8+2 = 50. Respond 3+24+10+3+10 = 50. U6 days 15 to 23 at 5+15+21+7+2 = 50.
- Every item has look-fors with a meets and a miss sample. Goal map days 15 to 23, practice shapes differ from exit shapes. Error letters and the component-to-move table.
- Biology accuracy: somatic and autonomic divisions, glutamate and GABA, adrenal medulla and epinephrine, thyroid feedback, EEG against fMRI against structural MRI, heritability as a population figure, methylation without sequence change.
- Sensitivity: brain injury with dignity, no family tracing, heritability never ranks groups, eugenics named on day 21, the "chemical imbalance" account rejected on day 16. Check-set addition (imaging tools compared) inside day 20.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:psychology:2": {"docs/courses/psychology/s02.md": "333432906bb68a40"}} -->
