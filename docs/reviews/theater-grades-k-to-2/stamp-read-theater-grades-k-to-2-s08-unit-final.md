STATUS: FAIL
Line: unit theater-grades-k-to-2 08 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/theater-grades-k-to-2/stamp-read-s08-unit-read-gemini.md) found 4 FIRM. The fixes were made in the unit plan in the same change and are re-checked in theater-grades-k-to-2-s08-unit-final-recheck.md. The full read follows.


I read docs/courses/theater-grades-k-to-2/s08.md in full, and its plan_facts.py view, against the layers above: the frame's unit 8 row, Seams (th-k-story to th-g1-story) and Models carried (story-map), scope and sequence unit 8, days.csv days 119 to 128, and th-g1-story with th-k-story. The Day list, ids, parts, days and kinds, the evidence line, both showings (class on day 125, families on day 128 with the family's yes), the community-story controls and the mimed net all match. As found, the plan had four FIRM faults. Three wrong answers sat under error letters that do not describe them. The rights line for the fable performed for families pointed to the Project Gutenberg home page marked "browser check". Field 4 gave the wrong last-use day. The family showing day 128 had no minutes. All four are fixed, and the plan now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s08.md:52, 53, 60, 96 | FIRM | error letters | "drops out of group sequence" was filed under A (skipping a freeze). "mismatched cause" was under B (no cause). "confuses characters" was under C (only action or only words). No letter's text describes those wrong answers | Added E (stepping out of the group's freeze order), F (a cause the story does not give) and G (one character's action or words given to another), and pointed the items to them |
| s08.md:18, 113, 115 | FIRM | rights | The family-showing text's rights line was "Project Gutenberg" with https://www.gutenberg.org/ and "exact URL needs browser check" | Now Project Gutenberg ebook 21 (Townsend's translation, public domain in the USA), https://www.gutenberg.org/ebooks/21, checked December 2026. The to-do is removed |
| s08.md:37 | FIRM | fact vs data | Said th-k-story was last used on day 62. days.csv days 63 and 64 use it, and the rendered table says day 64 | Now says day 64 |
| s08.md:101 | FIRM | minutes | Day 128, a concert-type family showing, had no minute plan inside the 40, though 30 children perform and each says a portfolio reflection | Added 5 + 3 + 24 + 4 + 4 = 40 (families seated, warm-up, six groups of about 4 minutes, reflections said to a partner or family member at the same time, close) |
| s08.md:28 | SOFT | builds on | Leads with units 5 to 7 as "strong". The assumed row th-k-story (frame Seams) has no strong or weak mark | Lead with th-k-story (unit 4), marked strong |
| s08.md:53 | SOFT | scored work | The scored story map is made on day 124, after the critique, so it gets no critique or revision of its own. The frame and days.csv set this | See For the layer above |
| s08.md:63-67 | SOFT | guide | Look-fors 2 to 4 are kept-card and table items, but the day 125 self-check covers all four | Self-check on look-for 1 only |
| s08.md:21, 98 | SOFT | style | Slash chains and "+" shorthand | Write them out |

Counts: 4 FIRM, 4 SOFT.

For the layer above: the frame's unit 8 evidence line has the story map made on "the last rehearsal day" (124), after the day 123 critique. To meet the critique-then-revise rule, the map could be begun on day 122 and talked over in the day 123 critique, or days.csv day 124 could say the map is checked and fixed with the teacher before it is kept.
For the layers below: the section plan should give the day 128 timings and the family seating space (clear floor kept for the groups).
For the brief: a family showing day needs its minute sum like any check day. Every wrong answer in an item needs a letter whose own text names it. "or" in a wrong-answer cell usually means a second letter.

Checked:
- The Day list against days.csv, word for word. Ids, parts and days per id. The retrieval day (120) and its prompt. Seams, the story-map model, the RL.1.3 lean, and the showing audience and days.
- Minutes on day 125 (39), day 126 (31) and day 127 (40). The community-story rules (school-made stories by default, no family story asked). The family note (English and Spanish, family yes asked).
- On the web: Project Gutenberg ebook 21, Three Hundred Aesop's Fables, translated by George Fyler Townsend (1814 to 1900), public domain in the USA.
- Not opened: the ebook text itself, because the host is blocked from this shell. Whether "The Lion and the Mouse" is in ebook 21 and the 1867 date come from the frame and from memory.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Error register and items (lines 52, 53, 60, 96): new letters E, F and G added, and the items repointed.
2. Rights (lines 18, 113, 115): now names Gutenberg ebook 21 with its URL; the browser-check to-do removed.
3. Field 4 (line 37): last use is now day 64.
4. Field 7 (line 101): day 128's minutes added.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.
<!-- read-hashes {"unit:theater-grades-k-to-2:8": {"docs/courses/theater-grades-k-to-2/s08.md": "fea74d022000dbe6"}} -->
