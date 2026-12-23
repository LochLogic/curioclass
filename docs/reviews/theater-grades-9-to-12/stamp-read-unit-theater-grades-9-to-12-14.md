STATUS: PASS
Line: unit theater-grades-9-to-12 14

**This is a small-change read, not a full read.**

## What was read

Every changed place in the diff, then the whole plan once.

## Findings

| Severity | File and line | What is wrong | Exact new words |
|---|---|---|---|
| MINOR | docs/courses/theater-grades-9-to-12/s14.md:202 | On day 433 the student stays in while moments are replayed, "unless the moment is their own." A groupmate's owed moment, on a scene the student does use, may need them as a player or helper. | "unless the moment is their own or their group's." |

Counts: FIRM 0, MINOR 1, NIT 0.

## What was checked

- Line 202 now agrees with line 203 (the same exception for the Enfield company) and with day 431's clock, which plays owed moments first on day 433.
- Safety, line 283: the star stays on washing after glue and paint, the sourced part; found objects are added without a star. Supplies do include found things.
- Spanish note: "otras escenas en su lugar, en cualquier momento" now matches the English "instead, at any time." The rest of the two notes agree.
- No clock is touched, and no words that were needed were cut.

**Sources opened:** none needed: the change states no new outside fact.

unitplan.py check: 0 failures on s14.md.

RIPPLE: none

<!-- read-hashes {"unit:theater-grades-9-to-12:14": {"docs/courses/theater-grades-9-to-12/s14.md": "957ad51fba6c12f6"}} -->
