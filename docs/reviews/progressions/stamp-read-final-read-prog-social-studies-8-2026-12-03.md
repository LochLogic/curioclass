STATUS: PASS
Line: prog social-studies 8
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 27 grade 8 rows in full, with the grade 5 to 7 rows they build on and the grade 9 rows that receive them; the C3 6-8 indicators and the Massachusetts grade 8 codes; `progression.py check social-studies` (0 failures); the latest Codex read v120 and the fixes merged since (PR 328).

Verdict: The 27 grade 8 rows place all Massachusetts grade 8 codes across ten units. The row items v120 raised are fixed on main: ss8-civic-action now records the grade 5 cycle as maintained through grade 6 and 7 action rows, offers a school-mediated outside audience and scores actual external communication for D4.3 and D4.8, and ss8-public-budget asks students to use receipts to see what happened when growth slowed. The rest are course items. v120's owner question stands: whether grade 7 should share the external parts of D4.3 and D4.8 when no outside partner is available.

Earlier findings: v120 listed 6 FIRM. Two were row text and are fixed. Four are course items, below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |

For the lower layers:
- docs/courses/civics-government-and-civic-life/s06.md:64, :77, :179, days.csv:88 | Brown v. Board (1954) was unanimous; the Plessy and Brown option cannot require a dissent from each case.
- docs/courses/civics-government-and-civic-life/s10.md:35, :40, days.csv:149 | day 148's readiness check calls action "last used grade 5"; grades 6 and 7 carried it, as the row now says.
- docs/courses/civics-government-and-civic-life/s07.md:93, :197 | days 114 and 116 never use receipts to show what happened to revenue when growth slowed.
- docs/courses/civics-government-and-civic-life/scope-and-sequence.md:5 | the course-wide "every unit closes with its assessment" line would displace unit 10's action and look-back.
- docs/courses/world-history-i/s01.md:59 | grade 9 opens by asking how to align two timeline lanes as if grade 8 maintained parallel timelines; grade 8 places amendments and events in time.
- Upward: owner call on sharing the external components of D4.3.6-8 and D4.8.6-8 between ss7-athenian-democracy and ss8-civic-action.

Counts: FIRM 0. SOFT 0. Lower-layer items 6.

<!-- read-hashes {"prog:social-studies:8": {"data/progressions/social-studies.csv#8": "1f309a64ec58ee36"}} -->
