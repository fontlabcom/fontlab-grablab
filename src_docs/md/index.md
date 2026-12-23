---
this_file: src_docs/md/index.md
---

# GrabLab

GrabLab saves screenshots of FontLab panels, menus and windows as PNG or SVG files. You can also export the glyph canvas as PDF and inspect widget geometry in the accompanying JSON files for window captures.

Use FontLab 9.1 or later for a current installation. The package requires Python 3.11 or later. Installing `fontlab-grablab` also installs `fontlab-fontlabapp>=1.2.44`. You can import `grablab` outside FontLab. Accessing `Grab` loads the native APIs.

The source installer declares `fontlab-fly>=1.3.0` for the Save script, macOS hotkey script and native smoke example. Install Fly separately if you installed only the GrabLab wheel and want to run those scripts from source.

```python
from grablab import Grab
capture = Grab(grab_canvas=False, grab_screens=False)
capture.newGrab()
paths = capture.grabPanel("elements")  # Open the Elements panel first.
```

Screenshots, native widget SVG, canvas SVG/PDF, panels, menus, glyph/font windows and screen capture retain the source
interfaces. An optional `Grab(application=app, **preferences)` reuses an existing context, useful for controlled capture
and temporary preference-library paths. By default, captures go into a timestamped subfolder of `GrabLab` in your Pictures folder.

Construction no longer alters rendering preferences or opens a confirmation dialog. Actual capture calls temporarily
adjust OpenGL, outline thickness and editor focus. They restore these settings and the dark-glyph preference even on failure.
Alternative-view exports restore the view in a `finally` block. Use the capture methods to restore preferences automatically. Calling `setAppPrefs()` directly leaves its changes applied. Creating `Grab` calls `preflib.save()` before applying keyword overrides.

`getPixmapPNG` raises `FileExistsError` for an existing target and returns `None` if the image save fails. Filename collisions are handled iteratively,
including existing directories. Menu capture returns image paths for visible submenu actions. Failed screen saves are omitted from returned
artifact lists. PNG and SVG preserve title/description metadata. `optimizeSVG(..., restyle=True)` explicitly opts into
the old font/stroke substitutions; raw capture preserves them.

```sh
# On Apple silicon, use the same Python architecture as FontLab:
uv venv --python cpython-3.11-macos-aarch64-none
uv pip install -e '.[test]'
./test.sh
uv build
```

`./test.sh` uses `--no-sync` and needs the prepared environment above. The suite covers capture, the source installer contract and the four icon modes. Designer compilation checks require Qt 5 `uic`.
Earlier wheel tests in FontLab 9.0.9794 checked Font and Glyph windows, canvas exports, four panels, paired metadata, DPR 2 and preference restoration. Qt 5 `uic` checked six Designer files. Current native behavior, light-theme canvas output, whole-desktop capture and the remaining panel/window configurations still need verification.

See [MIGRATION.json](https://github.com/fontlabcom/fontlab-grablab/blob/main/MIGRATION.json) for provenance and licences and [CHANGELOG.md](https://github.com/fontlabcom/fontlab-grablab/blob/main/CHANGELOG.md) for prior checks. Hatch VCS derives package versions from Git tags.

## Documentation map

Read [installation](installation.md), [capture bundles](capture-bundles.md), [SVG and icons](svg-and-icons.md), [development and limits](development-and-limits.md), and [licences](licence.md).
