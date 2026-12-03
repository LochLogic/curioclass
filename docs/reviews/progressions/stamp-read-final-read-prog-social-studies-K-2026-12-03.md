STATUS: PASS
Line: prog social-studies K
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 19 Kindergarten rows in full, with the grade 1 rows that receive them; the C3 K-2 indicators and the local frame lines the rows cite; `progression.py check social-studies` (418 rows, 0 failures); the latest Codex read v108.

Verdict: All 19 Kindergarten skills have one home unit and a reciprocal grade 1 handoff, and the rows sit at Kindergarten depth: rules have reasons, jobs and helping, fair and caring characters, a real class decision, wonder questions, and the first map, time and place ideas. Three rows need clearer wording, none a hard fault. Two items v108 raised are places where the course scores more than the row asks; the course may go further, and whether the row should name it is an owner call.

Earlier findings: v108's 5 FIRM. Three are row wording and are SOFT below. Two (revising an ineffective rule; justice in a story) are course work beyond the row, flagged upward.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:7 | ssk-class-decision | SOFT | standards | "try for agreement, and when people still differ, vote" lets a class skip the vote; D4.8.K-2 names consensus-building and voting, and D2.Civ.11.K-2 asks children to explain how they decided | "...try for agreement, then confirm by a vote by show of hands or blocks in a tower, and say how the class decided" | s02.md already requires the confirming vote |
| data/progressions/social-studies.csv:3 | ssk-jobs-helping | SOFT | wording | the first sentence assigns "a home job" while the note says home jobs are examples only | "Take a class job (line leader, plant waterer, door holder) and follow through; talk about home jobs as examples..." | s02.md:23, :54 |
| data/progressions/social-studies.csv:20 | ssk-asking-questions | SOFT | standards | D1.1.K-2 asks why the unit's big question matters to the child; "say why a question matters to us" can be met with any fact question and a class reason | "...and say why the unit's big question matters to me" | s01.md |

For the lower layers:
- Upward: docs/courses/social-studies-kindergarten/s01.md:54, :70, scope-and-sequence.md:42-45 score suggesting a change to a rule that does not work; ssk-rules-why does not ask it. Owner call: add it to the row, or the course stops scoring it.
- Upward: docs/courses/social-studies-kindergarten/s02.md:16, :23, :57 score identifying someone who puts an unfair situation right (justice, MA.K.T1.3); ssk-story-characters names fairness, care, responsibility and authority. Owner call: add justice to the row.

Counts: FIRM 0. SOFT 3. Lower-layer items 2.

<!-- read-hashes {"prog:social-studies:K": {"data/progressions/social-studies.csv#K": "26b73600ae505ae8"}} -->
