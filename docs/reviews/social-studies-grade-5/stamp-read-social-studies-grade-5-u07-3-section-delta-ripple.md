STATUS: PASS
RIPPLE: none

Parent diff (s07): field 7's Owner column now gives 7.3 only Q3. Q1a to Q2b go to 7.2, and Q4a, Q4b, Q5 and Q6 go to 7.4. The Northern Unfreedom note becomes note 40. Field 10 marks Northup VI as reached (2026-12-08): the New Orleans pen section from printed page 78, on Randall sold from his mother Eliza, which is "Day 106's first-person account of a domestic sale". Ownership already matched: u07-3.md:22 owns Q3 and says Q4a's final owner is 7.4. The note-40 reference already matched (u07-3.md:117). The day 106 lines still replaced an "unread" Northup with Douglass, which contradicted s07. That was a FIRM fault, now fixed. days.csv goal for day 106: "Explain the 1808 import ban and how domestic sales separated families, using enslaved people's own accounts. Identify whom the estimate of about one million counts..." The fix puts Northup's domestic-sale account first and keeps Douglass I as the custom-not-sale contrast, so the plan meets that goal more fully. Unit 7 has no items.csv rows and no built pieces or day files.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-5/u07-3.md:86 | FIRM | "Prepared Douglass rendering replaces unread Northup" contradicts s07 field 10, which marks Northup reached for day 106 | Now uses prepared Northup and Douglass renderings. Northup is reached; the exact selection is still to check. No invented narrator, auction image or re-enactment. |
| docs/courses/social-studies-grade-5/u07-3.md:82 | FIRM | Day 106's annotation read only Douglass I, which is a separation by custom, not a sale | Now reads a non-graphic, credited rendering of Northup VI from printed page 78 (Randall sold from Eliza; Northup is a kidnapped free man and a witness), then one line of Douglass I as custom, not sale. Each gets labels for narrator, separation and source limit. |
| docs/courses/social-studies-grade-5/u07-3.md:30 | FIRM | E106 practice note named only Douglass's account | Now names Northup's account of Randall's sale and Douglass's separation account. |
| docs/courses/social-studies-grade-5/u07-3.md:119, 121 | SOFT | Source list lacked Northup; plan point named a "narrator fallback" | Added the Northup link, section and status; the plan point now says "Northup passage selection". |

Fixed and re-checked:
- u07-3.md:30, 82, 86, 119 and 121 now match s07. unitplan.py check passes every grade 5 file. printday.py check passes. keypages.py build mapped 199 pages and changed 0 lines. keyprep.py check found 0 faults. gate.py --course social-studies-grade-5 shows 0 new failing findings.

For the lower layers: none built. When the day 106 page is written it must use the Northup passage, and the exact quotation is still to select.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-5:7.3": {"docs/courses/social-studies-grade-5/u07-3.md": "304f7b8a57839f77"}} -->
