STATUS: PASS
Line: prog career-and-technical-education 8
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/cte.csv, the grade 8 rows, with the grade 10 Pathways rows that receive them; the NCDG and Career Clusters codes each row owns; `progression.py check cte` (0 failures); the latest Codex read v81 (FAIL, 20 FIRM under the old rubric), the fix run x74 (applied 28; its PR 420 was closed) and PR 441, which kept its row fixes.

Verdict: All 106 grade 8 codes still have one owner, and every sub-cluster first look hands on to its grade 10 Pathways row by name. The row faults v81 found are fixed in the rows: the utilities task now gives a unit price for each month, so a bill can be computed and units saved are told apart from dollars saved; the plant-systems tray has an adult open and moisten bagged medium before students handle it, with gloves and handwashing; the physical-health task matches already-assigned invented tasks to role cards, with no diagnosis or treatment choice (PR 441). Sensitive ground is handled in the rows: no task asks about a student's or family's health, record or legal status; the military is neither promoted nor condemned; Resource Extraction is shown with its main views and no verdict. No hard fault remains in the rows.

Earlier findings: v81 listed 20 FIRM. Under this rubric: the plant-systems, utilities and physical-health items are row faults and are fixed. The sensitive-ground leave-out wording (rows 18, 22, 26, 82), the two load items, the five downstream-agreement items and the unit 2 sub-cluster count are course-page items, below. The seven standards items are a missing part of a code, which is SOFT; the culinary item and the economic-conditions item are SOFT, below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/cte.csv:25 | g8-sub-hospitality-culinary | SOFT | safety note | the task is paper, but the note for a school that adds cooking names knife and heat and not allergens or cross-contact | add "and follows the school's allergy plan for every ingredient" | none while the task stays paper |
| data/progressions/cte.csv:70 | g8-cd5-2-economic-conditions | SOFT | content | two hiring counts show change, not its cause | "names the economic condition that likely moved it, using the data sheet's dated note on that year" | grade 8 data sheet |
| data/progressions/cte.csv:58, 31, 33, 39, 41, 77, 84 | g8-cd3-2-job-study, g8-prac-2-communicate, g8-prac-4-teamwork, g8-prac-10-plan-path, g8-prac-12-academic-skills, g8-all1-6-attitude-habits, g8-all2-5-routes-after-school | SOFT | standard part | each task can be met without one part of its code (economic information and where to find it; a visual; the teamwork part v81 names; work style; the academic-skill link; a habit as well as an attitude; trade and military routes) | add the named part to each task, as v81 states it | grade 8 units 1 to 4 |

For the lower layers:
- Career exploration 6 to 8 frame, leave-out section: the same-cluster swap and the family note for rows 18, 22, 26 and 82, with the note going to a student who is 18 or over (closed PR 420, log on file).
- Frame and days: the shared-device rotation for g8-prac-5-digital-data and the 66-session path do not fit as scheduled (v81 load items).
- Frame unit 2: the count of sub-clusters sent on to Pathways is wrong (v81 content item).
- Frame and days: the five downstream-agreement items (g8-all2-4-move-to-high-school, g8-cd3-6-uncommon-jobs, g8-cd1-3r-revisit-goals, the g8-clu rows and the culinary day) take the row wording.

For the layer above: none.

For the owner: no row fix is needed for this slice to pass.

Counts: FIRM 0. SOFT 3. Lower-layer items 4.

<!-- read-hashes {"prog:career-and-technical-education:8": {"data/progressions/cte.csv#8": "eeb99017ba57e186"}} -->
