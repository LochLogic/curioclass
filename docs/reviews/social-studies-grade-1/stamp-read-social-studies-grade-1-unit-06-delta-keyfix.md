STATUS: PASS
RIPPLE: none

Small-change read of s06.md against its last full read. The parent diff is empty. The changes follow the key-read fixes. Day 67 now gives each child at most one spoken ask (item 6's closing s06-E16, one item 3 symbol, or item 1's limit s06-E3b), and the minutes add up (4 + 3 + 5 + 4 + 4 + 5 = 25, plus 5 of orientation; 14 hearing minutes for thirty children). Source A's lunch line is changed to "its city schools serve a school lunch", and item 1's key matches it. Source B drops its lunch sentence, so "B does not tell us" still holds. Source C splits the national-events line. New invented exits replace the old ones on days 57, 58, 66 and 68, with day 58 using Nairobi and keeping Singapore for item 2. These were checked against items.csv rows s06-X57 to s06-X68b and s06-E1 to s06-E16, and they agree. One internal contradiction was fixed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s06.md:42 | FIRM | The text said "Items 1, 2, 4 and 5 are paper only", but the same paragraph now names item 1's limit (s06-E3b) as a spoken ask. | Fixed: "Items 1, 2, 4 and 5 are answered on paper (...), with item 1's limit also asked aloud of the children the record sheet names". |
| docs/courses/social-studies-grade-1/s06.md:42 | SOFT | Six children give item 6's closing during item 3's working minutes, before they have drawn item 6's cards. | Optional: hear those six during item 5's working minutes, or after item 6. |
| docs/courses/social-studies-grade-1/s06.md:67 | SOFT | Line 21 and the day 58 days.csv note promise map keys and directions on 58, but the new exit uses only the key. | Optional: keep the direction work in teaching on 58; no change needed in the exit. |

For the lower layers: items.csv gives `unit` 6.1 for s06-E6 to s06-E16, but s06.md line 48 gives items 3 to 5 to section 6.3 and item 6 to section 6.4. items.csv s06-E1's Source B also has a line the unit's Source B does not ("Singapore's government says people keep their own mother languages and use English together").

Fixed and re-checked
- s06.md:42 paper and spoken wording. Re-read against s06-E3b and the rest of the paragraph: they agree now. `unitplan.py check social-studies-grade-1`: all PASS. `printday.py check social-studies-grade-1`: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:6": {"docs/courses/social-studies-grade-1/s06.md": "6a57dab2bbef2aa6"}} -->
