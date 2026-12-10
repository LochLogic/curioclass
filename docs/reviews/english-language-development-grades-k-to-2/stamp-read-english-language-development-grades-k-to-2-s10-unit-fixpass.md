STATUS: PASS
Line: unit english-language-development-grades-k-to-2 10

Read s10.md (Sound and light, days 227 to 245) in full with plan_facts.py, against the frame's unit 10 row, seams, models carried, course-level check and cross-subject lines; the scope and sequence unit 10 section; days.csv rows 227 to 245; progression rows g1-sc-explain, g1-si-explain, k-sc-explain and k-si-explain; APPROACH, lens, UNIT-PLAN fields, and the three WIDA codes. To confirm facts I opened the host science grade 1 pages the plan cites (u04-1 d031, u04-2 d032 and cards-motion-sequence, u05-1 d038). The day list matches days.csv word for word. Span, kinds (7/3/6/2/1), codes, retrieval on 228, withdrawal (5 and 6 after 233 and 236; light from 239, school day 79), check days, respond day, safety controls and the grade 2 handoffs (341, 360, 380, 386) agree, and every minute plan adds to 30. Two FIRMs. (1) The end-test game item 3b reused day 228's taught rule and reason word for word, so a remembered answer passed it (UNIT-PLAN rule 4). Fixed. (2) days.csv 229, 234, 243 and 244, the frame's unit 10 row and the g1-sc-explain progression note all name a "make the drum louder" test and rice jumping on a drum. Host science grade 1 has neither: it has the free-or-held stopping test (day 31) and sealed rice over a speaker (day 32). The plan correctly uses those, so it contradicts the layer above on those days. This cannot be fixed in the unit plan, so the read stays FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:66, 77, 81-83, 118 | FIRM | check reuses taught answer | The 3b *Find a match* rule "Pass the pile after one card" and its reason repeated the day 228 model "Pass the pile so the next player gets a turn". The level 3 and 4 "seen" sample was that model sentence. | Done: the new rule is "Put the pair in the done tray" and the question "Why do we put the pair in the done tray?" The key and the three entry-point samples are rewritten (the reason is that nobody picks the pair again, or that we can see how many are finished). Error E now reads "Says a later step, such as passing the pile or using the tray, before taking and matching a card." |
| s10.md:12, 51, 57-58, 65, 100 | FIRM (layer above, unfixed) | host fact | The plan departs from days.csv 229 ("How can we make the drum louder?", "rice jumping on the drum"), 234 ("Compare two ways the class made the drum louder"), 243 ("rice jumping on a drum") and 244 ("say which way worked better"). It uses the drum free or held after a tap, and rice on the speaker. The host has no louder test and no rice on a drum (grep of courses/science-grade-1/u04-1 and u04-2; d031 and d032). | Needs the layer above changed; see below. No plan change, because following the rows would cite host records that do not exist. |
| s10.md:65-66 | SOFT | time (tight) | 3a gets about 35 s and 3b about 25 s per child. Reading the three steps and the two-part question takes about 15 s of the 25. Realistically each child takes 65 to 70 s, so 15 children take 16 to 17 minutes against a 15-minute slot. | Say the overflow comes from the 6 finish minutes on 244 and the 3 collect minutes on 243, or put the *Find a match* steps on a picture card the child already holds. |
| s10.md:122-126 | SOFT | time | No minute outline for teaching days or the 4-step exit (s09 gives one). | Add a line such as "Teaching days: 3 open, 6 model, 9 tell and ask, 8 practice, 4 exit (partners in parallel; the teacher hears a planned third)." |
| s10.md:124 | SOFT | check | The written feedback cue "Show what both ways changed", given before the 244 revision, hands children the item 2 key (both ways lit the toy). | Use a neutral cue: "Show what changed between the boxes." |
| s10.md:58 | SOFT | one ask | Item 2 carries four asks: draw the chain, say what changed, tell three looks, and compare. | Keep the draw-the-chain ask and the compare ask, and turn the "tell the three looks" ask into a look-for. |
| s10.md:57 | SOFT | one ask | 1d asks for two causes (light and drum) in one item. | Split it into 1d (toy) and 1e (drum). |
| s10.md:154 | SOFT | source | The "course logic model" link goes to the frame's course in brief, which is not a logic model. None exists for this course yet. | "The course logic model (C16) is still to make." Drop the link. |
| s10.md:35 | SOFT | fact | "Science Explain returns at the grade 1 year-end check on 296 to 297": SC Explain is on 296 only (the 297 talk task is the narrate retell). | "...on 296, respond 298." |
| s10.md:38, 51 | SOFT | no-prep run | The fallback "a dated box record from an earlier grade 1 class" may not exist in a first year. "Leave the relevant evidence open if no genuine record exists" leaves the check content undecided. | Name the fallback as the host day 38 class record sheet. Once the layer above is fixed, state "use the sealed-rice record from the speaker test (day 32)" and drop the hedge. |

Counts: 2 FIRM, 8 SOFT.

For the layer above:
- days.csv day 229 goal: replace '("How can we make the drum louder?") and the observations from its records (rice jumping on the drum)' with '("Does holding it still stop the sound?") and the observations from its records (the drum top left free or gently held; rice on the covered speaker)'.
- days.csv day 234 goal: replace "Compare two ways the class made the drum louder and say which worked better." with "Compare the drum tapped and left free with the drum tapped and gently held, and say which kept sounding."
- days.csv day 243 goal: replace "(rice jumping on a drum; a toy seen and unseen in a box)" with "(a drum top free or held after a tap; a toy seen and unseen in a box)".
- days.csv day 244 goal: replace "say which way worked better" with "say which try kept sounding".
- frame.md unit 10 row: replace "(two ways to make the drum louder; opening the flap or shining a flashlight through a hole)" with "(the drum top left free or gently held after a tap; opening the flap or shining a flashlight through a hole)", and "(rice jumping on a drum; a toy seen and unseen in a box)" with "(a drum top free or held after a tap; a toy seen and unseen in a box)".
- data/progressions/eld.csv g1-sc-explain notes (owner's OK first): replace "two ways to make the drum louder" with "the drum top left free or gently held after a tap".
For the layers below: none (no section plan files for unit 10 yet; unitplan.py names no uNN file for this unit).

Checked:
- Day list copied word for word from days.csv (checked by script); span 227 to 245, school days 67 to 85, weeks 14 to 17, kinds count.
- Codes and skills per day, check days 243 and 244, retrieval 228 (k-si-explain last 113, k-sc-explain last 138), no readiness check.
- Withdrawal (cause chain to 240, frames for 5 and 6 after 233 and 236, 3 and 4 and 1 and 2 cloze off from 242, word bank kept), light only from 239 (school day 79).
- Seams: mid-year check carried unscored (246 to 248), year-end 296, grade 2 retrievals on 341, 360 and 380, and the claim on 386.
- Host facts against science grade 1 days 31, 32 and 38: the free and held stopping test, sealed rice over a speaker, the three box looks. The plan's facts are right.
- End-test parts: each part of both SC ids and the SI id has an item, with keys, error letters and look-fors with two samples per entry point.
- Minutes: retrieval 2+4+4=10; day 243 2+8+2+15+3=30; day 244 3+3+15+6+3=30; day 245 3+9+9+6+3=30; marking 30+20 minutes. No re-timing was made; the sums were re-added after the fix and are unchanged.
- Safety (sound at classroom level by an adult, no light in eyes, apparatus left with the host) and sensitivity (home languages, no personal stories, no translating, regla and vibrar notes).
- APPROACH fields 2 to 10; family note in English and Spanish; links resolve (courses/science-grade-1/...), with no tracking parameters.
- unitplan.py check: PASS on s10.md.

Late leans:
- g1-sc-explain on science:s1-see-with-light (week 16, during the unit; overlap note): (d). It stands as written: days 227 to 238 are sound only, and light opens on 239 (school day 79), the day the host's light unit opens, with a fallback record.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s10.md lines 66, 77, 81 to 83 and 118: the end-test game item 3b now uses a new rule (the done tray) with a new reason; the key, the samples and error E are updated. No minutes were changed.
2. Not fixable in the unit plan: the host-test wording in days.csv, the frame and the progression (see For the layer above).
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS. The layer-above FIRM is fixed: days.csv 229, 234, 243 and 244, the frame unit 10 row and the g1-sc-explain note now name the host's free-or-held drum test and the covered-speaker rice (stamp-read-english-language-development-grades-k-to-2-above-fixpass.md), and the Day list rows 229, 234, 243 and 244 are copied word for word from the new goals.

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:10": {"docs/courses/english-language-development-grades-k-to-2/s10.md": "a0f93beb0755f431"}} -->
