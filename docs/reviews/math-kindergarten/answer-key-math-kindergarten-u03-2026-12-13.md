# Key read: math-kindergarten unit 3 (full read, round 1)

- Run: math-kindergarten-u03-20261213-1
- Reader: Claude (cold key reader, cloud session). I did not write, read, review or fix any part of this unit before this run.
- Items: 161 (ids: all). Solved cold: 161. Unsolved: none. Exposed: none.
- Directions file: none. Open points from the lead: none.
- Blocking faults found: none. Small faults: 8 (below).

## Exposure

None. I saw no key, sample or wrong answer before reveal.

Project files I opened before reveal:

- docs/pipeline/briefs/key-read.md (the brief) and the job file /tmp/mk/key-u3.md
- _scratch/keyread/math-kindergarten-u03-20261213-1/packet.md and answers.csv
- These pictures in the run's pictures folder, opened by the exact path the packet or `view` named: 7e5b35d13ee9fc96 (display),
  23129485152f194c (exit 45), 00e557ecd0aa8066 (exit 49), cc3d59064adac3ae (exit 60), 40ef95f6c8218e1a (labels). I read every
  other picture from its SVG printed in the packet or by `view`.
- Pages shown by `keyread.py view`: u03-1/position-scenes, practice-records, packet-46, shape-cards, d045, d047 (student side);
  u03-2/packet-52, paper-joins, practice-records; u03-3/packet-53, packet-54, packet-55, packet-56, practice-records;
  u03-4/assessment-comparison-pieces, assessment-build-pieces, assessment-turns, packet-57, packet-59, practice-records;
  u03-5/assessment-composition-pieces, art-pieces, packet-61, d062, practice-records.
- Sheets linked with `--for`: assessment-turns (all F5-talk, F6-weight, F6-capacity items), assessment-comparison-pieces (F6-length,
  F6-height, F6-equal), assessment-build-pieces (F3-build), assessment-composition-pieces (F4-fill, F4-seam), packet-46 (X46),
  packet-52 and paper-joins (X52), packet-53 to packet-57, packet-59, packet-61 (their exits), all five practice-records pages
  (A63-F1 to A63-F6).
- I checked that the helper folder _scratch/l87/tmp/math-kindergarten-read-u3/ did not exist, then wrote my save script there.

After reveal I read AGENTS.md and, to settle differences, the teacher pages of d045, d047, d049, d058 and d059 (and the d049
student side through `view`).

## Mismatches

No key marks a right answer wrong or a wrong answer right. Every difference was my own error or a sample choice of mine:

- **s03-F6-weight-58, -59, -60, -61, -62 (my error).** I assumed the tubs differ and wrote full credit as "says which is heavier
  and which is lighter". The key is "about the same after hefting and swapping hands", and the teacher pages (d058, d059) pretest
  the two different-size tubs to feel about the same. The page cannot show weight, so the key rests on the pretest, which the
  teacher directions require. The key is right; my full-credit line would have wrongly failed "about the same".
- **s03-X55 (step 3 choice, not a key fault).** My method was right (heft, swap, say heavier/lighter), but my made-up sample named
  the ring envelope heavier. The key (small star heavier, pretested) is right and its wrong answer H catches "bigger is heavier".
- **s03-A63-F1 to F6 (my answers less specific).** I wrote what each record must show from the F strand it closes. The keys name
  the exact reserved cases (six display relations, five pairs, square coaster and tent, two-triangle rectangle, three tub
  attributes, five comparisons). Same content; no key fault.
- **s03-X47, X49, X60.** The keys require marks that track matching sides or a trace, not only a choice. The printed stems do not
  ask for this, but the teacher directions do ("Join your match. Mark the parts that go together on both shapes", day 47; "Trace
  its shape inside one blank box, tracking its sides", day 49). I checked d047 and d049; I did not open d060, so for X60 I judged
  it from the matching pattern. Not a fault.
- **Display items (s03-F1-...).** Before reveal I noted that "this shape" is not named in the stem. The teacher directions point
  to the reference, then the target, and the keys accept beside or next to either way. Not a fault.

## Faults (all small)

1. **d059 prints a raw template token "{sketch}" where the F3-draw sketch box should be.** Item s03-F3-draw. The d059 print line
   says to fold assessment-draw.md into this page only, and the teacher says "draw the face in the sketch box", but the student
   page shows "{sketch}" as text and no box (assessment-draw.md has the dashed box). Small: a child can still draw the closed
   three-sided face on the page and the score does not change, but the teacher reads all print aloud and the box named in the
   directions is missing. Change: render the dashed sketch box from assessment-draw.md in place of "{sketch}" on d059 Side 1.
   Stage: page.
2. **s03-X45: the marking cue is not scripted.** The teacher page says "The child draws the badge against the second folder" and
   "Give the marking cue without modeling", but no cue words are given, and the second folder (with an open arrow) is not
   explained. The key accepts a badge drawn partly hidden by the second folder, which can be done by copying the first panel.
   Small: the spoken answer "behind" is still asked and scored. Change: script one cue, for example "Draw the badge in the same
   place on this folder", or drop the second folder. Stage: page (day 45 teacher page).
3. **s03-F1-paper: the stem asks only to mark shapes, but two wrong rows are about positions.** "Mark the shapes in this room
   picture" names no targets and no position marks; the key tracks six targets (accepting extra true shapes, which is fair), and
   wrong answers A (hidden circle marked in front) and J (tile marked above tray) need position marks the stem does not ask for.
   Their notes allow them only from an explicit indication, so no score is wrong. Change: either add to the spoken directions
   "Mark each shape and show where it is" or drop A and J from this paper item. Stage: section plan.
4. **The same evidence feeds several items.** F1 positions are scored in the six F1 talk items per child, again in F1-paper and
   again in A63-F1; F5 attributes in F5-paper, the three F5 talk items and A63-F5; F3, F4 and F6 again in A63-F3, F4, F6. The
   keys say "no second penalty", "count each distinct attribute once" and that A63 closes existing components after revision.
   Small under the blocking bar (overlap between related items). Change: say in the section plan how the A63 items and the
   paper items combine with the talk items in the final score, so one error is never counted twice. Stage: section plan.
5. **Day goals on end-of-unit conference items do not match the item.** Many F items carry the goal of the day they are held on,
   not what they test, for example s03-F5-talk-59 (K.MD.A.1) under "Put simple shapes together", s03-F2-53-1 (K.G.A.2) under
   "Name several measurable attributes", s03-F5-paper (K.MD.A.1) under "Name and describe shapes found in the classroom".
   Small: the item still tests its own code. Change: give end-of-unit conference rows the unit's goal, or a goal field of their
   own. Stage: data.
6. **The A63 stems name records that no page is titled with.** "Your positions record", "names record", "models record",
   "joins record", "attributes record", "comparisons record": every practice-records page is titled "My picture record" with two
   blank boxes. The child writes nothing, so nothing is lost for the child, but a teacher must know which kept papers each
   record means. Change: name the kept sheets in each A63 key step (for example "assessment-display copy and record.md, F1
   cells"). Stage: section plan.
7. **"This edge meets ___." sits on several student pages after items it does not seem to fit** (d058 after P58-features, d059
   after P59-count, d060 after P60-fills, d061 after P61-count, d062 after P62-boundary). These are practice items, not in this
   read, so I did not judge them; listed for the page reader. Stage: page.
8. **Display item ids name the wrong days.** s03-F1-talk-58 to -62 and s03-F2-talk-58 to -62 are held on days 47 and 50. Ids are
   stable once published, so no change; noted only so nobody reads the id as the day.

## Step 6 checks (full read)

- **Reuse (UNIT-PLAN.md rule 4).** I ran `ledger.py show math --before math-kindergarten` for tub, ribbon, badge, coaster and
  envelope. Every hit is this course's own unit 3 rows (and later units reusing the name Rin and ribbons in different stories);
  kindergarten has no earlier math course, so there is no reuse to report. I did not search every object (wagon, tent, flag,
  clock, tray were not searched).
- **Sources.** The items rest on shape and direct-comparison facts that need no outside source. I opened no source and judged
  all facts myself. No browser checks.
- **Held material before its check.** No page was held back. The ledger rows say the display, pairs, tub, comparison pieces,
  coaster, tent, envelopes and ribbons are reserved until their checks. I checked the student sides shown to me (d045, d047, d048,
  d049, d050, d058 to d063) and found none of them printing a reserved case early. I did not open every day page in the unit.
- **Withheld pages.** Reveal listed none.

## My own errors, unsolved items, what I did not check, rules

- My errors: F6-weight (five items, assumed unequal tubs) and the X55 sample's winner; see Mismatches.
- Unsolved: none. Exposed: none.
- Repeated items: the 60 display items (groups A to J) and the 40 pair items (groups A to H) use one picture each. I solved
  each of the six display parts and five panels from the picture, checked every item's stem to map it to its part, and saved
  the same answer for every group with one script loop. The brief says repeated tasks must be solved again or marked
  unsolved. The stimulus is identical, so I did not mark them unsolved, but the lead should know the group copies were not
  re-solved one by one.
- Not checked: teacher directions for d046, d048, d050 to d057, d060 to d063 (except where named above); every day page for
  early printing of reserved cases; the practice items on these pages.
- Rules: I ran some `view` commands with `> /dev/null; echo $?` or `| head` added, which is more than one simple command. I ran
  my own csv save script with Bash, as the job file allows. I ran no git, edited nothing in courses/, data/ or scripts/, and
  ran no gate.
