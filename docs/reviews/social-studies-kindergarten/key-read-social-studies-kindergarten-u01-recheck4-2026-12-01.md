# Key read recheck 4: social studies kindergarten, unit 1, item s01-E2

Date: 2026-12-01. Reader: a new Claude agent that had not seen this unit before.

## Run

- Run: social-studies-kindergarten-u01-20261201-7 (packed with `--ids s01-E2 --directions _scratch/keyread/directions-social-studies-kindergarten-u01.md`).
- Items: 1. Solved cold: 1. Unsolved: none.
- The earlier run social-studies-kindergarten-u01-20261201-6 was not opened.

## Exposure

None for s01-E2.

Files opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, the directions file
named above, and my helper folder _scratch/l87/tmp/social-studies-kindergarten-read-u1-r6/ (one save script).
Pages shown by `keyread.py view`: with `--for s01-E2`, u01-2/d005.md, u01-3/d007.md, u01-3/d008.md, u01-3/d009.md
(each showed only its student page); with `--for none`, u01-3/cards-day9-check.md, u01-3/cards-exits-6-10.md,
u01-2/cards-rules-day3.md, u01-2/cards-rule-makers.md. Two of those card pages print answers for other items
(the day 3 matching cards and the rule-maker cards name their matches); none of that touches s01-E2.

## Cold answer

From the sample records (Sample for checking keys only. Not class results): the charter holds the scissors tub and
the door line. Day 7, yes, scissors tub, scissors put back after the drawing work. Day 8, yes, door line, kept a gap
at the door. Day 9, yes, scissors tub, scissors returned. Mark: yes. Full credit needs a yes or no note naming a
charter rule, its date and its context, after practice and feedback, with no reminder count and no grouping.

## Compare with the key

The key says: "Charter rule, date and context noted as a yes or no", with the example scissors tub and door line, and
the yes sample "puts the scissors back in the tub, later keeps a gap in the door line." My answer matches. No
mismatch in the result.

## Faults

### Blocking

1. **s01-E2: no rule for turning several dated notes into the one yes or no mark.** The stem asks for "yes or no"
   notes across days 7 to 9, the steps call it "a teacher's yes or no note across days 7 to 9", and day 9 says
   "Item 2: yes or no from your charter notes." Nothing says what to mark when the notes differ (for example no on
   day 7, yes on days 8 and 9, or yes on one rule and no on the other). The No sample's "still" hints that the later
   behavior counts, but it is not stated, so two teachers could mark the same child differently. Stage: section plan
   (item stem and key). Suggested stem change: replace "note yes or no whether the child follows the rules on Our
   Class Charter (day 5), with the rule, date and context" with "note yes or no each time you see the child at a rule
   on Our Class Charter (day 5), with the rule, date and context. Mark yes if, after practice and feedback, the
   child's latest note for each charter rule is yes; mark no if the child still does not follow a charter rule."
   Suggested key answer: "Yes if the latest note for each charter rule, after practice and feedback, is yes; no if the
   child still does not follow a charter rule. Each note gives the rule, date and context." Matching day 9 line:
   "Item 2: yes or no from your charter notes (yes when the latest note for each charter rule is yes)."

### Small

1. **s01-E2 No sample uses a rule outside the example charter.** The key's example charter is the scissors tub and
   the door line, but the No sample is "still leaves books in a heap on the rug and pushes at the door." Books on the
   rug is not one of the example's rules, and the item scores only charter rules. Stage: section plan (samples).
   Suggested No sample: "No: after practice and feedback, still leaves the scissors on the table and pushes at the
   door."
2. **Day 7 note wording records only kept rules.** u01-3/d007.md line 37 says "Days 7 to 9: note charter rules kept
   (item 2)." The item asks for yes or no notes, so a teacher who notes only rules kept has no record for a no.
   Stage: page. Suggested: "Days 7 to 9: note yes or no on the charter rules, with the rule, date and context (item 2)."
3. **Day 9 marking line sits next to the 2, 1, 0 scale.** u01-3/d009.md line 33 puts "Item 2: yes or no from your
   charter notes." directly before "Mark each part 2 (independent), 1 (content-prompted), 0 (heard, not shown) or
   blank". A reader could apply the 2, 1, 0 scale (which turns on prompting, close to a reminder count) to item 2. I
   judge this small because the item 2 sentence is plain, but it could be tightened. Stage: page. Suggested: "Item 2
   is yes or no only, from your charter notes (no 2, 1, 0 scale). For the talk circle items, mark each part 2
   (independent), ..."

## Own errors, rules and not checked

- My own errors: none found. I did not break a rule of the brief.
- Not checked: the E8 item that holds the ask and answer parts (named in the stem but not in this run); the full day
  pages beyond the lines on the charter and item 2 that I searched for after reveal; the record sheet itself (it is
  not among the unit pages offered), so I could not check that it has a place for the rule, date and context.
  Full-read checks of step 6 (ledger reuse, source rows, held passages) were not done, as this is a recheck.
