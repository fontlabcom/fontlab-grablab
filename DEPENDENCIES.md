---
this_file: DEPENDENCIES.md
---

# Dependencies

- hatchling and hatch-vcs: standard builds and Git-tag versioning.
- pytest: regression tests; native host checks run separately.
- fontlab-fontlabapp >=1.2.44: application/UI/preferences and the supported
  `qt.views.GlyphWindow` viewport adapter, including named-child lookup.
- fontlab-fly >=1.3.0: retained menu scripts and the native smoke example access
  App and native Qt through Fly aliases. This is a source-installer consumer
  requirement; the library-only wheel keeps its direct App dependency.
- Source installation explicitly requests `pyobjc-framework-Quartz>=10; sys_platform == 'darwin'` for the macOS F5/F6 hotkey script. App retains its
  optional `hotkeys` extra; the linked installer metadata writes Requires-Dist
  without optional dependency/Provides-Extra metadata, so the explicit override
  is needed. The library-only wheel does not activate that script or require Quartz.
- `install.vfpy` bootstraps `fontlab-python-instamix` with the standard library. The stub checks the required installer APIs and sets a minimum of 1.0.21 for ordinary installs. Instamix resolves and installs the declared dependencies.
- With uv available, the delegated installer submits the complete declared requirement list
  unchanged to the standard uv resolver, including versions, markers and extras.
  Satisfactory dependencies are not forcibly upgraded or reinstalled. Empty lists
  do not start a dependency-install process. Without uv, the retained fallback
  checks presence only and reports missing dependencies; it does not validate
  installed versions, markers or extras.
- Native PythonQt QtGui/QtSvg/Qt and FontLab: supplied by the host for capture.
- Standard pathlib, tempfile and ElementTree: existing file/SVG implementation.
- Optional `svg` extra: Pillow >=10 decodes PNGs into exact 8-bit premultiplied RGBa pixel keys;
  svgelements >=1.9.6 supplies maintained pure-Python SVG path/shape/transform
  bounds, avoiding a custom geometry parser or NumPy/SciPy dependency. Both are
  also test dependencies and are imported lazily only by postprocessing helpers.
- Optional `svg`/test extras also include cssselect2 >=0.8 and tinycss2 >=1.4:
  maintained pure-Python selector matching and CSS parsing for paint specificity,
  source order, importance and inheritance. Avoid a custom CSS parser and preserve
  CSS-defined `none` during ordinary recoloring; capture does not import them.

## Documentation build

The Python 3.13 docs environment uses the hash lock at `src_docs/requirements.txt`. The source requires fly-january 0.4.0 or later and the lock pins 0.4.0. The `fly-january-remote` theme loads Fly assets from FontLab’s CDN. The lock also pins ProperDocs 1.6.7, MkDocs 1.6.1, MaterialX 10.1.8 and PyMdown Extensions 11.0.1. The `fly` plugin supplies FontLab chrome and routes `search` to MaterialX.
