STATUS: PASS
RIPPLE: yes (sections 4.1 to 4.3: field 5 now splits ownership by part, so u04-1.md and u04-3.md were aligned in their own reads; docs/courses/social-studies-grade-1/u04-2.md:24 still says "owned: none (items 1 to 4 belong to section 4.3)" though 4.2 teaches s04-E8 to s04-E16b; the town card lost "People help pay through taxes"; exits 32, 33, 35, 37, 39 now copy the items)
Small-change read of s04.md. The ownership sentence matches the items.csv unit column; exits match s04-X32, X33/X33b, X35/X35b/X35c, X37, X39; dropping the tax sentence removes the s04-E13 giveaway while the paper part still circles the taxes card; the delegate count is withdrawn as sources.csv 37B records two counts (24 and 88). Parent diff empty. No hard fault.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s04.md:55-58 | SOFT | Owner column still says 4.3 for items 1 to 3; read with field 5 it means who runs the sitting | Rename the column "Runs" or list the teaching section when next opened |

Fixed and re-checked
None.
<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:4": {"docs/courses/social-studies-grade-1/s04.md": "be908a9b148575c9"}} -->
