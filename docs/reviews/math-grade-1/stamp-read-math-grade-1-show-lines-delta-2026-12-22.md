STATUS: PASS
Small-change read of 39 math grade 1 days

## Changed

39 days (7 to 15, 69, 74 to 81, 96 to 109, 111 to 117). All gained `Show: boards` in Together; days 9, 11, 12, 13, 79, 96, 100, 111, 112, 113, 115, 116 and 117 also gained `Show: say together. Re-model if many miss.` in Teach. Day 81 moved card 8 to side 2 and re-timed the two sides. The rest are small wording trims.

## Verdict

Pass after three fixes. I read the whole diff, the Show rules in ENGINES.md, the Teach part of every day that gained a Teach Show line, and the Together text (in the diff, or in the day file for most days where the diff cut it short). Every Show term is on the closed list. In Together, children write or draw on boards and the teacher acts on what is held up. In Teach, two choral checks sat on open "take two ideas" questions and were moved. The trimmed teacher lines keep their meaning and their numbers are right.

The lesson.py check was started on days 81, 96 and 111 but gave no result in the time allowed, so it is not claimed here.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| courses/math-grade-1/u05-1/d096.md:28 | FIRM | `Show: say together` sat on "When do we make a new ten?", which takes two ideas and is answered on day 100: no shared answer to say or re-model | Moved to "How much is each strip?" (Expect: ten) at line 34, same Teach |
| courses/math-grade-1/u06-1/d111.md:34 | FIRM | `Show: say together` sat on an open opening question (take two ideas), before anything was modeled | Moved to "Where must the ends meet?" (Expect: on one start line) at line 42, same Teach |
| courses/math-grade-1/u04-3/d081.md:48 | FIRM | Side 1 work is now seven minutes, but the small group still ran eight minutes before side 2 is read | Small group now seven minutes: four, then a three-minute retry |
| courses/math-grade-1/u04-3/d081.md:132 | SOFT | Cards 7 and 8 lost their small fix box; the other cards keep one. The blank in the number sentence still takes the answer | none; check the page fit before restoring |
| courses/math-grade-1/u01-3/d012.md:42 | SOFT | The expected answer has two parts, hard to say in one voice | none |
| courses/math-grade-1/u06-2/d116.md:44 | SOFT | The expected answer is a long sentence for a choral reply | none |
| courses/math-grade-1/u06-2/d117.md:42 | SOFT | The choral check comes before any model, so "re-model" has little to return to; the answer is short and the teacher states it next | none |

RIPPLE: none

## For the lower layers

A `Show: say together` line belongs on a question with one short answer, never on a "take two ideas" question.

## Fixed and re-checked

Days 81, 96 and 111: edited in the day file and the changed lines read again in place. On day 81 the solo part still adds to 21 minutes (2 + 7 + 2 + 8 + 2).

<!-- read-kind delta -->
<!-- read-hashes {"day:math-grade-1:7": {"courses/math-grade-1/u01-2/d007.md": "41dbf5f9c0b1053d"}, "day:math-grade-1:8": {"courses/math-grade-1/u01-2/d008.md": "6a36e86c39ae95f3"}, "day:math-grade-1:9": {"courses/math-grade-1/u01-2/d009.md": "77302da61a2daf55"}, "day:math-grade-1:10": {"courses/math-grade-1/u01-2/d010.md": "ec1dc6d7861d1992"}, "day:math-grade-1:11": {"courses/math-grade-1/u01-3/d011.md": "b0bf9c74c7a07d16"}, "day:math-grade-1:12": {"courses/math-grade-1/u01-3/d012.md": "51cda434279ca719"}, "day:math-grade-1:13": {"courses/math-grade-1/u01-3/d013.md": "9d52100f923e67d6"}, "day:math-grade-1:14": {"courses/math-grade-1/u01-4/d014.md": "f791b8b9e2838277"}, "day:math-grade-1:15": {"courses/math-grade-1/u01-4/d015.md": "7b5ff22816da90fa"}, "day:math-grade-1:69": {"courses/math-grade-1/u04-1/d069.md": "14c75d01443651d6"}, "day:math-grade-1:74": {"courses/math-grade-1/u04-2/d074.md": "9229e92d56d0491f"}, "day:math-grade-1:75": {"courses/math-grade-1/u04-2/d075.md": "5b88fa0791913912"}, "day:math-grade-1:76": {"courses/math-grade-1/u04-2/d076.md": "c904363ba64f6e64"}, "day:math-grade-1:77": {"courses/math-grade-1/u04-2/d077.md": "be5bd48bd2001336"}, "day:math-grade-1:78": {"courses/math-grade-1/u04-2/d078.md": "2665e1f79db6f96e"}, "day:math-grade-1:79": {"courses/math-grade-1/u04-3/d079.md": "baf931c23e97047b"}, "day:math-grade-1:80": {"courses/math-grade-1/u04-3/d080.md": "ee4d067796470834"}, "day:math-grade-1:81": {"courses/math-grade-1/u04-3/d081.md": "383f0bfba8e3e9bf"}, "day:math-grade-1:96": {"courses/math-grade-1/u05-1/d096.md": "f1799276e7379618"}, "day:math-grade-1:97": {"courses/math-grade-1/u05-1/d097.md": "6e2574a7d07d2812"}, "day:math-grade-1:98": {"courses/math-grade-1/u05-1/d098.md": "12a0c92a1ead1cd8"}, "day:math-grade-1:99": {"courses/math-grade-1/u05-1/d099.md": "89c2915dfdd7dd36"}, "day:math-grade-1:100": {"courses/math-grade-1/u05-2/d100.md": "4a340b2baff4ccf7"}, "day:math-grade-1:101": {"courses/math-grade-1/u05-2/d101.md": "5f6042fdbae12b40"}, "day:math-grade-1:102": {"courses/math-grade-1/u05-2/d102.md": "7c0da17cf0c36020"}, "day:math-grade-1:103": {"courses/math-grade-1/u05-2/d103.md": "dad58e29219929b3"}, "day:math-grade-1:104": {"courses/math-grade-1/u05-3/d104.md": "a3cede72af688067"}, "day:math-grade-1:105": {"courses/math-grade-1/u05-3/d105.md": "3fc530fce4941bc9"}, "day:math-grade-1:106": {"courses/math-grade-1/u05-3/d106.md": "532e784a2e79f851"}, "day:math-grade-1:107": {"courses/math-grade-1/u05-3/d107.md": "6cb4f595db8ee955"}, "day:math-grade-1:108": {"courses/math-grade-1/u05-4/d108.md": "c9268287c56cad08"}, "day:math-grade-1:109": {"courses/math-grade-1/u05-4/d109.md": "f9f483041e48c164"}, "day:math-grade-1:111": {"courses/math-grade-1/u06-1/d111.md": "d451d74006fdcd21"}, "day:math-grade-1:112": {"courses/math-grade-1/u06-1/d112.md": "d4df536e9414ea2b"}, "day:math-grade-1:113": {"courses/math-grade-1/u06-1/d113.md": "a58d16c6dfb524c0"}, "day:math-grade-1:114": {"courses/math-grade-1/u06-1/d114.md": "27089cc40805b147"}, "day:math-grade-1:115": {"courses/math-grade-1/u06-2/d115.md": "7a8973b175029111"}, "day:math-grade-1:116": {"courses/math-grade-1/u06-2/d116.md": "bfeb98b9c46d7e81"}, "day:math-grade-1:117": {"courses/math-grade-1/u06-2/d117.md": "0734f26efdebb36c"}} -->
