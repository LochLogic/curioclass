STATUS: PASS
Line: unit dance-grades-9-to-12 04

Fix pass 3 on the final read r/u3/unit-dance-grades-9-to-12-s04.md (3 FIRM, 3 SOFT). I opened the Japan Foundation interview (asiawa.jpf.go.jp/en/culture/features/asiahundred01/) this session: it gives the *Cry Jailolo* premiere as July 2013 at "Tari '13 – Dancing Across Borders", ASWARA, Kuala Lumpur, grown from the 2013 *Sasadu on the Sea* for the Jailolo Bay Festival, shown at the Indonesian Dance Festival, Jakarta, November 2014, built on the Sahu *legu salai* with the Ternate *soya soya* added, and in Supriyanto's words a lament of the sea and hope for regeneration. The plan now says that. Self-check minutes now match the check's timings, and da-g9-form's last day matches days.csv (day 84). Words were trimmed in the proposed section breaks to stay under the 1600-word cap. Then I re-read the plan in full as its contributor reader against the frame's unit 4 row, days.csv days 87 to 124 and the merged view: no further FIRM. The Johnson SOFT (a page where she names herself Yup'ik) needs a new source and stays open.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-9-to-12/s04.md:18 | SOFT | source | Neither cited page has Johnson naming herself Yup'ik in her own words (carried from the u3 read). | Add a page where she says so, opened in a browser, and cite it. Not done here: no page opened this pass. |
| docs/courses/dance-grades-9-to-12/s04.md:5 | SOFT | other | Proposed section 4.2 holds day 102 while check rows name section 4.1 (carried; fine while the header has one section). | Re-own rows if the lead takes the proposal. |

Counts: 0 FIRM, 2 SOFT.

The read found 3 FIRM. Fixed and re-checked:
1. docs/courses/dance-grades-9-to-12/s04.md:20: *Cry Jailolo* parenthesis replaced with the interview's facts (premiered July 2013, Tari '13 festival, Kuala Lumpur; from *Sasadu on the Sea*, Jailolo Bay Festival; Jakarta showing November 2014; Sahu *legu salai*, *soya soya* added; lament for the sea and hope for regeneration); "marine conservation context" now "environmental context". Source opened 2026-12-19.
2. docs/courses/dance-grades-9-to-12/s04.md:21: "(1978 to 2014)" now "(1978 to 2013)".
3. docs/courses/dance-grades-9-to-12/s04.md:153: "*Cry Jailolo* (2014, ...)" now "(2013, ...)" (the interview URL stays on line 20's rights line).
4. docs/courses/dance-grades-9-to-12/s04.md:75: self-check now "3 min on days 102 and 120; inside the 5-minute cool-down and self-check on day 119", matching line 83.
5. docs/courses/dance-grades-9-to-12/s04.md:41 (SOFT): da-g9-form "last day 83" now "last day 84" (days.csv day 84 skills column).
6. docs/courses/dance-grades-9-to-12/s04.md:5: proposed section breaks shortened (same days and content) to meet the word cap.

Checks after fixes:
- `python -X utf8 scripts/unitplan.py check dance-grades-9-to-12`: PASS for s04.
- `python -X utf8 scripts/plan_facts.py dance-grades-9-to-12 s04.md`: runs clean; readiness rows agree with the plan.
- Timings re-added: days 102 and 120, 2 + 4 + 33 + 3 + 3 = 45; day 119, 3 + 7 + 24 + 5 + 6 = 45.

<!-- read-hashes {"unit:dance-grades-9-to-12:4": {"docs/courses/dance-grades-9-to-12/s04.md": "3d8e7facd9ce9104"}} -->
