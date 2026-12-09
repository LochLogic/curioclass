STATUS: FAIL
Line: unit music-grades-k-to-2 01 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/music-grades-k-to-2/stamp-read-music-grades-k-to-2-s01-unit.md) found 3 FIRM. The fixes were made in the unit plan in the same change and are re-checked in music-grades-k-to-2-s01-unit-final-recheck.md. The full read follows.


Read docs/courses/music-grades-k-to-2/s01.md in full, including the plan_facts.py view, against the frame's unit 1 row and the lines that name unit 1, the scope's unit 1 section and its course-level checks, days.csv days 1 to 18 (all columns) and days 37 and 49 where unit 1 is sampled, the mu-k-read and mu-k-respond rows, the words-file lines for the four ids, and the arts context pages. Day span, kinds (9, 3, 4, 1, 1), ids per day, the day 17 end-of-unit assessment, the samples on days 37 and 49, the models carried and the showing all match the layers above. The three things are present and sound. As found, the read had 3 FIRM: one claim about the song's origin that the sources do not support, wrong answers filed under error letters that do not describe them, and singing and stick days left out of the safe-use lines. All three are fixed in s01.md and the plan passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s01.md:21 | FIRM | fact | "Kye Kye Kule" is called a "traditional Akan" song. Published accounts differ: one Ghanaian account calls it a Ga game, and the frame says only "taught as from Ghana". | Done: "taught as from Ghana, a traditional children's call-and-response game song; published accounts differ on which Ghanaian people first sang it". |
| s01.md:44-45, 84-90 | FIRM | key | Wrong answers are filed under letters that do not describe them. "Copies a neighbor's sign" is filed under D (no musical reason), "speeds up on louder notes" under B (high taken for loud), and "waves hand randomly" under C (shouting). | Done: added E (copying a neighbor's sign), F (rushing the beat when the music gets louder) and G (the hand not following the tune's direction), and refiled the three wrong answers under them. |
| s01.md:101 | FIRM | safety | The safe-use lines leave out days that need them. The voice rules skip singing days 12, 14, 15 and 18, the stick rules skip days 13 to 15 and 18, and the space rule skips days 14, 15 and 18. The frame's rule "no drum near a child's ear" is missing although the unit lists a hand drum. | Done: extended the day lists and added "hand drum and sticks never near a child's ear". |
| s01.md:35 | SOFT | consistency | "Start-of-year check: none needed; retrieval only." Unit 1 has no retrieval task, because year K assumes nothing. | "Start-of-year check: none; year K rows assume nothing, so there is no readiness check and no retrieval." |
| s01.md:19, 110-113 | SOFT | rights | No recording of Haydn's second movement is named. The three recordings on IMSLP are marked "Non-PD US", so they cannot be used. Field 10 does list the recording as still to make. | Name a recording that is public domain or openly licensed in the US, and give its page, before day 1 is written. If none is found, the work card describes the movement and the teacher plays only the opening tune on a found instrument. |
| s01.md:20, 111 | SOFT | source | The dùndún is linked only to the home pages of si.edu and metmuseum.org. Day 8 needs a listening page. | Link Smithsonian Folkways, "Drums of the Yoruba of Nigeria", https://folkways.si.edu/drums-of-the-yoruba-of-nigeria/world/music/album/smithsonian (track "Yoruba dundun players"), described and linked, not copied. |
| s01.md:105-107 | SOFT | family note | "Families leaving out this unit or singing ... (all four ids unclaimed)" mixes two cases. Leaving out only the singing leaves no id unclaimed, since every item can be done by body signs, patting or talk. "Students 18 or older" does not apply in kindergarten. | Name the four ids only for leaving out the unit. Drop the clause about students 18 or older, in both languages. |
| s01.md:7, 3 | SOFT | pipeline note | The proposed section breaks note ("for the lead") and the skeleton comment are pipeline notes left in the plan. | Move the breaks to the pull request. Delete the skeleton comment. |
| s01.md:44 | SOFT | item | The table item does not say that the sung pairs are new to the unit. Children in a group of five can see each other's signs. | Add: "new pairs not sung in class; each child shows in turn with eyes on the teacher". |
| s01.md:16 | SOFT | wording | The Parts line lists fluency day 9 as a "study" day for MU:Pr4.2.Ka. Slash chains ("high/low") appear throughout. | Write "practice day 9". Write the pairs in words. |

Counts: 3 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: section breaks proposed for the 18-day unit (days 1 to 9 and days 10 to 18). They follow days.csv and are for the lead's call. The day 17 item pages should use new sung pairs and a recording named on a checked page.
For the brief: plan-arts.md should say: (1) file each wrong answer only under a letter whose text describes it, adding a letter rather than reusing a near one; (2) in safe use, list every day that sings, plays or moves, checked against the day list, including the check and respond days; (3) for traditional songs, keep the frame's hedged origin ("taught as from Ghana") unless a source settles the people.

Checked:
- Header kinds and Day list against days.csv; ids per day; day 17 assessment; days 37 and 49 samples; models carried; showing on day 16.
- Each item against its words-file line and the error register; look-fors (none judge talent, speed, neatness, effort, identity or comparison); timing of day 17 (3 + 5 + 4 + 24 + 4 = 40 minutes).
- Web: "Kye Kye Kule" origin and game use (languagehat.com/kye-kye-kule, pancocojams 2012 post: a game song with no sacred use; the people of origin are disputed, Akan or Ga); Haydn No. 94 recordings on IMSLP (three, all "Non-PD US"; composed 1791); Smithsonian Folkways dùndún tracks; the Met dùndún object page (no audio, image restricted).
- unitplan.py check: PASS on s01.md before and after the fixes.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:21: the "Kye Kye Kule" origin is now hedged as the frame words it.
2. s01.md:44-45 and the error register: added letters E, F and G and refiled three wrong answers.
3. s01.md:101: the safe-use day lists now cover every singing, stick and moving day, and the drum-near-ear rule is added.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-k-to-2:1": {"docs/courses/music-grades-k-to-2/s01.md": "b209177e36501735"}} -->
