STATUS: PASS
Line: section social-studies-grade-3 4.4 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u04-4.md in full and its 10 pieces (opener, contribution cards, contribution table, governments card and table, authority strip, Bridge Day cards, event cards, exit cards and key), against s04.md, days.csv and the items.csv rows for days 83 to 85, Q5 and Q7. The plan, the cards and the keys agree with the data. The Eastern Band notice (Principal Chief Michell Hicks, Raleigh, 16 April 2025), the Dana biography and the Cherokee event cards rest on named pages. Removal is said plainly. Sovereignty is taught without imposing a pattern. Days 83 to 85 each total 40 minutes. No FIRM was found. The known built-key wrong on s04-E84b does not fit its question but changes no score.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u04-4/key-exits-83-85.md:34 | SOFT | built-key wrong row | s04-E84b's wrong "Yes, a law changed" (x) does not answer the how question. | wrongs.csv: replace it with "The tribe is part of the state government." (F). |
| courses/social-studies-grade-3/u04-4/key-exits-83-85.md:25 | SOFT | wrong-letter fit | E83b's wrong "A book" is filed under G, whose text (contributions shared by all nations) does not describe it. The same holds for Q5b and F89j. | wrongs.csv: file these under x. |
| docs/courses/social-studies-grade-3/u04-4.md:31 | SOFT | layer above | The unit plan says each exit is one question; E84 and E83 each print two asks (items.csv). | None in the section. |
| docs/courses/social-studies-grade-3/u04-4.md:114 | SOFT | source to check | The Eastern Band Government page content is not named in unit plan field 10; the plan already marks it source to check. | Check the card against the page before printing. |

Counts: 0 FIRM, 4 SOFT.

Items whose printed task or key changed: none.
For the layer above: in wrongs.csv, give s04-E84b the wrong "The tribe is part of the state government." under F, replacing "Yes, a law changed". File the "A book" wrongs on s04-E83b, Q5b and F89j under x.
For the layers below: none.

Checked:
- Codes, exits E83 to E85 and practice items against items.csv.
- The keys are fair.
- Contributions are named as each nation's own, in the present tense.
- The biography says only what its page says.
- No child is asked about home.
- The scripts.

Not checked: day files.

The read found 0 FIRM. Fixed and re-checked: none.

Checks: unitplan.py PASS. plan.py shows baseline shape-note lines only. printday and keypages show no FAIL. gate.py shows 0 new failing lines. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none
Delta read of section 4.4 after the layer-above pass. wrongs.csv now gives s04-E84b the wrong "The tribe is part of the state government." under F and files the "A book" wrongs on E83b and Q5b under x, as the full read asked; the rebuilt key-exits-83-85.md is right: the new E84b wrong answers its "how do they work with each other" question and fits F. Q5 (owned here) is unchanged in content. The section plan still filed E83's "a book" wrong under G against its own key, and called A a Narragansett record when the unit plan now makes A a made-up map: 1 FIRM (plan against its key and the layer above), fixed. No piece changed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u04-4.md:30, 114 | FIRM | E83 listed "a book as the source (G)" while the key files it under x; field 11 called A and B "the Narragansett records", but A is now the made-up two-town map. | Done: "a book as the source, with no source named from the card (x)"; field 11 now names the treaty record D, the made-up map A and the Narragansett record B. |
| docs/courses/social-studies-grade-3/u04-4.md:31 | SOFT | Carried from the full read: E83 and E84 each print two asks where the unit plan says one question per exit. | None in the section. |

Fixed and re-checked:
1. u04-4.md line 30 re-read against key-exits-83-85.md E83b: agrees. Line 114 re-read against s04 field 5 A and B: agrees.
unitplan.py check: PASS (every file). printday.py check: 8 FAIL, all s05-S1 to S8 (day 120, unit 5), none in unit 4.

<!-- read-hashes {"section:social-studies-grade-3:4.4": {"courses/social-studies-grade-3/u04-4/blank-day83-contribution-table.md": "1e6eb133744c695f", "courses/social-studies-grade-3/u04-4/blank-day84-authority-strip.md": "de45d4a8e870974f", "courses/social-studies-grade-3/u04-4/blank-day84-governments-table.md": "293731f6520e1613", "courses/social-studies-grade-3/u04-4/cards-day83-contribution.md": "05205060773d464e", "courses/social-studies-grade-3/u04-4/cards-day84-governments.md": "f226141926bf333a", "courses/social-studies-grade-3/u04-4/cards-day85-bridge-day.md": "b93aa69f1fb79dce", "courses/social-studies-grade-3/u04-4/cards-day85-events.md": "8ba485e8270b18a4", "courses/social-studies-grade-3/u04-4/cards-exits-83-85.md": "baaeb8037119388b", "courses/social-studies-grade-3/u04-4/key-exits-83-85.md": "39c3a6b5b051a156", "courses/social-studies-grade-3/u04-4/opener.md": "60105f558efb67de", "docs/courses/social-studies-grade-3/u04-4.md": "95f7a03f41f70ca3"}} -->
