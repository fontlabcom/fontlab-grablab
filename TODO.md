---
this_file: TODO.md
---

- [ ] Confirm the independent installer review (Issue 271).
- [ ] Verify the source installer on macOS and Windows: installed packages, scripts and owner files (Issue 271).
- [ ] Run `examples/native_smoke.py` from the released source archive against the installed wheel; record App/Fly/GrabLab import paths and check F5/F6, Save, glyph viewport capture and preference restoration (Issue 255).
- [ ] Run the App smoke against the matching installed cohort (Issue 122).
- [ ] In FontLab, check whole-desktop capture, the remaining panel/window configurations, the four named canvas exports in the light theme (glyph background and alternative view) and the four Scripts menu labels and entry points.
- [ ] Before enabling dialog capture, prove that QColorDialog and QFileDialog restore global state.
- [ ] Verify the fly-january wheel and remote stylesheet provenance.
- [ ] Check the [published documentation](https://code.fontlab.com/fontlab-grablab/) in the light theme.
- [ ] Check ancestry, unique work and owner worktree attachments before cleaning up branches.
- [ ] Confirm that a physical F5/F6 press writes a capture folder after starting `grablab_on_f5_mac.py` from the Scripts menu (only synthetic key events were checked).
- [ ] File or extend a fontlab/fl issue: `flWorkspace.setActiveCanvas(<font-window canvas>)` then `exportTo(path, "SVG")` segfaults FontLab 9.1.9835 in `flCanvas::viewPortRect()`.
- [ ] Consider deferring hotkey grabs out of the event-tap callback (`QTimer.singleShot(0, …)`) so a long capture does not stall keyboard input.
