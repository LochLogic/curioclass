STATUS: PASS
RIPPLE: yes
# Delta fix and read: social-studies-kindergarten unit plans and items after the section reads
## Changed
1. Note 1 (s01 / days.csv: the check's picture step opens day 10). Verdict: right; days.csv put every spoken part on day 9, but s01 field 5 says the picture step (items 1, 3, 4, 7) opens day 10. These were the smallest changes:
   - data/plans/social-studies-kindergarten/days.csv day 8 note: "the claim items are heard on day 9 and in the picture step opening day 10".
   - days.csv day 9 goal: appended "The picture-card, rule-change, compelling-question and why-it-matters parts are heard in a picture step opening day 10"; shows gains "a picture step opening day 10 = s01-E1 s01-E3 s01-E3b s01-E4 s01-E7".
   - days.csv day 10 goal: "Respond: the check's picture step first, then small groups re-teach ..."; shows gains "the check's picture step first = s01-E1 s01-E3 s01-E3b s01-E4 s01-E7".
   - docs/courses/social-studies-kindergarten/s01.md:162, 163, 164 (day list): copied the same three changes so the list matches days.csv.
2. Note 2 (s03 field 5 against s03-E2e and s03-X27). Verdict: right; the items are sound. docs/courses/social-studies-kindergarten/s03.md:48: "What is in the middle of each? Why does each map have a different middle?"; its sample answer: "With help: the Atlantic Ocean is in the middle of one and the Pacific Ocean in the middle of the other; the maker chose each middle." s03.md:68: "Mark: on address strips read aloud, put a token on the street strip, then on the state strip."
3. Note 3 (day 40 shows lacks s04-X40e). Verdict: right. days.csv day 40 shows: "and the reason from a photograph) = s04-X40d s04-X40c s04-X40e".
4. Note 4 (s05, optional, taken). docs/courses/social-studies-kindergarten/s05.md:70 (day 46 exit row, field 5): "The remaining phrases (Republic, indivisible, under God) get item 6's plain meanings on the day their phrase group is taught."
5. Note 5 (s06 round one names item 1). Verdict: right; item 1 is asked only from 60. docs/courses/social-studies-kindergarten/s06.md:54: "Round one, on 58 and 59, carries item 7's claim with its in-turn next step and revision".
6. Note 6 (s06 items 3 and 6 against s06-E8 and s06-E16). Verdict: right. s06.md:62: "mittens for freezing weather, a bowl of soup for a hungry pretend girl after a long walk, a decorative pinwheel and a costume crown"; "Mittens and soup meet the stated needs". s06.md:65: "Show a new card of a wooden spoon for sale at a pretend shop and a bicycle-repair card"; "Identifies the wooden spoon as a good ... "The spoon is a thing."
7. Note 8 (day 57 minutes). Verdict: right; 2/5/11/2 leaves no time for the E56 hand-back. s06.md:54: "Day 57 runs five to reopen (three for the day 56 exit hand-back, two to find the shelf on the saved map), five to model buying and selling, seven to set up the store, three for the exit."
8. Note 9 (day 61 spoken fresh tries). Verdict: right; 12 x 50 s fills the 10 minutes. s06.md:56: "a spoken fresh try is heard only in a group's spare minutes or a round-two turn with time left, and otherwise stays "not yet seen";"
## Items changed
none
## Not changed
- Note 1, items.csv s01-E1 "Heard in the child's own day group" (s01 hears item 1 in day 10's picture step): this run's rule keeps every items.csv row as it is. Listed for the item owner.
- Note 7, s06-E18: the key line in courses/social-studies-kindergarten/u06-3/key-day60-assessment.md ("Money saved or given also meets ...") differs from the items.csv answer ("Money also comes in other ways."). Rule 3 lets me edit a piece only to copy an item that changed, and this item did not change. Listed under the layers below. The item is unchanged.
## Later
- s01-E1's stem, if the item owner moves it to "Heard in the picture step opening day 10".
- s06-E18 and its key: settle on one wording.
- plan.py now has one new note (not a failure): the day 10 goal piece "the check's picture step first" is shown by end items only, with no exit. This is right for a check step.
## For the layers below
- u01-3.md (its day list if it copies days.csv) and d008, d009, d010: follow the new day 8 note and the new day 9 and 10 goals. The section already uses the day 10 picture step.
- u03-4.md:26 and courses/social-studies-kindergarten/u03-4/cards-exit-27-28-30.md:16: "circle the street, then the state" should become the token wording of s03-X27. Check that the day 29 pieces ask E2e's "Why does each map have a different middle?".
- u05-2 pieces and d045 to d047: plain meanings for Republic, indivisible and under God on their phrase-group days (u05 is held for the blind key read and was not touched).
- courses/social-studies-kindergarten/u06-3/key-day60-assessment.md:31: copy the s06-E18 items.csv answer word for word, or settle the wording with the item owner.
- d057: 5/5/7/3 as in u06-3.md. d060 and d061: re-align to round two, as in the u06-3 report.
## Checks
- unitplan.py check: 25 PASS, none failing.
- plan.py check: no new failing lines against the baseline. The new lines are notes only: prose word counts for s01, s03, s05 and s06, and the day 10 note above.
- sequence.py check: 0 failures.
- gate.py --course: 0 failing findings against the baseline, 9 new note lines, 0 new orphans, no "changed upstream" line.
## Files changed
- data/plans/social-studies-kindergarten/days.csv (days 8, 9, 10, 40)
- docs/courses/social-studies-kindergarten/s01.md
- docs/courses/social-studies-kindergarten/s03.md
- docs/courses/social-studies-kindergarten/s05.md
- docs/courses/social-studies-kindergarten/s06.md
<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-kindergarten:1": {"docs/courses/social-studies-kindergarten/s01.md": "a8b47b5f8202d95a"}, "unit:social-studies-kindergarten:3": {"docs/courses/social-studies-kindergarten/s03.md": "e3f4fe7ed460815c"}, "unit:social-studies-kindergarten:4": {"docs/courses/social-studies-kindergarten/s04.md": "e5b81432bb2324a4"}, "unit:social-studies-kindergarten:5": {"docs/courses/social-studies-kindergarten/s05.md": "f984fc74a1475573"}, "unit:social-studies-kindergarten:6": {"docs/courses/social-studies-kindergarten/s06.md": "3202b2f9bdf390e8"}, "ss:social-studies-kindergarten": {"docs/courses/social-studies-kindergarten/scope-and-sequence.md": "736a715ea93f4d5f", "data/plans/social-studies-kindergarten/days.csv": "874963bca8c6b908"}} -->
