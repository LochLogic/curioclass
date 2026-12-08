STATUS: PASS
Line: section social-studies-grade-3 2.2 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u02-2.md in full and all sixteen pieces of courses/social-studies-grade-3/u02-2/ (six blanks, eight card pieces, the key page and the opener). I judged them against s02.md, the days.csv rows for days 28 to 32, the items.csv rows s02-E28 to s02-T32 and Q1 to Q3, UNIT-PLAN.md and DEFAULTS.md. As found, the exit card page still printed a retired day 30 "School Card" (Tess, Ormond and Rex: "Who is on the school committee?"). The plan, items.csv and the key page all ask the district half sheet E30 and E30b from fresh official excerpts. The committee boxes also gave the Massachusetts advisory as "the state school advisory" for every class. Both are now fixed. The real facts on the town form cards (Boston 13 councilors; Boulder council and appointed manager; Lexington Select Board, appointed Town Manager, elected Town Meeting) and the Navajo Nation fallback (three branches, Council, Supreme Court) are right. Each day fits 40 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u02-2/cards-exits-28-32.md:27-32 | FIRM | piece prints a different item from its key and plan | The day 30 exit was the old School Card (Tess, Ormond, Rex) with "Who is on the school committee?". s02-E30 and E30b, the plan and the key ask about our district's titles and the selectors from fresh official excerpts. | Replaced the card with a note: fresh official excerpts (our district, an elected board, an appointed board), and the asks print on day 30's half sheet. The card-notes line in key-exits-28-32.md (outside the built block) now says the excerpts govern (done). |
| courses/social-studies-grade-3/u02-2/blank-committee-boxes.md:10 | FIRM | claim the source does not support | "The state school advisory says ..." is the Massachusetts advisory (source 2J), given as true for any state. | Now reads "Worked example, Massachusetts: the Massachusetts state school advisory says ..." (done). |
| courses/social-studies-grade-3/u02-2/key-exits-28-32.md:43,46 | SOFT | built key | The wrong answers for E30 and E30b name "Rex", who is on no page now. Built from wrongs.csv. | For the layer above. |
| courses/social-studies-grade-3/u02-2/key-exits-28-32.md:16-25 | SOFT | key coverage | Ask 3 of the Job Card (s02-E28c) prints on the exit card, but the key page has no entry for it. Its answer is only in the plan. | Add s02-E28c to the key-exits-28-32 row of key-pages.csv and rebuild. |
| docs/courses/social-studies-grade-3/u02-2.md:30-34 | SOFT | copy of data | The plan's quotes of E28, E31, E32 and E32b stems and answers paraphrase items.csv ("Which government spent the tax money ..." against "used the money to fix ..."). | Copy the items.csv wording. |
| courses/social-studies-grade-3/u02-2/cards-role-forms.md:12,15 | SOFT | sort ambiguity | "Hired to run the daily work for the council" and "Elected to vote on the city laws" each fit two forms. It is marked keyread choices, so nothing scores it. | Accept either form in talk, or reword card 1 to "for the Select Board". |
| docs/courses/social-studies-grade-3/u02-2.md:31 | SOFT | error letter | "She is called the manager" is filed under X (a leader's name in place of the action); it is a title, not a contribution. | Refile under A or x in wrongs.csv. |
| docs/courses/social-studies-grade-3/u02-2.md:95 | SOFT | time | Three fresh excerpts read aloud plus five blanks in 3 minutes is tight (about 1 minute reading and 2 writing). | Keep the excerpts to about 30 words each. |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: s02-E30, s02-E30b (the retired card text was removed from the exit page; the item stems and keys are unchanged and print on day 30's half sheet)
For the layer above: wrongs.csv for s02-E30: replace "Rex is on it." with "Our principal sets policy for every school." (A). For s02-E30b: replace "Rex is the superintendent." with "Voters choose all three boards." (A).
For the layers below: none (d030 already prints E30 and E30b on its own half sheet).

Checked:
- Days 28 to 32 against days.csv, unit plan fields 4 to 7 and the goal map
- Exits E28 to E32b against items.csv and the key page; fresh cases; no giveaway
- Real-fact cards (Boston, Boulder, Lexington, Navajo Nation, the national branches, the Massachusetts advisory)
- Minutes: each day 40
- Sensitivity: nations by their own names, in the present tense; no home ownership or payment questions
Not checked: day files (d030 opened only to confirm where E30 prints).

The read found 2 FIRM. Fixed and re-checked:
1. cards-exits-28-32.md: the stale day 30 School Card was replaced by an excerpt note; the card-notes line in key-exits-28-32.md was updated outside the built block.
2. blank-committee-boxes.md: the advisory is attributed to Massachusetts as a worked example.
Checks: unitplan.py PASS u02-2.md; plan.py no line names u02-2; printday.py and keypages.py no FAIL (an earlier draft that reprinted the E30 stems made printday FAIL, so I removed the stems); gate.py 0 new failing lines, no "changed upstream". Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none

Delta read of section 2.2. The one own-file change is in the built block of key-exits-28-32.md, where the wrong answers for E30 and E30b now come from wrongs.csv. E30 now reads "Our principal sets policy for every school." (A) and E30b reads "Voters choose all three boards." (A). That is the fix the full read asked for. Both are plausible wrong answers to the half-sheet asks, and neither names "Rex", who no longer appears on any page. The plan's line about E30 (a building principal taken for a district leader is error A) still fits. In s02.md, Q2's key is now the Thistle Town council, mayor and town-court judge, with the leader-to-place match answered from what was taught. Q3 (Harborbrook funding) is unchanged. Section 2.2 teaches the three jobs (day 28, including Bayview), the town forms (day 29) and collecting then spending (day 31), so it still feeds Q1 to Q3.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| courses/social-studies-grade-3/u02-2/key-exits-28-32.md:46 | SOFT | "Voters choose all three boards" is filed as error A (officials not told apart). Its own note, "one way of choosing taken for every board", reads closer to B, one form taken for every case. | Layer above (wrongs.csv): refile it under B, or keep A. Either is defensible. |
| docs/courses/social-studies-grade-3/u02-2.md:13 | SOFT | The limits line says the three jobs are named "for the state and nation only". Q2 now asks for all three jobs, a town court included, on the made-up Thistle Town card. The card prints each job, so the item can be answered, but no town court is taught. | Optional: add "a made-up town may show all three jobs on its card" to the limits line. |

<!-- read-hashes {"section:social-studies-grade-3:2.2": {"courses/social-studies-grade-3/u02-2/blank-committee-boxes.md": "89c5b3ad6cc36ea3", "courses/social-studies-grade-3/u02-2/blank-local-record-class-edition.md": "c5db1f87ff2e6de0", "courses/social-studies-grade-3/u02-2/blank-nation-card.md": "c1a5e85a7b6b1a41", "courses/social-studies-grade-3/u02-2/blank-our-towns-chart.md": "31e6979e415d3fc3", "courses/social-studies-grade-3/u02-2/blank-strip-collect-spend.md": "410dc3103e5965eb", "courses/social-studies-grade-3/u02-2/blank-town-packet-frame.md": "2c6f36e38639f8e7", "courses/social-studies-grade-3/u02-2/cards-bayview.md": "d324bf100096b0e3", "courses/social-studies-grade-3/u02-2/cards-exits-28-32.md": "fb2bb105eec38853", "courses/social-studies-grade-3/u02-2/cards-role-forms.md": "5cd9bc0a71399f82", "courses/social-studies-grade-3/u02-2/cards-school-decisions.md": "b6b4add7683010ae", "courses/social-studies-grade-3/u02-2/cards-service-costs.md": "4defba0baea80421", "courses/social-studies-grade-3/u02-2/cards-tax-fee.md": "56c5eaa2f310b2cc", "courses/social-studies-grade-3/u02-2/cards-three-jobs.md": "246ad58840f01307", "courses/social-studies-grade-3/u02-2/cards-town-forms.md": "8356e88c48c6ced4", "courses/social-studies-grade-3/u02-2/key-exits-28-32.md": "0265ae56c71741c8", "courses/social-studies-grade-3/u02-2/opener.md": "361b7e02d682eb4a", "docs/courses/social-studies-grade-3/u02-2.md": "b35c3ee2fe8ae3fa"}} -->
