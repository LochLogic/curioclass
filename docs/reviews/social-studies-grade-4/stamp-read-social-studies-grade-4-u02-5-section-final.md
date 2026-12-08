STATUS: PASS
Line: section social-studies-grade-4 2.5 (trusted final read)

Read the section plan docs/courses/social-studies-grade-4/u02-5.md in full and every piece of courses/social-studies-grade-4/u02-5/ that is not a day file (opener, key-exits, record, claim-notes, importance-record, practice-34 to practice-36, exit-34 to exit-36, sources-37, assessment-37, the response-a/b/c/d cards and their 11 variants, key-d039, key-d040, key-d041, exit-d041, and the SVGs end-atlas, pottery-map and clothing-map). I judged them against s02.md fields 5 and 7, the days.csv rows for days 34 to 38 and items.csv s02-X34 to X36, E1 to E10 and P38. Day 37's 4/3/6/3/4/7/8/5 and day 38's 5/20/10/5 match days.csv. Verdict as found: 2 FIRM.
1. Q5b's key gives a United States rival loss and Canadian and Mexican rival losses. Sources D and E never said which country the rivals belong to, although s02 says E is about competing United States assemblers. A child could not support the per-country table from the page.
2. exit-d041's inline SVG aria-label read "bridge north of reeds", which gives the X41 answer to a screen-reader user.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u02-5/sources-37.md:25 | FIRM | key not supported by the source | D's "rival assemblers" and "rival tube makers" and E's (line 30) "rival bicycle assemblers" do not name a country. E5b's key needs Canadian, Mexican and United States rival losses (s02: E compares "competing United States assemblers"). | Now reads "rival Canadian assemblers", "rival Mexican tube makers" and "rival United States bicycle assemblers". (done) |
| courses/social-studies-grade-4/u02-5/exit-d041.md:15 | FIRM | answer given away | The inline SVG aria-label "New invented exit map with bridge north of reeds" states C1-X41's answer to a screen reader. | Changed to "New invented exit map with a footbridge, reeds and a north arrow". (done) |
| courses/social-studies-grade-4/u02-5/assessment-37.md:12 | SOFT | teacher use | Items are numbered 1 to 14 with no Q1 to Q6 grouping, but day 37's timing runs by Q. | Add the Q labels (Q1 = 1, Q2 = 2 to 6, Q3 = 7 to 9, Q4 = 10 to 11, Q5 = 12 to 13, Q6 = 14). |
| courses/social-studies-grade-4/u02-5/assessment-37.md:100 | SOFT | stem vs look-for | Item 14 (E6) says "Explain the countries' connections" but never asks for a claim, while E6 scores claim and reasoning. Its look-for still credits an explanation. | See For the layer above. |
| courses/social-studies-grade-4/u02-5/key-exits.md:163 | SOFT | key breadth | P38d-H's answer names only the freight detail. The repair log's reopening detail would also strengthen the explanation. The look-for ("a concrete missing evidence detail") credits it. | See For the layer above. |
| courses/social-studies-grade-4/u02-5/end-atlas.svg:1 | SOFT | picture | Halifax's label sits about 130 px left of its dot. | Move the label beside the dot. |

Counts: 2 FIRM, 4 SOFT.

Items whose printed task or key changed: no stem or key changed. The shared stimulus (sources D and E) changed for s02-E2b, E2c, E2d, E5b, E6 and E10. C1-X41's accessible label changed; its printed task did not.
For the layer above:
- items.csv s02-E6 stem: change it to "Write a claim about how the three countries are tied together in this case. Use one detail each from D and E and explain how each supports your claim."
- items.csv s02-P38d-H answer: add "Accept the repair log's reopening detail as the missing detail."
- s02.md Owner column: see the 2.1 report.
For the layers below: the day 37 and day 38 day files print sources-37 and the response cards. Check that the day files carry the new country words in D and E.

Checked:
- Minutes.
- X34 to X36 stems and keys.
- The cold packet against s02's packet spec: Halifax, Prince Rupert, A/B origins, the D/E/F labels.
- E1 to E10 keys against the sources.
- Response cards against the group map, and the Haida governance record.
- Day 39 to 41 keys against their pages (exit-d041 only).
- 350-word load.
- unitplan.py, plan.py, printday.py, keypages.py and gate.py.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. courses/social-studies-grade-4/u02-5/sources-37.md. D and E now name each rival group's country.
2. courses/social-studies-grade-4/u02-5/exit-d041.md. The aria-label no longer states the answer.
Checks: unitplan.py PASS for u02-5.md. plan.py shows no FAIL for days 34 to 38 (one note on day 38). printday.py and keypages.py are clean. gate.py reports 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:2.5": {"courses/social-studies-grade-4/u02-5/assessment-37.md": "608ed53573fec38f", "courses/social-studies-grade-4/u02-5/claim-notes.md": "6879182c8d5791e4", "courses/social-studies-grade-4/u02-5/exit-34.md": "4bc32c0c56e04f16", "courses/social-studies-grade-4/u02-5/exit-35.md": "a27f5ff622c1a42e", "courses/social-studies-grade-4/u02-5/exit-36.md": "4afab8b8e309e487", "courses/social-studies-grade-4/u02-5/exit-d041.md": "7cce005a2b7ccd6b", "courses/social-studies-grade-4/u02-5/importance-record.md": "a2884d330823dc97", "courses/social-studies-grade-4/u02-5/key-d039.md": "ea4b91298c938742", "courses/social-studies-grade-4/u02-5/key-d040.md": "275fe28847b7ad35", "courses/social-studies-grade-4/u02-5/key-d041.md": "116d5b2aa3d7e435", "courses/social-studies-grade-4/u02-5/key-exits.md": "bd1881ea62b5a535", "courses/social-studies-grade-4/u02-5/opener.md": "13c091d5e6c402e4", "courses/social-studies-grade-4/u02-5/practice-34.md": "5e81ce315f576492", "courses/social-studies-grade-4/u02-5/practice-35.md": "cbd25b73625b6096", "courses/social-studies-grade-4/u02-5/practice-36.md": "741af2ea4f22d486", "courses/social-studies-grade-4/u02-5/record.md": "81af0b0037a2bbd7", "courses/social-studies-grade-4/u02-5/response-a-b.md": "2bc3b55488d1986a", "courses/social-studies-grade-4/u02-5/response-a-j.md": "7ebfd320d7072551", "courses/social-studies-grade-4/u02-5/response-a-q.md": "8fceb8ea6bddb2b2", "courses/social-studies-grade-4/u02-5/response-a.md": "c714225dc8fb6cdb", "courses/social-studies-grade-4/u02-5/response-b-i.md": "db70380f47ebc7c3", "courses/social-studies-grade-4/u02-5/response-b-k.md": "19acf7d7ad93ad4b", "courses/social-studies-grade-4/u02-5/response-b-l.md": "a569ee56d9443562", "courses/social-studies-grade-4/u02-5/response-b-m.md": "27fe82b9ef5b9637", "courses/social-studies-grade-4/u02-5/response-b.md": "7e38103735c61cc0", "courses/social-studies-grade-4/u02-5/response-c-e.md": "07ba6aa932b12dd8", "courses/social-studies-grade-4/u02-5/response-c-o.md": "d9358d31af5fb7b9", "courses/social-studies-grade-4/u02-5/response-c.md": "64aac91cb89809d3", "courses/social-studies-grade-4/u02-5/response-d-h.md": "74b3c9791516b721", "courses/social-studies-grade-4/u02-5/response-d-p.md": "9879c7e3dcce8bbe", "courses/social-studies-grade-4/u02-5/response-d.md": "369517520d69bb60", "courses/social-studies-grade-4/u02-5/sources-37.md": "bdaff13cdddbc76d", "docs/courses/social-studies-grade-4/u02-5.md": "aa0a232b72d6d156"}} -->
