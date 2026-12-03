STATUS: PASS
Line: prog english-language-development 6,7,8,9,10,11,12
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/eld.csv, the grade 6 to 12 rows, with the host rows each one names; the WIDA ELD standards each row owns; data/progressions/eld-edges.md; `progression.py check eld` (0 failures); the latest Codex read v84 and the fixes merged since (PR 430, plus PR 412 from the cross-grade read).

Verdict: All 91 rows have a placement and all 104 ids have one owner. PR 430 fixed the row faults v84 found: the grade 7, 9, 10 and 11 social studies rows that offer a family-previewed alternative now give that route its own target and say the alternate sources carry the whole unit, including its check; the grade 11 light argument is about which model explains a given observation; the grade 12 science and math rows name hosts the courses teach at that time (Cascadia plate motion; Precalculus unit 4 exact and inverse values); the Spanish notes no longer exclude valid meanings of asistir and realizar; the grade 12 cognate note no longer calls a Greek root Latin; and the reported-speech model is fixed. No row states something false or unsafe. Five SOFT items remain.

Earlier findings: v84 listed 20 FIRM and 6 SOFT. Seven FIRM were in the rows and are fixed. Eleven were course and day-map items (the 9 to 12 day-map standard codes, the grade 12 frame timing, the 6 to 8 leave-out and mixed-grade rules, the host returns, the adult audiences, the grade 11 email) and are listed for the lower layers. The levels 5 and 6 thinking step is SOFT under this rubric (a design call), and the grade 12 written-request step is flat only against the course, not the rows. Of the v84 SOFT, four still apply to the rows; two are fixed.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/eld.csv:74,79,105 | g6-si-inform, g6-la-argue, g8-la-argue | SOFT | entry points | levels 5 and 6 alone compare two classes, answer a counterclaim or judge credibility; grade 7 then calls the counterclaim new | the same owner call as K to 5: name the step in the common task, or call it the 5 and 6 language stretch | grade 6 to 8 ELD frames |
| data/progressions/eld.csv:81 | g6-ma-argue | SOFT | boundary | "claims are checked with examples" can let two different expressions pass on one value (x + x and x + 2 at x = 2) | "claims are tested with several values and then shown with a property" | grade 6 ELD math unit |
| data/progressions/eld.csv:80,83,93,106 | g6-ma-explain, g6-sc-argue, g7-ma-explain, g8-ma-explain | SOFT | scaffolding | the fade notes say a cloze is gone for levels 3 and 4, but the cloze belongs to levels 1 and 2 | name the level 3 and 4 frame that comes off, or say levels 1 and 2 | grade 6 to 8 ELD math and science units |
| data/progressions/eld.csv:103 | g8-la-narrate | SOFT | entry points | the common task allows a flashback or rising tension; levels 5 and 6 must explain a flashback | "explaining why they used a flashback or how they built tension" | grade 8 ELD LA unit |
| data/progressions/eld.csv:106 | g8-ma-explain | SOFT | host mapping | m8-function-model is named as a lean, but the grade 8 course leaves it unused because the modeling lessons come later | keep m8-linear-equations and mark m8-function-model "when the host reaches it" | none |

For the lower layers:
- 9 to 12 days.csv: all 480 grade 9 to 11 days and 33 grade 12 SI uses carry bare codes where the rows mark the use with "~".
- 9 to 12 scope:14 and frame:109, 299-307: say the model alone from day 1; the grade 12 rows give levels 3 and 4 a frame withdrawn before the end task. Under align up the rows stand; the scope rule and days 531 and 541 follow them.
- 6 to 8 scope:320-323: the leave-out rule assesses an omitted unit's row through a ten-minute model introduction.
- 6 to 8 scope:324-325: places a mixed-grade group by majority; the frame and the ELD standard say by youngest grade.
- Hosts not yet reached in the course, each needing a short return after the host: g7-ma-argue (populations from samples, unit 16), g8-sc-argue (gravity and mass, unit 21), g9-sc-argue (common ancestry, unit 4), g10-sc-explain (reaction rates, unit 16), g11-sc-explain (wave technologies, unit 21), g12-ss-explain (market prices, unit 29), g12-ss-argue (the history research route, units 32 and 36).
- 9 to 12 scope:452, 532: grade 11 already turns the office call into an email; g12-si-inform says a written request is new in grade 12.
- 9 to 12 scope:456, 605, 649, 685: the rows' adult audiences are played by the teacher or heard in seminar.

Counts: FIRM 0. SOFT 5. Lower-layer items 7.

<!-- read-hashes {"prog:english-language-development:10": {"data/progressions/eld.csv#10": "ddb4b65bcdb024c9"}, "prog:english-language-development:11": {"data/progressions/eld.csv#11": "811e3b6472d37139"}, "prog:english-language-development:12": {"data/progressions/eld.csv#12": "5e021f265d3d0015"}, "prog:english-language-development:6": {"data/progressions/eld.csv#6": "2bcdc3559fa57c53"}, "prog:english-language-development:7": {"data/progressions/eld.csv#7": "722b27d73e1c2e09"}, "prog:english-language-development:8": {"data/progressions/eld.csv#8": "15720b1db9ab43e5"}, "prog:english-language-development:9": {"data/progressions/eld.csv#9": "733297537e092db7"}} -->
