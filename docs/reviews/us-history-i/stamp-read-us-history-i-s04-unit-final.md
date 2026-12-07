STATUS: PASS
Line: unit us-history-i 04 (trusted final read)

I read docs/courses/us-history-i/s04.md in full. I judged it against the unit 4 row and every line in frame.md that names the unit, the unit 4 section of the scope and sequence, the days.csv rows for days 50 and 51 to 71, the progression rows us1-market-revolution, us1-slavery-economy, us1-slavery-resistance and us1-reform-movements (and what they assume), the social studies lens, STANDARD.md, DEFAULTS.md and the MA.USI.T3 and T4 standard lines. As found, the plan was sound in its arc, its readiness and retrieval, its assessment blueprint (all 16 codes, each part prompted, 5 + 40 + 5 = 50 minutes, items 4 + 9 + 10 + 4 + 8 + 5 = 40), its unseen Douglass chapter XI source and its sensitivity controls. It had one hard fault. days.csv now places the shared reform paper's final hand-in on ELA day 75: day 71 gives draft feedback, and historical reasoning is scored after day 75 in a paired school. The plan still said the paper is "scored day 71". That was in its generated day list (days 56, 61, 66, 70 and 71 were stale against data), in its day 70 goal copy, in Component P, in the Conditions, in Marking and in the day 71 response minutes. All of these are now fixed. The read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:272,277,282,286,287 | FIRM | mechanical field against data | The day list rows for days 56, 61, 66, 70 and 71 did not match days.csv: the notes on the shared brief checkpoints, the day 70 goal and the day 71 goal (draft feedback, scoring after ELA day 75). | Copied the five rows from days.csv by hand (no gen markers here, so plan.py tables was not run). |
| s04.md:66 | FIRM | contradicts days.csv and scope | The copy of the day 70 goal said the reform paper is "scored day 71". | Now reads "historical reasoning scored from the single final artifact submitted on ELA day 75". |
| s04.md:81, 88, 225, 227 | FIRM | contradicts days.csv and scope | Component P was scored on day 71 for every school, and day 71 held no draft feedback on the paper. Scope: a paired school gives draft feedback on 71 and scores after ELA day 75; a school without ELA 11 hands in on 69 and scores on 71. | Component P, Conditions and Marking now state both paths. Day 71's "research revisions five" is now "reform-paper draft feedback five". |
| s04.md:27 | SOFT | wording against frame | "Introduce continuity-change on 51", but the frame says every model comes in from earlier grades (here, from grade K). | Say "Retrieve continuity-change on 51". |
| s04.md:21 | SOFT | inquiry arc | Supporting question "What inspired reform (56)?" sits on the wrong day: the Awakening and Republican Motherhood are taught on day 55. | Change (56) to (55). |
| s04.md:22 | SOFT | inquiry arc | The closing claim on "free labor" in the North leans on Douglass chapter VII (Baltimore literacy), which says little about Northern wage work. | Name a Northern labor source taught in the unit (the strike accounts of day 53) in its place. |
| s04.md:90 | SOFT | exit/item wording | Item 6 calls the one paragraph "two parts", then asks for "one detail from each paragraph". | Say "each part". |
| s04.md:130-150 | SOFT | one ask | Several exits stack two or three asks (for example day 51; day 56 names a setting and also writes a research question). | Section plans may split them, or score one ask. |
| s04.md:208-217 | SOFT | sensitivity note | The frame's "slurs not printed" and "enslaved people's own accounts first" survive only in the generated day notes. The 1930s interviews (dialect transcription, slurs) have no teacher note in the plan's own prose. | Add one teacher-background line on reading the WPA interviews (no slurs printed; who transcribed the dialect, and why). |
| s04.md:45 | SOFT | wording | "Items 1 and 2 serve section 4.1's cotton supply", but the cotton link is taught in 4.3 (day 57). | Say 4.3. |

Counts: 3 FIRM, 7 SOFT.

For the layer above: none. (The days.csv notes "toward ELA completion day 60/65/70" and day 69's "final draft" sit beside the ELA day 75 single hand-in; that is coherent but crowded. No change is needed.)
For the layers below: none open (no u04-*.md section plan exists). When section plans are written, they must carry day 71's draft feedback and the paired school's post-day-75 scoring.

Checked:
- Day span 51 to 71, sections and their days, kind counts (11/8/1/1), every day's goal, codes and notes against days.csv
- Readiness on day 50 (ss5-slavery-expansion, ss5-abolition); retrievals on 51, 55 and 57 match days.csv; First Great Awakening taught on day 5
- Frame handoffs (three grade 10, two grade 5, one grade 9) and models; returns to days 72, 73, 88, 110 and 123
- Assessment: every code and part, minutes, unseen source reserved, components R and P on their teaching days
- Facts: 1808 import ban, Massachusetts 1852 attendance law, Erie Canal 1817/1825, Robinson 1851 against Gage 1863, Dix 1843, Mann 1848, Douglass 1845 Boston edition, chapter XI wording and footnote, Brazil 1850, Cuba, Haiti, British emancipation
- Sensitivity controls against the frame's unit 4 cell; family note; check-set candidates (Lowell magazine day 53, temperance and prison reform day 55)
- unitplan.py check

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s04.md day list: the rows for days 56, 61, 66, 70 and 71 were recopied from days.csv.
2. s04.md:66: the day 70 goal copy now matches days.csv.
3. s04.md:81, 88, 225, 227: Component P scoring, Conditions, Marking and the day 71 response now follow the paired path (draft feedback on 71, scored after ELA day 75) and the history-only path (hand-in 69, scored 71).
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:us-history-i:4": {"docs/courses/us-history-i/s04.md": "d889dd9f1400b355"}} -->
