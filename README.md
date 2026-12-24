---
this_file: README.md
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

See [MIGRATION.json](MIGRATION.json) for provenance and licences and [CHANGELOG.md](CHANGELOG.md) for prior checks. Hatch VCS derives package versions from Git tags.

## Vector PDFs and F5/F6

With `grab_pdf` (on by default), each published SVG also gets a vector PDF of the
same name, with the page size of the SVG viewBox in points, and `grabCanvas()` also
saves FontLab's print-style outline PDF as `fl_gcn_*.pdf`. It needs an active
Glyph window canvas; without one it writes nothing and returns an empty list.

On macOS, run **GrabLab: Screengrab on F5/F6 Mac** from the Scripts menu. F5
captures the FontLab interface (or the open modal dialog) and F6 the glyph canvas.
Running the script again replaces the earlier hotkeys. This needs App 1.2.44 or
later and Quartz.

## Widget capture bundles

`grabWidget`, panel/window/menu captures, and standalone `grabWidgetPNG` / `grabWidgetSVG` reserve one basename across
`.png`, `.svg`, `.pdf` (with `grab_pdf`), `.json` and `.ui`. Image names no longer append physical pixel dimensions, so DPR 2 PNG and logical SVG
stay paired. Existing image-only path list returns (and single-path methods) remain compatible; discover additive
sidecars with `path.with_suffix(".json")` and `path.with_suffix(".ui")`. The enabled image formats remain configurable.
A failed image or sidecar aborts the bundle; exclusive publication never replaces existing files and rolls back this
capture's published members on failure.

JSON uses the FontSnap version-2 field shapes with `manifest.tool="grablab"` and
`extensions.schema="grablab.capture/1"`; this describes compatibility, not FontSnap authorship or an identical capture
policy. Identical records are embedded in PNG text key `grablab` and SVG `<metadata id="grablab-metadata">`. `size`,
`rects`, and widget coordinates are logical units; `pixels` records actual PNG dimensions and `dpr` its device ratio.
Use `pixels / size` per axis for fractional-scale mapping. Widget SVG-only captures leave raster measurements null.

`extensions.widgets` records the bounded visible QWidget hierarchy (at most 2,000 widgets), root-relative `rect`,
parent-relative `geometry`, original semantic statusTip/objectName, unique XML-safe `id`, allowlisted control content,
and local action associations. The `.ui` is Qt Designer XML with runtime geometry/content; JSON retains details
unsuitable for Designer. Separate child windows, hidden children, models and arbitrary Qt properties are never
traversed. The root may be hidden for owned test captures; descendants use `isVisibleTo(root)` so explicitly shown
children painted by `render()` remain represented. Password text is omitted; other editable content is captured and may
contain document data. No source code is copied from FontSnap.

Runtime capture cannot recreate layouts, signal connections, custom painting or icon resources. Original custom widget
plugins are needed to load their classes. Coordinates describe widget rectangles, including portions clipped by
ancestors; they do not prove pixel ownership. Directly owned named actions absent from rectangles populate
`context.outside`; remote `reaches`, opener, build, theme and background stay explicitly unknown where unmeasured.
The JSON and UI comment record truncation and other limits. Native SVG/PDF methods keep their existing interfaces.

Designer content uses writable properties for known standard controls; read-only progress/spin display text and
unknown-class content remain in JSON. Numeric ranges/precision precede values, and checkable precedes the deduplicated
checked property. QMenu/QMenuBar actions have their visible, nonempty rectangles measured only when wholly inside the
widget and captured image; hidden/null/clipped owned actions stay outside. Designer action/addaction elements preserve
supported QAction labels/state; submenu structure and signal wiring remain runtime-only.

## Screen and canvas bundles

`grabScreens()` respects the screen-selection and PNG/SVG flags, captures each chosen screen once, and publishes
requested images, a PDF beside the SVG when `grab_pdf` is on, and one JSON sidecar under a shared basename. Its SVG embeds that same PNG in logical screen
coordinates: `extensions.capture_kind="screen-raster"` explicitly discloses a raster-backed representation, not desktop
vectorization. Actual PNG pixels/DPR and desktop geometry are retained. SVG-only still embeds a temporary PNG; it
publishes no standalone PNG. `grabScreenPNG` retains its single PNG-path/None interface.

`grabCanvas()` writes four named workspace vector exports. With `grab_pdf` it also writes a PDF beside each SVG and the print-style `fl_gcn_*.pdf`. The `gc` and `gca` names use the current glyph background and its alternative view. In a dark UI, `gd` and `gad` toggle the dark-glyph setting for the other background. In a light UI, they reuse the current background setting. Each enabled PNG renders the paired SVG with Qt’s `QSvgRenderer` on a transparent `QImage`.
`extensions.capture_kind="canvas-export"`, `source_viewBox` and `frame_mapping` describe the native vector frame,
logical dimensions and raster scale. PNG uses DPR1 at ceil(viewBox width/height); it does not claim correspondence to
another editor viewport. PNG-only keeps its source SVG temporary; SVG-only skips rendering.

These non-widget captures have empty semantic records and no fabricated `.ui`. They reuse exclusive staged publication,
collision checks and failure rollback; rendering preferences and alternative/dark toggles restore on failure. Return
lists contain image and PDF paths. Earlier testing checked the four named canvas exports in FontLab 9.0.9794. Light-theme canvas output and whole-desktop capture still need native checks.

## Host-free SVG processing

Install `fontlab-grablab[svg]` outside FontLab for postprocessing. Pillow decodes PNG pixels; pure-Python svgelements
measures transformed SVG geometry. Neither dependency loads during native capture or ordinary `import grablab`.

```python
import json
from pathlib import Path
from grablab import svg

root = svg.read_svg("panel.svg")
index = svg.build_raster_index("assets-manifest.json", source_dirs=["source-pngs"])
mapping = svg.map_images(root, index)  # JSON-serializable URI -> candidates/status
stats = {"icons": svg.process_images(root, mapping)}
stats["widgets"] = svg.tag_widgets(root, json.loads(Path("panel.json").read_text()))
svg.write_svg(root, "panel-processed.svg")  # refuses any existing output
svg.restyle(root, wireframe=True, background="white")
svg.write_svg(root, "panel-wireframe.svg")
```

Every data URI must match known decoded PNG dimensions and 8-bit premultiplied RGBa pixels exactly. This preserves Qt's
rendered pixels despite lossy PNG unpremultiplication at translucent edges; it is not fuzzy or alpha-only matching.
Index schema 2 records `pixel_format="RGBa8"`; rebuild older indexes before use. Candidates disclose
`match="pixel-exact"` for exported PNG matches and `match="source-name"` for authoritative source PNGs associated by
unique original asset name (only `@2x` is normalized). The latter preserves provenance but does not claim the new vector
renders exactly like the old PNG. Multiple distinct SVG candidates are ambiguous and stay rasterized; unknown,
unsupported and malformed images also remain untouched. Retain mapping and index JSON as receipts; paths may contain
local/private information.

Nested SVGs retain image viewport/aspect ratio, ancestor transforms and clipping; local IDs, fragment/url references and
CSS classes are namespaced. `tag_widgets` tags original elements in place using transformed bounds and the smallest
containing `extensions.widgets[].rect`, preserving paint order and existing IDs. Equal-area ties require one proven
descendant through the recorded parent chain; otherwise elements stay untagged, with sorted candidate IDs in ambiguity
stats. New IDs derive from widget IDs; `data-widget` records the exact widget identity. Text uses its transformed
anchor, disclosed by `data-widget-method="text-anchor"`, rather than invented font metrics. Bounds containment is
approximate ownership: clipping, text extents, use-instance ownership and arbitrary CSS are not inferred.
Unsupported/unmatched counts and limits remain in returned stats.

`compose([(path, x, y), ...], width=..., height=...)` uses explicit logical positions, input paint order, source viewBox
sizes and collision-free local IDs. `restyle` changes stroke/fill/width/background/font (`system-ui` by default),
including inline CSS. Documents containing `<mask>` are refused before any mutation, including font-only changes:
inherited paint and text geometry affect mask opacity. Wireframe keeps readable monochrome text and outlines on opaque
surfaces. Monochrome applies a root grayscale filter, preserving luminance and existing filter effects. It refuses
author stylesheets, important root filters and CSS-wide root-filter values before mutation. Wireframe alone wraps
retained rasters with grayscale groups; combining rasters with author stylesheets is refused because wrapping can change
selectors. Stylesheet-only vector inputs remain supported for wireframe and ordinary restyling. Image bytes/geometry
remain intact; filtered_images reports the affected raster count. CSS grayscale needs a supporting SVG renderer.
Ordinary color changes preserve effective `none` from presentation attributes, class/ID CSS and inline styles using
specificity, source order, inheritance and `!important`. Conditional stylesheet rules and unresolved contextual paints
fail before mutation. cssselect2/tinycss2 provide the selector and declaration parsing. External resources, global CSS
selectors and `!important` rules need separate review; helpers target trusted Qt captures and the known Illustrator
assets.

Optional `deduplicate_paths` removes only consecutive identical opaque fill-only paths without IDs, strokes or inherited
opacity/effects. Repeated antialiased edges can differ; compare processed renders or leave cleanup disabled when exact
pixels matter. Raw inputs remain separate. Host-free tests and asset indexing do not establish native screenshot
fidelity.

## Icon representation modes

`process_images(root, mapping=None, *, icon_mode="inline-svg", output=None)` returns mode, linked/inlined/retained counts,
retained reasons and resolved targets. The existing `inline_images` API is unchanged. Modes:

- `base64`: retain every image without indexing assets; mapping is optional.
- `png-url`: link a matching exported PNG, preferring exact pixels; ties use
  sorted paths. Source-name matches use the manifest's standard PNG (then the
  first sorted PNG variant). The link records the source association. If source-name candidates resolve to different exported PNGs, the embedded image stays in place.
- `svg-url`: link the unique matched SVG without inserting its paths.
- `inline-svg` (default): retain the existing namespaced vector substitution.

URL modes require `output`, the destination SVG filename, and emit escaped relative URLs to the original named assets.
They do not copy/rename resources. Keep the referenced asset tree available when moving or serving the result. Both href
forms are read with SVG2 href precedence; a replaced image has only href. Geometry, transforms, clipping, opacity and
aspect ratio stay intact. Missing/invalid targets and ambiguous/unknown images are retained with reasons. Base64 mode
preserves even malformed image URIs without decoding them. Pass `output` to `compose` as well when its directory differs
from the panels; it rebases relative image URLs, preserving queries/fragments and remote URLs. These helpers target
trusted Qt captures without XML base overrides.

Linked SVG interiors cannot inherit screenshot paint or font changes. Mono filters the rendered image; wireframe keeps a
grayscale image rather than converting its paths. Open linked screenshots directly or use HTML iframe/object. HTML img
embedding restricts external resources, so an SVG load event alone does not prove its icons loaded. See the [SVG2
processing modes](https://www.w3.org/TR/SVG2/conform.html#secure-static-mode) and [image
element](https://www.w3.org/TR/SVG2/embedded.html#ImageElement).

## Source installation and retained scripts

The source distribution includes the four `Scripts/GrabLab` scripts and
`install.vfpy`; the wheel installs only the library. The source installer declares
App >=1.2.44, Fly >=1.3.0 for the authored consumers, and
`pyobjc-framework-Quartz>=10; sys_platform == 'darwin'` for the macOS F5/F6 hotkey script. App's optional `hotkeys` extra remains available;
the linked installer metadata needs the explicit Quartz requirement. See
[DEPENDENCIES.md](DEPENDENCIES.md) for its metadata boundary.

To install into FontLab 9.1 or later, open `install.vfpy` from a checkout in FontLab
(double-click it or drop it onto FontLab), then restart FontLab. The stub delegates to
[fontlab-instamix](https://github.com/fontlabcom/fontlab-python-instamix).
It reuses a compatible installation or checks local wheels. If no local wheels are present, it downloads from PyPI. Instamix installs the package, its scripts and declared dependencies under extension ID `com.fontlab.grablab`. Native installation on macOS and Windows still needs verification.

Glyph-window capture uses App's supported adapter for both direct and named-child
viewports. Missing viewports raise `LookupError`; visibility preferences, viewport
then window order, image-only returns and failure restoration remain unchanged.
Current native capture is a separate acceptance surface.

Five earlier helpers remain preserved historical source, outside active Scripts
and distributions, with individual dispositions:

- `copy_statusid.py`: clipboard/status-ID watcher; needs owned disconnect/traversal/clipboard acceptance.
- `copy_statusid2.py`: quick-help/clipboard watcher; needs separate lifecycle qualification.
- `print_menu.py`: manual Markdown menu-export candidate; screenshot APIs do not replace its output.
- `print_uimenu.py`: manual Designer-menu export candidate; dialog and loader state need native qualification.
- `ui_hider.py`: persisted visibility/watcher prototype; needs persistence ownership and visibility/signal restoration.

These helpers are inactive and still need native verification.
