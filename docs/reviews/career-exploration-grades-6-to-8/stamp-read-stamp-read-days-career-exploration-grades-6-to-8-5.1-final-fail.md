STATUS: FAIL
RIPPLE: yes (items.csv s05-X62 stem needs the printed label; u05-1.md 86-session day 63 split; scripts/lesson.py readiness error letters resolve against the current day's unit)

Codex FIRMs: the final reader rejected none (all five upheld, split into six fixes). Its four SOFT calls left unchanged (d064 teller row, d059 home source, d066 timing, d063 credit) were rightly not FIRM: Codex rated them SOFT itself, and each is workable as printed.

## Hunks

- d059 Warm-up (cut "Challenge assumptions about ability by tracing what Jo checks"): removes nothing wrong, but drops a plan line 17 move from day 59. SOFT, see below.
- d059 Check-block (cut "Keep unknown hours open"): fine, the student page still says "Mark missing hours as unknown".
- d059 Shorter: PASS. Seven meetings 6+12+7+6+11+3 = 45 and 86 sessions 6+6+14+7+6+3+3 = 45. Both match u05-1.md lines 261-262 and s05 field 5. Piece names (Missing slip, Entry cards, Parcel tags) match the files. Habit start on day 60 and the return on day 62 agree with the plan.
- d060 Shorter: FAIL. See FIRM 1.
- d062 Before class (cut "Supply invented school goals..."): fine. The student page still says "You can use invented goals".
- d062 Exit: PASS for the day page. The teacher says the label aloud and writes it on the board, which is the spoken half of u05-1.md line 27. The printed half is still missing from items.csv (see RIPPLE).
- d062 Shorter: PASS. 10+5+5+12+5+3+5 = 45, matching the plan (line 261). The Short schedule retry (2 compare, 2 cover and write, 1 check; L, I, C) is correct. The 86-session E60-for-E61 swap matches line 262.
- d063 Shorter: PASS. Seven meetings 6+7+6+15+8+3 = 45, with the E62 pull of 5 inside the cards block and E64 in the last 2 of the brief block, as in the plan. The 86-session 13-minute give-back is split 6 and 7, which the plan leaves unstated (RIPPLE). E64 and E63 stay on separate slips.
- d067 Q8 line, student page: PASS. It matches ALL2.K2 (own learning, reason scored alone) and the s05-Q8 stem ("small moment from today's class") and u05-1.md line 56. Asking the child about their own learning is compatible with the stem.
- d067 Private check and Share: PASS. The copy to Silent check, met or missed, the heads-down counts of missed 1 and missed 3, naming no one and the post-class check match u05-1.md lines 236-237. mark.md has the fields. The At home steps agree.
- d068 Jobs, Accounts, Design bullets and last-five-minutes line: partly FAIL, see FIRM 2. The Jobs fix (a fresh line per cue letter A, B, C, D, E, L, with keys) is sound and each line tests its own error. The Design box fix is sound.
- groups.md Jobs lines A to L: PASS. Fresh cases, each independent and unseen. The keys.md answers are correct (E: Clerk fall = 21; C: mail clerk; A unchanged).
- groups.md Accounts bars: arithmetic correct (11 marks = $55, 8 marks = $40, 5 dollars per mark). `<pre>` is already used in bar.md.
- groups.md Design sketch box: PASS (same class="sketch" div as the existing box).
- keys.md Jobs: PASS, by cue letter and matching groups.md.

## FIRM

1. **d060.md line 83 (Shorter, 86 sessions).** The fix tells the teacher to "cover it" (the Short schedule strip) and have students write from recall. u05-1.md line 262 says the opposite for 86 sessions: "Keep the strip visible for the two marks and omit the habit log until instruction." Covering is the recall-before-looking habit, which is not taught until later that day. Exact fix: replace "Give two minutes to compare cues, cover it, give two to write the clerk's branch and the teller's route, then one to uncover and check." with "Give two minutes to compare cues, two to write the clerk's branch and the teller's route with the strip still visible, then one to check both." Keep "Leave the habit log until you teach it today."

2. **d068.md line 37 (Accounts bullet), with groups.md lines 43-46.** The new wording is "Cover the cost bar and name the excess." Covering the cost bar leaves nothing to measure the excess against, so the teacher cannot run it as written (the lane text said "cost length", which meant the stretch of the income bar equal to costs). Exact fix: "Slide a strip the length of the cost bar along the income bar, cover that stretch and name what is left, $15."

## SOFT

- d059 line 29: the cut sentence was the day's only "challenge assumptions" move from u05-1.md line 17. The error D repair on day 68 now carries it, so this is not FIRM. Restore a short form ("Jo still checks the entries.") if the word cap allows.
- groups.md Jobs C: "Mail clerk" and "Loan analyst: bachelor's degree" read as real routes. They sit under the invented-practice label, but real-sounding routes need a source check (plan line 17). Use plainly invented titles or add the "source to check" tag.
- groups.md Accounts: the retry is a profit case only, but error M shows on loss cases. A loss case would test it better.
- d068 Jobs: one covered key now holds six answers. Say to release only the matching line.
- d059 and d063 Shorter: the piece lists in the print line are not extended for the alternate paths. The Shorter text names the pieces, so this is workable. materials.csv used_days for Missing slip, Entry cards, Parcel tags, Short schedule and Shelf strip do not show the shorter-path days.
- d060 86 sessions: say that the Business actions warm-up gives way to the five-minute retry (it is not stated now).

## RIPPLE detail

- data/plans/career-exploration-grades-6-to-8/items.csv row s05-X62 (line 204): begin the stem with "Invented for practice, Curio Class, 2026. " so the label prints on the half-sheet, as u05-1.md line 27 requires.
- docs/courses/career-exploration-grades-6-to-8/u05-1.md line 262: state the 86-session day 63 split of the thirteen minutes (6 to cards and comparison, 7 to sketch testing).
- scripts/lesson.py ~2306-2321: readiness error letters resolve against the current day's unit, so day 68's unit 6 R2 error F shows unit 5's F. Confirmed from the code and wrongs.csv 254 and errors.csv 105. Not a day-page matter.

Checked: all ten changed hunks against u05-1.md, s05.md field 5, the pieces, items.csv, errors.csv, wrongs.csv and materials.csv. No em dashes in the changed files. Not checked: images, word caps by script, the lesson.py output.

<!-- read-hashes {"day:career-exploration-grades-6-to-8:59": {"courses/career-exploration-grades-6-to-8/u05-1/d059.md": "d7f7ade30b9b43ea"}, "day:career-exploration-grades-6-to-8:60": {"courses/career-exploration-grades-6-to-8/u05-1/d060.md": "ad907d30c7b9e615"}, "day:career-exploration-grades-6-to-8:61": {"courses/career-exploration-grades-6-to-8/u05-1/d061.md": "db2c8a5de3dbb8ee"}, "day:career-exploration-grades-6-to-8:62": {"courses/career-exploration-grades-6-to-8/u05-1/d062.md": "e04680d2b9912fe4"}, "day:career-exploration-grades-6-to-8:63": {"courses/career-exploration-grades-6-to-8/u05-1/d063.md": "5408fe10df0d0a51"}, "day:career-exploration-grades-6-to-8:64": {"courses/career-exploration-grades-6-to-8/u05-1/d064.md": "7423138d54cd6ec5"}, "day:career-exploration-grades-6-to-8:65": {"courses/career-exploration-grades-6-to-8/u05-1/d065.md": "fbd392be51a71747"}, "day:career-exploration-grades-6-to-8:66": {"courses/career-exploration-grades-6-to-8/u05-1/d066.md": "398a1b910659fe4b"}, "day:career-exploration-grades-6-to-8:67": {"courses/career-exploration-grades-6-to-8/u05-1/d067.md": "5ca9a3f010f6af50"}, "day:career-exploration-grades-6-to-8:68": {"courses/career-exploration-grades-6-to-8/u05-1/d068.md": "5d7b320685e5ad4b"}} -->
