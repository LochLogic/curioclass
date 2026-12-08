# Key read: social-studies-grade-1 unit 8, named items (Claude, read 4, 2026-12-08)

- Run: social-studies-grade-1-u08-20261208-4
- Items: 6 (s08-X88, s08-X88b, s08-X89, s08-X90, s08-E4, s08-E6). Solved cold: 6. Unsolved: 0.
- Directions: none. Open points given: none.
- Kind of read: named items (recheck), so the full-read checks of step 6 were not done.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: the job file and brief (/tmp/ss-sec/g1-key4-u8.md), packet.md, answers.csv, and
these pages through `keyread.py view`:

- u08-3/cards-exits-88-90.md (for X88, X88b, X89, X90)
- u08-3/d088.md and u08-3/cards-saving-reasons-day-88.md (for X88, X88b)
- u08-3/cards-corner-bank-day-89.md and u08-3/extract-savings-page-day-89.md (for X89, E6)
- u08-3/d089.md and u08-3/sheet-my-bank-page-day-89.md (for X89 only; see "My own errors")
- u08-3/d090.md and u08-3/sheet-three-jars-day-90.md (for X90)
- u08-4/packet-day-92.md (for E4, E6)
- u08-2/cards-bookshops-day-87.md (for E4)

After reveal: reveal.md and AGENTS.md.

## Results

All six answers match their keys in substance. No item had a key error on its main answer.

## Faults

### Blocking

1. **s08-E6, ask "Is interest wages?"** The ask is a yes or no question, but the key's step needs a reason ("says no:
   interest is paid for keeping savings, and wages are pay for work"). A child who says only "No" answers what was
   asked and could lose credit; a guess also earns the "no" half of the time. Suggested change: make the ask "Is
   interest wages? Why or why not?", or score a bare "no" as meeting the step. Stage: data (items.csv stem and steps).

2. **s08-E6, ask "What does the bank do for savers and for borrowers?"** The key needs the child to say "borrowers
   repay". The question asks what the bank does for borrowers, and the natural answer is "it lends them money". A
   child who says "the bank lends money to borrowers" may not get credit. Suggested change: the step reads "for
   borrowers, says the bank lends them money, or that a loan is repaid". Stage: data (items.csv steps).

3. **s08-E6, mark choices.** The three pictures (savings on a record page, gifts handed out, money given to anyone)
   are the same three choices as the day 89 exit (s08-X89: record page, gifts without end, tokens to anyone with no
   record). The day 92 packet is meant to be never rehearsed, so this end item repeats an exit item children marked
   three days before. The mark's own words also match the answer by wording ("what the bank records ... savings on a
   page"). Suggested change: give the end item new wrong choices built from the taught misconceptions, for example
   "the bank keeps the saver's tokens as its own" and "the saver's amount is gone once the bank lends", and ask
   "circle what the bank does with a saver's money", so the word "records" does not point to the answer. Stage: section
   plan and page (packet-day-92.md Part 6, items.csv stem).

4. **s08-X90, no read-aloud words on the exit card.** The day 90 exit card in cards-exits-88-90.md lists only
   "Pictures" (Pat, three jars, 5, 3 and 2 tokens, a watering can, a 6-token snack). Unlike day 89, it has no
   "Read aloud" line, and the card set has no general instruction to read the exits aloud. A grade 1 child cannot tell
   from pictures alone that the save jar is for the watering can or that the snack costs more than the spend jar holds,
   and both facts carry the mark and both asks. Suggested change: add "**Read aloud:** 'Pat has 10 tokens: 5 in spend,
   3 in save and 2 in share. Pat is saving for a watering can. A snack costs 6 tokens today. The spend jar holds 5.'"
   Stage: page (cards-exits-88-90.md).

5. **s08-X88b ask 2 with s08-X88.** The spoken ask is heard first, before the mark. Ask 2, "Which of the three cannot
   wait?", has the same answer as the mark (the gate), and ask 1's keyed answer ("the ticket was planned and the gate
   was not") is the mark's reason too. For the rotating six, one idea is scored twice, and the child's own spoken
   answer just before decides the mark. I am not sure the overlap would change a score, so by the brief it is called
   blocking. Suggested change: replace ask 2 with one that compares two reasons without naming the unplanned one, for
   example "The ticket is for next month. How can someone get ready to pay for it?", or put the spoken ask after the
   mark and score only ask 1's comparison. Stage: section plan and data (items.csv, cards-exits-88-90.md).

### Small

- **s08-X89** tests ownership and the record, but not the day goal's "pays a little for keeping it" (interest). It
  is tested at E6, so this is a gap in the exit only. Suggested change: none needed now, or offer "What extra does
  the bank pay Kemal?" as a third ask later. Stage: section plan.
- **s08-X90** does not ask the child to split an amount, which is half of the day 90 goal ("split a made-up amount").
  The split is done on the three-jars sheet. Stage: section plan.
- **s08-X88** card gives no exact read-aloud words ("Read aloud each" only), unlike day 89. Suggested change: print
  the three sentences as in the packet stem. Stage: page.
- **s08-E4** mark: "a buyer who might pick it" lets any join pass (the key's step is "joins each shop card to a
  buyer"), so the mark carries little and the spoken ask does the scoring. This is consistent with day 87 and Pip
  ("both are fine"), so not blocking. Stage: data.

## My own errors, what I did not check, rules I broke

- I used the Write tool once to fill answers.csv, not the Edit tool the job file named. Every row came from solving.
- The E4 key scores from the revised My Two Shops Page (day 87), and the E6 key from the revised My Bank Page (day 89).
  I did not view sheet-my-two-shops-page-day-87.md at all, and I linked sheet-my-bank-page-day-89.md only to s08-X89,
  not to s08-E6. So a later change to either sheet would not send E4 or E6 back. The lead should relink them on the
  next read of these items.
- I did not see the record sheet that chooses each spoken ask; none was listed for viewing.
- Named-items read: I did not check UNIT-PLAN.md rule 4 reuse with the ledger, source rows, or held-passage order.
  I opened the CFPB extract page as printed; I did not open the source itself.
