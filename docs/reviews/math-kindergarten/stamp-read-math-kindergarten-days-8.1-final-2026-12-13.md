STATUS: PASS
Line: days math-kindergarten 135-139

I read days 135 to 139 in full, in order. I judged each against its plan block in u08-1.md, its days.csv row, its items and the pieces it uses. Every day's minutes add to 60, and the observation roster reaches all 30 children (6 a day for 5 days, 45 s each). The unit 7 language roster has 30 places (6 a day on days 136 to 140). Before fixes, 8 FIRM faults:
- Day 135 left out two retrieval prompts the unit plan requires, and its sort used small cut cards.
- Day 136 left out the plan's P repair.
- Day 138 put two repair groups in one five-minute slot for one adult, and its exit text described a picture the exit does not print.
- Day 139 had a spliced, unreadable centers paragraph, left out the plan's P contrast, and named an "error x" that contradicts the plan and day 140.

All are now fixed, and daycheck.py is clean.

Timing arithmetic:
- Day 135: 8+5+5+7+2+25+8=60. Model 2+3+1+1=7; Connected 1+1=2; centers 10+5+8+2=25; exit 3+6×0.75+0.5=8.
- Day 136: 5+10+7+5+25+8=60. Transfer 1.5+3+6×0.75+1=10; game 3×1.5+0.5=5; practice 8, with the teacher's P group in the first 5 while the others do 4×2=8 minutes of independent repairs; tidy 2.
- Day 137: 5+10+5+10+12+10+8=60. Counting instruction 8×1+2=10, which is 80 echoed names, about 3 s per utterance: tight but possible. Centers 3+(6×0.75+0.5)+2=10.
- Day 138: 5+5+10+12+20+8=60. Model 5 (C) + 5 (D); Connected 9+3; centers 5+13+2, with language turns 6×0.75+0.5=5 inside the 13.
- Day 139: 5+5+10+12+20+8=60. Centers 3 (A138 revision) + 5 (game) + 10 (sequences, language turns inside) + 2 = 20.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d135.md:32 | FIRM | content | s08 field 4 and plan day 135 retrieval require "Show one feature of the cube" (one 45-s sample) and "Fix the arrow so we go from fewest to most". The day had neither. | Added both prompts, with the key dots, stripes, rings, inside the existing 2 + 3 minutes. Unscored. |
| d135.md:38 | FIRM | safety | "Cut only the six loose cards" meant about 180 paper pieces of 0.3 to 0.5 in, against frame.md "large intact pieces that cannot be swallowed". The day also never told children that mat icons are not counted (see the section report). | Changed to "Nothing is cut: children draw a line from each loose picture to its mat", plus the label-line script. |
| d135.md:56 | SOFT | other | Plan centers include "a reversed practice arrow" in the eight practice minutes. The day has only the count boundary. | Add one reversed-arrow partial to the eight minutes. |
| d135.md:62 | SOFT | timing | Exit: 3 + 6×0.75 + 0.5 = 8 leaves no time to hand out or read the stem. | Shorten or skip an optional observation when needed. |
| d136.md:47 | FIRM | content | The plan's section 4 P row and day 136 block give "five for P with the supplied run from 1 to 3"; the day had no P repair for day 135 reversals. | In the first five of the eight minutes the teacher meets the P group: turn the arrow on 1, 2, 3, then place a fresh partial run (4 and 6 around 5). The others do the four two-minute repairs alone. |
| d136.md:43 | SOFT | one-adult | During the 4.5 min of E/F turns, the other children's task is only "work independently". | Name it: their own practice sheet. |
| d136.md:38 | SOFT | other | The plan puts the 18-disk array in Connected work; the day moves it to centers. | Fine as is; align the plan or the day. |
| d137.md:46 | SOFT | other | The plan says "Three minutes to finish partial story pictures. Omit the game". The day uses the G137 game cards for a quiet correction. The data rows exist, so this is listed as a data fix. | Lead's choice. |
| d137.md:84 | SOFT | handoff | Next-day note said "choose one priority" for C or D. | Updated to match day 138: D in Return and repair, C in the first five Model minutes. |
| d138.md:28, 32 | FIRM | one-adult | Return and repair offered C or D per child in one five-minute slot: one adult cannot run two groups in five minutes. The plan says "Repair D... Save C for Model" and Model "First five minutes for C"; the day's Model had no C. | Return and repair now takes D (s08-R-D138). The Model's first five take C (s08-R138), the last five D (s08-P138-1, s08-Q-why138). |
| d138.md:52 | FIRM | content | The exit text said "Read the minus-one and plus-one icons... complete the two picture spaces as one neighboring-count relation". exit-138 has one arrival and one space, and s08-X138 says "No one-less demand". | Replaced with "Read the context separately first: Eleven counters are here and one joins... one blank space; there is no one-less ask". |
| d139.md:40-50 | FIRM | other | The centers paragraph was spliced mid-word ("gives immedia[...]te feedback"), so its order and minutes could not be followed. The plan puts A138 revision in the first three minutes. | Rewrote it: three minutes A138 revision, five game, ten sequences with the five language minutes inside, two tidy. |
| d139.md:32 | FIRM | content | The plan Model says "contrast a reversed run (P) on a started row with forward counting"; the day had no P. | Added: write 8, 7, 6 with its arrow beside 6, 7, 8 counted forward; children mark the arrow that starts at the smaller end. |
| d139.md:84 | FIRM | handoff | "A descending order gets a descriptive note, error x" contradicts the plan (P, repaired in day 140 centers) and day 140 ("error P"). | Now "error P, repaired in day 140 Counting centers...". wrongs.csv still says x; see data fixes. |
| d139.md:28 | SOFT | other | The plan's retry "two in a column gaining one to make three" is missing. | Add it if time allows. |
| d139.md:48 | SOFT | content | The row goal says "start a count from a chosen number", but s08-P-start139 has the adult supply six. | Let the child choose the start in the second pass. |

Counts: 8 FIRM, 11 SOFT.
- Day 135: 2 FIRM, 2 SOFT.
- Day 136: 1 FIRM, 2 SOFT.
- Day 137: 0 FIRM, 2 SOFT.
- Day 138: 2 FIRM, 0 SOFT.
- Day 139: 3 FIRM, 2 SOFT.
- Section-wide SOFTs are in sec-8.1.md.
Items whose printed task or key changed: s08-X135, s08-X139, s08-S135, s08-L135-1, s08-L135-2, s08-L135-3 (pictures only; see the section report). No key changed.
Data fixes for the lead: wrongs.csv s08-X135 and s08-X139, error x → P; add errors.csv row 8,P; correct the s08-Q135 to Q139 Shown samples; s08-S135 steps without cutting; decide the s08-G137 rows. The exact rows are in sec-8.1.md.
For the layer above: s08.md field 6, add register letter P. s08.md field 4 and s08-Q135-flat, use one wording. Both are in sec-8.1.md.
Checked / not checked:
- Checked: each part's minutes; the one-adult load; observation and language-roster reach; hand-offs between days (134 to 135, through 139 to 140); rule 4 against each exit (the exit cases 5/3/0, 7 vs 9, 7+1, 11+1 and 13 to 16 do not appear in teaching or practice); the safety of small pieces; and no child is asked to tell about home or family.
- Not checked: solving every check item; the blind key read does that.
The read found 8 FIRM. Fixed and re-checked:
1. d135:32: added the cube-feature and arrow retrieval prompts.
2. d135:38: link lines replace cutting; added the label-line script.
3. d136:47: added the P group in the first five practice minutes.
4. d138:28 and 32: D in Return and repair, C in the first five Model minutes.
5. d138:52: the exit text now matches exit-138 and s08-X138.
6. d139:40-50: rewrote the centers in plan order.
7. d139:32: added the P contrast to the Model.
8. d139:84: error x → P.

I trimmed duplicate prose on days 135, 136, 138 and 139 to stay under the 900-word cap. The handback wording ("day N's written tasks and day N's exit") is kept.
daycheck.py after fixes: clean

## Lead data fixes (2026-12-13)

- items.csv s08-Q135 to s08-Q139: the "Shown:" sample now gives each day's own supplied stretch (nine to thirteen; seventeen to twenty; sixteen to twenty; forty-nine to fifty-three; fifty-nine to sixty-three), matching key-teacher.md, which already printed these.
- errors.csv: added register row 8,P (Reverses the requested order), day 135, as given in data fix 2.
- wrongs.csv s08-X135 and s08-X139: error x -> P. s08-X135's note now says P only when the whole run is reversed, otherwise describe the miss.
- items.csv s08-S135 steps: loose cards -> pictures linked to their mats by drawn lines, nothing cut, mat icons above a label line and not counted.
- items.csv s08-G137-1 to G137-6 steps: rewritten as the three-minute quiet correction day 137 runs (no maker/checker game; immediate checking against the supplied picture). Rows kept, since d137 cites them.
- key-teacher.md (u08-1) synced word for word for S135 and G137-1 to G137-6.
- Not applied: s08.md field 6 letter P and the field 4 day 135 wording (layer above). s08-G137-4 is 4 - 3 = 1, the same fact as the C151 choice that 8.3 set aside; it was not flagged by an 8.1 read, so it is left for the lead.

Checks after: plan.py tables (0 files changed; s08.md unchanged); plan.py check 12 FAIL, the same 12 known same-stem lines; daycheck.py 8.1, 8.2, 8.3 no FAIL lines.

<!-- read-hashes {"day:math-kindergarten:135": {"courses/math-kindergarten/u08-1/d135.md": "779ce4956d32471e"}, "day:math-kindergarten:136": {"courses/math-kindergarten/u08-1/d136.md": "f38316c5933a0fa5"}, "day:math-kindergarten:137": {"courses/math-kindergarten/u08-1/d137.md": "38ad2a9b3649a756"}, "day:math-kindergarten:138": {"courses/math-kindergarten/u08-1/d138.md": "d6ea1c3b6db882a7"}, "day:math-kindergarten:139": {"courses/math-kindergarten/u08-1/d139.md": "3c0227ece0d80850"}} -->
