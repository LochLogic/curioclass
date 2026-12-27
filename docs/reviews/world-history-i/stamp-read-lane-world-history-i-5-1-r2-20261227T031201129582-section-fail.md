STATUS: FAIL  
Line: section world-history-i 5.1

I read the complete section plan, all ten supporting pieces, the unit plan, the applicable course rules and the relevant data rows. The section has a sound historical sequence and a workable sources engine. One source discrepancy needs correction before the final read. The actual day 64 reading differs from the assigned biography and uses background reserved for E66.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-1.md:68`, `study-64.md:18`, `s05.md:55,69-71,193` | FIRM | content | The section assigns the Library of Congress biography. The sheet instead credits Stanford and the National Library of Medicine, matching `ledger.csv:1170` but contradicting the assigned reading. It also gives the NLM account's Greek, Persian and Indian background before E66, although unit field 4 reserves those source details. The NLM account describes this combination in Baghdad's medical tradition. | Restore a checked, attributed day 64 reading from the assigned biography, supplemented by Stanford for geography if necessary. Teach the contribution through the *Canon*'s organization of earlier medicine and its treatment of Galen. Keep the NLM background and dated al-Majusi selection for E66. Align the day, sheet and source records together. If the assigned biography cannot be checked, refer the substitution to the lead as described below. |
| `u05-1.md:85` | SOFT | engine | “Separate a foundation from later teaching” gives a corrective distinction but leaves the inspection of every student's mark implicit. The actual day supplies the inspection and response at `d065.md:47`. | Specify that the teacher scans every date mark, rereads the two Bologna sentences if many conflate teaching with association, and checks the marks again. |
| `u05-1.md:127` | SOFT | content | The plan still describes Oxford's overview as awaiting a source check. `sources.csv:429` already records Gillard as checked, and the account supports the sheet. | Replace the pending-source sentence with a reference to Gillard's early Oxford schools and later organization. Keep the precise Oxford assessment entries reserved. |
| `daily.md:10-42`, `record.md:11-37` | SOFT | other | Both records are designed for individual students. The quick class-list option specified in `LESSON-DAY.md:244-246` is absent. The existing records can still record the required decisions. | Supply a class-list version with 30 names and separate columns for the two readiness decisions and each daily exit. Retain the individual component record. |

**Counts: 1 FIRM, 3 SOFT.**

**Data fixes for the lead:**

- `sources.csv:392`, `U5-0` — remove day 64 from `days` once its NLM material is removed. Retain the later uses and identify the E66 selection explicitly in `note`.
- `sources.csv` — add the assigned [Library of Congress record](https://www.loc.gov/item/2021667333/) for day 64 if verified, with `use=teach`, `rights=paraphrase only` and its actual check status. Do not record a successful check based on this read.
- `ledger.csv:1170` — replace the day 64 text entry with the sources actually used after correction. Reconcile the corresponding planned entry at line 358.
- `ledger.csv:355-357` — correct the damaged apostrophe and the two occurrences of `C?rdoba` in the planned entries to `al-Khwarizmi's` and `Córdoba`.

**For the layer above:** `s05.md:193` assigns the Library of Congress summary, which did not open during this read. If the lead cannot verify it, replace that selection in field 10 with the [Stanford biography](https://plato.stanford.edu/entries/ibn-sina/) and [Bodleian Libraries account of the Canon](https://visit.bodleian.ox.ac.uk/sites/default/files/bodwhatson/documents/media/mim-canon-medicine.pdf#page=1). They support geography, systematic medical scholarship and the relationship to Galen independently of the reserved NLM passage. Preserve the day 64 goal and E64 demand.

**For the layers below:** Restore day 65's planned question about evidence of compliance and day 66's dated, attributed written judgment. See the days report. Carry the section's source correction through `d064.md:59,82` without counting it again.

**Checked / not checked:**

- Read the complete section, pieces and unit plan against the named days, standards, skills, error, material, source, handback and ledger rows. Checked the applicable frame, scope and sequence, defaults, engine, lesson and plan rules.
- Both verbose dayshape reports returned no finding for section 5.1. The frame check returned zero failures.
- The full filtered lesson check stopped because the sandbox had no writable temporary directory. The read-only course checker with Chrome disabled reported zero failures for all ten pieces and three days. Printed dimensions were not checked.
- Checked the mathematics and translation accounts against [Hogendijk](https://www.jphogendijk.nl/khwarizmi.html), [St Andrews](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/) and [Butzer, pp. 7 and 16](https://sites.utexas.edu/butzer/wp-content/uploads/sites/6106/2017/07/Butzer-1994-IslamicTradiationAgeroecolog-1.pdf#page=16). The distinction between Indian calculation and algebra is supported.
- Checked medicine against [Stanford](https://plato.stanford.edu/entries/ibn-sina/), [NLM Arabic Legacies](https://www.nlm.nih.gov/hmd/topics/medieval/index_alla.html) and the [NLM manuscript colophon](https://www.nlm.nih.gov/hmd/topics/medieval/Haly-Abas-Kamil_9401918-sm.html?imgid=1). The 1208 witness postdates Constantine's work.
- Checked [Benedict's Rule, chapter 48](https://sourcebooks.fordham.edu/source/rul-benedict.asp), [UCLA's manuscript history](https://hob.gseis.ucla.edu/HoBCoursebook_Ch_4.html), [Bologna](https://www.unibo.it/en/university/who-we-are/our-history/nine-centuries-of-history/the-birth-of-the-studium-and-the-commune), [Paris](https://www.pantheonsorbonne.fr/universite/presentation/histoire-luniversite), the [1215 statutes](https://medieval.ucdavis.edu/120B/Paris.html) and [Gillard's Oxford account](https://education-uk.org/history/chapter01.html).
- [Hoque and Abdullah](https://journal.unisza.edu.my/jonus/index.php/jonus/article/download/633/301/) did not open. [MELA Notes, no. 81](https://www.mela.us/wp-content/uploads/2016/05/MELA-Notes-81-2008.pdf#page=50) independently supports the traditional 859 mosque date and subsequent university development. The exact attributed passage remains unverified.
- Checked religious and medical framing, private responses, both family-note languages, the invented map's factual labels and the component record. No safety or disclosure fault found.
- The plan identifies anticipated errors as coming from memory. No historical finding in this report rests solely on memory. Classroom timing remains a desk estimate.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:5.1": {"courses/world-history-i/u05-1/daily.md": "3b7938b51e171979", "courses/world-history-i/u05-1/e64.md": "bbbb60e685238b4c", "courses/world-history-i/u05-1/e65.md": "db41a1b6ab0132ae", "courses/world-history-i/u05-1/e66.md": "e30fd6c30e012f4c", "courses/world-history-i/u05-1/family.md": "c9e8b89477f0f840", "courses/world-history-i/u05-1/opener.md": "04293bdea58b7003", "courses/world-history-i/u05-1/record.md": "ce3b93d414f0c9ce", "courses/world-history-i/u05-1/study-64.md": "e2990841f8fc36a5", "courses/world-history-i/u05-1/study-65.md": "e851f1241915af2a", "courses/world-history-i/u05-1/study-66.md": "151b32efe090c832", "docs/courses/world-history-i/u05-1.md": "27b7fb657ae21fe4"}} -->
