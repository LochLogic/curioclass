STATUS: PASS
Line: prog social-studies 12
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 103 grade 12 rows in full (US History II, US Government and Politics, Economics, Psychology), with the grade 9 to 11 rows they build on and the science and math rows they retrieve; the C3 9-12 indicators, the Massachusetts USII, GOV and PFL codes and the APA high school psychology standards; `progression.py check social-studies` (0 failures); the latest Codex read v56 and the fixes merged since (PR 410).

Verdict: All 103 rows have one placement in the four course frames. The content and standards faults v56 found in the rows are fixed on main: Korematsu upheld the military exclusion order, the 1988 act authorised redress, ENIAC programmers are civilians, statistical significance is defined under a no-effect model, a share's return comes from dividends and price changes, the economic-systems row compares how systems weight goals, Sacco and Vanzetti run to the 1927 execution, the civil-rights row includes the NAACP's UN petition, desegregation draws on Boston and Springfield court and community records, federalism uses the Massachusetts constitution and city and town government, and the psychology rows retrieve physics waves and the normal curve only if taught. Two civics rows still leave out part of the indicator they own; those are SOFT.

Earlier findings: v56 listed 21 FIRM. Fifteen were row text and are fixed. Two are SOFT below. The rest are course items, below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/social-studies.csv:358 | gov-local-action | SOFT | standards | the sole owner of D2.Civ.5.9-12 judges effectiveness at the local level only; the indicator runs from local to international | add: "Compare the local body's handling with how a state, national or international body handled a similar issue." | gov s09.md:21, :59 |
| data/progressions/social-studies.csv:345 | gov-ideals-gap | SOFT | standards | D2.Civ.9.9-12 asks students to choose deliberation methods that fit the setting as well as use them; the row assigns settings | add: "Students choose the deliberation method for a given question and explain why it fits." | gov s02.md:21, :59, :207-209 |

For the lower layers:
- docs/courses/psychology/frame.md:420-421, scope-and-sequence.md:58, :110, :134, :151 | adult students get the notice and the decision themselves, as rows 413 and 417 say.
- docs/courses/us-government-and-politics/scope-and-sequence.md:132 | the shorter route keeps Gideon alone; MA.GOV.T3.2 needs two decisions in context.
- docs/courses/us-government-and-politics/s09.md:63, scope-and-sequence.md:108 | the day 79 rubric requires a civic recipient beyond school; keep a classroom-only option.
- docs/courses/us-government-and-politics/scope-and-sequence.md:114, s01.md:187, s04.md:85, :267, s06.md:127, :242 | political socialisation, apportionment and redistricting, and state voting rules are taught and scored with no row. Upward: owner call on adding them to the government rows.
- docs/courses/economics/s08.md:89, :101, :175 | day 64 teaches filing a tax return, which no row owns. Upward: owner call on adding it to econ-earning-income.
- docs/courses/economics/scope-and-sequence.md:64, :72, s06.md:22, :74, frame.md:137, s05.md:178 | the row puts the money-supply explanation in unit 5; the scope teaches it in unit 6.
- docs/courses/us-history-ii/scope-and-sequence.md:23, :26, :123, :153, frame.md:123, :126 | units 7 and 10 list no readiness check because another course "already checked"; printed items alone do not supply one.
- docs/courses/psychology/scope-and-sequence.md:80, :72, frame.md:36 | unit 7 says schemas come from unit 6, but the first words entry is psy-thinking in unit 7.
- docs/courses/psychology/frame.md:362, :392, :399, :400 | match the rows on signed languages, significance and the conditional retrievals.

Counts: FIRM 0. SOFT 2. Lower-layer items 9.

<!-- read-hashes {"prog:social-studies:12": {"data/progressions/social-studies.csv#12": "86163140db4bc0ea"}} -->
