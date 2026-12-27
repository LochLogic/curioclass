STATUS: FAIL
Line: days english-language-development-grades-k-to-2 273-295

I read all 23 day files in order, including their headers, classroom procedures, home alternatives, supports, hand-offs and student pages. I compared them with the section blocks, the 23 day rows, 64 item rows, 86 wrong-answer rows, the records and supplied pieces. The full-length headings agree with the stored minutes and total 30 minutes each. The exit sequence generally builds toward the assessment successfully. Four additional faults begin in the day files. The shared section faults above also need correction before these days are ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d275.md:17,86; d279.md:17,86 | FIRM | content | Both days declare `credit: ours` while their Credit sections identify an adaptation. `days.csv:275,279`, `s12.md:154` and `LESSON-DAY.md:298–310` require the sentence-study adaptation credit. `lesson.py:2513–2517` omits the header credit from the student footer when its value is `ours`. | On both days replace the header value with `Adapted from EL Education K-5 Language Arts Curriculum, 2017, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. Changed by Curio Class.` Keep the corresponding teacher credit and the original science sentences. |
| d282.md:15,52 | FIRM | content | The print line requires the covered sequence sheet to be used “for pointing only.” The exit requires a private mark on the numbered sheet. The section plan at 290 and the key distinguish the initial match from the subsequent oral retelling. Without an agreed record, a teacher can lose the initial choice once the pictures are covered. | Specify one numbered sequence sheet per child on which to mark the chosen row, or one numbered scrap per child for a row mark. Scan and retain that choice before covering the pictures. Use the same method in the folded 283 opening. |
| d284.md:40,78 | FIRM | lost | The level 5 and 6 direction says to use speech without cards or frames. This removes the cards from the day's defining practice. `days.csv:284` calls for “Report-page steps rounds with step cards.” `s12.md:33` carries the cards on 284, and `u12-1.md:323–325` explicitly trades and orders them. | Let all entry points manipulate the step cards during the practice rounds. Give 5 and 6 no sentence frame. Remove the cards for every child's independent explanation. |
| d285.md:48 | FIRM | handoff | Day 284 promises a repair for changed order, and `u12-1.md:341` requires the group to recall each move and place the caption. The receiving day demonstrates the deer build, then asks the group only to place a puppy caption. Correct placement alone cannot show whether the child has recovered the three-step order. This loses the named G repair in `wrongs.csv:940`. | Keep two minutes for the deer model. In the next two minutes have each child reconstruct the dog page with its picture, heading and caption in the modeled order, cover it and indicate the three moves. Use the final minute to verify order. All other children continue the nursing-caption task. |
| d274.md:36 | SOFT | content | The direction to point to the dog's food follows placement of the words “Animal meal” and “A dog eats.” Neither `details.md` nor the dog cards actually shows a meal. The topic-and-fact lesson can still run from the words. | Before the lesson draw a small food bowl on the example scrap, or change the instruction to point to the word naming the action. |
| d275.md:15,26,48 | SOFT | one-adult | The print and preparation lines describe shared strips for pairs. Independent work asks each child to place the repeat phrase. The materials row provides a student set, but the distribution instruction could leave 15 sets for 30 children. | Give both children a repeat-phrase slip for the independent part. Keep the remaining sentence pieces shared during practice. |
| d277.md:32 | SOFT | other | The partner repair refers to another pair of moon views. The day lists the school chart and picture bank, while the timed moon set is listed only for 275 and 276. The named cutout and fixed roof permit a paper fallback. | Specify that partners make two positions with the existing paper moon and roof, or carry the timed moon cards into 277 in the header and materials data. |
| d290.md:26,52 | SOFT | timing | The seven-minute exit leaves 420 − 180 − 45 − 90 = 105 seconds to examine 30 boards and gather sets. That permits at most 3.5 seconds per board before gathering. The numbered-grid route requires following multiple selected cells and a separate likeness row. This is tight, though the preserved choices allow later inspection. | Use the live scan for presence of two actors and a separate likeness selection. Retain the numbered arrangements for the existing five-minute marking period, where the teacher can inspect the links individually. |
| d291.md:36 | SOFT | handoff | The teacher is told to find the picture indicated by each child's caption on the 289 report. That exit requires a topic, visit and likeness with labels. It does not require a single conventional caption. A valid labeled report may have several labels instead. | Ask each child to indicate the picture that one chosen label or caption describes. Use the supplied loose caption for the placement reminder if the report has only labels. |
| d292.md:26,36,54 | SOFT | other | The independent repair requires the F group to match a loose caption with two pictures after the instruction to clear everything except picture words. The opening already uses the fawn and puppy, so the necessary material can be retained without another print. | Prepare a loose copy of “The fawn has spots” with the two practice pictures on scrap. Keep them in a separate folded repair packet and reopen it during the assigned sort, away from the assessment material. |

**Counts: 4 FIRM, 6 SOFT.** The credit fault on 275 and 279 is counted once where it starts. The five section findings are counted only in the section report.

| Day | FIRM | SOFT |
|---|---:|---:|
| 273 | 0 | 0 |
| 274 | 0 | 1 |
| 275 | 1 | 1 |
| 276 | 0 | 0 |
| 277 | 0 | 1 |
| 278 | 0 | 0 |
| 279 | 0 | 0 |
| 280 | 0 | 0 |
| 281 | 0 | 0 |
| 282 | 1 | 0 |
| 283 | 0 | 0 |
| 284 | 1 | 0 |
| 285 | 1 | 0 |
| 286 | 0 | 0 |
| 287 | 0 | 0 |
| 288 | 0 | 0 |
| 289 | 0 | 0 |
| 290 | 0 | 1 |
| 291 | 0 | 1 |
| 292 | 0 | 1 |
| 293 | 0 | 0 |
| 294 | 0 | 0 |
| 295 | 0 | 0 |

**Data fixes for the lead**

- None required for the four additional day FIRMs. The corrections can use existing materials and items.
- If the timed moon cards are retained instead of using the cutout on 277, add `277` to `materials.csv:sky moon` `used_days` and add `sky moon` to `days.csv:277` `supplies`.
- The shared section schedule and assessment-source changes are listed in the section report.

**For the layer above**

The section report identifies the shorter-period schedule conflict, comparison answers in the unit assessment source and missing unit register entries. Resolve those once at their originating layers. The section's independent-work and turn allocations also need the shared changes described there.

### Exit and assessment evidence

The following checks distinguish an instructional model from a supplied answer. I treated listening and retelling a report, reading a picture and recalling an observed build as the intended skills. The concern about the separate comparison questions is recorded upstream.

| Item | Teaching evidence | Where I checked for the answer |
|---|---|---|
| X273 | d273:32,36,40 teaches chart direction and recurrence. | `chart.md`, `bank.md`, `view273.md` and the spoken options at 52. Only the second row has two rises. |
| X274 | d274:32,36,40 teaches shared parts and *both*. | Masked deer photograph, maple and dog cards, `pairs.md`, the face reveal at 52 and home directions. Both ears and noses are visible. |
| X275 | d275:36,40,48 teaches the event and frequency phrase. | Sunrise strips, frames, chart, `view275.md` and the four loose spoken choices. The child assembles a sentence for the different sunset record. |
| X276 | d275:36,44 and d276:36,40 teach apparent height changes. | Host timed moon pictures, school chart and the new arch strip. The strip shows low, high, low across the view. |
| X277 | d277:36,40,48 teaches topic and dated supporting facts. | Shared sunrise map, blank map, mixed labels, mill strip and spoken account at 52. The strip is removed before the child maps the account. |
| X278 | d278:36,40 and the host robin and fawn readings teach actors, signals and responses. | `accounts.md:13`, host sequence, `view278.md`, spoken row descriptions and home script. Only the first row preserves the requested order. |
| X279 | d279:36,40,48 teaches joining the two clauses. | Cheep model, movable strips, `view279.md` and separate action descriptions. The reaching example requires the child to create the link. |
| X280 | d278:36 and d280:36,40 teach the difference between pictured and heard evidence. | Host robin captions, wide feeding photograph, practice drawings and `view280.md`. The reserved close drawing shows no adult response. |
| X281 | d281:36,40,48 teaches assigning actions to roles. | `accounts.md:17`, detail strips, role sheet and mixed labels. The account introduces two short calls. The blank role boxes do not assign actions. |
| X282 | d282:36,40,48 teaches matching actors and actions to heard reports. | Twig sequence, spoken account and the covering instructions. The bottom row matches. The conflicting recording directions are reported above. |
| X283 | d283:32,36,40 teaches sequence and the benefit of caption placement. | Deer demonstration, frames, step cards and the oak build. The oak explanation uses a different order. |
| X284 | d283:36,40 and d284:36,40 teach ordering and explaining the steps. | Maple and deer practice, time words, shell picture and hidden demonstration. The shell is inserted last. |
| X285 | d285:36,40,48 teaches how captions identify an action. | Wheelbarrow page, deer captions, mixed loose words and the uncaptioned chick portrait. The key accepts other visible actions. |
| X286 | d274:36, d281:36–40 and d286:36–40 teach likeness, actions and evidence. | Host captions, photo, shared map, reserved nest view, report sheet and loose labels. The two pictured actors have shared visible features. |
| X287 | d287:36,40,48 teaches supplying the actor and action for an absent reader. | Revised 286 report, covered rehearsal pictures, worm close-up and the pointing utterance. No completed caption is supplied for that view. |
| X287b | d287:36,40,48 teaches what a reader gains from revision. | The child's own completed caption and the second spoken question. The key allows an accurate explanation of remaining ambiguity. |
| X288 | d279:36 and d288:32,36,40 teach how *when* links actions. | Drum and robin models, `accounts.md:19`, empty action spaces and the new sentence. The child locates the two linked actions. |
| X288b | d287:48 and d288:36,40,52 establish inspection of both actions in the child's own page. | Private book page and `self.md`. The judgment depends on the individual page, and the key separates reflection from writing quality. |
| X289 | d281:36, d286:48–52 and d289:36–40 teach reporting from heard and visible evidence. | Removed robin model, resting tunnel picture, `accounts.md:21`, spoken account and blank paper. The child constructs a report from the new case. |
| X290 | d279:36, d281:40 and d290:36–48 teach linking, likeness and word substitution. | `words290.md`, numbered grid alternative, entrance pictures and spoken directions. The words are mixed and include alternatives. |
| X291 | d283:36, d284:36–40 and d291:36–40 teach order and reader purpose. | Feather pieces, private witness icons and earlier report. Any witnessed order is accepted. Independent minutes require the shared correction. |
| X292 | d282:36–40, d289:48 and d292:36–40 teach recovering and passing on reports. | Tunnel view, picture bank and `accounts.md:23`. The second visit is a result-first account. The reduced turns are reported at section level. |
| I1a | d277:36, d281:32 and d289:32 teach distinguishing topic from details. | `scripts.md:15`, source and listening sheets, heading choices and the material issued to both groups. The square represents the feeding topic. |
| I1b | d278:36, d281:36 and d282:36–40 teach distinguishing the cue from the response. | `scripts.md:17`, listening sheet and neutral action descriptions. Upper right to lower right is the correct match. |
| I2 | d278:36, d280:40, d281:36–40 and d286:48–52 teach signal meaning, roles and labeled reporting. | `scripts.md:19`, blank report space, closed-beak source, loose labels and picture bank. The listening sheet is collected first. |
| I3a | d279:36–40, d282:52, d286:48 and d292:40 teach linking a complete cue to its response. | `scripts.md:15,21`, resting picture, separate picture words and the conference procedure. The child retells the heard account. |
| I3b | d274:36, d281:40 and d286:40 teach the visible likeness. | `scripts.md:15,23` and `source.md`. The exact beak comparison is supplied in the unit's account. See the upstream finding. |
| I3c | d274:36,44 and d281:40 teach a visible contrast. | `scripts.md:15,25` and the resting pair. The unit's account supplies the smaller-chick comparison. See the upstream finding. |
| I4a | d283:36, d284:36–40 and d291:48–52 teach recovering actual order. | `scripts.md:27` and the three demonstration pieces. Shell, leaf and stone orders agree with their respective keys. No numbered history is shown. |
| I4b | d283:36–40, d284:40 and d287:36 teach the reader benefit. | `scripts.md:29` and unnumbered finished pages. A valid reader reason is accepted independently of order recall. |
| R295a | d277:36, d281:32 and d295:37 teach topic and signal purpose. | `accounts.md:25`, mixed retry bank and covered log account. The child constructs a heading. |
| R295b | d278:36, d281:36 and d295:37 teach possible protective responses and role assignment. | Puppet drawings, `accounts.md:27` and mixed retry bank. The protection case differs from feeding practice. |
| R295c | d273:36, d275:36 and d295:37 teach recurrence. | Window records, `accounts.md:29` and retry bank. The permissive common-feature key is reported at section level. |
| R295d | d283:36, d291:40 and d295:37 teach ordering and caption purpose. | Cloud page, `accounts.md:31` and mixed retry bank. The reported order comes from the maker's note. The child supplies the reader reason. |

### One-adult and hand-off checks

- **Ordinary partner work** uses 15 simultaneous pairs. Six turns × 45 seconds + 30 seconds to reset = 300 seconds. The additional four turns × 45 seconds = 180 seconds. These fit the stated ordinary exchange blocks.
- **Return work** ordinarily uses 1 + 2 + 2 = 5 minutes. The two private follow-ups require 2 × 45 = 90 seconds. The matching practices and returns are present, subject to the reported independent-work and G-repair faults.
- **Day 292** has 2 opening minutes + 4 listening + 1 demonstration + 20 visits + 3 exit = 30. Each of the first five pairs has 20 − 5 sorting minutes − 4 visit minutes = 11 paired minutes. The stagger avoids asking the teacher to hear two speakers at once. The exit turns still require correction.
- **Days 293–294** use ten visits each. Four prompts of five seconds, replies of 30 + 20 + 25 + 15 seconds and ten seconds to mark and switch total 120 seconds per visit. The higher-entry comparison substitution also totals 120 seconds. Day 293 gives 2 + 4 + 2 + 21 + 1 = 30 minutes. Day 294 gives 3 + 20 + 5 + 2 = 30 minutes.
- **Day 295** gives 2 + 18 + 3 + 6 + 1 = 30 minutes. The first model overlaps return, followed by three remaining minutes for that group and three further five-minute rotations. Six independent minutes meet the course shape reported by `dayshape.py`.
- **Marking** at 30 × 10 seconds, 30 × 20 seconds and 30 × 40 seconds gives 5, 10 and 20 minutes respectively. The longer assessment marking has its stated reason.
- **Boundary hand-offs** match the adjacent pages. Day 272:87 returns its map or cue without further repair, received on 273:32. Day 295:81 carries the observation unscored, received on 296:25,35. I checked those adjacent instructions only.

**Late leans**

- `g1-sc-inform` → `science:s1-parent-offspring` — **(d) stands as written.** The opening five days use the earlier likeness and sky work. Day 278:36 introduces the signal and response directly through the robin, fawn and rain accounts. Children can participate if the host lesson has been delayed.

**Checked / not checked**

- Checked the engine order, role headings, all-student responses and teacher actions, solo tasks, exits, return routes, ordinary and shortened timings, material lists, safety, supports, sources, keys and assessment separation.
- Compared the section's timed headings, Show entries, `drop_first`, `look_back`, materials and exit references with every day file and its day row. No mechanical disagreement was found in those fields.
- Both verbose day-shape checks returned no in-scope findings. `frame.py check` and the additional Kit 21 check returned zero failures.
- Full `lesson.py check` could not finish because the sandbox had no writable temporary directory. The read-only course checker returned **0 failures in 23 days**. Its two in-scope notes concerned earlier-section numbers on 277 and 285. Both earlier activities are identifiable from the day text. Printing and physical page fit remain unchecked.
- Student-page counts were 11–39 words. The supplied directions require adult reading of the additional print. I did not assume independent decoding of the word banks. Actual classroom timing and individual access arrangements remain untested.
- External source checks and their limitations are recorded in the section report. No finding rests on memory. No files were changed.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**

<!-- read-hashes {"day:english-language-development-grades-k-to-2:273": {"courses/english-language-development-grades-k-to-2/u12-1/d273.md": "18fbac1bc3405689"}, "day:english-language-development-grades-k-to-2:274": {"courses/english-language-development-grades-k-to-2/u12-1/d274.md": "7f9e9157f70a3d8a"}, "day:english-language-development-grades-k-to-2:275": {"courses/english-language-development-grades-k-to-2/u12-1/d275.md": "a7ab1ac3c105e81b"}, "day:english-language-development-grades-k-to-2:276": {"courses/english-language-development-grades-k-to-2/u12-1/d276.md": "52b5168bd9586725"}, "day:english-language-development-grades-k-to-2:277": {"courses/english-language-development-grades-k-to-2/u12-1/d277.md": "0a48f337ce613890"}, "day:english-language-development-grades-k-to-2:278": {"courses/english-language-development-grades-k-to-2/u12-1/d278.md": "438ac1229314dddc"}, "day:english-language-development-grades-k-to-2:279": {"courses/english-language-development-grades-k-to-2/u12-1/d279.md": "952b4ef5f7658293"}, "day:english-language-development-grades-k-to-2:280": {"courses/english-language-development-grades-k-to-2/u12-1/d280.md": "ff7909d8b1ee3dc9"}, "day:english-language-development-grades-k-to-2:281": {"courses/english-language-development-grades-k-to-2/u12-1/d281.md": "701cba9cac905fe8"}, "day:english-language-development-grades-k-to-2:282": {"courses/english-language-development-grades-k-to-2/u12-1/d282.md": "8eb7b0bd66ed3faf"}, "day:english-language-development-grades-k-to-2:283": {"courses/english-language-development-grades-k-to-2/u12-1/d283.md": "82f03cf3da7ef224"}, "day:english-language-development-grades-k-to-2:284": {"courses/english-language-development-grades-k-to-2/u12-1/d284.md": "06445bf801eafcc9"}, "day:english-language-development-grades-k-to-2:285": {"courses/english-language-development-grades-k-to-2/u12-1/d285.md": "04dc815d287b6704"}, "day:english-language-development-grades-k-to-2:286": {"courses/english-language-development-grades-k-to-2/u12-1/d286.md": "01d32da534e5362c"}, "day:english-language-development-grades-k-to-2:287": {"courses/english-language-development-grades-k-to-2/u12-1/d287.md": "fdbb02c64061552c"}, "day:english-language-development-grades-k-to-2:288": {"courses/english-language-development-grades-k-to-2/u12-1/d288.md": "63db57d001cd769b"}, "day:english-language-development-grades-k-to-2:289": {"courses/english-language-development-grades-k-to-2/u12-1/d289.md": "be70630997d465f5"}, "day:english-language-development-grades-k-to-2:290": {"courses/english-language-development-grades-k-to-2/u12-1/d290.md": "2c9d23daa105c8b8"}, "day:english-language-development-grades-k-to-2:291": {"courses/english-language-development-grades-k-to-2/u12-1/d291.md": "22e195f6949460b2"}, "day:english-language-development-grades-k-to-2:292": {"courses/english-language-development-grades-k-to-2/u12-1/d292.md": "e951bf4b489c207a"}, "day:english-language-development-grades-k-to-2:293": {"courses/english-language-development-grades-k-to-2/u12-1/d293.md": "a742d3d5f8edf897"}, "day:english-language-development-grades-k-to-2:294": {"courses/english-language-development-grades-k-to-2/u12-1/d294.md": "f15e0f37aa6b9840"}, "day:english-language-development-grades-k-to-2:295": {"courses/english-language-development-grades-k-to-2/u12-1/d295.md": "c962ae499037788c"}} -->
