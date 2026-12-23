---
this_file: PLAN.md
---

# Remaining work

## Installer and capture

- **Issue 271.** Locate or complete independent review of the Instamix 1.0.18 installer at `f383b9b`. Test source installation in FontLab on macOS and Windows after native admission. Check the installed package, scripts and preservation of owner files. The v1.1.19 source archive contains the reviewed template bytes.
- **Issue 255.** After D43 recovery and admission, run `examples/native_smoke.py` from the published v1.1.14 sdist against the installed v1.1.14 wheel and matching App/Fly packages. Record loaded paths. Exercise F5/F6, Save and the glyph viewport, including preference restoration on failure.
- **Issue 122.** Run the separate App smoke against the matching installed cohort.
- Check whole-desktop output, the remaining panel/window configurations and the four named light-theme canvas exports in FontLab. Check the installed Scripts menu labels and entry-point behavior. Keep dialog capture on hold until an owned check proves that QColorDialog and QFileDialog restore global state.

Preserve image-only returns, JSON/UI sidecars, ambiguous rasters and named URL-mode resources. Keep font/stroke substitution explicit with `restyle=True`. Use the serialized native runner, restore capture preferences and retain the owner’s font creation/export waiver.

## Documentation

Verify the locked fly-january 0.4.0 wheel and remote stylesheet provenance. Run the strict build, documentation tests and clean-rebuild comparison before accepting the generated site. Check the published [GrabLab documentation](https://code.fontlab.com/fontlab-grablab/) in the light theme.

## Release

Verify v1.1.21 release CI, the GitHub release and the PyPI distributions. PyPI publication uses GitHub trusted publishing through `.github/workflows/release.yml`.

## Conditional follow-up

Keep the five historical helpers inactive. Before reactivating a helper, test the lifecycle, signals, clipboard, dialog or persistent state identified in its README disposition. After main integration, check branch ancestry, unique files and owner worktree attachments before any authorized cleanup.

Issue 123 remains paused. Reconcile the Issue 207 candidate with later source before promotion. Issue 210 describes future architecture. Issue 211 follow-up checks remain open; retain their recorded scope.

Use focused checks across changed App/Fly interfaces and preserve payload, licence and migration provenance. Run the repository gates, including the existing 80% changed-module gate, before delivery. Source, ordinary installed artifacts and FontLab execution each need their own verification.
