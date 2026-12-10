STATUS: FAIL
Line: unit theater-grades-k-to-2 07 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/theater-grades-k-to-2/stamp-read-s07-unit-read-gemini.md) found 3 FIRM. The fixes were made in the unit plan in the same change and are re-checked in theater-grades-k-to-2-s07-unit-final-recheck.md. The full read follows.


I read docs/courses/theater-grades-k-to-2/s07.md in full, and its plan_facts.py view, against the layers above: the frame's unit 7 row, Seams and Models carried, the safety and sensitivity bullets, scope and sequence unit 7 and the course-level checks, days.csv days 105 to 116 (every column), and th-g1-design and th-g1-world with their assumes rows. The Day list, ids, parts, days and kinds, the evidence line, the showing (partner class, day 114), the Cn10 option and the check-day minutes all match. As found, the plan had three FIRM faults. Safe use left out days where objects are handled, and it had none of the frame's every-unit rules for voice, sound or flashlights. Both works' rights lines pointed to site home pages marked "browser check", and the mamulengo registration had no date, though the frame asks for one. Field 4 gave the wrong last-use days. All three are fixed, and the plan now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s07.md:111 | FIRM | unsafe | Object rules were listed for days 107 and 110 to 116 only, but children handle class-box objects on days 105 and 108. The frame's every-unit rules (voice rest and no forced loud sound; flashlights LED only, no button battery, no light in the eyes, no flashing) were missing, though days 111 to 114 use "one named light or sound". Tubes had no rule to keep them away from the face | Objects listed for days 105 and 107 to 114 and 116, with "no tube or object held to a face or eye". Added a voice and sound-volume line for days 105 to 116, and the flashlight line for days 111 to 114 and 116 |
| s07.md:18-19, 121, 123 | FIRM | rights, fact | The rights lines pointed to the home pages ich.unesco.org and gov.br/iphan with "exact URL needs browser check" (the pilot rule bars archive home pages). The mamulengo registration had no date or "As of" line, though the frame asks "(as of its date)" | Added UNESCO's Ningyo Johruri Bunraku page (proclaimed 2003, inscribed 2008) and IPHAN's page on the 2015 registration (ten years marked in April 2025), "As of December 2026", both checked. Field 10 now points to them, and the "confirm URLs" to-do is gone |
| s07.md:38-39 | FIRM | fact vs data | Said th-k-design was last used on day 50 and th-k-world on day 51. days.csv day 52 (respond) uses both, and the plan's own rendered table says day 52 | Both lines now say day 52 |
| s07.md:95 | SOFT | error register | Letter A holds two mistakes ("only one thing, or miming a weapon"). UNIT-PLAN asks for one per letter | Split into A and a new letter at the next edit |
| s07.md:29 | SOFT | builds on | Leads with unit 6 and marks only that one "strong". The assumed rows th-k-design and th-k-world (frame Seams) have no strong or weak mark | Lead with the two Seams rows, marked strong, then unit 6 as the frame's "why here" |
| s07.md:55-57 | SOFT | scored work | The scored prop-sketch items are labeled on day 110, but the day 112 critique and day 113 revision are about the drama, not the sketch. The frame and days.csv set it up this way | Let the day 113 revision add a missing label after the critique (see For the layer above) |
| s07.md:67-71 | SOFT | guide | Look-fors 2 to 4 are kept-card and table items, but the day 114 self-check runs on all four | Self-check on look-for 1 only |
| s07.md:15, 21, 110 | SOFT | style | Slash chains ("props/costumes", "own/invented") | Write them out in full sentences |

Counts: 3 FIRM, 5 SOFT.

For the layer above: the frame (unit 7 evidence line) and days.csv day 113 could let groups fix a prop-sketch label after the day 112 critique. That would meet the rule that scored work comes after critique and revision. Suggested day 113 note: "Props touched up only, no new making; after the critique a group may add a missing label to its kept prop-sketch."
For the layers below: the section plan should give day 110's minutes (making with a 6-minute clean-up while the teacher labels six sketches), and carry the flashlight line wherever a real light is used.
For the brief: say that safe use carries the frame's every-unit rules (voice, sound, light) on every day they apply, not only the unit's own hazards column. A rights line needs the exact checked page. A home page with "browser check" fails.

Checked:
- The Day list against days.csv, word for word. The ids, parts and days per id. Kinds, assess days, the retrieval day (106) and its prompt and miss plan. Seams and models carried. The course-level check (unit 7 carried unscored on day 117).
- Minutes on day 114 (3+5+24+3+4=39), day 115 (3+24+4=31) and day 116 (3+5+25+3+4=40).
- That each item's wrong answers sit under a letter that describes them. That the Cn10 option is there and marked the same. The family note (English and Spanish, family yes asked).
- On the web: UNESCO, Ningyo Johruri Bunraku puppet theatre (Japan, proclaimed 2003, inscribed 2008, three puppeteers in view). IPHAN, Teatro de Bonecos Popular do Nordeste, registered 2015 and still marked in 2025. A Correio da Manhã article of 30 October 2026 confirms the 2015 date.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Safe use (line 111): object-check days now cover 105 and 108, with a face and eye rule for tubes; voice and sound-volume line and flashlight line added.
2. Works and sources (lines 18-19, 121, 123): checked UNESCO and IPHAN pages, the 2015 registration date and "As of December 2026" added; the browser-check to-do removed. Field 10's reads line was shortened to stay under the word cap.
3. Field 4 (lines 38-39): last use is now day 52.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.
<!-- read-hashes {"unit:theater-grades-k-to-2:7": {"docs/courses/theater-grades-k-to-2/s07.md": "d74c82a005c4e176"}} -->
