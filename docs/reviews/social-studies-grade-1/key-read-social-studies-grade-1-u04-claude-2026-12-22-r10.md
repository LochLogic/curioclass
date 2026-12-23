STATUS: FAIL

# Key read, social studies grade 1 unit 4 (s04-X35c, s04-E8)

Reader: Claude, blind key reader, 2026-12-22. Run: social-studies-grade-1-u04-20261222-1. Answers were written and locked before the reveal. Before it I opened no key, record, teacher page, plan, item file, review, directions file or git history. Items exposed: none. Items unsolved: none.

- **s04-X35c. BAD: a right answer would be marked wrong.** The stem is "Draw why voters pick only one of these helpers", after a signal on the mayor and the librarian. Before the reveal I gave two full answers: voters choose the mayor because the mayor leads or decides for the whole town, or the contrast that the librarian is hired. The key takes only the second. Its one step is "shows or dictates that the library job is filled by hiring". A child who draws people voting for the mayor who leads the whole town gives a true reason, taught on day 35 and part of MA.1.T1.7 (duties), and gets no credit. The card also never says that the librarian is hired.

  Exact fix, in data/plans/social-studies-grade-1/items.csv (through rows.py), stem unchanged:
  - answer: "The librarian is hired, and the mayor is elected to lead the whole town. Accept either reason, as a picture or a dictated explanation: a hiring picture for the librarian, or voters choosing the mayor because the mayor leads the town."
  - steps: "shows or dictates that the library job is filled by hiring, or that voters choose the mayor to lead the whole town | a picture of a mayor or a library with no voting, leading or hiring is not enough"
  - samples, first one: "The librarian is hired. The mayor is voted for, to lead the town."
  - In courses/social-studies-grade-1/u04-2/opener.md, Day 35 line, change "Look for a hiring scene for the librarian." to "Look for a hiring scene for the librarian, or voters choosing the mayor to lead the town."

  The other choice is to keep the key and ask for the contrast in the stem: "Draw how the librarian gets the job." That asks for less than the present stem, so I prefer the first.
- **s04-E8.** Mine: President to Leads the country, Governor to Leads the state, Drives the bus left alone. The key agrees. Holds.

Bad: s04-X35c.
