# Cold key read, recheck 9: science-grade-4, unit 1

Run: science-grade-4-u01-20261130-9. Date: 2026-11-30.
This read covered five named items: s01-A1, s01-A2, s01-A2b, s01-A3 and s01-A4. I solved all five cold.
For A3 and A4, I solved the day 14 items first, then wrote what finished work must show. No real child work was
supplied, and I did not make any up.

**Result:** A1, A2 and A3 have no fault. A2b has two faults, and A4 has the same two because it uses the A2b key.
There are also two unit-level points.

## Exposure

None. Before reveal I opened key-read.md, packet.md (including the two drawings in its code) and answers.csv. With
`view`, I opened d014.md (linked to A1, A2 and A2b), d015.md (A3 and A4) and station-page.md (A3 and A4).
For d014.md and d015.md I printed only the first lines, because the packet already shows their full student pages.
CLAUDE.md and a memory index loaded automatically. Neither holds an answer to these items.
My one helper file is `_scratch/l87/tmp/science-grade-4-read-u1/fill.py`.

After reveal I read AGENTS.md, d014.md, d015.md, key-unit-2.md, the opener and the start of record.md. I also read
parts of key-unit.md, the unit and section plans, and the data files, including the U1-assessment-account source row.
I searched keyread.py for its `--open` option.

## Faults

### 1. s01-A2b and s01-A4: the key doesn't say if slower-trial evidence is enough (data)

The item asks what happens if **a slower roll is repeated**. It never asks for a comparison with the faster rolls.
A child can predict a short swing of about 4 to 5 cm because the slower trials were 4, 5 and 4. That is a sound way to
predict a repeat. The answer instead expects "less flap motion than in the faster records". It says to support the
prediction with the slower travels, the faster travels **and** the listener reports.

"Not every number is needed" does not say whether all three sets are needed. Neither does the look-for, "Support the
prediction with the supplied controlled records." One teacher could mark slower-trial evidence shown, and another not
yet seen. Before reveal, I had written that a short swing like the slower trials should count. A4 has the same problem:
it uses the A2b answer, and its own look-for says only "prediction uses the supplied evidence".

**Suggested change to s01-A2b in items.csv:**
- Replace the first two sentences of the answer with: "Expect a short flap swing, like the slower trials (4, 5 and 4
  centimeters). A comparison with the faster trials (11, 12 and 11 centimeters) also works. Sound is usually quieter
  than in faster contacts."
- Replace the second look-for with: "Support the prediction with the supplied records. The slower flap travels alone
  are enough. A comparison with the faster trials also counts. A separate sentence about the listener reports is not
  needed; sound is scored in the drawing."

**Suggested change to s01-A4 in items.csv:** after "prediction uses the supplied evidence", add "(the slower flap
travels alone are enough)". Update the same text in key-unit-2.md and in the day 14 row of s01.md.

If the writer does want all three sets, the stem must ask for them instead.

### 2. s01-A2b and s01-A4: the key doesn't say if the child must name the source of warming (data)

The look-for is "The drawing includes slight warming of objects and air, from the background. Labels ... count in the
drawing." The answer adds "warming comes from the background", and record.md names the component "account-based
warming". A teacher could read this as asking for a source label. Another could read it as telling the teacher where
the fact comes from.

The stem tells the child to use the background and show every place the energy goes. It never asks for the source of
warming. Other unit tasks do teach or score the difference between records and the account, so a teacher could easily
expect it here. A child who draws warming of the objects and air but doesn't name a source could get either score.
Before reveal, I had written that the source label should not be needed. The sample does not settle this: it names the
background in its sentences but not in its drawing.

**Suggested change:** in the A2b look-for and its match in A4, use "The drawing includes slight warming of the objects
and nearby air. The child need not name the source. Do not accept a claim that warming was measured here." Keep the
sentence saying that labels or a scribe's record count. In the A2b answer, replace "warming comes from the background"
with "The child need not say that warming comes from the background." Make the same change to that sentence in A4's
answer. Update key-unit-2.md and s01.md to match. In record.md, change "account-based warming" to "slight warming" in
the item 2b list.

If the writer does want the source named, the stem must ask for it instead.

## Unit-level points

1. **key-unit-2.md is out of date (page).** Day 15 tells the teacher to read this key, but two entries differ from
   items.csv:
   - **s01-P15-revise:** the key names only A1 and A2 and says "six A2" look-fors. items.csv also names A2b and says
     "two A2 and four A2b".
   - **s01-P15-2:** the key leaves out slight warming from the account. items.csv accepts it, so a teacher using this
     key could mark a right answer wrong.

   **Change:** replace both entries with the items.csv answers and look-fors. Then compare the other P15 entries. I
   did not do a full comparison. The A1, A2, A2b, A3 and A4 answers and look-fors match. The A3 and A4 entries have no
   wrong-answer lines, but day 15 prints their item keys.
2. **The station work has two different student forms (page).** Day 15 prints it on side 1, but also tells the
   teacher to put station-page.md at desks. The opener says to print station-page.md too. That sheet leaves out
   s01-P15-distance and s01-P15-push, and words its tasks and labels differently. Both forms print the revise
   direction, but only day 15 has the revision note lines.

   **Change:** use only the day 15 page. Remove station-page.md from the day 15 set-up, the opener's print list and the
   section plan's shared pieces, and update its other listings. Or make it an exact copy and print only one form. This
   does not change any A3 or A4 score, because neither scores the note.

## Item by item

- **s01-A1: no fault.** My answer meets all four look-fors. The stem does not ask children to list what stayed the
  same or to say what centimeters measure. No look-for needs either one. Neither listed wrong answer earns a look-for
  by itself.
- **s01-A2: no fault.** I wasn't sure if the question must use the word "energy". The key settles this: an observable
  effect that shows transfer is enough. It also says children need not list what stays the same. "Which speed is best?"
  has no outcome, so it cannot earn full credit.
- **s01-A2b: faults 1 and 2.** My answer used both sets of trials and the listener reports, and named the source of
  warming, so it meets the key either way. The problem is with other right answers. The motion and sound look-fors
  match what the stem asks for. I had asked if children would see the spool's own motion as a place energy goes. The
  stem asks for both objects and every place, and day 10 checks the same idea, so I don't count this as a fault. "All
  energy becomes sound" can earn the sound look-for, but not motion or warming. That credit is for showing sound, not
  for the claim, so I don't count this as a fault. The other listed wrong ideas do not earn a look-for by themselves.
- **s01-A3: no fault.** It records A1's same four parts after revision. It accepts a comparison without every number.
  A next step matters only if one was marked, so a child with nothing to fix can earn full credit.
- **s01-A4: faults 1 and 2, both from A2b.** Otherwise its six parts match the two A2 parts and four A2b parts. The
  question and the drawing are judged separately. A child with nothing to fix can earn full credit.
- **Scored together:** day 14 gives feedback on gaps but no final score. Day 15 records the ten parts once, four in
  End 6 and six in End 7. P15-revise uses the same ten parts and adds no marks. The revision note is kept but isn't
  scored in A3 or A4. I found no double scoring in the directions I read.
- **Goals and standards:** A1 and A3 fit 4-PS3-1. A2, A2b and A4 fit 4-PS3-3. The stems suit grade 4 and can be read
  aloud. Reveal listed no withheld pages.

## My errors, unsolved items and limits

- **My errors:** no answer mismatch. My doubt about the word "energy" in A2 is settled by the key.
- **Unsolved:** none.
- **Not checked:** step 6 (reuse, every fact's source, and held cases printed early), because this was not a full
  read. I judged the warming science and read its source row, but did not open the source. I did not check a printed
  PDF, other unit items or real student work, or fully compare the P15 keys.
- **Rules:** I know of none broken. I edited nothing in courses/, data/ or scripts/, and nothing in docs/ except this
  report. I did not run git or the gate. The tool writes the read records when I close the run.

## Lead check (November 30, 2026)

I agree with both faults and both unit-level points. All four are fixed.

- **Evidence (A2b and A4):** the question asks only about repeating a slower roll. The slower flap travels alone are now enough. A comparison with the faster rolls also works, and no separate sentence about the listener reports is needed. I did not change the question.
- **Warming (A2b and A4):** the child need not name the source. A claim that warming was measured here is still not accepted. The item 2b line in `u01-1/record.md` now says "slight warming".
- **Same words:** both rows, `key-unit-2.md` and day 14 in `s01.md` now agree. A2b and A4 are version 7.
- **key-unit-2.md:** P15-revise and P15-2 now match their rows. I compared the other P15 entries in this key with their rows. Their answers and look-fors match. P15-distance and P15-push are not in this key; day 15 prints their item keys.
- **Station forms:** day 15's side 1 is now the only form. I removed `station-page.md` from day 15, the opener, section plan 1.4 and materials.csv. The file is in `S:\CurioClass-archive\science-4-second-station-form-2026-11-30\`.

- **Key length:** these changes first put key-unit-2.md over its 1,200-word limit. To fix that, A3 now points to A1's answer and look-fors, as A4 already did for its items (A3 is version 3). I also cut a repeated line in A4, a repeated look-for in P15-2 and two labels. No scoring rule changed, and the next gate exited 0.

A different new reader must read the changed items.
