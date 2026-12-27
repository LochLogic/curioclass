STATUS: FAIL
Line: section world-history-i 5.1

I read the full section plan, all ten non-day pieces, the unit plan, the relevant course rules and the supporting data. The historical sequence is coherent, and the three exits require distinct applications of the learning. One FIRM remains. The section drops the comparison chart that the unit plan assigns to day 65. The section needs a fix before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-1.md:84-86`, `study-65.md:26-33` | FIRM | lost | `s05.md:126` requires practice that “Compares monastery copying and early universities in a chart by place and purpose.” The chart contains only Fez, Bologna, Paris and Oxford. The teacher discusses monastic copying separately, and `s05-P65-2` never asks students to put it into the comparison. The comparison across the two kinds of institution first becomes compulsory on E65. | Add a monastery row to the chart. During Teach, model entering hand copying and preservation under purpose, with an unknown date where the account supplies none. Have students compare that row with one teaching community during independent work. Retain all four existing rows and the unseen exit label. Update `s05-P65-2` accordingly. |
| `u05-1.md:22-32` | SOFT | content | The three exit prompts are paraphrases of the actual stems in `items.csv:553-555`. E65 in particular omits the separate instruction to explain what the dates establish. The substantive requirements survive in the surrounding prose. | Use the exact three CSV stems in field 3, retaining the instructional commentary separately. |
| `u05-1.md:72,90`, `hard-to-see.csv:60-61` | SOFT | other | The first two hidden ideas differ in wording from their data rows. The meanings are compatible. | Use “A translator can face a new problem” and “Teaching can precede formal organization” in the plan. |
| `sources.csv:392`, `u05-1.md:30-32` | SOFT | content | `U5-0` says `teach` on days `66 73`, although its own note and `s05.md:69-71` reserve this selection for E66. The actual section keeps it unseen until the ticket. The data classification could mislead a later writer. | Set `use` to `exit` and `days` to `66` for this selection. Keep the reservation note. |
| `u05-1.md:127`, `sources.csv:429,435` | SOFT | other | The outstanding source check is described as Oxford, although Gillard is now checked in the register and supports the nonreserved account. The Library of Congress entry remains marked `browser check`. | Replace the Oxford reminder with the outstanding Library of Congress browser check. Preserve the reserved Oxford dates for day 73. |
| `opener.md:10-14`, `u05-1.md:119` | SOFT | other | The opener gives useful logistics and care instructions but omits the promised language frame and the distinctions teachers need to explain the sources. `LESSON-DAY.md:30-33` assigns that explanation to the opener. | Add the practice frame and a short explanation distinguishing translation from transliteration, a rule from evidence of compliance, and the date of a work from the date of a surviving copy. |

Counts: 1 FIRM, 5 SOFT

**Data fixes for the lead**

- `items.csv:602`, `s05-P65-2`. Add the monastery to the named chart rows. Add “Monastic scribes copied texts by hand to keep them available. The account gives no particular monastery date.” to the answer. Add `monastic copying and preservation` to the look-fors and corresponding evidence to the meeting sample. Retain the four institutional histories and existing date qualifications.
- `sources.csv:392`, `U5-0`. Change `days` from `66 73` to `66` and `use` from `teach` to `exit`.
- `sources.csv:435`, `U5-64-LOC`. Retain `browser check` pending direct verification. The factual content has independent support.

**For the layer above:** none

**For the layers below**

Day 66 loses the section's explicit connection between the five source checks and a surviving copy. Day 65 also needs a more substantial independent task during the repair group. See the days report. The day 65 chart omission is counted only here.

**Checked / not checked**

- Read `u05-1.md`, `opener.md`, `family.md`, `daily.md`, `record.md`, all three study sheets and all three exit evidence pieces in full. Checked the record's ten component counts against the assessment rows. All agree.
- Checked the unit plan, relevant frame and scope lines, defaults, engine rules, lesson format, section fields, kit lessons and the applicable ledger, source, material, error, item and handback rows.
- Both verbose day-shape reports produced no finding for section 5.1 or days 64 to 66. Other sections have existing findings. `frame.py check world-history-i` returned zero failures.
- The repository-wide filtered `lesson.py check` had not finished in the sandbox. The equivalent course-filtered check returned zero failures for all ten pieces and three days. Browser printing was disabled to preserve read-only operation, so physical page and slip fit remain unchecked.
- Verified the algebra and translation accounts against [Hogendijk's catalog](https://www.jphogendijk.nl/khwarizmi.html), [St Andrews](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/) and [Butzer's study of agricultural knowledge](https://sites.utexas.edu/butzer/wp-content/uploads/sites/6106/2017/07/Butzer-1994-IslamicTradiationAgeroecolog-1.pdf#page=16).
- Verified Ibn Sina's geography and intellectual contribution against [Stanford](https://plato.stanford.edu/entries/ibn-sina/) and the [Bodleian Libraries](https://visit.bodleian.ox.ac.uk/sites/default/files/bodwhatson/documents/media/mim-canon-medicine.pdf). The [Library of Congress record](https://www.loc.gov/item/2021667333/) has a recorded 403 and was not retried. [Encyclopaedia Iranica on the Canon](https://www.iranicaonline.org/articles/avicenna-x/) and [its European reception](https://www.iranicaonline.org/articles/avicenna-xiii/) independently support the summary.
- Checked the [Benedict translation](https://sourcebooks.fordham.edu/source/rul-benedict.asp), [monastic book history](https://hob.gseis.ucla.edu/HoBCoursebook_Ch_4.html), [Bologna history](https://www.unibo.it/en/university/who-we-are/our-history/nine-centuries-of-history/the-birth-of-the-studium-and-the-commune), [Paris history](https://www.pantheonsorbonne.fr/universite/presentation/histoire-luniversite), [Paris rules of 1215](https://medieval.ucdavis.edu/120B/Paris.html) and [Gillard's Oxford account](https://education-uk.org/history/chapter01.html). The [Hoque and Abdullah PDF](https://journal.unisza.edu.my/jonus/index.php/jonus/article/download/633/301/) was inaccessible through the web tool. [Archnet](https://www.archnet.org/sites/6448?media_content_id=64412) corroborates the conventional 859 mosque construction date.
- Verified E66 against the [National Library of Medicine manuscript account](https://www.nlm.nih.gov/hmd/topics/medieval/index_alla.html), including the traditions, translation, manuscript identifier and date.
- No historical finding rests on memory. Anticipated student errors remain the writers' predictions. Classroom feasibility judgments are estimates, not observations.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:5.1": {"courses/world-history-i/u05-1/daily.md": "3b7938b51e171979", "courses/world-history-i/u05-1/e64.md": "bbbb60e685238b4c", "courses/world-history-i/u05-1/e65.md": "db41a1b6ab0132ae", "courses/world-history-i/u05-1/e66.md": "e30fd6c30e012f4c", "courses/world-history-i/u05-1/family.md": "c9e8b89477f0f840", "courses/world-history-i/u05-1/opener.md": "04293bdea58b7003", "courses/world-history-i/u05-1/record.md": "ce3b93d414f0c9ce", "courses/world-history-i/u05-1/study-64.md": "64a7b54cc9f01fee", "courses/world-history-i/u05-1/study-65.md": "e851f1241915af2a", "courses/world-history-i/u05-1/study-66.md": "151b32efe090c832", "docs/courses/world-history-i/u05-1.md": "27b7fb657ae21fe4"}} -->
