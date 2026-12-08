# Key read: social-studies-kindergarten unit 1, items s01-E2, s01-E3, s01-E5, s01-E8 (Claude, round 4, 2026-12-08)

Run: social-studies-kindergarten-u01-20261208-4. Items: 4. Solved cold: 4 (s01-E2 and s01-E5 from made-up sample records, s01-E3 and s01-E8 as open spoken tasks with a strong-student answer). Unsolved: 0. Exposed: none.

I did not write, read, review or fix any part of this unit before this run.

## Exposure

None. Before reveal I opened only: the job file /tmp/ss-sec/key4-social-studies-kindergarten-u1.md, packet.md and answers.csv of the run, and these pages through `keyread.py view`: u01-3/d009.md (for all four items), u01-3/cards-day9-check.md (for s01-E3, s01-E8), and with `--for none`: u01-2/d005.md, u01-3/d006.md, d007.md, d008.md, d010.md, u01-1/d001.md, u01-1/readiness.md, u01-1/cards-room.md, u01-1/cards-exits-1-2.md, u01-2/cards-claim-frame.md, cards-rule-makers.md, cards-rules-day3.md, cards-exits-3-5.md, u01-3/cards-talk-rules.md, cards-teaching-card.md, cards-reply-cards.md, cards-two-views.md, cards-exits-6-10.md, cards-day10-fresh-tries.md. `view` showed only the student page of each day, never the teacher text. I also wrote one helper script in _scratch/l87/tmp/social-studies-kindergarten-read-u1-4/ (the -1 to -3 folders already existed). No picture files were linked; the cards are text descriptions.

After reveal I read AGENTS.md, grepped data/plans/social-studies-kindergarten/items.csv for s01-E2, s01-E3, s01-E3b and s01-E8, and grepped the day 8 and day 9 pages for the record and step lines.

## Class data

For s01-E2 and s01-E5 I wrote records for three made-up children (A, B, C), labeled "Sample for checking keys only. Not class results." The record sheet form was not viewable (it is not a listed page), so I built the form from the stems. My sample marks agreed with the keys in every case (latest action counts, one reminder is yes, repeated prompts or unfinished is no, unobserved is blank; a reply with no reason is short of full credit on s01-E5).

## Mismatches and faults

### 1. s01-E8 key does not fit the exchange the day 9 page runs. Blocking.
d009 runs s01-E8 in the pair step, after the playground-ball question ("Where should our playground balls live?"), so the claim being questioned is net bag or bin. The key's answer and sample ("Why do you think that rule helps? Because people can get in.") and wrong answer F ("What color is the trolley?") belong to the School Doorway picture step instead. A teacher scoring the ball exchange has a key about a different case. Cold, I could not see the teacher text, so I also placed the exchange on the doorway and garden cards: the key and the stem together led me there, which is the same confusion a teacher would meet.
Change: key s01-E8 to the ball exchange (sample "Why do you think the bin is better? Because we can all reach it."; wrong F "What color is the bag?" with no question about the claim), or move the why-question on the page to follow the picture-step claim. Stage: data (items.csv key) or page (d009), whichever the section plan intends.

### 2. s01-E2 step 2 rests on an exchange that is about a ball, and it scores s01-E8's evidence again. Blocking.
s01-E2's second step scores asking and answering why a rule is needed "in the s01-E8 exchange", and its key says to leave it blank if the exchange was not about a rule. On day 9 the s01-E8 exchange is about where balls live, so for most children step 2 can never be filled: the step has no task that produces its evidence. Where it does fill, the same exchange is also scored in s01-E8 (question aims at the claim, answer explains), so one weak exchange costs the child in two items. The key's "with help" is also not in the stem (small on its own).
Change: base s01-E2 step 2 on the day 8 pair exchange ("Which rule matters most for our class? ... Why do you think that?"), which is about a charter rule, recorded on day 8; or drop step 2 and let s01-E8 alone score asking and answering. Stage: section plan (which exchange carries which item), then data.

### 3. s01-E3 and s01-E3b can both be earned by one sentence. Blocking.
s01-E3's key says a reason "said as what goes wrong without the rule also counts when it names who or what the rule protects". s01-E3b, asked in the same breath, scores "what could happen without each rule" (key: "The plants could get crushed."). A child who says only "The plants could get crushed; the kids couldn't get in" earns both items, under the same standard (D2.Civ.3.K-2, parts "need, purposes"), from one answer. My own cold answer was of this kind.
Change: in s01-E3's key, drop the sentence that lets a what-goes-wrong reason count, and require a purpose ("so everyone can get in", "so the plants can grow"); or merge s01-E3 and s01-E3b into one item with two steps. Stage: data (items.csv key), possibly section plan.

### 4. The day 9 picture step cannot run in its minutes. Blocking (unit level, put in --open).
d009 gives "about fifty seconds a child" for nine spoken questions carrying five items (s01-E3, s01-E3b, s01-E4, s01-E1, s01-E7), including two read notices and a full "I think ..., because ..." claim. That is not doable for a kindergartner in fifty seconds, so evidence for s01-E3 will often be cut short. The pair step has the same squeeze (s01-E6, s01-E5, s01-E8 in about a minute a pair). "Point to the school rule" is also unclear (the doorway card or the charter?).
Change: split the picture step over two sittings, or move s01-E1 and s01-E7 to another step, and give each child at least two minutes. Stage: page (d009), section plan timing.

### 5. s01-E5 asks for a tell-back that no step scores. Small.
The stem asks "Tell it back, then say if you agree and why"; the key's step is "a reply that matches the idea heard, with agree or disagree and a reason". The sample includes a tell-back, so scoring is not affected, but the step could name the tell-back. "In the circles of days seven to nine" is also loose wording (circle time). Change: step 2 to "tells back the idea heard, then agrees or disagrees with a reason". Stage: data.

### 6. s01-E2 has a "with help" in the key that the stem lacks. Small.
Change: add "with help" to the stem's last sentence, or drop it from the key. Stage: data.

### Tool note (not a course fault)
The packet listed no page for any of these items ("Pages the items print on" was empty) because d009 marks them as "(s01-E3)" rather than [[s01-E3]], and `view` showed only student pages. A cold reader therefore never sees the teacher steps that set the case each item is asked on, which is how fault 1 stayed hidden from me before reveal.

## My own errors

My s01-E8 answer used the doorway and garden cards, not the playground-ball exchange the page actually runs (see fault 1 and the tool note). My s01-E3 answer would have taken credit through a what-goes-wrong reason, which the key allows but which I flag in fault 3.

## Not checked

The record sheet itself (not viewable to me), s01-E3b, s01-E4, s01-E1, s01-E6 and s01-E7 as items (outside this run), the ledger and sources (not a full read), and wrongs.csv beyond what reveal showed. I broke no rule that I know of.
