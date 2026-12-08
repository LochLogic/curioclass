STATUS: PASS
RIPPLE: none

Small-change read of section 6.2. Own diff: the X78 and X78b keys and the unit plan's ownership line and X78 wrongs. The parent diff is the same s06 change as for 6.1. The ownership line now agrees with s06: item 2 (s06-E8 to s06-E10) is owned by 6.3 and draws on day 76. X78b's "added" wording matches the plan. One FIRM, fixed. The diff changed the plan's X78 wrongs for card 1 and card 2 to "no letter, another group's card; not yet seen". But wrongs.csv (lines 642 and 643) and the key built from it score both as error L. So the plan contradicted the ledger on how those wrongs are scored. The plan was put back to (L), to match the ledger.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/u06-2.md:38 | FIRM | X78 cards 1 and 2 were tagged "no letter" in the plan, but wrongs.csv and key-exits-76-78.md tag them L. | Done: "Wrong: The token is on card 1 (L); The token is on card 2 (L); The token is on card 4 (H)." |
| docs/courses/social-studies-grade-2/u06-2.md:55 | SOFT | The L row's wrong example ("The nation was here long ago") is narrower than the ledger's new gloss for X78 cards 1 and 2 (another group's card chosen, the living nation's addition today not seen). The repair still fits. | Widen the L row's wording at the next full read if wanted. |
| docs/courses/social-studies-grade-2/u06-2.md:11 | SOFT | "No sources.csv rows exist for this course yet" is stale. This was there before the diff. | Reword at the next full read. |

For the lower layers (for the lead):
- wrongs.csv s06-X78 rows 642 and 643: if the fixer meant "no letter" for cards 1 and 2, that is an item-level call for the ledger, and the plan would follow it. As things stand, the plan follows the ledger.

Fixed and re-checked:
- u06-2.md:38 now agrees with wrongs.csv and key-exits-76-78.md. unitplan.py check: PASS for all 32 plans. printday.py check: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-2:6.2": {"courses/social-studies-grade-2/u06-2/blank-dated-strip.md": "a0460b044bfca230", "courses/social-studies-grade-2/u06-2/cards-bag-or-person.md": "dd7542e30af8c20b", "courses/social-studies-grade-2/u06-2/cards-exits-76-78.md": "8d66ca192c962be7", "courses/social-studies-grade-2/u06-2/cards-ines-tavo.md": "43170eb468fcdc05", "courses/social-studies-grade-2/u06-2/cards-language-today.md": "18767aabd21b736a", "courses/social-studies-grade-2/u06-2/cards-repairs-77-78.md": "72f17086c36e6b4b", "courses/social-studies-grade-2/u06-2/cards-strip-events-day-76.md": "e9b240f920b4ad62", "courses/social-studies-grade-2/u06-2/cards-tavan-pell.md": "8e7915ebd98748f7", "courses/social-studies-grade-2/u06-2/cards-town-day-78.md": "ed4ce1f53edf3fbe", "courses/social-studies-grade-2/u06-2/key-exits-76-78.md": "70013454bb82837d", "courses/social-studies-grade-2/u06-2/opener.md": "526a4f0c3055996a", "docs/courses/social-studies-grade-2/u06-2.md": "98b38fbcec9469ca"}} -->
