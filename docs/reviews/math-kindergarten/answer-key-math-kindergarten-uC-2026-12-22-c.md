# Blind key read: math-kindergarten unit C, changed items, 2026-12-22 (third report)

Run math-kindergarten-uc-20261222-3. Reader: a fresh Claude worker who wrote, fixed or read no part of this unit. 8 items packed with `--changed`, 8 solved cold, 0 exposed, 0 unsolved.

**Exposure:** none. Opened before reveal: docs/pipeline/briefs/key-read.md, the job file, the delta job files (DELTA.md, COMMON.md), the two directions files, the packet and its pictures, and courses/math-kindergarten/u08-3/d153.md through `view`.

## Result by item

All 8 answers agree with the key.

- sC-E152-T: agrees (ten ones and nine more). A line of nineteen is held as pending with a follow-up ask, which is fair.
- sC-E153-A: agrees, but the scoring has a **blocking** gap, below.
- sC-X154-3: agrees (one).
- sC-X155-1: agrees (any two different pairs for nine). Day 90 does teach that a switched pair repeats.
- sC-X155-3: agrees. The spoken words ask for the drawing, the longer mark and the extra part.
- sC-X155-4: agrees. Any one square face counts, and dots on the card also count.
- sC-X155-5: agrees, with the same **blocking** gap.
- sC-X159: agrees (14, more than ten, any first guess).

## Blocking

**sC-E153-A and sC-X155-5: a wrong answer can score as shown.** The look-for gives "Shown" for two or more measurable attributes and holds back only the child who marks all five pictures. A child who marks how long, how tall and the stripes, or four pictures with the stripes, meets the printed "Shown" line although the stripes were marked as something to measure. The rule should turn on the stripes, not on the count of five. Stage: data (items.csv).
- In `steps` of both rows, change "A child who marks all five pictures, stripes included, is not yet shown:" to "A child who marks the stripes, even with two or more that fit, is not yet shown:".
- In `samples` of sC-E153-A, change "Shown: Two or more measurable attributes of this same box." to "Shown: Two or more measurable attributes of this same box, stripes not marked." In sC-X155-5, change "Shown: Two of length, height, weight, capacity of same object." to "Shown: Two of length, height, weight, capacity of same object, stripes not marked."
- In `samples` of both, change "Not yet shown: marks all five, stripes included;" to "Not yet shown: marks the stripes with others;".

## Small

- sC-X155-5, wrong answer V and its sample say "Only surface color", but the ticket shows stripes. Suggest "Marks only the stripes." Teachers can still match it. Stage: data.

## Not checked

The other items of the unit, and the drawing quality of the pictures. No rule broken except that some allowed files were opened with a shell command and not the Read tool.
