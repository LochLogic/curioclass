STATUS: PASS
Line: unit theater-grades-6-to-8 03 (trusted final read)

Read s03.md in full in its merged view against the arts.csv rows (design, judge), frame.md unit 3 row and Models carried, scope-and-sequence.md unit 3, and days.csv days 33 to 48; the Day list matched days.csv (14 rows, 0 mismatches). As found, the plan had seven hard faults: Ishioka linked only to a museum home page where the frame asks for a recorded museum or archive page, Bread and Puppet named as a company rather than one piece, a judging miss and a cue miss filed under letters that do not describe them, a baseline day not matching days.csv, a respond day without set-up or close, and a safe-use line that did not list the light, making and floor days. All are fixed with the Edit tool.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:22 | FIRM | works | Bread and Puppet named as a company, no one piece | The giant puppets of the pageant closing *Our Domestic Resurrection Circus* (Glover, each summer until 1998); founded New York City 1963, Glover since the 1970s; "As of December 2026: Schumann living and the company touring" with Bennington and NPR links |
| s03.md:23 | FIRM | works, rights | Ishioka linked to a museum home page, "browser check" | *M. Butterfly* designs (Broadway 1988); papers at UCLA Library Special Collections, https://guides.library.ucla.edu/costume/costumehistory; finding aid browser check |
| s03.md:65 | FIRM | items | Re9.1.6b "names prop without judging aesthetic effect" filed under C (taste) | New D; row D added (s03.md:96) |
| s03.md:58 | FIRM | items | Cr3.1.6c "skips cues" filed under B (no trigger or log) | Skips cues to new E; row E added (s03.md:97) |
| s03.md:71 | FIRM | items | Baseline day 38; days.csv puts first tech rehearsal on day 41 | "day 41 (first tech rehearsal)" |
| s03.md:103 | FIRM | time fit | Respond day 48 ran 5+25+10 with no set-up or close | set-up 3, sort 3, groups 26, one line 4, close 4; missing marks taken live |
| s03.md:109 | FIRM | safe use | Light, making and floor days not listed; floor line missing | Frame hazard wording with days 37, 38, 41, 43 to 46 and 48; making day 40; floor line for 41, 43 to 46 and 48 |
| s03.md:71 | SOFT | items | Portfolio "design sketch or cue sheet" where day 44 keeps the sketch | "design sketch" |
| s03.md | SOFT | retrieval | Miss plan covers new students only | Add absent students |
| s03.md:113 | SOFT | family | Family note gives no work dates; 18+ line does not apply to grades 6 to 8 | Add dates; drop the line |
| s03.md:28 | SOFT | sensitive | Restaged Unit 2 scene carries Unit 2's backstory note; "no content note" reads oddly | "Content note as Unit 2; only the double-dinner scene is staged" |
| s03.md:30 | SOFT | layers above | Carried has no review note for `script-markup` | Copy the frame row |
| s03.md | SOFT | seams | "Unit 4 (day 53)" not verified against days.csv | Check at the unit 4 read |

Counts: 7 FIRM, 6 SOFT.

For the layer above: none.

For the layers below: the cue-calling days should use the LED-only flashlight rule and keep the floor line on every rehearsal day.

For the brief: plan-arts.md should say a company is never a work: name one production or event with its date, and for a maker whose designs sit in an archive, the plan records the archive's item or guide page.

Checked:
- Day list against days.csv (14 rows, 0 mismatches); no em dashes; word cap.
- Bread and Puppet: founded New York City 1963, moved to Vermont 1970, the Circus and pageant at Glover until 1998 (Wikipedia).
- Peter Schumann living: NPR profile October 2025 at age 91; spring 2026 tour, Bennington College, March 30, 2026.
- Ishioka: UCLA Library guide names the Eiko Ishioka Papers with *M. Butterfly* (1988) costume and set drawings (OAC finding aid LSC.2288 refused an automated read).

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Bread and Puppet named event and "As of" line.
2. Ishioka archive page.
3. Re9.1.6b to D with row D.
4. Skipped cues to E with row E.
5. Baseline day 41.
6. Respond day 48 minutes.
7. Safe use days and floor line; Sources and Still to make lines updated.

unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:theater-grades-6-to-8:3": {"docs/courses/theater-grades-6-to-8/s03.md": "945b454a6ebc1e05"}} -->
