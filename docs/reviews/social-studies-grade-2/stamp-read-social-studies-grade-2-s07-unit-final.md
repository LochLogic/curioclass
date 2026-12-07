STATUS: PASS
Line: unit social-studies-grade-2 07 (trusted final read)

Read in full: docs/courses/social-studies-grade-2/s07.md (A country up close, days 82 to 93), against the frame's unit 7 row (menu rules, paper path, the D4.3 digital part, stereotype limits), seams, models and course-level checks, the scope and sequence's unit 7 section, the days.csv rows for days 82 to 93, the progression row ss2-country-report (with ss1-supporting-questions as its assumes and ss2-claim-sources one hop), and the lens, STANDARD.md, DEFAULTS.md and AGENTS.md. These match the data: the header, Day list, exit codes, the day 82 retrieval, the assessed and respond days, and the menu (16 countries, none of them Ghana, Canada or Mexico, with Japan and Iceland off the menu). The minutes also hold: the daily path is 4 + 6 + 18 + 2, day 91 is 10 + 16 + 2 + 2, day 92 is 5 + 16 + 4 + 5 (as in check_min), and day 93 is 5 + 15 + 8 + 2, each 30. As found, the read was FAIL on one FIRM: item 4 said day 92 "asks for a short claim about Iceland", but no item, minute or days.csv goal holds such a task. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:54 | FIRM | plan contradicts itself and days.csv | "The fresh transfer on 92 asks for a short claim about Iceland": items 2 and 3, the day 92 minutes (check_min: read 5, item 2 8, item 3 8, spare 4, reflection 5) and the days.csv goal hold no Iceland claim | "On 92 the fresh transfer is item 2's last ask (how the facts help decide what matters about life in Iceland); no new digital turn is required." |
| s07.md:41-42 | SOFT | retrieval table against data | Rows for days 84 and 88 sit under the "(days.csv)" column, but days.csv names retrieval on day 82 only; ss2-country-report assumes only ss1-supporting-questions | Mark them "added in the plan, inside existing time" |
| s07.md:51 | SOFT | ask without minutes | Item 1 adds "Use the key to show where the water is on your map", but items 1 and 4 have no sitting minutes | Take it from the day 85 exit and retained map, or give it minutes from the spare 4 |
| s07.md:52-53 | SOFT | one ask per item | Items 2 and 3 each hold three asks in one stem | Number the sub-asks on the printed sheet |
| s07.md:86 | SOFT | wording | Day 91 runs "thirty short showings" in two circles, then says "a class over twenty-four moves the extra showings to day 90". 30 x 30 seconds is 15 minutes, which fits the 16 even in one circle when no second adult is free | Drop the over-twenty-four clause; note that one circle also fits |
| s07.md:130 | SOFT | plan contradicts itself, mildly | "Tools: one offline display (light), not yet made" then "needs no custom tool"; "At home, the adult ... runs the same display" sits badly with the family note "no ... device is needed" and the no-upload rule | "Tools: None (a prepared offline display on the shared device)"; cut the at-home display line |
| s07.md:158 | SOFT | check set | Tennessee is "not yet compared" (the frame asks for all three states); the scope settles "none to keep" | Compare when the PDF can be read, or record "source to check" |
| s07.md:144-149 | SOFT | frame rule against geography | "At least two from each inhabited continent": under the seven-continent model, Australia (the continent) is one country, so the plan counts Papua New Guinea and New Zealand as "wider Oceania". That is reasonable, but it is not what the frame says | See "For the layer above" |
| s07.md:15 | SOFT | wording | The "Closing claim, day 89" label, while days.csv and the scope put the claim on 88 and drafting on 89 | "Closing claim, days 88 and 89" |

Counts: 1 FIRM, 8 SOFT.

For the layer above: Frame unit 7 row and scope unit 7 "at least two from each inhabited continent". Under the seven-continent model the course teaches, the continent of Australia holds one country. Suggested change: "at least two from each inhabited continent, counting Australia with the wider Oceania region". Not blocking: the plan already does this.
For the layers below: Day 92 items 2 and 3: number the sub-asks. Item 1's key-use ask needs a source in retained day 85 work. The day 82 exit in the plan (choose a country card and a part to investigate) and the goal map (a token on the question that asks how people live) differ; the day 82 section plan should pick one.

Checked:
- Header (days 82 to 93, school days 131 to 150, sections, kinds 4/6/1/1) and Day list against days.csv (no difference)
- Exit codes on each day; retrieval on day 82; assessed day 92 and respond day 93; frame models (map-key, region, claim-evidence-reasoning, opportunity-cost and corroboration review)
- Inquiry arc: the compelling question allows different defensible claims; supporting questions map to days 85 to 88
- Each end and exit item: new case (Iceland and Postcard P held back, Japan only for teaching); taught before it is assessed
- Facts: Iceland fish work and exports; most people in or near Reykjavík (about 63 to 64 percent); Statistics Iceland; Web Japan run by the foreign ministry; the Indigenous Journalists Association renamed from NAJA; Randolph and DeMulder 2008
- Minutes: daily path, day 89 and 90 rotation (about 15 children at about one minute each inside 18 minutes), days 91, 92 and 93
- Paper path, the shared offline device, no disclosure of why a country was chosen, no stereotypes, sensitivity study list
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s07.md:54: item 4 now names item 2's last ask as day 92's fresh transfer, in place of an Iceland claim task that did not exist.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-2:7": {"docs/courses/social-studies-grade-2/s07.md": "3cdee018ce262763"}} -->
