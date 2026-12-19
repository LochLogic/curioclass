# Re-green reads, Dec 16 (thread "Re-green units and above")

- DBRIEF.md: delta-read template ({MODE}, {OUTDIR}, {FIXRULE}, {NODES}); brief-sel-a-fix.md / -final.md are filled
  examples (fix pass, then independent cold final). brief-h-top-fix.md adds the frame/scope variant.
- Inputs: /tmp/rg/lines/<node>.json = `stamp.py line "delta <node>"` output. Reports /tmp/rg/{fix,final,final2..}/<node>.md.
- file.py: files everything in order (fix pass non-final "Claude (final-read fix pass)", then --final "Claude final
  read"; core courses one non-final read). Footers computed from CURRENT text, so file only after all edits. When a
  final reader fixes, its report becomes the fix pass (STATUS rewritten to PASS with a note) and the next cold final
  files --final.
- WORDING.md: the K-2 marking-scale switch brief (met/partly/not yet -> shown/shown with help/not yet seen).
- ela4-r2/: section+days read brief for lane R2 reads (worktree /tmp/ela4) and daycheck.py (per-section lesson.py
  checks, 4 s instead of the 4.5 min full lesson.py check).
- Scope reads used project files curriculum/{science,ss}-scope-reads/BRIEF.md plus a note on lower days.csv columns.
