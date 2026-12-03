STATUS: PASS
Line: frame theater-grades-6-to-8 (trusted final read, align up)

Read docs/courses/theater-grades-6-to-8/frame.md in full against its frames.csv row, the 24 th grade 6 to 8 progression rows, the arts lens, STANDARD.md and the named APPROACH sections, with seams checked against the theater 3 to 5 and 9 to 12 frames. No FIRM fault was found: every id sits once in its own year, all totals and minutes check out, and the facts checked hold. Four SOFT points remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/theater-grades-6-to-8/frame.md:324 | SOFT | evidence fit | TH:Cr3.1.6b ("Spot effective body and voice traits", words file line 806) is assessed only by a look-for on the student's own showing. That marks how the student performs, not whether they can spot traits. It also departs from the th-g6-actor row's written item. | Keep the showing look-for and add one line to the showing day's 3-minute self-check: "one body trait and one voice trait that worked in a partner group's scene, each with what it showed". Score that line as the Cr3.1.6b item, so written day 17 stays at three items. |
| docs/courses/theater-grades-6-to-8/frame.md:324, 328, 330 | SOFT | words | The six words in units 1, 5 and 9 all come from the actor row. None of them come from the notice row (react, taste, preference, belief, compare, judge, criteria), but the Re7 and Re8 written items in those units ask for exactly those words (lens: "words that were never taught"). | In each unit, swap two actor words for two notice-row words. Unit 1: "given circumstances, trait, warm-up, method, react, taste". Unit 5: "goal, inner, warm-up, trait, compare, belief". Unit 9: "tactic, obstacle, motive, technique, criteria, judge". |
| docs/courses/theater-grades-6-to-8/frame.md:325 | SOFT | fact wording | "Carlo Goldoni, The Servant of Two Masters (Venice, written 1746": the play is set in Venice, but Goldoni wrote it in Pisa for Sacchi's company, and it was first staged in Milan in 1746. As written, "Venice" reads as the place where it was made. | Change to "(Italy, set in Venice; written for Antonio Sacchi's company and first staged in Milan, 1746, public domain;". |
| docs/courses/theater-grades-6-to-8/frame.md:326 | SOFT | fact wording | "Bread and Puppet Theater (Glover, Vermont, founded 1963": the company was founded in New York City in 1963 and moved to Vermont in the 1970s. | Change to "(founded in New York City in 1963 by Peter Schumann, born 1934, and based in Glover, Vermont, since the 1970s;". |

Counts: 0 FIRM, 4 SOFT.

Checked:
- frames.csv row: 12 units and 192 days, 40 minutes, 2 sessions a week, 96 weeks. The frame matches: 64 course days a year, 60 in units (18+14+14+14) plus 2 check and 2 respond days. scripts/frame.py reports 0 failures for this course (unit days 60/60/60; 180 in units, 12 for checks).
- Progression slice: all 24 rows (8 a year) are placed once, in the right year. Each year's ids total 24 (7+5+6+6) and sit only in their own grade's year. Each unit's Owned standards cell matches the rows' standard cells. scripts/progression.py check arts reports 0 failures, with no line naming this course.
- Unit day ranges in the Seams tables: 1-18, 19-32, 35-48, 49-62, plus 64 a year. The mid-year check falls on days 33 and 34 (week 17) and the year-end check on days 63 and 64 (week 32). Week 32 is allowed as the finals week (CALENDAR stagger rule 3), and week 17 is not in any grade's listed core check weeks.
- Minutes: showing day 3+5+24+3+4=39; written day 2+6+3+25+4=40; course check day 3+3+8+18+4=36. All fit in 40.
- Once-a-week path: units 2+0+4+3=9, 2+0+2+3=7, 1+1+3+3=8 and 1+0+2+3=6, for 30 sessions, plus 2 for the year-end check makes 32. The design unit runs weeks 17 to 24 (after 16 sessions). Every unit keeps a separate showing check, written check and respond session, and the design unit's making session stands alone.
- Cn10 and own-life tasks: Cn10.1.6a uses an unseen description. Cn10.1.7a offers invented interview cards beside the class's own stories, and Cn10.1.8a offers an invented town, marked the same. Re8 c-items in units 1, 5 and 9 carry the invented "a viewer who..." option.
- Seams: the grade 5 unit and day ranges match the theater 3 to 5 frame (units 9-12: days 129-144, 145-162, 165-180, 183-192). Level 1's bridge reteaches the grade 8 threads and assumes no prior course, so there is no ladder gap.
- Facts confirmed: the Unicorn Theatre's 2015 production of The Caucasian Chalk Circle (by web search). The following were checked from knowledge and found consistent: Safety Last! (1923, US public domain, store scenes, the Glasses character after Lonesome Luke); Yuyachkani (1971, Rubio Zapata); One Man, Two Guvnors (2011, Brighton 1963); Ishioka (1938-2012, M. Butterfly 1988); Foriwa (1962); Taki Rua (1983); The Proposal and Lomov; Hansberry v. Lee (1940); In the Heights (2008); Shakuntala (1855 Monier-Williams and 1912 Ryder translations, the fisherman and ring); Natyashastra dating; kabuki (UNESCO 2008); Es Devlin (born 1971); Spiderwoman Theater (1976, the Miguel sisters and Lisa Mayo); Kamiriithu (1977); The Rivals (1775, the Jack Absolute plot); Stanislavski and Spolin dates; Julien's 1832 French Chalk Circle; Brecht (1944 and 1948); Complicite at the NT (1997); the Hongtong Water God temple mural (1324); the Globe (1997); Ilbijerri (1990); Arena Stage (1950); Boal (1931-2009); Woza Albert! (1981, Market Theatre); Native Voices (1994).
- Safety: no lifts, falls or contact; LED-only flashlights with no button cells; no heat; adult-only blades; nothing hung overhead. Sensitive ground: no accent or costume of another culture, invented or public issue lists, content note for Woza Albert!. The leave-out text is present.

For the layer below (not judged): none.

Not checked:
- scope and sequence, days.csv and every layer below (align up)
- museum object pages (none are named with a link in the frame; the unit plans name them)

<!-- read-hashes {"frame:theater-grades-6-to-8": {"docs/courses/theater-grades-6-to-8/frame.md": "c788e5aa7bffbe57"}} -->
