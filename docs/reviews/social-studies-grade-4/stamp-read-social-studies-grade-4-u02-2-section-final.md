STATUS: PASS
Line: section social-studies-grade-4 2.2 (trusted final read)

Read the section plan docs/courses/social-studies-grade-4/u02-2.md in full and every piece of courses/social-studies-grade-4/u02-2/ that is not a day file (opener, key-exits, record, topic-notes, people-sources, government-sources, government-table, land-sources, industry-sources, practice-23 to practice-26, exit-23 to exit-26, winnipeg-inset.svg). I judged them against s02.md, the days.csv rows for days 23 to 26 and items.csv s02-X23 to X26, P23 to P26 and their variants. Days and minutes agree, and every day totals 40 minutes. These facts check out: the census figures (Canada 2021, 237,420 Indigenous people who can hold a conversation in an Indigenous language; Mexico 2020, 7,364,645 speakers aged 3 and over), the Article 2 dates (August 9, 2019 and September 30, 2024), the government forms, the Rideau Canal, Chapultepec Castle, and Winnipeg at the meeting of the Red and Assiniboine rivers. The sawmill study's 2023 date was confirmed on its Statistics Canada page (released February 20, 2023). First Nations, Inuit and Métis are kept distinct and named in the present. Verdict as found: 1 FIRM, in the plan itself. Line 78 told the teacher to use the Gabriel Dumont Institute project record during Research work, while lines 77, 87 and 166 reserve that Michif record for the E23 exit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u02-2.md:78 | FIRM | plan contradicts itself and leaks the exit | Research work says "Use the prepared organization summaries and Gabriel Dumont Institute project record". The same day withholds that record for E23, so a teacher could hand out the exit source during practice. | Changed it to: "Use the prepared organization summaries; the Gabriel Dumont Institute's Michif project record stays withheld until the exit." (done) |
| courses/social-studies-grade-4/u02-2/exit-24.md:14 | SOFT | weak exit | The stem prints the comparison that the key asks for, almost word for word. This follows s02's E24 design, a card-reading exit. | See For the layer above. |
| courses/social-studies-grade-4/u02-2/land-sources.md:10 | SOFT | piece and practice key | P25 asks for a land feature, but the Canada path gives no natural land feature (only a city, the canal and wood), and the key lists none for Canada. | Add one natural land detail to the Canada path, or reword P25 for that path. |
| courses/social-studies-grade-4/u02-2/people-sources.md:16 | SOFT | sensitivity sources | For Mexico, the only organization named is the binational FIOB. INPI and a community-run source inside Mexico (s02 field 10) are missing. | Add an INPI summary line once the sensitivity read chooses the community source. |
| courses/social-studies-grade-4/u02-2/government-sources.md:10 | SOFT | teaching | Canada's card leaves out confidence. E24 relies on it, and it is taught only through the plan's gloss. | Add the line: "The government needs the elected House's support (confidence)." |
| courses/social-studies-grade-4/u02-2/winnipeg-inset.svg:1 | SOFT | caption | The aria-label "Winnipeg at the river junction" states the answer. It is not exposed while the image is used through markdown alt text. | Change it to "Winnipeg inset with two rivers and a city marker". |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: s02.md field 5, E24, and items.csv s02-X24 stem. Print a card with separate per-country lines (Canada: prime minister, government needs the elected House's confidence; Mexico: president; United States: president). Ask: "Explain one way Canada's government differs from the other two." That way the stem does not print the answer.
For the layers below: none

Checked:
- Day rows against days.csv; minutes.
- X23 to X26 stems and keys against items.csv and s02.
- Facts: census figures and their scope, the Article 2 dates, government forms, landmarks, Winnipeg rivers, Montreal cargo record, sawmill study date (opened).
- Sensitivity: named nations, present tense, no language survey.
- Exits withheld from practice.
- unitplan.py, plan.py, printday.py, keypages.py and gate.py.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. docs/courses/social-studies-grade-4/u02-2.md:78. Research work no longer hands out the withheld Michif record.
Checks: unitplan.py PASS for u02-2.md. plan.py shows no FAIL for days 23 to 26, only goal-piece notes on days 23 and 24. printday.py and keypages.py are clean. gate.py reports 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:2.2": {"courses/social-studies-grade-4/u02-2/exit-23.md": "4e62ed8a6b3355e5", "courses/social-studies-grade-4/u02-2/exit-24.md": "d18c79458c335110", "courses/social-studies-grade-4/u02-2/exit-25.md": "a4eadad2526aceac", "courses/social-studies-grade-4/u02-2/exit-26.md": "549919d00553960e", "courses/social-studies-grade-4/u02-2/government-sources.md": "4330846131cafd3f", "courses/social-studies-grade-4/u02-2/government-table.md": "f4d1a0996ff9c136", "courses/social-studies-grade-4/u02-2/industry-sources.md": "5cda02399be98a86", "courses/social-studies-grade-4/u02-2/key-exits.md": "70c0f4eddcb377c1", "courses/social-studies-grade-4/u02-2/land-sources.md": "58196d31d0ad76e4", "courses/social-studies-grade-4/u02-2/opener.md": "65245fbf8b3aae61", "courses/social-studies-grade-4/u02-2/people-sources.md": "d0ac57aec7f1b5e8", "courses/social-studies-grade-4/u02-2/practice-23.md": "b294d06da95571df", "courses/social-studies-grade-4/u02-2/practice-24.md": "030501a31a0009ea", "courses/social-studies-grade-4/u02-2/practice-25.md": "d43d8c6f167ba3c7", "courses/social-studies-grade-4/u02-2/practice-26.md": "3cc618512818e90b", "courses/social-studies-grade-4/u02-2/record.md": "aced340f0bd87a06", "courses/social-studies-grade-4/u02-2/topic-notes.md": "4533caa3d6208981", "docs/courses/social-studies-grade-4/u02-2.md": "f16947c10a047918"}} -->
