# Audit: the 292 unbuilt ELA, social studies, ELD and library tool specs

Written 2026-12-08. Read-only audit of /home/user/curioclass. Scope: the 292 ids in
/tmp/toolaudit/list-spec-ela-ss.txt (ELA 147, social studies 122, ELD 16, library 7), all at stage `spec`.

## What I read, and what I did not

- All 292 concept paragraphs (data/tools-concepts.csv), in full. The kind, mechanic and verdict for 258 of the 292
  rest on the concept paragraph only; I did not open their spec.md.
- 34 spec.md files: vowel-team-tag in full; for the other 33 the sections One idea, Who and how, Standards map,
  Screens and modes, Content and Can it be beaten?, each cut at a few hundred characters (rhyme-time-rumble,
  big-book-pointer, sentence-train, echo-reader, word-zoo, main-idea-umbrella, syllable-surgeon, story-blanks,
  headline-writer, inference-interrogation, summary-squeeze, argument-x-ray, counterclaim-rally, rhetoric-spotter,
  tone-dial, satire-decoder, question-sharpener, claim-quote-comment, cer-builder, boolean-builder, backpack-pack,
  capsule-from-1965, the-last-carousel-ride, map-maker, settle-the-valley, why-the-pony-express-ended,
  hunter-to-farmer, unlabeled-archive, evidence-corkboard, layers-and-scales, inflation-wallet, two-space-races,
  fed-chair, whose output was cut after One idea). So "read in full" is true of one; the rest were read in their load-bearing sections. No idea.md read.
- docs/agents/SPEC.md (first 60 lines and a grep), IDEA-PASS.md and GUEST-SPEC.md (grep only).
- docs/APPROACH-ELA.md lines 95 to 180 and docs/APPROACH-SOCIAL-STUDIES.md lines 60 to 130.
- Field 8 ("Tools and supplies across the unit") of every section plan sNN.md in the ELA, social studies, history,
  civics, economics, government, geography, ELD, library and psychology course folders (188 plans matched by script;
  about 60 read by eye).
- TOOL-ASKS.md for ELA grade 2, ELA kindergarten and World History I, in full.
- Two written days in full (courses/english-language-arts-grade-2/u02-1/d034.md,
  courses/social-studies-grade-3/u04-2/d076.md) and the folder listings and sort cards around them.
- data/progressions/ela.csv (374 skills) and social-studies.csv (418 skills): columns profiled by script, the
  foundational rows read.
- Not checked: ELD and library course plans beyond field 8; the idea.md files; any built tool.

## The four findings that decide everything else

**1. The specs were generated one per catalog module, and the catalog is not the curriculum.**
data/tools-concepts.csv has 800 concepts over 797 distinct module_ids (data/modules.csv has 814 modules). One tool
per module, with three exceptions. docs/agents/IDEA-PASS.md line 3 calls the job "firm up every catalog tool that
is still only a catalog line (474 tools)", and its template is "Module: <module_id>, grade <g>. Codes: <codes from
the module>". docs/agents/SPEC.md makes each spec carry a "Standards map" with one row per standard code. Format
variety was imposed by quota, not by the idea: SPEC.md lines 24 to 27, "No format above 25% of any subject", "Each
subject uses at least 8 formats", "No three tools in a row with the same format within a grade".

The ELA modules are skill topics (ela-2-author-s-purpose, ela-3-main-idea-and-key-details, ela-4-text-structures).
The ELA courses are not built that way. Their units are knowledge topics around anchor texts: grade 2 is "Schools
and community", "Fossils tell of Earth's changes", "The secret world of pollination", "Providing for pollinators";
grade 6 is a flood year, Babylonian law, storm forecasting, writing systems; grade 9 is suspense stories, the
Odyssey, stories in translation, "Appeals for union, 1796 to 1863", teen sleep, Darwin, Romeo and Juliet.
APPROACH-ELA line 96: "A strategy is taught where a text needs it, never as a unit of its own." A tool whose whole
subject is "main idea" on three invented passages about bees, seeds and the Wright brothers (main-idea-umbrella)
is a unit of its own for a strategy. That is the module model contradicting the course model, 147 times.

The social studies modules use a generic grade sequence (grade 6 ancient world, 7 medieval, 8 early US, 9 and 10
world, 11 US, 12 government, economics, psychology). The courses follow a different one: grade 3 is the student's
own place and state, grade 4 North America, grade 5 US history through Reconstruction and after, then World
Geography and Ancient Civilizations I and II, grade 8 civics, World History I and II, US History I and II. So the
grade on most social studies specs is wrong for the course that would use the topic. Example: evidence-corkboard is
a grade 8 Erie Canal case; the Erie Canal appears in the plans of social-studies-grade-4, ELA grade 4 and US
History I. Topics in specs that no course plan mentions at all (grep over docs/courses, sNN and uNN files): Pony
Express, Lake Chad, the 1871 Chicago Fire, Helen Keller, Patrick Henry, Phineas Gage, Goldilocks.

**2. The written curriculum asks for almost no tools in these subjects, and none of these.**
Field 8 of the section plans, by pattern match: 62 of 73 ELA section plans and 109 of 115 social studies, history,
civics, economics and psychology section plans say "Tools: None" (or "no key tool", "Bespoke tools: None"). Typical:
"Tools: None. Print is the instrument throughout; no tool asks are needed" (us-history-i/s01.md). "Tools: None.
Paper supports source comparison and annotation" (social-studies-grade-5/s08.md). APPROACH-SOCIAL-STUDIES line 97:
"Almost every kindergarten to grade 3 day names no tool". APPROACH-ELA line 176: "Tools are about a tenth of the
year".

Every tool the plans do name, in all of these subjects:
- a shared offline text editor or word processor that prints (ELA K s02 days 69, 75; grade 1 days 67, 73, 74;
  grade 2 days 66, 72, 102, 105, 147, 148; grade 3 days 68 to 75, 148 to 155; grades 5 to 12 for W.x.6);
- an audio recorder with local playback (ELA 2 s03, the only key tool in ELA: days 112, 116, 117; ELA 3 s01 days
  30 to 35, s02; ELA 5 six recording stations; ELA 6 audio playback beside print);
- reference screens: a menu, glossary and dictionary page a child moves through (ELA 2 s02 days 49, 51, 57,
  "does not exist"; ELA 1 s03 day 85; ELA 5 digital glossary);
- keyword search over teacher-selected local pages (ELA 3 s02; ELA 6 s06 "fenced source pages", day 144);
- a linked publication editor: "The software must make links, a foldable note ... and keep dated versions"
  (ELA 9 s06, day 113);
- an offline geographic layer editor (World History I s01, key, days 8, 10, 14, "does not fit; does not exist");
- an offline map and graph maker (World Geography and Ancient Civilizations I s09, key, days 120 to 123, "does
  not exist");
- an adult-run offline blank display (social studies grade 2 s07, days 89 to 91).

Eight instruments. All are plain, open, reusable and unthemed. None is a catalog id. That matches what the context
file reports for math (the plans name number line, tape diagram, area model; zero catalog ids).

**3. What students do in a written day is read the course's own text, talk, and write, with small physical pieces.**
ELA grade 2 day 34: the teacher rereads pages 1 to 3 of the course's own story "The Mark in the Stone" (text
g2-u2-03), the class fills the beginning box of a wall story map, pairs read pages 2 and 3 aloud, a turn-pair-link
discussion, each child writes "The beginning introduces ___", an exit question on a second course reader ("The Park
Cart", g2-u2-cr6), then a foundations block: build jars, horn, turns, her, birds, curl with letter tiles, a
dictation station, and six children read the cycle 6 oral card to the teacher. Social studies grade 3 day 76:
the teacher reads the Narragansett and Penobscot cards with their credits, pairs fill a feature-practice-place
chain strip, each child writes one sentence, and the exit uses a fresh card. No invented mascot, no points, no
levels. The pieces are tied to data: data/plans/<course>/wordlist.csv (1,559 rows across the ELA courses),
sources.csv (4,345 rows across courses; every row has maker, date, rights, difficulty and days), the cycle word
lists, blank maps, timeline strips and chain strips.

Where would one of the 292 slot into day 34? Nowhere without displacing the anchor. The only screen-shaped slot is
the 37-minute rotation, where "Tiles: jars, horn, turns, her, then change one letter" and partner dictation run
on the cycle's ten words. The spec that covers that standard, vowel-team-tag, has a fixed word bank of its own
(train, chain, snail, paint ...) wrapped in a playground maze with a kangaroo coach, and cannot take cycle 6's
words.

**4. Many specs break rules the curriculum has since written down.**
- "A tool cannot judge open writing" (APPROACH-ELA line 108; FOUNDATION section 5 item 4). I class 23 specs as
  FRAME, a writing template with an automatic check; in the five I opened the check is a keyword or a structure test: cer-builder "Reasoning must use a keyed science-idea word";
  summary-squeeze "keywords light details"; headline-writer admits "a short word list passes the check ... The
  check is a nudge, not a gate".
- "grammar taught as a subject of its own did not improve writing, and sentence combining did ... sentence work
  uses sentences from the anchor text and from students' own drafts" (APPROACH-ELA lines 112 to 115). word-zoo,
  story-blanks, grammar-garage, tense-time-line, parallel-parking, punctuation-power-ups, postcard-writer and
  sentence-train are grammar as a subject on invented sentences.
- A tool "may not ... be the only place the anchor is read" and may "check closed questions on a cold text"
  (lines 173 to 175). Every spec I opened for grades K to 8 uses texts "written for Curio Class" that belong to no
  unit; they are neither the anchor nor the named cold text.
- "No role play, reenactment or simulation puts a child in a victim's or perpetrator's place"
  (APPROACH-SOCIAL-STUDIES, hard history). At risk: constitutional-convention (bargain "slavery's compromises" as a
  delegate), factory-floor (run a mill whose costs are "paid by workers and enslaved cotton growers"),
  settle-the-valley (place newcomer farms "in a river valley where people already live" until "a flood forces
  families to move"), ship-s-log, mill-town, home-front-mobilizer, manor-life.
- "a class vote or deliberation is on a real class or local choice". town-council, pool-repair-vote,
  school-fix-it-meeting, playground-rules, motion-on-the-floor and promise-check replace a real class vote, which
  the plans already run with ballots and counters (social-studies-grade-3/s02.md), with a scripted one.
- "no task needs a child to share family, home, money ... or personal history". my-life-timeline has the child
  "build your own life timeline".
- "Money is made-up class examples or tokens": market-day, paper-plane-assembly-line and teddy-bear-makers put on
  screen what the unit does with real tokens and paper.

## A. Kind and mechanic distribution

Kind (rubric), all 292:

| kind | count | share |
|---|---|---|
| EXPLORER (browse or compare a curated set, often with keyed checks) | 80 | 27% |
| SKINNED-QUIZ (closed keyed answers under a swappable theme) | 75 | 26% |
| STUDIO (student writes, records or draws a product) | 45 | 15% |
| MODEL (change inputs, see consequences) | 42 | 14% |
| INSTRUMENT (open reusable representation) | 20 | 7% |
| MECHANIC-GAME (the idea is the mechanic) | 18 | 6% |
| TEACHER-SHOW (projector call-and-response) | 12 | 4% |

Two cautions on those numbers. STUDIO is generous: 23 of the 45 are FRAME, a paragraph template with a keyword
check, which is a worksheet with a reader persona. MODEL is generous too: 20 of the 42 are turn-based allocation
"tycoons" whose numbers are "a teaching model, labeled made for this game" (hunter-to-farmer spec).

Mechanic stripped of theme: 15 distinct mechanics under 292 themes.

| mechanic | what the student does over and over | count |
|---|---|---|
| BROWSE | open cards, rooms, map layers or a time slider through a curated set | 39 |
| PICK | pick the right option of 3 or 4 per round (includes speeded and fill-the-blank forms) | 30 |
| SORT | drag items into 2 to 6 bins or a Venn | 27 |
| BRANCH | choose one of a few moves each turn in a scripted story or role play | 23 |
| FRAME | fill slots in a writing template, checked by keyword or structure | 23 |
| BUILD | free construction tested by a consequence (a map a traveler follows, a query, a split word) | 23 |
| ALLOC | spend tokens or turns among a few options and watch meters (the tycoon loop) | 20 |
| TAG | mark spans in a supplied text with a label, sometimes link them | 18 |
| MAKE | open writing or drawing with no real check | 17 |
| COMPARE | two or more accounts side by side: mark shared, only-one, changed | 17 |
| PARAM | set a dial or rule, the system responds | 13 |
| ORDER | sequence cards, place on a line, rank | 13 |
| PIN | attach evidence cards to claim or reason slots | 11 |
| XFORM | change one thing in a text (a comma, a narrator, a sentence) and see or hear the meaning change | 10 |
| RECORD | record your voice against a model or prompter, play back | 8 |

The cookie-cutter measure: the six closed-task mechanics (PICK, SORT, ORDER, PIN, TAG, COMPARE) are one family,
"classify or attach supplied items against a key", and cover 116 of 292 (40%). BROWSE plus BRANCH, "walk a
scripted set", is another 62 (21%). FRAME plus MAKE is 40 (14%). So three families hold 75% of the collection. The
21 catalog formats do not map to mechanics: the `sort` format is SORT 18 times of 23, `tycoon` is ALLOC 9 of 11,
`roleplay` is BRANCH 11 of 21, `explorer` is BROWSE or TAG or COMPARE 40 of 43; but `builder` splits into FRAME 9,
BUILD 9, ORDER 5, PIN 4, PICK 3, `puzzle` is PICK 6 of 19, and `mystery`, `cards`, `showdown` and `data` are labels
over PICK, PIN, COMPARE and SORT. A format name here is a costume.

The specs are also cut from one template at the screen level. In the 25 K to 8 specs I opened, nearly every one has: a
painted place with a named mascot or host (Coach Kit the kangaroo, Dr. Tabby the cat, Flip the frog, Conductor
Wally the walrus, Keeper Gus the gorilla, Drizzle the duck, Rumbles the monster, Dot the mouse, Echo the bat,
Ranger Hal, Ms. Delgado, Detective Okoro, Dr. Mensah, Mr. Okafor, Mr. Cho, Mrs. Ellery, Nara); a first hint "Tap X
to start" with `welcomeAfter: true`; three to nine stations, wards, bouts, acts or levels, one per standard letter;
a fixed bank of 6 to 18 items per station; and a "Can it be beaten?" table computing guess odds for a pick of 3 or
4. One mini-activity per standard letter with six items each is breadth by construction: rhyme-time-rumble covers
RF.K.2a to e in five bouts and its Rhyme bout has six items. That is not "many cases fast", which FOUNDATION names
as the thing a key tool does that print cannot.

The upper-grade specs (9 to 12) are a different and better population: rhetoric-spotter uses the real texts of
Henry 1775, Anthony 1873 and Roosevelt 1933; satire-decoder uses real satire; tone-dial, boolean-builder,
layers-and-scales and fed-chair are real models or instruments. The social studies inquiry specs from grade 5 up
(why-the-pony-express-ended, evidence-corkboard, unlabeled-archive, two-space-races) use real documents and are
honest work. Their problem is different: each is a whole document-based lesson frozen into one case, on a topic and
grade the course did not choose, competing with a unit that already does the same inquiry on paper with its own
sources.

## B. Keep, rework, drop

| verdict | count | share |
|---|---|---|
| keep (build roughly this, re-pointed at course data) | 24 | 8% |
| rework (do not build this spec; fold its idea into a shared instrument) | 138 | 47% |
| drop | 130 | 45% |

By subject: ELA keep 11, rework 83, drop 53. Social studies keep 12, rework 45, drop 65. ELD rework 10, drop 6.
Library keep 1, drop 6.

Read "rework" honestly: it is not 138 tools to build. The 138 collapse into about 20 shared instruments (codes in
the table): WRITE 20 (paragraph and essay frames with no fake judging), ANNOT 13 (annotation desk), MODEL 12
(keep the model, re-point to the course unit), SBS 11 (side-by-side account reader), MAP 10 (map and layer maker
content), EVID 9 (evidence board), SRC 8 (source desk), WORD 8 (word-parts and shades-of-meaning work on the unit
word list), XFORM 7 (text-change lab), TL 7 (timeline maker), REC 7 (recorder), SENT 6 (sentence workbench),
RESEARCH 5 (fenced library with search and notes), ARGMAP 4, EDITOR 3, ARC 3 (plot and tension line), PHON 2,
TALK 1, CHAIN 1, READER 1. So the real build list from this pile is about 24 kept specs plus about 20 instruments,
and several of the 24 are the first version of one of the 20. Roughly 40 things, not 292.

Drops by mechanic: PICK 22 of 30, BROWSE 21 of 39, SORT 20 of 27, BRANCH 18 of 23, ALLOC 15 of 20. Dropped kinds:
SKINNED-QUIZ 56 of 75.

### The 15 best, with what they would serve

Skill ids are from data/progressions; days are from field 8 or TOOL-ASKS. Where I name no day, no plan asks yet,
and FOUNDATION section 6 item 1 says it waits.

1. **layers-and-scales** (INSTRUMENT, BUILD). The only spec that is close to a key-tool ask: World History I
   TOOL-ASKS "offline geographic layer editor", days 8, 10, 14, and World Geography and Ancient Civilizations I s09
   "offline map and graph maker", days 120 to 123. Rework: the ask wants supplied data sets per unit, a separate
   assessment data set, no hints in assessment, a printable artifact. Merge region-compare and state-economy-map
   into it. Skills using map-scale, map-key, region: about 130 rows.
2. **map-maker** (INSTRUMENT, BUILD; a traveler follows your map and gets lost where it is wrong). ss2-make-map,
   ss3-map-skills, ss1-map-represents. WORLD feedback, the mechanic is the standard (D2.Geo.1.3-5). Make the base
   picture loadable so grade 2 unit 1 and grade 3 unit 1 can use their own maps; fold compass-rose-quest in.
3. **syllable-surgeon** (MECHANIC-GAME, BUILD: cut a long word at its boundaries, read the pieces). e3-long-words,
   e4-long-words, e5-long-words, e2-two-syllable-words, e2-prefixes-suffixes. APPROACH-ELA makes RF.3.3 to 5.3
   must-pass and "a taught sequence for long words". Rework: word bank from the course's sequence, not the fixed 12
   per ward; hundreds of words, not dozens.
4. **echo-reader** and 5. **script-read-through** (INSTRUMENT, RECORD). One recorder with two faces. e1-fluency
   to e5-fluency, e2-tell-and-record, e3-fluency (RF.3.4, SL.3.5). ELA 2 s03 key tool days 112, 116, 117; ELA 3
   s01 days 30 to 35; ELA 3 s03 "whole script". Rework: load the course's decodables and scripts, keep audio
   local, drop any rate display ("No tool shows a student a timer", APPROACH-ELA line 152). The wave picture is a
   nice-to-have; first-take beside last-take is the point.
6. **little-book-press** (STUDIO, MAKE) with my-story-strip folded in. ek-revise-publish, e1-revise-publish,
   e2-revise-edit; W.K.6 to W.2.6 and SL.K.5 to SL.2.5. ELA K days 69, 75, 147, 148; grade 1 days 67, 73, 74, 152
   to 154; grade 2 days 66, 72, 102, 105, 147, 148. This is the "shared offline text editor ... large print ... the
   page prints" ask with drawing and recording added.
7. **linked-feature** (STUDIO, MAKE) with deadline-desk and living-explainer folded in. e6-produce-publish to
   e12-process (W.6.6 to W.11-12.6). ELA 9 s06 day 113 states the requirement word for word: links, a foldable
   note, dated versions, local, no accounts. ELA 3 days 68 to 75; ELA 6 days 25 to 27, 127, 128, 142, 148, 149.
   Strip the newsroom story; it is an editor.
8. **sentence-remixer** (MECHANIC-GAME, BUILD: combine choppy sentences; an unclear pronoun glitches). Sentence
   combining is the one sentence method APPROACH-ELA names, and 20 progression skills carry the sentence-combining
   model (ek-sentences ... e9-l-phrases-clauses). Rework into a sentence workbench fed with sentences from each
   unit's anchor; comma-chameleon, pause-and-break, verb-switchboard and sentence-tree-builder become modes.
9. **unlabeled-archive** (MECHANIC-GAME, TAG: find a clue on an unlabeled source, check it against a reference
   shelf, fill maker, date, place, audience). Sourcing is the game. 75 skills use source-sourcing
   (ss2-source-maker, ss3-primary-secondary, ss4-primary-source, ss5-sourcing-corroboration,
   wh1-sources-of-the-past ...). Keep as the engine of a source desk that loads rows from sources.csv; its fixed
   1650 box is one content pack.
10. **research-notebook** (INSTRUMENT). e9-w-short-research, e10-w-research, e7-research-questions,
    e8-self-generated-research; the research-cycle and citation models (29 skills). ELA 9 days 76, 77, 122 to 128
    ask for a search trail and source log. Plain, local, printable.
11. **socratic-seminar-board** (TEACHER-SHOW, a talk map of who answers whom). ek-discussion to e12-seminar (13
    skills). Every ELA section plan must name "the discussion routine ... and a look-for sheet". A tool cannot
    judge talk; it can record who built on whom. Keep the tracker half of book-group-table, drop its scripted
    classmates.
12. **boolean-builder** (INSTRUMENT, BUILD: a typed query shades a Venn of 36 records). Library 9 to 12;
    e5-locate-sources upward. WORLD feedback, own idea, 20 minutes, done.
13. **tone-dial** (MODEL, PARAM). e10 RL.9-10.4 and L.9-10.5. The best model in the set: one dial, eight slots,
    facts fixed, then the same move on Poe, Austen and Irving. No plan asks for it; SHELF until ELA 10 does.
14. **fed-chair** and **economy-dashboard** (MODEL and INSTRUMENT on real series). Economics course; skill ids not
    checked beyond econ-markets-prices, econ-market-shifts, econ-price-controls existing. Lagged response to a
    policy choice is what print cannot do. economics/s09 says "None", so these wait for a plan.
15. **big-book-pointer** (MECHANIC-GAME: the pointer reads only the word it lands on; go the wrong way and the
    page reads scrambled). ek-print-concepts (RF.K.1a to c). Rework: load the unit's own big-book text and class
    poem ("Practised on large-print shared texts", progression note), drop the letter-naming mode.

Next five: pacing-strip (the student tags their own sentences and sees where the scene rushes; structure, no
judging), checks-and-balances (ss5-constitution, ss8-three-branches; 22 skills use branches-of-government),
hunter-to-farmer, interest-seesaw (ss3-money-saving; grade 3 s03 teaches "interest"), train-your-dog (psychology).

## C. What ELA and social studies need that is not in these specs

Named as instruments, each driven by the course's own data, each reusable across grades:

1. **A decodable word builder driven by the course's phonics scope.** Tiles, change one letter, dictation with
   self-check, read the cycle's list and sentence. Input: the cycle word lists the days already print (cycle 6:
   car, park, jar, corn, horn, born, her, bird, turn, fern) and the sound-spelling-map model (18 skills, ek-letter-
   sounds to e5-long-words). This is the honest fluency candidate: immediate feedback, hundreds of cases, the
   rotation slot exists every day in K to 2 (37 minutes on day 34). vowel-team-tag, rhyme-time-rumble and
   syllable-surgeon are three themed fragments of it with frozen word banks.
2. **A phonemic awareness listen-and-respond set** (ek-early-phonology, ek-phonemes, e1-phonemes), audio only, no
   letters, hundreds of items in the course's order, with the teacher's record sheet printable. rhyme-time-rumble
   has the right rule ("no letter ever appears on screen") and six items a bout.
3. **A high-frequency and irregular word mapper** (ek-high-frequency, e1-irregular-words, e2-tricky-spellings): map
   the regular letters, star the odd part, as day 34 does with "great". Nothing in the 292 does this.
4. **A source desk.** One source from sources.csv on screen with its record (maker, date, rights), the sourcing
   questions "who made it, when, for whom, why" asked first as APPROACH-SOCIAL-STUDIES requires, zoom on an image
   or map, margin notes, "the page does not say" as a legal answer, print. Loads any unit's set. 4,345 source
   rows already exist to feed it.
5. **A side-by-side account reader with a corroboration table**: both say, only one says, they clash, and "which
   teller had their own way of knowing" (ss2-two-accounts up to wh1-sources-and-interpretations; 29 skills use
   corroboration). Eleven specs each freeze one pair; none loads the unit's pair.
6. **An evidence board that uses the unit's real sources**: claim, reasons, pins, a limits tag per pin, prints as
   an argument card for the teacher to judge. evidence-corkboard is the right design; nine specs are the same board
   with one case each.
7. **A timeline maker the student fills**, with parallel lanes (social-studies-grade-5/s09 already uses a
   "parallel timeline"; 78 skills use the timeline model) and a cause-effect chain strip (90 skills) as a second
   view. The ten `timeline` specs are browse-a-finished-timeline, not make one.
8. **The map and layer maker** asked for twice, with per-unit data packs, an assessment mode with no hints, and a
   then-and-now overlay for a teacher-loaded map pair (grade 3 unit 1's "local map pair").
9. **An annotation desk for the anchor text**: numbered lines, colored threads with a required quoted line per
   mark (idea-threads has this), a tally view, print. It must load the course's text, never replace the print copy.
   Thirteen specs are one-text versions.
10. **A sentence workbench** on anchor and draft sentences: combine, expand, move a phrase, hear punctuation.
11. **The plain production set the plans actually ask for**: text editor that prints (K to 2 large print, adult
    typing mode), linked editor with dated versions (6 to 12), audio recorder with first and last take, reference
    screens (menu, glossary, dictionary built from the unit's word list), keyword search over a fenced set of local
    pages. Five tools serve about 40 named days across K to 9 today.
12. **A unit word-list practice engine** fed by wordlist.csv (before, during, after, and "comes back in a later
    unit"), including a shades-of-meaning line. "practice with feedback on words" is the first thing
    APPROACH-ELA allows a tool.
13. **A plot and story-map line** for any course story (story-map 24 skills, narrative-arc 45): place the unit's
    events, set tension, pull one out. "plot order" is the third allowed thing.
14. **A discussion tracker** for the projector.
15. **Cold-text check players**: closed questions on the named cold text, printable. Allowed by APPROACH-ELA and
    absent from the 292.

Honest non-candidates for a screen, by progression strand: comprehension of a whole text (reading-literature 109
skills, reading-informational 87: the tool may hold the annotation, never the reading), discussion (27), extended
writing (78: structure and typing yes, judging no), and in social studies most history (178) and civics (71)
skills, where the plans say print fits. Honest candidates: the 29 foundational skills, the 44 language skills
through word and sentence work, map and timeline construction (42 geography skills plus the model columns), source
annotation, and the 56 economics skills where a real model beats a table.

## D. Blunt read

Yes, the per-topic themed-tool model is wrong for these two subjects, and more wrong here than in math or science.

- In ELA the thing a student learns from is the text, and the course owns the text. A themed tool has to bring
  its own text, so it is either off the unit's knowledge topic or a second anchor. 147 specs each invented a small
  reading curriculum with a mascot. The course then taught the same standards on fossils and pollination and
  Babylon and wrote "Tools: None" 62 times.
- In social studies the thing is the source set and the question, and the course owns those too. The best
  inquiry specs are good lessons; the unit already is that lesson, on paper, with a rights-checked source set.
  Building them means maintaining two curricula.
- The theme is where the cost goes and where the cookie-cutter shows. Strip the walrus and the kangaroo and 75% of
  the pile is three loops: classify against a key, walk a script, fill a frame. A child meets pick-of-three in a
  boxing ring, a zoo, a train yard and a playground and learns that school on a screen is pick-of-three. That is
  the worksheet in a widget the owner fears, drawn nicely.
- Where these subjects do want software, they want the opposite of a themed topic tool: a small number of plain,
  open instruments that take the unit's own words, texts, sources and maps. The plans say so in their own asks.
  Fun here comes from the consequence (a traveler lost on your map, a sentence that glitches, your first take
  beside your last, a query that shades a Venn), not from a host character.
- What to save: the 24 keeps, the engines inside about a dozen reworks (evidence board, sourcing by clue and
  reference, side-by-side table, thread annotation, text-change lab, pacing strip), the real-document research in
  the grade 5 to 12 social studies specs (move the checked sources into sources.csv for the units that teach those
  topics), and the upper-grade models as shelf pieces. Do not build the other 250 or so as specced. Per FOUNDATION
  section 6 item 5 they were already "deferred until a plan asks"; the evidence says most will never be asked for,
  and the catalog should stop presenting them as a backlog.

One caution against overcorrecting: the K to 2 foundations block is the one place in these subjects where a
well-made practice tool earns daily time, and the plans have not asked for it yet only because every plan must
also run on paper. That instrument (C1 to C3) is worth proposing to the ELA K to 2 section plans rather than
waiting.

## Rubric applied to the 34 opened specs

loop | thinking | feedback | fun 0-3 | distinct | reuse | verdict. All fun scores are from the spec text, not from
play; nothing is built.

| id | loop | thinking | feedback | fun | distinct | reuse | verdict |
|---|---|---|---|---|---|---|---|
| vowel-team-tag | steer a letter pair to platforms; tag words it completes | partly: it is classify-by-spelling; steering adds nothing | MARK (fizzle) | 1 | TEMPLATE (pick/classify with host) | one module, fixed 24 words | REWORK into word builder |
| rhyme-time-rumble | hear a word, pick 1 of 3 pictures | yes, ears only; but 6 items a bout | MARK | 1 | TEMPLATE | K sound strand if item bank grows | REWORK into phonemic set |
| big-book-pointer | tell the pointer where to go; hear what it reads | yes: wrong direction reads scrambled | WORLD | 2 | OWN | K print concepts, any shared text if loadable | KEEP |
| sentence-train | couple word cars to match a picture | partly: seven stations, one per L.K.1 letter | WORLD (train leaves) + MARK | 1 | TEMPLATE (stations) | K only | REWORK into sentence workbench |
| echo-reader | hear a sentence, record it, compare | yes for prosody; cannot check accuracy | WORLD (own recording) | 2 | OWN | grades 1 to 5 fluency | KEEP as recorder |
| word-zoo | drag a word to 1 of 4 habitats, pick a reason | no: labelling parts of speech in isolation | MARK | 0 | TEMPLATE (sort + host) | one module | RETIRE |
| main-idea-umbrella | pick 1 of 4 labels for a paragraph | partly: too-small and too-big distractors are sound; text is invented | MARK dressed as rain | 1 | TEMPLATE | one module | RETIRE |
| syllable-surgeon | cut a long word at affix and syllable boundaries, read pieces | yes | MARK + reads the pieces | 2 | OWN | grades 2 to 5 long words | KEEP, course word bank |
| story-blanks | grab a tile for a labelled blank | no: grammar as subject | MARK (narrator stumbles) | 1 | TEMPLATE (pick) | one module | RETIRE |
| headline-writer | type a headline, drag 3 details | partly; check is a word list, spec says so | MARK | 1 | TEMPLATE (frame) | one module, invented news | RETIRE |
| inference-interrogation | drag a quote, tag stated or inferred, write the "so" | yes for citing; invented mystery | MARK | 1 | TEMPLATE (tag) | idea reusable on any text | REWORK into annotation desk |
| summary-squeeze | rewrite a passage in 50, 25, 10 words | yes: the budget forces choosing | MARK by keyword gauge | 2 | OWN (the squeeze) | any course text if loadable | REWORK: keep budget, drop gauge |
| argument-x-ray | tag sentences claim/reason/evidence, link them | yes | MARK (cracks vs key) | 1 | sibling of claim-court, premise-inspector, argument-map | 22 argument-map skills | REWORK into argument mapper |
| counterclaim-rally | pick a move and a card to answer a scripted point | partly: keyed moves | MARK (net) | 1 | TEMPLATE (pick) | one module | RETIRE |
| rhetoric-spotter | sort a speech line to ethos/pathos/logos, tap the words | partly: bins are contestable; real texts | MARK vs "the reading" | 1 | TEMPLATE (sort) | ELA 9 unit 5 if texts match | REWORK into annotation desk |
| tone-dial | turn a dial, eight words change, check which swaps change facts | yes | WORLD | 2 | OWN | grades 6 to 10 tone and connotation | SHELF / KEEP |
| satire-decoder | pull clue lines from real satire onto a case board | yes | MARK vs key | 1 | sibling of inference-interrogation | ELA 11 to 12 | REWORK into annotation desk |
| question-sharpener | assemble a question from chips; a price model says too broad or narrow | no: chips and invented prices, not the student's question | WORLD of a made-up model | 1 | OWN | one module | RETIRE |
| claim-quote-comment | write claim, pick quote, write comment; lamps light | partly; lamp logic is keyed and structural | MARK | 1 | TEMPLATE (frame; siblings quote-picker, cer-builder, summary-scaffold) | idea across 6 to 12 | REWORK into writing frame, no judging |
| cer-builder | run a canned experiment, fill claim/evidence/reasoning | partly; reasoning check is a keyword | MARK | 1 | TEMPLATE (frame) | ELD 6 to 8 | REWORK into writing frame |
| boolean-builder | type a query, watch the Venn shade | yes | WORLD | 2 | OWN | library 6 to 12 | KEEP |
| backpack-pack | fill six pockets from twelve things, see the trip | yes: capacity is scarcity | WORLD | 2 | OWN | K economics, one lesson | KEEP (light) |
| capsule-from-1965 | move a magnifier, tap the clue for maker, date, place | yes for sourcing; sources invented | MARK | 1 | sibling of unlabeled-archive, made-for-whom | grade 1 unit 2 uses the school's own past | REWORK into source desk |
| the-last-carousel-ride | drag parts of two tellings to both/only-one, pin clues to reasons | yes; all made up | MARK | 1 | sibling of 10 compare specs | ss2-two-accounts | REWORK into side-by-side reader |
| map-maker | trace, place, add key, scale, grid; a traveler follows it | yes | WORLD | 3 | OWN | grades 2 to 4 map making | KEEP |
| settle-the-valley | place farms and a mill over five decades | partly; child plays the displacing settler | WORLD | 2 | OWN | one unit | RETIRE (hard-history rule) or rework as observer |
| why-the-pony-express-ended | highlight a line on a card, pin it under a reason, two kinds needed | yes | MARK (locks) | 1 | sibling of evidence-corkboard | topic in no course plan | HARVEST engine |
| hunter-to-farmer | split 30 people among three jobs each year | yes: trade-off shows in health and hours | WORLD (model numbers invented) | 2 | sibling of 19 allocation sims | WGAC I Neolithic | KEEP if that unit asks |
| unlabeled-archive | find a clue, check a reference, fill the label | yes | WORLD-ish (label narrows) | 2 | OWN | sourcing strand, grades 4 to 12 | KEEP as source-desk engine |
| evidence-corkboard | pin evidence to reasons, tag each pin's limit | yes | MARK (sagging strings) | 1 | sibling of 8 PIN specs | every inquiry unit if loadable | REWORK into evidence board |
| layers-and-scales | choose variable, map type, breaks; map redraws | yes | WORLD | 2 | OWN | geography 6 to 12 | KEEP, matches two asks |
| inflation-wallet | spend, hold or trade each month as prices run | partly; the cause board after is a keyed check | WORLD | 2 | sibling of allocation sims | World History II one unit | REWORK / SHELF |
| two-space-races | place milestones on two timelines, flag what each hid | yes | MARK | 1 | sibling of compare specs | US History II one unit | REWORK into side-by-side timeline |
| fed-chair | set the rate at four real moments, watch lagged response | yes | WORLD | 2 | OWN | economics, government | KEEP if a plan asks (output truncated; Standards map not seen) |

## Per-tool classification, all 292

Kind and mechanic as defined in A. Rework targets: WRITE writing frame without judging; ANNOT annotation desk;
MODEL keep the model and re-point; SBS side-by-side reader; MAP map and layer maker; EVID evidence board; SRC source
desk; WORD unit word engine; XFORM text-change lab; TL timeline maker; REC recorder; SENT sentence workbench;
RESEARCH fenced library, search and notes; ARGMAP argument mapper; EDITOR text editor; ARC plot and story-map line;
PHON foundations word builder and sound set; TALK discussion tracker; CHAIN cause-effect chain; READER course text
reader with audio. 258 rows rest on the concept paragraph alone.

| id | subj | gr | kind | mechanic | verdict |
|---|---|---|---|---|---|
| ad-agency | ela | 12 | SKINNED-QUIZ | PICK | drop |
| agora-assembly | social-studies | 6 | EXPLORER | BRANCH | drop |
| alike-and-different-books | ela | k-2 | SKINNED-QUIZ | SORT | rework -> SBS |
| alliance-web | social-studies | 9 | MODEL | PARAM | rework -> MODEL |
| allusion-hunter | ela | 7 | EXPLORER | TAG | drop |
| ambiguity-lab | ela | 12 | MODEL | XFORM | rework -> XFORM |
| american-lit-timeline | ela | 11 | EXPLORER | BROWSE | rework -> TL |
| argument-builder-pro | ela | 9 | STUDIO | FRAME | rework -> WRITE |
| argument-map | ela | 12 | INSTRUMENT | BUILD | rework -> ARGMAP |
| argument-x-ray | ela | 6 | EXPLORER | TAG | rework -> ARGMAP |
| audience-shift-briefing | ela | 9 | STUDIO | FRAME | drop |
| author-s-mailbox | ela | 2 | SKINNED-QUIZ | SORT | drop |
| backpack-pack | social-studies | k | MECHANIC-GAME | ALLOC | keep |
| baron-or-builder | social-studies | 11 | EXPLORER | ORDER | rework -> EVID |
| barter-bay | social-studies | 4 | MODEL | PARAM | rework -> MODEL |
| because-bridge | ela | k-2 | TEACHER-SHOW | PIN | drop |
| bedtime-retell | eld | k-2 | STUDIO | RECORD | rework -> REC |
| behind-the-podcast | social-studies | 11 | EXPLORER | TAG | rework -> EVID |
| big-book-pointer | ela | k | MECHANIC-GAME | BUILD | keep |
| big-question-chart | ela | k-2 | TEACHER-SHOW | PIN | rework -> EVID |
| bike-lane-briefing | ela | 8 | SKINNED-QUIZ | SORT | drop |
| bill-to-law-board-game | social-studies | 4 | SKINNED-QUIZ | BRANCH | drop |
| blizzard-scenes | ela | 6-8 | STUDIO | MAKE | rework -> WRITE |
| blueprint-builder | ela | 4 | SKINNED-QUIZ | SORT | drop |
| book-group-table | ela | 6 | SKINNED-QUIZ | BRANCH | rework -> TALK |
| boolean-builder | library | 9-12 | INSTRUMENT | BUILD | keep |
| border-trade-post | social-studies | 6 | MODEL | PARAM | rework -> MODEL |
| brain-explorer | social-studies | 12 | EXPLORER | BROWSE | keep |
| build-a-government | social-studies | 12 | MODEL | BUILD | rework -> MODEL |
| campaign-manager | social-studies | 12 | MODEL | ALLOC | rework -> MODEL |
| capsule-from-1965 | social-studies | 1 | EXPLORER | TAG | rework -> SRC |
| case-conference | social-studies | 12 | SKINNED-QUIZ | SORT | drop |
| cause-and-effect-rewind | eld | 3-5 | MECHANIC-GAME | PICK | rework -> SENT |
| causes-web | social-studies | 12 | INSTRUMENT | BUILD | rework -> CHAIN |
| cer-builder | eld | 6-8 | STUDIO | FRAME | rework -> WRITE |
| changemaker-cards | social-studies | 2 | EXPLORER | BROWSE | drop |
| character-face-off | ela | 5 | STUDIO | FRAME | drop |
| character-web | ela | 9 | EXPLORER | TAG | rework -> ANNOT |
| chart-narrator | eld | 9-12 | STUDIO | FRAME | rework -> WRITE |
| checks-and-balances | social-studies | 12 | MECHANIC-GAME | BRANCH | keep |
| civil-war-map-room | social-studies | 8 | EXPLORER | BROWSE | rework -> MAP |
| claim-court | ela | 5 | SKINNED-QUIZ | PIN | rework -> ARGMAP |
| claim-quote-comment | ela | 6-8 | STUDIO | FRAME | rework -> WRITE |
| claim-repair-shop | social-studies | 10 | SKINNED-QUIZ | PICK | drop |
| claim-vs-claim | ela | 8 | STUDIO | SORT | rework -> WRITE |
| class-pet-pitch | ela | 3 | STUDIO | MAKE | rework -> WRITE |
| climate-on-the-move | social-studies | 10 | EXPLORER | BROWSE | drop |
| climbing-reads | ela | 6-8 | EXPLORER | BROWSE | drop |
| cold-war-crisis-room | social-studies | 10 | EXPLORER | BRANCH | drop |
| colonial-newsroom | social-studies | 8 | STUDIO | MAKE | rework -> SRC |
| colonial-trade-routes | social-studies | 5 | EXPLORER | BROWSE | rework -> MAP |
| columbian-exchange | social-studies | 7 | SKINNED-QUIZ | SORT | rework -> MAP |
| comma-chameleon | ela | 5 | MECHANIC-GAME | XFORM | rework -> SENT |
| community-helpers-village | social-studies | 1 | MODEL | PARAM | drop |
| compass-rose-quest | social-studies | 1 | MECHANIC-GAME | BUILD | rework -> MAP |
| constantinople-defense | social-studies | 7 | MODEL | ALLOC | drop |
| constitutional-convention | social-studies | 8 | EXPLORER | BRANCH | drop |
| context-clue-hunt | ela | 1 | SKINNED-QUIZ | PICK | drop |
| context-roots-dictionary | ela | 6-8 | SKINNED-QUIZ | PICK | rework -> WORD |
| counterclaim-rally | ela | 7 | SKINNED-QUIZ | PICK | drop |
| counterpoint-frames | eld | 9-12 | SKINNED-QUIZ | FRAME | rework -> WRITE |
| day-in-the-life | social-studies | 3 | EXPLORER | BROWSE | drop |
| deadline-desk | ela | 3-5 | STUDIO | MAKE | rework -> EDITOR |
| debate-prep-desk | ela | 6 | STUDIO | PIN | rework -> EVID |
| decades-explorer | social-studies | 11 | EXPLORER | BROWSE | drop |
| definition-duel | eld | 9-12 | SKINNED-QUIZ | PICK | drop |
| dialogue-director | ela | 3 | STUDIO | MAKE | rework -> WRITE |
| docent-tour-talk | ela | 6-8 | STUDIO | RECORD | rework -> REC |
| double-meanings | ela | 8 | SKINNED-QUIZ | SORT | drop |
| draft-car-wash | ela | 3-5 | SKINNED-QUIZ | PICK | drop |
| draft-versus-draft | ela | 6-8 | STUDIO | COMPARE | drop |
| dramatic-irony-theater | ela | 8 | MODEL | XFORM | rework -> XFORM |
| echo-reader | ela | 1 | INSTRUMENT | RECORD | keep |
| economy-dashboard | social-studies | 12 | INSTRUMENT | BROWSE | keep |
| editors-in-the-margin | ela | 9-12 | SKINNED-QUIZ | PICK | drop |
| empire-debate | social-studies | 11 | EXPLORER | PIN | rework -> EVID |
| enduring-questions | library | 9-12 | EXPLORER | BROWSE | drop |
| essay-rope-team | ela | 5 | SKINNED-QUIZ | ORDER | drop |
| evidence-corkboard | social-studies | 8 | EXPLORER | PIN | rework -> EVID |
| expansion-map | social-studies | 8 | EXPLORER | BROWSE | rework -> MAP |
| explainer-sections | ela | 6-8 | STUDIO | FRAME | rework -> WRITE |
| explainer-studio | ela | 7 | STUDIO | FRAME | rework -> WRITE |
| eyewitness-vs-reporter | ela | 4 | SKINNED-QUIZ | COMPARE | rework -> SBS |
| fact-fusion | ela | 5 | EXPLORER | COMPARE | rework -> SBS |
| factory-floor | social-studies | 9 | MODEL | ALLOC | drop |
| fair-use-review | library | 9-12 | SKINNED-QUIZ | PICK | drop |
| fed-chair | social-studies | 12 | MODEL | PARAM | keep |
| festival-parade | social-studies | 1 | SKINNED-QUIZ | PICK | drop |
| first-next-last | ela | 1 | MECHANIC-GAME | ORDER | rework -> WRITE |
| five-themes-field-trip | social-studies | 6 | EXPLORER | PIN | rework -> MAP |
| flashback-editor | ela | 8 | STUDIO | ORDER | rework -> WRITE |
| founding-words-explorer | ela | 9 | EXPLORER | BROWSE | rework -> ANNOT |
| genre-remix | ela | 4 | STUDIO | SORT | drop |
| glossary-makers | ela | 3-5 | STUDIO | FRAME | rework -> WORD |
| go-along | social-studies | 12 | MODEL | BRANCH | rework -> MODEL |
| grammar-garage | ela | 4 | SKINNED-QUIZ | PICK | drop |
| headline-writer | ela | 3 | STUDIO | FRAME | drop |
| historians-disagree | social-studies | 7 | EXPLORER | COMPARE | rework -> SBS |
| history-article-review | social-studies | 5 | STUDIO | FRAME | drop |
| history-or-fiction | ela | 7 | EXPLORER | COMPARE | rework -> SBS |
| home-front-mobilizer | social-studies | 11 | MODEL | ALLOC | drop |
| house-of-wisdom | social-studies | 7 | EXPLORER | BROWSE | drop |
| how-do-you-know | social-studies | 2 | SKINNED-QUIZ | PICK | drop |
| how-it-works-diagrams | ela | 3-5 | MECHANIC-GAME | SORT | rework -> ANNOT |
| hunter-to-farmer | social-studies | 6 | MODEL | ALLOC | keep |
| i-choose-because | eld | k-2 | TEACHER-SHOW | FRAME | drop |
| idea-threads | ela | 9-12 | INSTRUMENT | TAG | rework -> ANNOT |
| ideas-that-spread | social-studies | 9 | EXPLORER | BROWSE | drop |
| idiom-illustrator | ela | 3 | STUDIO | MAKE | drop |
| inbox-simulator | eld | 9-12 | SKINNED-QUIZ | FRAME | drop |
| independence-timeline | social-studies | 10 | EXPLORER | ORDER | rework -> TL |
| inference-interrogation | ela | 5 | SKINNED-QUIZ | TAG | rework -> ANNOT |
| inflation-wallet | social-studies | 10 | MODEL | ALLOC | rework -> MODEL |
| inquiry-ladder | social-studies | 4 | SKINNED-QUIZ | BUILD | drop |
| interest-seesaw | social-studies | 5 | MODEL | PARAM | keep |
| jury-room | social-studies | 12 | EXPLORER | BRANCH | drop |
| key-term-tracker | ela | 9-12 | INSTRUMENT | TAG | rework -> ANNOT |
| layers-and-scales | social-studies | 9 | INSTRUMENT | BUILD | keep |
| learn-and-earn | social-studies | 4 | MODEL | ALLOC | drop |
| levers-of-power | social-studies | 8 | SKINNED-QUIZ | BRANCH | drop |
| linked-feature | ela | 6-8 | STUDIO | MAKE | keep |
| little-book-press | ela | k-2 | STUDIO | MAKE | keep |
| living-explainer | ela | 9-12 | STUDIO | MAKE | rework -> EDITOR |
| logic-gym | ela | 7 | SKINNED-QUIZ | PICK | drop |
| made-for-whom | social-studies | 4 | EXPLORER | TAG | rework -> SRC |
| main-idea-pinboard | ela | 3-5 | SKINNED-QUIZ | PIN | rework -> ANNOT |
| main-idea-umbrella | ela | 2 | SKINNED-QUIZ | PICK | drop |
| manor-life | social-studies | 7 | MODEL | ALLOC | drop |
| many-voices-book | library | k-2 | STUDIO | MAKE | drop |
| map-maker | social-studies | 3 | INSTRUMENT | BUILD | keep |
| market-day | social-studies | 1 | MECHANIC-GAME | ALLOC | drop |
| math-explainer | eld | 3-5 | STUDIO | FRAME | rework -> WRITE |
| meet-the-book-makers | ela | k | SKINNED-QUIZ | SORT | drop |
| memoir-and-biography | ela | 6-8 | EXPLORER | COMPARE | rework -> SBS |
| mill-town | social-studies | 8 | EXPLORER | BRANCH | drop |
| missing-voices-archive | social-studies | 11 | EXPLORER | BROWSE | rework -> SRC |
| mongol-messenger | social-studies | 7 | SKINNED-QUIZ | PICK | drop |
| mood-in-the-pictures | ela | 3-5 | EXPLORER | COMPARE | drop |
| moral-of-the-story | ela | 2 | SKINNED-QUIZ | ORDER | drop |
| motion-on-the-floor | social-studies | 8 | SKINNED-QUIZ | BRANCH | drop |
| movement-strategy-room | social-studies | 11 | EXPLORER | BRANCH | rework -> SRC |
| muckraker-studio | social-studies | 11 | STUDIO | MAKE | rework -> EVID |
| museum-label-writer | social-studies | 6 | STUDIO | FRAME | drop |
| my-life-timeline | social-studies | 1 | INSTRUMENT | ORDER | rework -> TL |
| my-story-strip | ela | k | STUDIO | MAKE | rework -> EDITOR |
| myth-museum | ela | 4 | EXPLORER | BROWSE | drop |
| note-card-shuffle | ela | 3 | INSTRUMENT | SORT | rework -> RESEARCH |
| old-patterns-new-stories | ela | 8 | EXPLORER | COMPARE | drop |
| one-life-many-stages | social-studies | 12 | EXPLORER | BROWSE | drop |
| one-more-hour | social-studies | 12 | MODEL | ALLOC | rework -> MODEL |
| opinion-builder | eld | 3-5 | STUDIO | FRAME | rework -> WRITE |
| owl-wants-more | ela | k-2 | STUDIO | FRAME | drop |
| pacing-strip | ela | 9-12 | INSTRUMENT | TAG | keep |
| page-audio-screen | ela | 6-8 | EXPLORER | COMPARE | drop |
| page-to-screen | ela | 10 | EXPLORER | COMPARE | drop |
| panel-of-experts | social-studies | 7 | EXPLORER | COMPARE | drop |
| paper-plane-assembly-line | social-studies | 3 | MODEL | ALLOC | drop |
| paragraph-surgeon | ela | 8 | MODEL | XFORM | rework -> XFORM |
| parallel-parking | ela | 9 | SKINNED-QUIZ | PICK | drop |
| pause-and-break | ela | 6-8 | MECHANIC-GAME | XFORM | rework -> SENT |
| pen-pal-parcels | social-studies | 2 | EXPLORER | BROWSE | drop |
| perspective-camera | ela | 6 | MODEL | XFORM | rework -> XFORM |
| perspective-frames | eld | 6-8 | SKINNED-QUIZ | SORT | drop |
| piggy-bank-planner | social-studies | 2 | MODEL | ALLOC | drop |
| pitch-deck-studio | ela | 8 | STUDIO | MAKE | rework -> REC |
| planetarium-guide | ela | 3-5 | STUDIO | RECORD | rework -> REC |
| playground-rules | social-studies | k | MODEL | PIN | drop |
| plot-rollercoaster | ela | 6 | INSTRUMENT | BUILD | rework -> ARC |
| podcast-listening-club | ela | 6-8 | SKINNED-QUIZ | TAG | drop |
| poem-drum | ela | k-2 | TEACHER-SHOW | RECORD | rework -> REC |
| poetry-soundboard | ela | 7 | MODEL | XFORM | rework -> XFORM |
| pool-repair-vote | social-studies | 3 | SKINNED-QUIZ | BRANCH | drop |
| portrait-in-four-media | ela | 10 | EXPLORER | COMPARE | rework -> SBS |
| postcard-writer | ela | 1 | SKINNED-QUIZ | FRAME | drop |
| premise-inspector | ela | 11 | EXPLORER | TAG | rework -> ARGMAP |
| printing-press | social-studies | 7 | MODEL | ALLOC | drop |
| promise-check | social-studies | 3 | SKINNED-QUIZ | SORT | drop |
| punctuation-power-ups | ela | 10 | SKINNED-QUIZ | PICK | drop |
| question-cube | ela | k-2 | TEACHER-SHOW | PICK | drop |
| question-sharpener | ela | 12 | MODEL | BUILD | drop |
| quote-picker | ela | 4 | SKINNED-QUIZ | PICK | rework -> WRITE |
| rabbit-hole-notebook | library | 6-8 | EXPLORER | BROWSE | drop |
| radio-hour-notes | ela | 3-5 | SKINNED-QUIZ | SORT | drop |
| read-along-shelf | ela | k-2 | EXPLORER | BROWSE | rework -> READER |
| reconstruction-amendments | social-studies | 8 | EXPLORER | BROWSE | rework -> TL |
| region-compare | social-studies | 6 | INSTRUMENT | BUILD | keep |
| remembrance-archive | social-studies | 10 | EXPLORER | BROWSE | rework -> SRC |
| research-notebook | ela | 9 | INSTRUMENT | MAKE | keep |
| research-rover | ela | 4 | EXPLORER | BROWSE | rework -> RESEARCH |
| revolution-road | social-studies | 5 | EXPLORER | BROWSE | rework -> TL |
| rhetoric-spotter | ela | 9 | EXPLORER | TAG | rework -> ANNOT |
| rhetorical-situation-simulator | ela | 11 | MODEL | PARAM | rework -> XFORM |
| rhyme-time-rumble | ela | k | TEACHER-SHOW | PICK | rework -> PHON |
| rights-match | social-studies | 5 | SKINNED-QUIZ | SORT | drop |
| ripple-street | social-studies | 3 | SKINNED-QUIZ | BRANCH | drop |
| river-kingdom | social-studies | 6 | MODEL | ALLOC | drop |
| rome-republic-to-empire | social-studies | 6 | EXPLORER | BRANCH | drop |
| root-detective-cards | ela | 4 | SKINNED-QUIZ | PICK | rework -> WORD |
| salt-and-gold-caravan | social-studies | 7 | MODEL | ALLOC | drop |
| satire-decoder | ela | 11 | EXPLORER | TAG | rework -> ANNOT |
| school-fix-it-meeting | social-studies | 3 | SKINNED-QUIZ | BRANCH | drop |
| scramble-for-africa | social-studies | 9 | EXPLORER | BROWSE | rework -> MAP |
| script-read-through | ela | 3-5 | INSTRUMENT | RECORD | keep |
| sentence-remixer | ela | 6 | MECHANIC-GAME | BUILD | keep |
| sentence-train | ela | k | MECHANIC-GAME | BUILD | rework -> SENT |
| sentence-tree-builder | ela | 7 | MECHANIC-GAME | BUILD | rework -> SENT |
| setting-swap | ela | 7 | MODEL | XFORM | rework -> XFORM |
| settle-the-valley | social-studies | 4 | MODEL | ALLOC | drop |
| shakespeare-remix | ela | 9 | EXPLORER | COMPARE | rework -> SBS |
| shaping-our-week | social-studies | 8 | EXPLORER | BROWSE | drop |
| ship-s-log | social-studies | 5 | EXPLORER | BRANCH | drop |
| show-and-tell-spotlight | ela | k-2 | TEACHER-SHOW | RECORD | rework -> REC |
| show-don-t-tell | ela | 4 | STUDIO | MAKE | drop |
| side-by-side-reader | ela | 3-5 | INSTRUMENT | COMPARE | rework -> SBS |
| silk-road-traders | social-studies | 6 | MECHANIC-GAME | ALLOC | drop |
| simile-slam | ela | 5 | SKINNED-QUIZ | PICK | drop |
| skateboard-fund-chances | social-studies | 4 | MODEL | ALLOC | drop |
| slow-mo-writer | ela | 5 | STUDIO | MAKE | rework -> WRITE |
| smoke-and-honey | social-studies | 6 | MODEL | PARAM | rework -> MODEL |
| socratic-seminar-board | ela | 10 | TEACHER-SHOW | BUILD | keep |
| source-mixer | ela | 11 | EXPLORER | PIN | rework -> EVID |
| source-portfolio | library | 9-12 | SKINNED-QUIZ | BUILD | drop |
| source-scout | social-studies | 5 | SKINNED-QUIZ | SORT | drop |
| source-sorter | ela | 6 | SKINNED-QUIZ | SORT | rework -> RESEARCH |
| state-economy-map | social-studies | 4 | INSTRUMENT | BUILD | rework -> MAP |
| state-story-timeline | social-studies | 4 | EXPLORER | BROWSE | drop |
| stay-in-character | ela | 3 | SKINNED-QUIZ | BRANCH | drop |
| stock-market-1929 | social-studies | 11 | MODEL | ALLOC | drop |
| storm-helpers | social-studies | 2 | EXPLORER | BROWSE | drop |
| story-blanks | ela | 3 | SKINNED-QUIZ | PICK | drop |
| story-building-blocks | ela | 3 | SKINNED-QUIZ | ORDER | drop |
| story-map-treasure | ela | 1 | SKINNED-QUIZ | FRAME | rework -> ARC |
| story-stage | ela | k | STUDIO | BUILD | rework -> REC |
| stretch-shelf | ela | 3-5 | EXPLORER | BROWSE | drop |
| structure-spotter | ela | 3 | SKINNED-QUIZ | SORT | rework -> RESEARCH |
| suburb-boom | social-studies | 11 | MODEL | PARAM | rework -> MODEL |
| summary-scaffold | eld | 6-8 | STUDIO | FRAME | rework -> WRITE |
| summary-squeeze | ela | 6 | STUDIO | MAKE | rework -> WRITE |
| supreme-court-simulator | social-studies | 12 | EXPLORER | BRANCH | rework -> SRC |
| swap-the-teller | ela | 3-5 | EXPLORER | XFORM | drop |
| syllable-surgeon | ela | 3 | MECHANIC-GAME | BUILD | keep |
| symbol-spotter | social-studies | k | EXPLORER | BROWSE | drop |
| talk-moves-trainer | eld | 3-5 | SKINNED-QUIZ | BRANCH | drop |
| teddy-bear-makers | social-studies | 1 | SKINNED-QUIZ | ORDER | drop |
| tenochtitlan-builder | social-studies | 7 | MODEL | BUILD | rework -> MODEL |
| tense-time-line | ela | 5 | SKINNED-QUIZ | PICK | drop |
| tension-meter | ela | 9 | INSTRUMENT | ORDER | rework -> ARC |
| text-feature-makeover | ela | 1 | MODEL | PARAM | rework -> RESEARCH |
| the-last-carousel-ride | social-studies | 2 | EXPLORER | COMPARE | rework -> SBS |
| the-shrinking-lake | social-studies | 6 | EXPLORER | BROWSE | drop |
| theme-evidence-ladder | ela | 6-8 | SKINNED-QUIZ | ORDER | rework -> ANNOT |
| theme-ledger | ela | 9-12 | INSTRUMENT | TAG | rework -> ANNOT |
| theme-tracker | ela | 4 | SKINNED-QUIZ | TAG | rework -> ANNOT |
| then-and-now-flip | social-studies | k | SKINNED-QUIZ | SORT | drop |
| then-and-now-overlay | social-studies | 3 | EXPLORER | BROWSE | rework -> MAP |
| then-what-happened | eld | 6-12 | STUDIO | FRAME | rework -> WRITE |
| three-towns | social-studies | 2 | SKINNED-QUIZ | SORT | drop |
| time-machine-talk | eld | 3-5 | STUDIO | FRAME | drop |
| tone-dial | ela | 10 | MODEL | PARAM | keep |
| tools-for-change | social-studies | 5 | SKINNED-QUIZ | PICK | drop |
| tough-text-club | ela | 9-12 | EXPLORER | BROWSE | drop |
| town-council | social-studies | 2 | SKINNED-QUIZ | BRANCH | drop |
| train-your-dog | social-studies | 12 | MODEL | PARAM | keep |
| trait-lab | social-studies | 12 | EXPLORER | BROWSE | drop |
| tricky-word-lab | ela | 6-8 | SKINNED-QUIZ | PICK | rework -> WORD |
| turn-and-talk-wheel | ela | k | TEACHER-SHOW | PICK | drop |
| two-authors-one-event | ela | 7 | EXPLORER | COMPARE | rework -> SBS |
| two-parties | social-studies | 8 | SKINNED-QUIZ | BRANCH | drop |
| two-sides-theater | ela | 2 | STUDIO | RECORD | drop |
| two-space-races | social-studies | 11 | EXPLORER | COMPARE | rework -> TL |
| two-villages | social-studies | 12 | MODEL | PARAM | rework -> MODEL |
| unlabeled-archive | social-studies | 7 | MECHANIC-GAME | TAG | keep |
| verb-switchboard | ela | 8 | MODEL | XFORM | rework -> SENT |
| vocabulary-jar | ela | k-2 | TEACHER-SHOW | PICK | rework -> WORD |
| voices-of-freedom | social-studies | 8 | EXPLORER | BROWSE | rework -> SRC |
| vowel-team-tag | ela | 2 | SKINNED-QUIZ | PICK | rework -> PHON |
| where-s-my-phone-from | social-studies | 10 | EXPLORER | BROWSE | rework -> MAP |
| who-decides | social-studies | 12 | STUDIO | BRANCH | drop |
| who-gets-to-vote | social-studies | 8 | EXPLORER | ORDER | rework -> TL |
| who-has-the-power | social-studies | 12 | SKINNED-QUIZ | SORT | drop |
| who-said-that | ela | 1 | SKINNED-QUIZ | SORT | drop |
| why-the-pony-express-ended | social-studies | 5 | EXPLORER | PIN | rework -> EVID |
| windblown-pages | ela | k-2 | TEACHER-SHOW | SORT | drop |
| windows-and-mirrors-shelf | library | 3-5 | EXPLORER | SORT | drop |
| wonder-kite | social-studies | 1 | SKINNED-QUIZ | BUILD | drop |
| word-family-tree | ela | 12 | EXPLORER | BROWSE | rework -> WORD |
| word-lab | ela | 2 | MECHANIC-GAME | BUILD | rework -> WORD |
| word-meaning-yard | ela | k | TEACHER-SHOW | SORT | drop |
| word-problem-decoder | eld | 6-8 | SKINNED-QUIZ | TAG | rework -> ANNOT |
| word-thermometer | ela | 6 | MECHANIC-GAME | ORDER | rework -> WORD |
| word-zoo | ela | 1 | SKINNED-QUIZ | SORT | drop |
| world-lit-atlas | ela | 10 | EXPLORER | BROWSE | drop |
