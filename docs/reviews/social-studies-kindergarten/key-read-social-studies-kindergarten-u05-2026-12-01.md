# Key read: social studies kindergarten, unit 5 (2026-12-01)

A first full cold key read of unit 5 (days 41 to 51) of the Curio Class social studies kindergarten course, done by a new reader who had not seen this unit, following docs/pipeline/briefs/key-read.md Parts 1 and 2.

- Run: social-studies-kindergarten-u05-20261201-1
- Items: 45 (31 exit items, s05-X41a to s05-X51j; 14 end-of-unit assessment items, s05-E1 to s05-E13 with E5b)
- Solved cold: 45. Exposed: 0. Unsolved: 0.
- My answers matched the key on all 45 items. The faults below are in the key, the pages or the tooling, not mismatches in what the right answer is.

## Exposure

None. No page showed me a key answer before reveal.

Files I opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, and these pages through `keyread.py view --for` (each linked to the items that use it):
u05-1: cards-day41-holiday-board.md, d041.md, cards-day42-record-and-questions.md, readaloud-a-thank-you-wall.md, d042.md, pages-king-day43.md, d043.md, cards-day44-holidays-strip.md, readaloud-two-presidents.md, d044.md.
u05-2: cards-exit-45-47.md, d045.md, d046.md, d047.md, sheet-sort-bins.md (first viewed with `--for none`, then viewed again with its item ids), pages-assessment-symbols.md.
u05-3: cards-day51-fresh-tries.md, d051.md, readaloud-two-celebrations.md, cards-day49-pictures.md, cards-exit-48-49.md, sheet-same-and-different-chart.md, d048.md, d049.md, pages-day50-hearing.md, d050.md.
`view` showed only the student-page part of each d0NN.md file.

`view` refused u05-2/readaloud-symbols-we-ask-about.md ("not shown until reveal: the page may print an answer"), even though `pack` reported "0 pages held back". I wrote the answers to the symbol items (flag, eagle, anthem, Pledge) from sheet-sort-bins.md, pages-assessment-symbols.md and my own general knowledge of the 1777 and 1818 flag laws, the 1782 Great Seal, Francis Scott Key and the 1931 anthem law. Every one of those answers matched its key.

I used no helper folder under _scratch/l87/tmp/. I kept the script that filled answers.csv in my session scratchpad, outside the repository.

## Invented records

- s05-E3 and s05-E4 need the child's own symbol explanation and question. I made up a child who explained the eagle and asked "Who picked the eagle for the seal?". With that record, the key lets a teacher mark right and wrong clearly: E3's "a relevant question the book could answer" and E4's "names the question ... points to the words: leaders picked it for the seal" both fit it.
- No other item needed a class record.

## Faults

### Blocking

1. **s05-X46c: two printed forms, and the short one leaves out a step the key scores.** The day 46 teacher page (courses/social-studies-kindergarten/u05-2/d046.md line 37) and the item ask: "What is one question about this bird that our book page could answer? Point to the page." Two other places print a shorter form with no pointing: courses/social-studies-kindergarten/u05-2/cards-exit-45-47.md line 18 (Spoken 2, "What could we ask our book about this bird?") and d046.md line 56 (At home). The key's second step is "points to the page". A teacher reading the card asks for no pointing, so a child who gives a good question can be marked down. Fix: in cards-exit-45-47.md line 18, replace `**Spoken 2, same six:** "What could we ask our book about this bird?"` with `**Spoken 2, same six:** "What is one question about this bird that our book page could answer? Point to the page."`. In d046.md line 56, replace `**Say.** "What could we ask our book about this bird?" Expect: a question the page can answer.` with `**Say.** "What is one question about this bird that our book page could answer? Point to the page." Expect: a question the page can answer, and a point to the page.` Stage: page.

2. **s05-X47b: the key's steps score something the question does not ask, and they contradict the key's own answer.** The question is "How did our national anthem get its words?". The answer column says "Who wrote it and what he saw is enough", but the third step is "a law later chose it, not that people liked it". A teacher who follows the steps would mark down a child who answers exactly what was asked (Key saw the flag still flying and wrote words about it). Fix in data/plans/social-studies-kindergarten/items.csv line 143, steps column: change `a law later chose it, not that people liked it` to `if the child says how it became the anthem: a law chose it, not that people liked it (not needed for full credit)`. Stage: data.

3. **s05-E8: a step is scored that the question does not ask for.** The question is "What do the colors stand for?". The key's first step is "the law gave no reason". A child who answers from the teaching ("People say red means being brave", readaloud-symbols-we-ask-about.md line 16) gives the source of the meaning correctly but never mentions the law, because nobody asked about it. The key could mark that answer short. Fix the prompt in courses/social-studies-kindergarten/u05-2/pages-assessment-symbols.md line 14: replace `"What do the colors stand for?"` with `"What do the colors stand for, and how do we know?"`, and make the same change to the stem in data/plans/social-studies-kindergarten/items.csv line 167. Stage: section plan and page.

### Unit-level point (given as --open)

4. **A page that children hear was held back as a key page.** reveal.md lists courses/social-studies-kindergarten/u05-2/readaloud-symbols-we-ask-about.md as held back for s05-X51i. That file is the read-aloud the teacher reads to children on days 45 to 47. Line 30 ("The words mean one country, together, not split apart") is the teaching that X51i later asks children to say in their own words. That is meant to be taught, so it does not give the item away. The file also contains a `## Key (teacher)` section (lines 44 to 46) inside the children's book. Because `view` held the file back, none of the symbol items that rest on it (s05-X45b, X46b, X46c, X47b, X51c, X51e, X51f, X51g, X51h, X51i, E3, E4, E5b, E6, E7, E8, E9, E10) could be linked to it. A later change to the book will therefore not send those items back for another read. Suggested fix: move lines 44 to 46 into a teacher-only key file (for example courses/social-studies-kindergarten/u05-2/key-symbols.md), and stop the tool from treating taught content in a read-aloud as a printed answer. Then send the 18 items above to a new reader so they can be linked. Stage: page and tool.

### Small

5. **s05-X51i, X51g, X51h: the "fresh tries" reuse the day 47 puppet lines.** readaloud-symbols-we-ask-about.md line 42 already rehearses "I can say it fast, so I know what it means" (the X51i puppet line, word for word), "The song everybody cheered at the game is our anthem" (close to X51g) and "Only children who say the words may use the art table" (close to X51h). That goes against rule 4 (no reused case) and against the fresh-try sheet's own promise of "a changed picture or question". It is small because the meaning the child must give is still asked fresh. Fix in courses/social-studies-kindergarten/u05-3/cards-day51-fresh-tries.md: change `a puppet says it can say it fast so it knows what it means` to `a puppet says it has heard the words many times, so it must know what they mean`, and make the same change to the X51i stem in items.csv. Stage: page.
6. **s05-X43a: the right picture does not show an unfair rule or a change.** "Neighbors standing in a room around a paper rule on the wall and talking it over" is the only picture of people working together, so the key's answer can be defended. But nothing in it shows the rule is unfair or being changed, and a child could argue for the grown-up "putting up a new rule sign" as changing a rule. It is small because the key's reason ("working together", one person alone) is visible in the pictures. Fix in courses/social-studies-kindergarten/u05-1/cards-exit-41-44.md line 22: replace `neighbors standing in a room around a paper rule on the wall and talking it over` with `neighbors standing together around a paper rule that keeps some people out, talking it over to change it`, and make the same change to the stem. Stage: page.
7. **Old note in A Thank-You Wall.** courses/social-studies-kindergarten/u05-1/readaloud-a-thank-you-wall.md line 26 says the day 42 exit card is "a visiting veteran and a harvest table". The exit actually uses a visiting veteran and children in costumes (X42a), plus a record paper with a ribbon and a basket (X42c). Replace `(a visiting veteran and a harvest table)` with `(a visiting veteran, children in costumes, and a record paper with a ribbon and a basket)`. Stage: page.
8. **UK spelling.** courses/social-studies-kindergarten/u05-3/d051.md line 23 says "practise". Replace it with "practice" (AGENTS.md: US spelling). Stage: page.
9. **The day 51 student page does not fit.** d051.md line 77 says "Scored from the work you handed in. Write nothing here." Every day 51 item is spoken or marked with a token, so nothing is handed in. Suggested text: `Your teacher listens and marks. Draw here if you like.` Stage: page.
10. **The packet lists no printed page for most items.** Only s05-X42b and s05-X43b showed a "printed on" line, although the exit cards for days 41 to 49 print the other exit items too. This is a tool or data point, not a fault in any item.

## What I checked after reveal

- Each key against my answer, its steps, its samples and the wrong answers in reveal.md. All 45 answers matched. Apart from faults 2 and 3, the steps ask only for what the question asks, and the listed wrong answers cannot earn credit.
- Rule 4: I searched the ledger for "River Town", "Lake Town", "swing", "brass plate", "line leader" and "say it fast". Earlier courses have no social studies ledger entries. Inside this course, "line leader" was a unit 2 class job and "swing" is planned for a unit 6 exit case. Both are common classroom objects, not a reused case or story. The only real reuse I found is the one inside this unit (fault 5).
- Facts I judged from my own knowledge and did not check against source rows: the 1777 flag resolution gives no meanings for the colors; the 1818 law adds a star for each state; the eagle was put on the Great Seal in 1782 and the bald eagle is native only to North America; Key wrote the words in 1814 and a law made the song the anthem in 1931; the 1943 Supreme Court ruling that a school cannot make a child say the Pledge; the Emancipation Proclamation of January 1, 1863; Juneteenth, 1865, Texas; the 1621 harvest meal; the dates of the Monday holidays. All of them are correct as the pages state them. I did not open sources.csv or source-map.csv, and I opened no web page.
- Held pages: I checked that no day page before day 50 prints the day 50 hearing cards or the Great Seal Hand Press photograph. I checked this only through the page notes and the view output, not with a full search.

## What I did not check, and rules

- I did not read any key-cards or key-exits file, the plans, wrongs.csv, or any earlier report. I opened d046.md, d051.md, readaloud-symbols-we-ask-about.md and items rows 141, 143 and 167 after reveal, only to settle faults 1 to 4.
- I did not check pictures: the unit has no image files in the packet.
- I broke no rule that I know of. I ran no git and no `record`, `settle` or `accept`. I edited nothing in courses/, data/ or scripts/.
