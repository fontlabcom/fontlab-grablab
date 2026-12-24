---
this_file: PLAN.md
---

# Remaining work

## Installer and capture

- **Issue 271.** Get an independent review of the installer. Test source installation in FontLab on macOS and Windows; check the installed package, scripts and preservation of owner files.
- **Issue 255.** Run `examples/native_smoke.py` from the released source archive against the installed wheel and matching App and Fly packages; record loaded paths. Exercise F5/F6, Save and the glyph viewport, including preference restoration on failure.
- **Issue 122.** Run the separate App smoke against the matching installed cohort.
- Check whole-desktop output, the remaining panel/window configurations, the four named light-theme canvas exports and the Scripts menu labels in FontLab. Keep dialog capture on hold until an owned check proves that QColorDialog and QFileDialog restore global state.

Preserve image-only returns, JSON/UI sidecars, ambiguous rasters and named URL-mode resources. Keep font and stroke substitution explicit with `restyle=True`. Restore capture preferences and keep the owner's font creation/export waiver.

## Documentation

Verify the locked fly-january wheel and remote stylesheet provenance.

## Conditional follow-up

Keep the five historical helpers inactive. Before reactivating one, test the lifecycle, signals, clipboard, dialog or persistent state named in its README entry. Before any authorized branch cleanup, check ancestry, unique files and owner worktree attachments.

Issue 123 stays paused. Reconcile the Issue 207 candidate with later source before promotion. Issue 210 describes future architecture; Issue 211 follow-up checks stay open.
