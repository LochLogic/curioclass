STATUS: PASS
Line: days math-kindergarten 19-20

Read d019.md and d020.md in full, in order, against the u02-1.md day blocks, the days.csv rows for days 19 and 20, their items, wrongs and handbacks, and the pieces they use. Both days teach what the rows and plan say, in order. Their parts sum to 60 (19: 8+5+5+7+5+20+2+8; 20: 5+5+8+12+20+2+8). The exits are the rows' (s02-X19, s02-X20), and no exit case, picture or number appears in teaching. Hand-offs hold: day 18 records come back on day 19, day 19's packet comes back on day 20, day 20's on day 21, and the leaf transfer is marked after day 21. Each day had one FIRM. Day 19's one-adult gap is fixed. Day 20's exit uses the swallow-size bear pieces, which cannot be fixed in section files.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d019.md:52 | FIRM | one-adult | Counting centers: the teacher guides "one group" for 5 minutes (unit 1 correction) and then another 5 (missed-leaf repair), 10 minutes in all. The page gave the other roughly 24 children no work, so one adult could not both guide the group and keep the room working. The plan (u02-1.md:62) says classmates "work from their cues". | Fixed: "Otherwise guide one group while the others redo their returned page from its cue with their own squares." |
| d020.md:8, 54, 58 (with bear-pieces.md, exit-20.md) | FIRM | safety | The exit uses bear-pieces.md bears of about 0.45 x 0.6 in, five per child (150 pieces), placed on exit outlines of about 0.27 x 0.4 in. They are swallow-size against s02 field 10's floor and not the "large" bears the plan and materials.csv require. They are also too small for five-year-olds to trace with broad crayons. | Not fixable in section files; see the section report, "For the layer above". Open. |
| d019.md:46 | SOFT | one-adult | Connected work lasts 5 min (30 s + 6 x 45 s for O19). The others' task, three links on s02-P19-1, takes about a minute, which leaves about 4 minutes with nothing to do. | Add: "Then show the three squares another way with your own pieces and link a mark to each." |
| d019.md:18 | SOFT | one-adult | Before class asks for five leaves and ten squares per child (450 adult-cut pieces) with no prep minutes. | Name the prep time, or reuse the unit 1 squares. |
| d019.md:50 | SOFT | timing | Returning 30 packets and reading each child's attached cue privately in 5 minutes gives 10 s a child with no transitions. | Pre-place packets in named folders. Read picture cues only to children who ask. |
| d020.md:28 | SOFT | one-adult | "Read cues for one minute" cannot mean 30 private readings (2 s each). It works only if the cues are the picture cues for touch, move and cover laid out before class. | Write "Name the three picture cues (touch, move, cover) aloud for one minute; children find theirs." |
| d020.md:8, 54 | SOFT | one-adult | The print line "Cut five bears from bear-pieces.md" does not say per child, but the exit needs 30 x 5 = 150. Tidy gives 2 minutes to hand out 30 slips plus 30 bear sets (about 4 s a child) while supervising tidy. | "Per child: one bear-pieces.md, cut before class; clip each set of five to its covered slip." |
| d020.md:40 | SOFT | content | "checks eight links": the s02-P20-1 picture has no links to check. | Fixed in place: "joins each of the eight marks to its square". |

Counts: 2 FIRM, 6 SOFT. Day 19: 1 FIRM (fixed), 3 SOFT. Day 20: 1 FIRM (open), 3 SOFT (one of them fixed in place).
Items whose printed task or key changed: none
Data fixes for the lead:
- days.csv day 20 `supplies`: add "u02-1/bear-pieces.md (adult-cut large bears); large paper leaves".
- days.csv days 19 and 20 `codes`: drop K.CC.A.3, which s02 and u02-1.md defer to day 30, or have the owner confirm it. SOFT.
For the layer above: the s02-X20 half-slip bear move cannot meet the small-parts floor; options (a) to (c) are in the section report.
Checked / not checked:
- Checked: the arithmetic for every part:
  - Retrieval and partner rounds: 15 pairs x 90 s.
  - O19 and O20: 30 s + 6 x 45 s = 5 min.
  - Exits: 1 + 2 + 4.5 + 0.5 = 8 min.
  - L20 block: 5 + 3 + 2 = 10 min, with cue ticks at 30 x 6 s = 3 min.
  - After class: 30 x 30 s = 15 min.
  - At-home paths: 2 + 4 + 4 + 10 + 2 + 8 = 30 min.
- Also checked: rule 4 (sevens, clips, blank mats, keys, disks, bears and eight-leaf routes stay out of teaching), error letters and examples, hand-offs from day 18 to day 21, safety, and that no child is asked to disclose home, family or money.
- Not checked: the unit 1 pieces the days cite, the rendered print, and a full key solve (left to the blind key read).
The read found 2 FIRM. Fixed and re-checked:
1. d019.md:52: added independent work for the other children during the ten group-guidance minutes in Counting centers.
(d020.md:40 wording, a SOFT, also fixed.) The day 20 bear safety FIRM is open.
daycheck.py after fixes: clean

## Lead fix (2026-12-13)

The bear-pieces FIRM (safety, swallow-size bears) is fixed by option (a). Item s02-X20's stem and key in items.csv are unchanged; no CSV, s02.md or file above the section was edited.

- courses/math-kindergarten/u02-1/bear-pieces.md: redrawn as "Bear cards", a grid of 20 cards in four rows of five, each card 140 x 190 units = 1.4 x 1.9 in at the 7.3 in page width, with a bear at scale 3.5 (about 1.1 x 1.5 in) inside. One row is one child's five bears, so eight sheets serve 30 children. teacher_note: print at actual size, stack-cut on the straight lines only, never around a bear, and clip each child's five cards to a bear mat. These cards are well over the 1.25 in cylinder floor (s02 field 10).
- courses/math-kindergarten/u02-1/bear-mat.md (new, piece: blank, header copied from bear-pieces.md): a full sheet with a small box holding five close dashed card outlines (3 + 2, 1.4 x 1.9 in each, 0.1 in apart, a grey bear in each) and a Name line, and below it a wide blank patch of 7.2 x 3.85 in (the close box is 4.6 x 4.1 in), where five cards fit far apart. The child moves each card there, draws round it and draws one trail from its old outline. SVG 8.2 in tall, which leaves about 1.5 in for the title, line and foot on a 10 in printable page.
- courses/math-kindergarten/u02-1/exit-20.md: keeps "## s02-X20" and the stem word for word. The small picture is replaced by "Use your bear mat." The slip stays the dated record (name, day, any scribed reason) and is collected on top of its mat. teacher_note rewritten to match.
- courses/math-kindergarten/u02-1/d020.md: materials (per child: exit-20.md, the full-sheet bear-mat.md and five 1.4 x 1.9 in cards from bear-pieces.md; bear-pieces dropped from per class), print (bear-mat.md one full sheet per child; bear-pieces.md at actual size, eight sheets, stack-cut, five cards per child), leans_on (+ bear-mat.md), Before class (clip five cards and the slip to each named mat), Tidy (set out the clipped mats face down), Exit ticket (cards on the close outlines, point to the mat's wide patch, move, draw round and trace; collect each slip on its mat), Other rooms (hand-copy the mat, cut scrap cards at least 1.4 x 1.9 in) and At home exit line.
- docs/courses/math-kindergarten/u02-1.md: E20 (bear cards on bear-mat.md's close outlines, the half slip carries the stem and goes in with the mat), Key moment day 20 (cards 1.4 x 1.9 in, stack-cut on straight lines), day 20 Tidy (set out covered bear mats with five cards) and Exit ticket (the half slip and the bear mat).
- courses/math-kindergarten/u02-1/opener.md: "bear cutouts" now "large bear cards".

Timing, one adult, 30 children: exit 1 min (uncover, cards on outlines, count once) + 2 min independent start + 6 observed x 45 s = 4.5 min + 0.5 min collect = 8 min, unchanged. The mats are set out pre-clipped in the 2 min Tidy, so nothing is handed out inside the exit. Prep moves before class: 8 sheets stack-cut on straight lines (about 8 cuts a stack) and 30 clip-ups.

Checks after the fix: daycheck.py 2.1 clean (d019 clean, d020 clean, no piece lines; d020's teacher page was trimmed back under the 900-word cap). keyprep: 0 faults. printday: every check item prints on a page of its own day. The SOFT findings above are unchanged. item-reads.csv still holds hashes of the old bear-pieces.md and exit-20.md, so s02-X20 needs a fresh key read.

<!-- read-hashes {"day:math-kindergarten:19": {"courses/math-kindergarten/u02-1/d019.md": "4feed10f8fdc47a3"}, "day:math-kindergarten:20": {"courses/math-kindergarten/u02-1/d020.md": "5b3ba7aee05c68ed"}} -->
