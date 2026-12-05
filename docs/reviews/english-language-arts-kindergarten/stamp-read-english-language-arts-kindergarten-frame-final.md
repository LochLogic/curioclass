STATUS: PASS
Line: frame english-language-arts-kindergarten (trusted final read)

Read the whole frame against itself, its frames.csv and course-list.csv rows, all 29 kindergarten rows of data/progressions/ela.csv (with the grade 1 rows for `assumes` and hand-offs), the ELA lens, RUBRIC-ELA.md, AGENTS.md "Reads and stamps" and DEFAULTS.md. No hard fault: units, days, minutes, row placement, standards ownership, models and hand-offs all check out, so the frame passes, with nine SOFT notes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/english-language-arts-kindergarten/frame.md:9 | SOFT | standards listing | "Every kindergarten standard and lettered part has one owner" holds only through row notes: SL.K.1a, SL.K.1b and L.K.5a to L.K.5d exist in ccss-ela-standards-full.txt but appear in no Owned standards cell (unit 1 lists only SL.K.1 and L.K.5). | In unit 1's Owned standards add "SL.K.1a; SL.K.1b; L.K.5a; L.K.5b; L.K.5c; L.K.5d" beside their parents (and ask the row owner to add the codes to ek-discussion and ek-word-relationships). |
| docs/courses/english-language-arts-kindergarten/frame.md:85 | SOFT | parent placement | L.K.2 (parent) is owned in unit 2, but its part L.K.2d is taught in unit 3; every other parent (RF.K.1, RF.K.2, RF.K.3, L.K.1, L.K.4) sits with or after its last part. The frame follows the row (ek-sentences) and discloses L.K.2d in unit 3, so it is not a misplacement. | In unit 2's "Lettered parts ... taught in another unit" add: "L.K.2 is completed in unit 3, with L.K.2d." |
| docs/courses/english-language-arts-kindergarten/frame.md:85 | SOFT | standard wording | RF.K.2e is "add or substitute individual sounds"; unit 2 says only "changing one sound" (line 44 says the same). The row note names both moves (sat from at; mat from sat). | Change "blending, segmenting and changing one sound" to "blending, segmenting, and adding or changing one sound (at to sat, sat to mat)". |
| docs/courses/english-language-arts-kindergarten/frame.md:86 | SOFT | standard wording | RF.K.3d (chaining) is owned in unit 3, but unit 3's foundations text never names chaining; only unit 4 and the hand-off line 53 do. | In unit 3's foundations block, after "spelling them", add "and chaining (pin to pen), saying which sound changed (RF.K.3d)". |
| docs/courses/english-language-arts-kindergarten/frame.md:86 | SOFT | wording | "Print work begins in cycle 12 with the digraphs" reads as if no print work came before; units 1 and 2 already taught letters in print. | Change to "Unit 3's print work begins in cycle 12 with the digraphs sh, th and ch". |
| docs/courses/english-language-arts-kindergarten/frame.md:84 | SOFT | standard wording | Three standards owned in unit 1 are not named in its What students learn text: RL.K.5 (telling storybooks from poems), L.K.6 (using words from read-alouds and talk) and L.K.2c (writing a letter for a heard sound). Lines 9 and 36 cover them, so the course states them, but the unit cell does not. | Add to unit 1: "telling a storybook from a poem (RL.K.5)", "using the unit's words in talk and writing (L.K.6)" and "writing the letter for a sound heard (L.K.2c)". |
| docs/courses/english-language-arts-kindergarten/frame.md:95 | SOFT | internal gap | Check 1 retells The Magic Bow, "heard in unit 1 and revisited in unit 2", but unit 2's text (line 85) does not name that revisit, and the source map (line 143) names only "Toy Riddles" and "Attributes of Toys" as adapted. | Add "The Magic Bow" to the line 143 notes as adapted, and to unit 2 "a reread of The Magic Bow before check 1". |
| docs/courses/english-language-arts-kindergarten/frame.md:91 | SOFT | time not shown | "All time budgets use 30 children", but no budget is shown. Check 1 is 2 days x 120 min = 240 min; take about 20 min for the whole-class read-aloud, and about 7 min a child is left for 52 letter names, 26 sounds, rhyme, syllables, blending, segmenting and a picture-card retell. That is tight but can run, given the stated reuse of records from the last ten days. Check 2 fits easily (about 3 min a child plus a whole-class read and write). | Add after line 91: "Check 1: 30 children x about 7 minutes one-to-one = 210 minutes, plus a 20-minute whole-class read-aloud, inside 240; letter and sound items already recorded in the last ten days are reused, not repeated." |
| docs/courses/english-language-arts-kindergarten/frame.md:13 | SOFT | wording against the row | The frame (lines 13, 134, 161) makes all 13 cycle readers Curio Class originals. The ek-emergent-reader note says the 2017 Skills Block readers "are adapted where their pictures are cleared and the gaps written new". Writing them all new still fits the row, so this is not a contradiction. | None in the frame; see the layer above. |

Counts: 0 FIRM, 9 SOFT.

For the layer above: none that the frame cannot honestly fit. These are advisory row notes only, not fit failures:
- ek-sentences puts the L.K.2 parent in unit 2 while its part L.K.2d sits on ek-cvc-decoding (unit 3). Consider moving the L.K.2 parent to ek-cvc-decoding, as RF.K.3 already is.
- ek-emergent-reader's note still describes adapting the 2017 readers. The settled course choice (frame item 3) is 13 originals; the note could say "written new in the 2017 Skills Block sequence".
- ek-discussion and ek-word-relationships could list SL.K.1a, SL.K.1b and L.K.5a to L.K.5d as codes.
- ek-cvc-decoding reads RF.K.3b's long sounds as the letter name tied to the printed vowel, with no long-vowel spelling pattern. This follows the base text and is an owner judgment, not a fault.

Checked:
- Units: 4 in the frame, 4 in frames.csv. Days: 34 + 42 + 39 + 39 = 154, plus 4 check days and 2 respond days = 160, which matches frames.csv (160, 120 to 120 minutes, 5 a week, 32 weeks) and course-list.csv (active, year, catalog ela-k12).
- Fit: the base topic lessons are 30 + 40 + 35 + 34 = 139, so 154 - 139 = 15 days spare. The Skills Block lessons are 25 + 35 + 35 + 35 = 130, so 154 - 130 = 24 spare. Every unit holds both its module lessons and its cycles (unit 1: 34 days for 30 and 25; unit 2: 42 for 40 and 35; unit 3: 39 for 35 and 35; unit 4: 39 for 34 and 35).
- 60 + 60 = 120 minutes a day. The week ranges (unit 1 weeks 1 to 7, unit 2 weeks 7 to 16, check 1 week 16, unit 3 weeks 16 to 24, unit 4 weeks 24 to 32) match the day counts. Days 24, 32, 35 to 48, 49, 155 and 156 all fall in the units named.
- All 29 K rows are placed once (14 + 9 + 4 + 2). No grade 1 row is claimed. No K row has `assumes`, and the model order is right (story-map unit 2 to unit 4; claim-evidence-reasoning unit 1 to unit 4; sound-spelling-map unit 1 to unit 3).
- Owned standards: 66 codes with no duplicates. Each unit's cell equals the union of its rows' standard columns. Every K code in the standards file is placed except the six lettered parts noted above. The split counts on line 9 (RF.K.1 and RF.K.2 over two rows; RF.K.3, L.K.1 and L.K.2 over three) are correct.
- Hand-off table: all 29 rows match each row's hands_on, and every named grade 1 row lists the K row in its assumes. All 11 models are introduced in K and taken in by grade 1 model_in.
- Unit content against the CCSS wording for every owned standard. Cross-subject week claims against the unit weeks.
- Licence and edition lines against BASE-TEXTS.md. The RUBRIC-ELA "grades 3 to 12" claim. The edges claim on line 24.
- `python -X utf8 scripts/frame.py check`: "frame english-language-arts-kindergarten: 0 failure(s)"; note "4 units, 160 days (154 in units, 6 for checks and respond days)".
- Not verifiable here: the source-store lesson counts and file contents (S:\ store not mounted); docs/reviews files cited by the frame (not opened, per the blind rule).

Not checked: scope and sequence, days.csv, unit plans, days.

<!-- read-hashes {"frame:english-language-arts-kindergarten": {"docs/courses/english-language-arts-kindergarten/frame.md": "efe677b5357c0d33"}} -->
