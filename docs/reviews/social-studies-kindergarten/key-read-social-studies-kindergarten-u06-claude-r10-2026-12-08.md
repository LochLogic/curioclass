# Key read: social-studies-kindergarten unit 6, item s06-E20b (Claude, r10, 2026-12-08)

- Run: social-studies-kindergarten-u06-20261208-11 (a new run; the earlier attempt stopped before reveal and exposed nothing)
- Items: 1 (s06-E20b). Solved cold: 1. Unsolved: none. Exposed: none.
- Directions file: none. Open points from the lead: none.

## Exposure

None. Before reveal I opened only: my job file, packet.md, answers.csv, and these pages through `keyread.py view`
(all with `--for s06-E20b` unless noted): u06-3/d060.md, u06-3/photo-bakers-fsa-8b23599.jpg (`--for none`; this item
does not use it), u06-3/pages-day59-source-cards.md, u06-1/readaloud-work-around-us.md,
u06-1/pages-jobs-book-davi-mina.md, u06-3/sheet-station-sheets-and-store-record.md, u06-3/d059.md, u06-3/d057.md,
u06-3/d058.md. The repository's CLAUDE.md text was in my starting context; I read AGENTS.md only after reveal.

After reveal I opened reveal.md, AGENTS.md, and u06-2/readaloud-jobs-book-stall-and-ride.md (to settle the Mina sample).

## Result

My answer matches the key. The key wants one true detail on the named card that shows a reason people work
(helping, caring, earning), judged apart from the claim in s06-E19. My full-credit rule was the same (one specific
thing the named card really shows), with sample details for each source card, and Pip's circular "because they work"
as not yet seen, which matches wrong answer H ("Because people just do.").

Difference that is my error: my Jobs Book examples came only from the day 53 page (Davi drives, Mina grows beans).
I did not view the day 56 Jobs Book page before reveal, so I did not list the key's sample, "Mina selling beans to
earn money". That page (readaloud-jobs-book-stall-and-ride.md) does show Mina selling beans at her stall and earning
tokens, and the day 59 source card shows "Mina at her stall", so the key's sample is a true detail. Not a key fault.

## Faults

1. **Blocking: scored again through s06-E20.** The item is asked about "the card named" in s06-E20. The key protects
   it from s06-E19 ("a claim marked not yet in s06-E19 does not lower it") but says nothing about s06-E20. A child who
   names no card in s06-E20 has nothing to describe here, so one miss can cost two marks. Suggested change (data:
   the item's steps and answer, and the day 60 page prompt): add "If the child named no card in s06-E20, the teacher
   points to the source cards and says: Pick one. What does that card show? Judged apart from s06-E19 and s06-E20."
   Stage: data (key and steps) and page.
2. **Small: "card" means two things.** The day 60 page says "the source cards (Work Around Us, Jobs Book, Our Store
   Record)", as if they are three cards, while the day 59 source card is one card with three small pictures, one from
   each source. A teacher can still run the item, and a child who points to a picture is fine, so it should not change
   a score. Suggested change (page, pages-day60-assessment.md s06-E19): "The child's day 59 source card (three
   pictures: Work Around Us, Jobs Book, Our Store Record) and the wonder wall are before the child." Stage: page.

## What I did not check

- The wonder wall named on the day 60 page: no page for it was listed, so I did not see it.
- Whether code MA.K.T4.1 is the right standard for this item: I did not open the standards source.
- Step 6 checks (reuse ledger, sources, held passages) apply to full reads only; this was a named-item read.

## Rules and deviations

- On the lead's instruction I filled answers.csv with the Edit tool rather than Python's csv module, and wrote no
  helper scripts or helper files. I ran one inline Python command to confirm the save parsed (1 row) before reveal.
- No git, no edits to courses/, data/ or scripts/, no gate run. No command was refused.
