STATUS: PASS
RIPPLE: none

# World Geography I, day 98: small-change read at ff23959fc (2026-12-22)

## FIRM

None.

## SOFT

None on the day page.

## For the lower layers and the shared sheets

These do not count against this node.

- `courses/world-geography-and-ancient-civilizations-i/u07-4/key.md and items.csv, s07-E3-2`
  Now: "Card P’s words copied word for word earn no credit, the note above the quote too."
  Use: "Words copied from Card P earn no credit. That includes the note above the quote."
  Why: the last phrase has no verb. The ruling itself is right: the note "They disagreed about some practices" would otherwise pass as an answer.
- `items.csv s07-E6-4 and u07-4.md, 6.4`
  Now: "Tell one way that it changed by place or time."
  Use: "Tell one way that this changed from place to place or over time."
  Why: optional. "It" and "changed by place" are harder for grade 6 than they need to be. The key stays true.
- `docs/courses/world-geography-and-ancient-civilizations-i/u07-4.md, field 6 and the day 98 plan (two places), and s07.md, day 98 paragraph`
  Now: "1,033 words"
  Use: "1,035 words"
  Why: item 2.3 grew by two words. I counted 389 on the student page, not 387. Change "387 on the student page" and "387 of them on the student page" to 389 as well. Reading stays 8.6 minutes.

## What I read

The diff in the footer, the change to the layer above, commit ff23959fc, and each changed line in place with every other copy of it.

The day page's own change is line-height 1.14 to 1.13. I printed day 98 with scripts/print_check.py and it passed, so the longer 2.3 and 6.4 still fit on their sides. Both new questions read well on the page and keep the same number of answer lines. The stem of 6.4 now asks for the two parts that the key scores. Minutes and print counts did not change.

## Not checked

I did not solve the changed keys blind; another agent does that. I did not run gate.py, print on paper or open outside sources. I edited no course file.

## Hashes

Checked again when this report was written: 1 of 1 match the files.

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:98": {"courses/world-geography-and-ancient-civilizations-i/u07-4/d098.md": "f17707e3afc10545"}} -->
<!-- read-kind delta -->

{"brief": "A small-change read. The node was read and passed (docs/reviews/world-geography-and-ancient-civilizations-i/stamp-read-stamp-read-wg-s74-days-final.md). Read only what changed: its own diff and the diff of its parent since it was read. Answer: STATUS: PASS or STATUS: FAIL (hard faults only, AGENTS.md; a disagreement with a layer below is listed under \"For the lower layers\", never failed), then RIPPLE: none (nothing below this node is affected) or RIPPLE: yes (name what below needs a look). Keep the read-hashes and read-kind footers.", "diff": "--- courses/world-geography-and-ancient-civilizations-i/u07-4/d098.md (read)\n+++ courses/world-geography-and-ancient-civilizations-i/u07-4/d098.md (now)\n@@ -94,5 +94,5 @@\n ### Side 1\n \n-<style>body.student:not(.large) .side { font-size: 12pt; line-height: 1.14; } body.student:not(.large) h1 { margin: 0 0 .15em; font-size: 16pt; } body.student:not(.large) .side p { margin: .07em 0; } body.student:not(.large) .side .blank[style*=\"24.3em\"] { width: 100% !important; }</style>\n+<style>body.student:not(.large) .side { font-size: 12pt; line-height: 1.13; } body.student:not(.large) h1 { margin: 0 0 .15em; font-size: 16pt; } body.student:not(.large) .side p { margin: .07em 0; } body.student:not(.large) .side .blank[style*=\"24.3em\"] { width: 100% !important; }</style>\n \n **I can explain origins and relationships with unfamiliar evidence.** (Set 2, one side only)\n", "drift": 0.0, "footer": "<!-- read-kind delta -->", "kind": "delta", "nodes": {"day:world-geography-and-ancient-civilizations-i:98": {"courses/world-geography-and-ancient-civilizations-i/u07-4/d098.md": "f17707e3afc10545"}}, "parent_diff": "--- docs/courses/world-geography-and-ancient-civilizations-i/u07-4.md (read)\n+++ docs/courses/world-geography-and-ancient-civilizations-i/u07-4.md (now)\n@@ -51,5 +51,5 @@\n Shape: 2.2 match three lines to two leaders. Reserve this list.\n \n-2.3 \"Why did Moses matter in this account?\"\n+2.3 \"Why did Moses matter in the Hebrew Bible\u2019s account?\"\n \n Shape: 2.3 give one reason a leader mattered. Reserve this item.\n@@ -123,5 +123,5 @@\n Shape: 6.3 explain a spread by links. Reserve this item.\n \n-6.4 \"How did Roman officials treat Christians before Constantine, and was it the same in every place and time?\"\n+6.4 \"How did Roman officials treat Christians before Constantine? Tell one way that it changed by place or time.\"\n \n Shape: 6.4 describe a policy that varied. Reserve this item.\n--- courses/world-geography-and-ancient-civilizations-i/u07-4/key.md (read)\n+++ courses/world-geography-and-ancient-civilizations-i/u07-4/key.md (now)\n@@ -32,5 +32,5 @@\n **s07-E3-1** Let each person decide. Accept any answer about living with the difference or being sure for oneself. Card P\u2019s last sentence copied word for word earns no credit. (U)\n \n-**s07-E3-2** They did not all keep the same special days. Paul\u2019s sentences copied word for word earn no credit. (H)\n+**s07-E3-2** They did not all keep the same special days. Card P\u2019s words copied word for word earn no credit, the note above the quote too. (H)\n \n **s07-E3-3** What every Christian did. Accept any true limit, such as which side was larger or whether a belief is true. (L)\n@@ -58,5 +58,5 @@\n **s07-E6-3** People like Paul traveled, taught and sent letters. Accept travel, letters or trade routes and roads. Card P\u2019s words copied alone earn no credit. (AE)\n \n-**s07-E6-4** Some punished or killed them. It was not the same everywhere or all the time. Score two parts, the punishment and the change by place or time. Accept for the second part any true limit, such as an emperor who told officials not to look for Christians. (Q)\n+**s07-E6-4** Some punished or killed them. One emperor told officials not to look for Christians, so it was not the same all the time. Score two parts, the punishment and the change by place or time. Accept for the second part any true change by place or time. Saying only that it changed earns nothing for the second part. (Q)\n \n **s07-E7-1** He lived in Galilee under Roman rule. He taught people to love their neighbors. Score each sentence. Accept Judaea, Jewish community or Rome ruled. Accept love God, or give to God what is God\u2019s. (F)\n@@ -80,5 +80,5 @@\n **s07-E10-2** H is at 622 CE, inside the bar. Judge the H against the student\u2019s own bar. It belongs near the end. (X)\n \n-**s07-E10-3** They believe it is God\u2019s message. (Y)\n+**s07-E10-3** They believe it is God\u2019s message. \u201cIt is their scripture\u201d alone earns no credit, because the belief that it is God\u2019s message is the reason asked for. (Y)\n \n **s07-E10-4** Profession of faith is d, prayer is a, giving is f, fasting is b, pilgrimage is c. Score each one. (AD)\n", "what": "a small-change read of day:world-geography-and-ancient-civilizations-i:98"}

<!-- read-kind delta -->

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:98": {"courses/world-geography-and-ancient-civilizations-i/u07-4/d098.md": "f17707e3afc10545"}} -->
