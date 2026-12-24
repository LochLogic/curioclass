STATUS: PASS
Line: unit dance-grades-9-to-12 18

**This is a small-change read.** I compared before.md with the live s18.md myself, read the plan whole, and traced day 577 and *Café Müller* through every line that names them.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:159 | SOFT | family note | "may swap it for a Unit 15 dance": Unit 15 has two dances (*River*, *Rooms*), but field 5 gives a task for *River* only. "It" also follows a sentence whose subject is the review. | "may swap the work for *River* (Unit 15);" |
| s18.md:161 | SOFT | family note, Spanish | Same point. "cambiarla" reads as changing "una reseña" (the review), the nearest feminine subject. | "pueden cambiar la obra por *River* (Unidad 15);" |
| s18.md:12 | SOFT | leave-out trace | The closing claim says the work is "informed by *Café Müller*", which is not true of a student who left it out. | "informed by *Café Müller* (or *River*)." |
| s18.md:94 | SOFT | leave-out trace | The student is away from the class talk on day 577, and the hook (line 10) ends with the class hearing the compelling question. Nothing brings the student back for it. | Add after "marked the same.": "The student rejoins the class for the compelling question." |

Counts: 0 FIRM, 4 SOFT.

All four swaps are in `tmp/r2-dance18/fix1.py <in> <out>`. Tested on a copy (out1.md): checker functions return no problems, 1,600 counted words, exactly at the cap.

For the layer above:
- Unit 15 day 443 already asks how *River*'s water site shapes pacing and audience framing. The day 577 leave-out question (two ways the site shapes staging) is close to it, so a Unit 15 student partly repeats an answer. The class also meets its work a second time, so I did not mark it.
- *Café Müller* as a "found space" work comes from frame.md and days.csv. It premiered on an opera house stage with a designed set. This is older than these changes.

For the layers below:
- The *River* card should carry enough for two staging answers. The page s15.md cites supports two: travel follows the current ("downstream" set by the site), and a floating driftwood sculpture. Two reviews reposted on the same site add an audience seated around or above the water.

Checked:
- Warning: "a review of *Café Müller* describes a man repeatedly dropping a woman" is the same in s13.md and s18.md in all three places, apart from s13's "(day 367)" tag. s13's "Students read printed cards and no nudity is shown" is not carried; s18 says "watched/read only" and that the teacher previews any link.
- totaltheatre.org.uk page opened (200): a woman throws herself into a man's arms, he drops her, and they repeat it faster and faster. The warning is true to it.
- "No content note needed" is gone in English and Spanish. The two notes match on the warning, the swap and the days.
- *River* task: same id as day 577 (`DA:Pr6.1.IIIa`), a real outdoor site work, so it answers the question.
- *River* content note: none found to be needed. The artists' page and two 2011 reviews describe slow movement in water, with Eiko in a robe or dress. Wikipedia says many of the pair's works contain nudity; no page I opened says so of *River*.
- Every *Café Müller* line: 5, 10, 12, 20, 25, 94, 101, 159, 161, 165, 167, 173. Only day 577 uses the work; no sample, scored item or later goal-map row names it.
- Cuts: the stop cue is still in lines 13, 155 and 159; chairs and closed eyes in 20, 25 and 173; the three reassessed ids in 14 to 17; the unread safety PDFs in 165. The safety summary cut from line 166 is held in lines 25 and 155. Nothing real was lost.
- Day list unchanged. No em dashes.

Not checked:
- The 1995 New York Times review of *River* (the PDF gave only its title as text).
- Recordings of either work: I read pages only.

unitplan.py check: PASS for s18.md, 1,599 counted words.

<!-- read-hashes {"unit:dance-grades-9-to-12:18": {"docs/courses/dance-grades-9-to-12/s18.md": "3b004c91c0a0c5be"}} -->
