# Key read: social-studies-grade-1, unit 8 (Claude, 2026-12-08)

Run: social-studies-grade-1-u08-20261208-1. Full read (ids = all, no directions file, no open points given).
Items: 41. Solved cold: 41. Exposed: 0. Unsolved: 0.

I had not written, read, reviewed or fixed any part of this unit before this run.

## Exposure

None. Before reveal I opened only: the job file (/tmp/ss-sec/g1-key-u8.md), packet.md, answers.csv, and these
pages through `keyread.py view`:

- u08-1/cards-exits-81-84.md (--for X81, X81b, X82, X83, X84)
- u08-2/cards-exits-85-87.md (--for X85, X85b, X86, X87)
- u08-3/cards-exits-88-90.md (--for X88, X88b, X89, X90)
- u08-4/cards-exit-day-91.md (--for X91)
- u08-4/cards-fresh-tries-day-93.md (--for all eleven X93 items)
- u08-4/packet-day-92.md (--for all sixteen E items)
- u08-1/cards-pilar-noor-hal-day-81.md (--for none; teaching words for wages, salary, employed, income)
- u08-2/cards-ama-and-lena-day-85.md (--for X85b; the meaning of "cost")
- u08-3/cards-corner-bank-day-89.md (--for X89, X93f, E6)

No page printed an answer. The packet named no pictures (all pages are text cards), so there was nothing to view as PNG.

## Result of the compare

Every one of my 41 answers matches its key on the marked part. My spoken answers match each key's steps. One own
weakness: on E8 my "save all" alternative gave a reason (Robin cannot pay for both) that does not really support
saving all; the key's alternative (keep enough for the 9-dollar repair) is better. That is my error, not the key's.

## Faults

### Blocking

1. **s08-X89 (page).** The day 89 exit card (u08-3/cards-exits-88-90.md) prints no read-aloud words, only picture
   descriptions, while d089 says "Read the card aloud" and the item stem says "read aloud". Card three ("a bank giving
   tokens to anyone and keeping no record") and card two cannot be told apart reliably from a line drawing by a
   grade 1 child, and each teacher would improvise different words. This can confuse a child and change what the
   day 93 groups are built from. Change: add a **Read aloud:** line to the day 89 card with the stem's three
   sentences ("Card one: a bank keeps a record page that says how many tokens Kemal put in. Card two: a bank hands
   out gifts without end. Card three: a bank gives tokens to anyone who asks and keeps no record."). Stage: page.

2. **Unit-level: what scores items 1 to 6 (unit plan / page).** record.md says both "Items 1 to 6 are scored from
   the revised records of days 84, 86, 88, 90 and 91" and "Work of days 81 to 91 is practice, not scored". d092
   agrees with the first: only up to ten children answer the E1a to E6 packet items, and everyone else is scored from
   revised My Earning / Flyer / Choice Mat / Two Shops / Saving / Bank pages. The keys for s08-E1a to s08-E6 describe
   only the packet answers; nothing in reveal says how a revised record earns 2, 1 or 0 for those items. So for most
   children the scored evidence and its key were outside this read, and the record sheet contradicts itself. Change:
   in record.md, say that the day 81 to 91 exits are practice while the revised records are scored evidence; and give
   each of items 1 to 6 a key line for the revised record (what on My Earning Page etc. counts as shown). Then send
   those items and sheets to a new reader. Passed as `--open`.

### Small

3. **Steps without "or" on one-ask items:** s08-X88b, s08-X90, s08-X91, s08-E1a, s08-E3b2, s08-E5a list the steps
   of both alternative asks as if both were needed, while other items (X81b, X82, X84, X87, X89, E6) mark the
   alternatives with "or". record.md's rule "leave a cell blank when a part was not heard" keeps this from changing an
   End score, so I call it small. Change: join each alternative step with "or", as in X81b. Stage: data.
4. **s08-X88b** steps score "both need saved money", which neither ask requests ("How are the two different?" /
   "Which cannot wait?"); and the "Which cannot wait?" ask has no step (the gate). Change: steps "says the ticket was
   planned and the gate was not | or says the gate cannot wait". Stage: data.
5. **s08-X93g** steps score "what waits", but the spoken ask is only "What is the save jar for?". Day 93 is
   practice. Change: drop "and what waits" from the step, or add "and what waits?" to the card. Stage: data.
6. **s08-X87** stem says Stall A "plants a tree for every basket sold"; the printed card says only "We plant trees."
   Change: make the stem match the card (or the card the stem). Stage: data/page.
7. **s08-X81b** key answer talks about Bram, who is not in that item's stem. Change: drop the Bram sentence. Stage: data.
8. **s08-E5b** wrong sample "The planned trip." names an option that is not in the packet (blanket, garden gift,
   window). Change: "The picnic blanket." Stage: data.
9. **s08-E4** spoken ask "Why might the seed buyer pick either shop?" is unclear when there are two buyers. Change:
   "Why might each buyer pick a different shop?" Stage: data/page.
10. **Exit cards 88 and 90** also lack a printed read-aloud line (the pictures are simpler, so small). Change: add
    read-aloud lines as on cards 81 to 87.
11. **Day 89 teaching card**: "Interest is not pay for work. Pay for work is wages." Salary is also pay for work.
    Change: "Pay for work is wages or a salary." Stage: page.
12. **Tool note:** packet.md listed no pages under "Pages the items print on" though d081 to d093 carry the item
    marks (seen after reveal in d088 to d090 and d092). Worth a look in keyread.py by the lead.

## Step 6 checks

- **Reuse (ledger):** searched Suri, Kemal, Robin, Dara, Uma, plum, kite, Orla, Wen, hose, wagon. "Suri" was a name
  in u04-1 (garden captain election), a different case; "kite" appears in kindergarten u06-2 as a want, a different
  case. No reused case, story, picture or numbers found. Name-only reuse of Suri is noted, not a fault.
- **Sources:** I did not open source rows (81A, 81B, 89A to 89C or the savings extract). The facts on wages, salary,
  interest, loans and goods/services I only judged; they read correct for grade 1 except fault 11.
- **Held packet:** grep across u08 day pages found Robin/Dara/seed shops only in d092 and the packet. Nothing
  prints the packet before its check.

## Not checked

Revised record sheets (My Earning Page, My Flyer Page, My Choice Mat, My Two Shops Page, My Saving Page, My Bank
Page) and their scoring; source rows; day pages other than the parts of d088 to d090 and d092 named above; the repair
cards. No rule broken that I know of. I read AGENTS.md after reveal (first part).
