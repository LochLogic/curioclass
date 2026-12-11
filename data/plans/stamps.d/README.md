# Per-read stamp files

Since 2026-12-11 each `stamp.py` record call writes its own CSV here instead of appending to stamps.csv (Lemay, 2026-12-10: per-read stamp files, so parallel lane PRs stop conflicting on one file). stamps.csv keeps every older row and is read first; these files follow in name order.
