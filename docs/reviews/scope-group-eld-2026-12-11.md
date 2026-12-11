STATUS: PASS (after the lead's fixes below; the read itself found 2 FIRM)
Line: ss-review english-language-development (cross-grade read)

# Scope group read: English Language Development, K to 12 (2026-12-11)

What I read:
- The brief; AGENTS.md ("What a read fails on", "Layers align up", "Fixes never align down"); DESK-ANSWERS "2026-11-26: after-core scope lead calls"; CALENDAR.md rules 1 to 4; the ELD lens; STANDARD.md in full; APPROACH.md (kinds, Home languages, Sensitive ground, tools, pacing); RUBRIC-ELD skimmed by heading only.
- data/progressions/eld.csv (all 162 rows: skill_id, standard, assumes, hands_on; notes for the LA Inform and LA Narrate rows at the seams) and eld-edges.md.
- The four frames, by section: Seams (Picked up, Inside the band, Handed on), Models carried, Entry points, Units tables (host columns).
- Scopes: K to 2 and 6 to 8 in full; 3 to 5 opening, grade 3 year map and units 1 to 5, grade 4 year map, every Host bullet, course-level checks, newcomer strand, shorter path; 9 to 12 opening, the "Earlier rows" table, grade 9 units 1 and 2, every Host line, shorter path, newcomer strand.
- days.csv for all four, scope columns only, through Python csv scripts in /tmp/eld-group/scratch/: band day 1 and 2 and each year's first two days, every retrieves cell, kinds by unit, every Application day and help-withdrawal note, every codes cell, notes searched for named tests, tools, recording, translation, status and "new to the band".
- Host frames and days.csv unit ranges for all 56 host courses that the four scopes name (ELA K to 12, math K to 8 and the high school courses, science K to 8 and the high school sciences, social studies K to 5, the 6 to 8 and high school social studies courses).

## Findings

1. **FIRM (fixed).** english-language-development-grades-9-to-12 scope-and-sequence.md:14 and days.csv (one note per unit, 36 units). **What is wrong:** the scope said levels 5 and 6 "lose the sentence frame after the first independent piece", and each unit's note stood on that day. That is 2 to 5 days after the unit's first Application day. **Why it matters:** all four frames' Entry points bullets and every eld.csv row note set the rule as "for 5 and 6 the frame comes off after the first application day". The K to 2, 3 to 5 and 6 to 8 days put the note on that day (my per-unit count: the 6 to 8 note always falls on the day after the first Application day; the K to 2 and 3 to 5 notes name it "after band day N"). Grade 9 was the one band that broke the rule, and it kept the frame for level 5 and 6 students longer than grade 8 did. That contradicts the layer above and breaks the ladder at the 8 to 9 seam. **Fix:** in days.csv, the sentence "Levels 5 and 6: the sentence frame comes off after today." moves from each unit's first independent piece to that unit's first Application day. In the scope, line 14 now reads "levels 5 and 6 lose the sentence frame after the unit's first Application day (the day the note names)". This makes grade 9 to 12 stricter, not looser, so it does not align down. **Home:** 9 to 12 scope and days.csv.

2. **FIRM (fixed by the lead, see "Lead's fixes").** english-language-development-grades-3-to-5 days.csv, codes column: 184 rows. **What is wrong:** every grade 4 day (band days 161 to 320) writes the cluster 4-5 content ids plain, for example WIDA.ELD-MA.4-5.Argue.Interpretive. Every grade 5 day (321 to 480) that works an SI 4-12 id writes it plain. The grade 4 and grade 5 course-level check days (232, 233, 303, 304, 406, 407, 458, 459) do the same. **Why it matters:** eld.csv gives the g4 content rows as `~WIDA.ELD-*.4-5.*`, because grade 5 owns them, and the g5 SI rows as `~WIDA.ELD-SI.4-12.*`, because grade 4 owns them. The 3 to 5 scope (band on one page; grade 4 year map "(carried)"; course-level checks "as practice toward grade 5, not as owner claims") and the Desk rule (begun ids are written ~ID) agree with the progression. So the days count carried ids as completed and claim another grade's ownership. The other three bands write every carried id with `~` (my script found none plain outside its owner year). The 3 to 5 unit plans' own part tables already write `~` (for example s09.md lines 19 to 24). **Fix tried:** add `~` to those 184 cells. Python csv, other columns byte-identical. sequence.py passed. The gate then showed 12 new failing unitplan lines (s09 to s18, s20, s23), because each plan's day table copies the plain codes. Per the brief I reverted it: days.csv is byte-identical to the original, and the gate is back to 0. **Home:** 3 to 5 days.csv, together with the unit plans' day tables (see "For the layers below").

3. **SOFT.** 3-to-5 scope-and-sequence.md, every "Host." bullet (lines 59 to 497, 25 places) reads "E.LA", "S.ocial studies", "S.cience", "M.ath". A stray period has been inserted into each course name. Fix: remove the period. Not done, since the item is SOFT.

4. **SOFT.** All four scopes, line 3. The banner "Held on C11 ... It has had no expert read or fix pass" is stale now that each scope has passed its trusted final read. K to 2 For the lead item 2 and 6 to 8 For the lead item 1 make the same point. One lead line could update all four together.

5. **SOFT.** The school_day convention differs between bands. K to 2, 3 to 5 and 6 to 8 write the band day (1 to 480). 9 to 12 writes the day of the year (1 to 160 in each year). 6-to-8 scope-and-sequence.md:20 says "as the other band scopes count it", which is untrue of 9 to 12. calendar.csv comes out the same for both conventions, since frame.py splits by 160, so nothing breaks. One wording or one convention would do.

6. **SOFT.** Band first days. All four use the same rule: day 1 is a hook, day 2 is the retrieval of the band before, no readiness check is placed, and the Desk rule holds in all four. But only the three lower bands write the "a student who joined without the earlier year meets it at entry points 1 and 2 with the earlier year's model on the card" line (and "a class that never had grade N learns the routine") into the day 2 notes: 3 to 5 on every unit's day 2, and K to 2 and 6 to 8 on the band's or year's opening days. The 9 to 12 days carry it on no day, even though that is the band most often entered fresh. Its scope's "Earlier rows" paragraph does state it. Adding the line to the day 2 notes of grade 9's units would match the other bands.

7. **SOFT.** The ladder at the K to 2 / 3 to 5 seam. Grade 2's talk routine is "tell, answer, retell" (K to 2 days 321 and 322). Grade 3's is "tell, ask, retell" (3 to 5 days 1 to 3), taught as new. These are near the same routine at the same depth. The K to 2 frame's hand-on says grade 3 students "run the partner routine themselves". The grade 3 day 1 to 3 goals should name that step up (students lead it; the clarifying question).

8. **SOFT.** The ladder at the 8 to 9 seam (narrate). The g8-la-narrate row is "a scene with a flashback or tension", with the level 1 and 2 cloze "Years before, ___ had ___. Now ___.". The g9-la-narrate row is "a scene with one time shift", with the cloze "Now ___. Years earlier, ___.". These are close to the same depth. The scopes follow their rows (6 to 8 unit 23; 9 to 12 unit 1, which adds reflective "looking back" and a two-time-line map). See "For the layer above".

9. **SOFT.** Timing of the sensitive-host family note. K to 2, 3 to 5 and 6 to 8 send it on the unit's day 1. In 6 to 8 day 1 already plays the flood novella's opening, and day 321 already plays the wartime letter. 9 to 12 sends it "before today". The STANDARD's preview-and-ask-for-the-other-text rule works best before day 1, so 9 to 12's timing is the safer one to share across bands.

10. **SOFT.** 9-to-12 scope-and-sequence.md:653 (unit 31) calls "Statistics unit 10's investigation plan" retrieved. Statistics unit 10 runs Statistics days 47 to 160, so in unit 31's weeks (10 to 13) the plan is in progress, not retrieved. Better: "alongside".

Hosting (check 5): I checked every unit-level host claim in all four scopes (course, unit number, title topic and host day range) against the host frame's Units table and the host days.csv unit ranges. I also checked every named science test in the K to 2 and 3 to 5 notes: the push test, the drum test (science grade 1 unit 4 has its box drum), the light test, the material tests, science grade 4 unit 1's ball test, unit 3's code test, and grade 3 unit 1's force test. Each exists in its host. I found no false host claim. Grade 2 unit 4's fables and folktales, grade 3 unit 4's area and distributive idea (m3-area-distributive), the CYOA story in ELA grade 4 unit 2, the well story in ELA grade 3 unit 4 and the line plots in math grade 3 unit 7 all exist.

Counts: 2 FIRM, 8 SOFT.

Late leans: from `school_year.py pack` for each course. Each line gives the row, the lean and the call (a lower the demand, b repoint, c "Just in time" note, d stands as written). All are SOFT and all checks ran.
- K to 2: k-la-inform to ek-sentences (d, ELD teaches its own pattern orally, day 6); k-si-inform to ek-describe-aloud (d, teacher models it, day 2); g1-la-inform to e1-main-topic and e1-sentences (d); g1-la-narrate to e1-narrative (d); g1-si-argue to e1-opinion (d); g1-si-inform and g1-si-narrate to e1-describe-present (d); g2-la-inform to e2-main-topic-paragraphs and e2-sentences (d, unit 14 teaches the paragraph itself); g2-ma-argue to m2-odd-even (a, day 404 note: comes later, not used); g2-si-inform to e2-tell-and-record (d).
- 3 to 5: g3-la-inform to e3-sentences (d); g3-si-argue to e3-opinion (d); g3-si-inform to e3-speaking-reports (d); g4-ss-argue to ss4-primary-source (a, day 178 note: works from the research unit's records); g5-si-inform and g5-si-narrate to e5-presenting (d).
- 6 to 8: g6-si-inform and g6-si-narrate to e6-present-claims (c, day 2 note); g7-la-argue to e7-evaluate-argument (c, day 251); g7-la-inform to e7-text-organization (c, day 194); g7-ma-explain to m7-two-step-equations (b, it returns in unit 16, day 294); g7-si-inform and g7-si-narrate to e7-present-salient (c, day 168); g8-la-inform to e8-paragraph-structure (c, day 328); g8-si-inform and g8-si-narrate to e8-present-reasoning (d).
- 9 to 12: g9-la-narrate to e9-w-narrative (c, day 9 "If later"); g9-si-narrate to e9-sl-presentation (d); g9-sc-argue to bio-evidence-common-ancestry (a, day 61 "If later"); g12-la-narrate to e12-lit-structure (d); g12-si-narrate to e12-presentation (d); g12-ss-argue to us2-research-paper (d, no note; a "Just in time" line in unit 32 would help); g12-ss-explain to econ-markets-prices (a, day 497 note: Economics not used).

For the layer above:
- The 9 to 12 frame's Seams, "Picked up" row for g8-la-narrate, describes grade 8's work as "Point of view and episodes". That is grade 6's (g6-la-narrate). Grade 8 hands on dialogue that reveals a character and a flashback (6 to 8 frame Handed on: "a flashback grows into time shifts and parallel plots"). A frame fix is needed. The g8-la-narrate and g9-la-narrate rows of eld.csv sit at near the same depth (finding 8). Raising grade 9 (for example, parallel plots or two time shifts, as the 6 to 8 frame promises) is an owner call on the progression.
- The four frames' rule "for 5 and 6 the frame comes off after the first application day" does not say whether an SI-review Application day counts. Every band now counts it (for example 3 to 5 unit 5 day 81, 6 to 8 unit 1 day 9, 9 to 12 unit 3 day 47), so the frame comes off one or two days before the joint construction. A frame line could settle this either way.
- STANDARD section 6 and the frames' C11 hold lines are stale (finding 4).

For the layers below:
- 3 to 5, units 9 to 25: the day tables in unit plans s09 to s25 copy the plain carried codes of finding 2. The plans and days.csv need one lead-approved change together: `~` on the 4-5 content ids in grade 4 days and on the SI 4-12 ids in grade 5 days, including course-level check days 232, 233, 303, 304, 406, 407, 458 and 459. The gate's unitplan check flags s09 to s18, s20 and s23 when days.csv changes alone.
- 9 to 12: no unit plans yet; the plans to come should put the levels 5 and 6 withdrawal on each unit's first Application day (finding 1).
- K to 2, 6 to 8: none from this read.

Checked:
- Seams: script over all four days.csv. For each row's first day, every eld.csv assumes row is retrieved on or before it or earlier in the band. The only hits are the designed hook days (day 1 names the row, day 2 retrieves). No row is modeled before it is warmed. Every g2, g5 and g8 row is retrieved in the next band at the unit its frame names: 12 of 12, 13 of 13 and 13 of 13 (3 to 5 grade 3 table; 6 to 8 units 1 to 8; 9 to 12 units 1 to 9).
- Ownership: wida-2020.txt has 104 ids; eld.csv owns each once (no multi-owner, none unowned). All 162 progression rows sit in some band's skills, none lost. Every owned id has at least one teaching day and one end-of-unit assessment day in its owner year. The only `~` breach is finding 2.
- Readiness: no `readiness` in any assess column. Assess kinds are end, course and mid (mid in K to 2 units 1, 2 and 19 and 6 to 8 units 1 and 8). Course-level checks are 2 Check days plus 1 Respond day in all 24 checks. Check weeks: K to 2 18/28, 18/28, 17/27; 3 to 5 19/27, 15/29, 18/28; 6 to 8 17/32, 17-18/32, 20/32; 9 to 12 17/32 three times and 16/32. They match the frames and CALENDAR rules 1, 3 and 4. `frame.py calendar` reports no break.
- Help withdrawal: per unit, I compared the first Application day against the 5-and-6 note day in all 107 units (finding 1).
- Safety: none of the four days.csv files has a day that records a voice, scores an accent, uses a device as required, or asks a student to translate or to give status, origin or family work. Replay and audio are optional, with a paper path, in K to 2, 3 to 5 and 9 to 12. 6 to 8 is paper only. These are age-fit and match APPROACH "Sensitive ground" and "What a tool may and may not do".
- Scripts: `sequence.py check` gave 0 failures on all four (before and after). `frame.py check` gave 0 failures on all four ELD frames, and its notes name only unit-day counts. `school_year.py pack` ran on all four (Late leans above).
- days.csv round trip with the csv module is byte-identical on 3 to 5 and 9 to 12, so the edits re-flowed no other row. In the 9 to 12 edit, only the note column changed (72 rows).

Not checked: unit plans, sections, days, items.

Fixed and re-checked:
1. data/plans/english-language-development-grades-9-to-12/days.csv, note column only, 72 rows. The 5-and-6 withdrawal note moved, as from day to day, in every unit 1 to 36: 10 to 7, 34 to 31, 52 to 47, 70 to 67, 93 to 88, 109 to 104, 125 to 123, 139 to 136, 152 to 149, 170 to 165, 185 to 183, 200 to 197, 216 to 213, 232 to 229, 253 to 250, 269 to 265, 287 to 285, 310 to 305, 330 to 327, 346 to 343, 363 to 359, 377 to 375, 391 to 389, 411 to 408, 425 to 421, 440 to 435, 462 to 457, 488 to 486, 506 to 501, 523 to 518, 538 to 536, 552 to 550, 570 to 567, 590 to 585, 608 to 603, 625 to 621. Units touched: 1 to 36.
2. docs/courses/english-language-development-grades-9-to-12/scope-and-sequence.md line 14 (the Entry points bullet). Units touched: all (a course-wide rule).
3. The 3 to 5 days.csv tilde edit (finding 2) was made, tripped the gate and was reverted. The file is byte-identical to the original and the gate is back to 0.
sequence.py check: 0 failures on all four. gate: 9 to 12 has 0 failing findings, 0 new lines (against its baseline); 3 to 5 has 0 failing lines after the revert.

Result after fixes: FAIL (finding 2 stays FIRM, unfixed, pending the lead's joint days.csv and unit plan change).

## Lead's fixes (2026-12-11)

- **Finding 2 fixed.** 3 to 5 days.csv: the 184 codes cells now write the carried ids with `~` (grade 4 days 161 to 320,
  the 4-5 content ids; grade 5 days 321 to 480, the SI 4-12 ids; check days included). Units 9 to 25 copy them in their
  day lists (176 rows) and check-item tables (35 rows), changed cell for cell; the part tables already wrote `~`.
  Course gate 0 new failing lines, sequence.py 0 failures. Filed as delta reads: the scope
  (stamp-read-english-language-development-grades-3-to-5-xgrade-fixpass / -final) and units 1 to 24
  (-sNN-xgrade-delta / -final). Unit 25 is held and takes its own read when it resumes.
- **Finding 1** (9 to 12) filed as stamp-read-english-language-development-grades-9-to-12-xgrade-fixpass / -final. The
  scope line now reads "after the unit's first Application day (the day the note names)".
- **Finding 3 fixed** (the stray periods in the 3 to 5 Host bullets, 25 places). **Finding 4** fixed in 3 to 5 and 9 to
  12 (banner dropped). K to 2 and 6 to 8 keep the stale banner until their scopes next change: dropping it now would
  cost a full K to 2 scope read (its last full read is no longer in git) and stale the 6 to 8 unit reads under way.
- Findings 5 to 10 (SOFT) and "For the layer above" stay open as listed.

Result: PASS. The subject's cross-grade scope read is done; the ELD gate (owner approves the baseline) is next.
