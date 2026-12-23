---
this_file: src_docs/md/development-and-limits.md
---

# Development and limits

Run `./test.sh` outside FontLab to check capture logic, SVG processing and the installer contract. Use FontLab to verify the resulting images and keyboard shortcuts.

The maintained 090234b source/main and ordinary artifact milestone passed 149 tests per recorded run, with 85.12% grab and 96.65% SVG module coverage. These are source and ordinary results. The source installer now delegates the complete declared requirements to uv, including versions, markers and extras; the no-uv fallback remains presence-only. Native capture, macOS Accessibility, owner installation and script activation remain separate gates. No FontLab runtime, private historical helper or source installer is executed by this documentation build.

MIGRATION.json remains unchanged. The five retained historical helpers (`copy_statusid.py`, `copy_statusid2.py`, `print_menu.py`, `print_uimenu.py`, `ui_hider.py`) remain private historical/manual evidence, not newly delivered or activated scripts. Recovery does not authorize restoring them over current source.

Development uses the repository test recipe and its existing arm64 Python 3.11 host environment. Preserve the App adapter floor of 1.2.0, Fly >=1.3.0 for authored consumers, and the direct Darwin Quartz dependency declared for source installation. One runtime owns application state. See the installation and capture pages for the complete public contracts and provenance. Private Pages configuration and publication remain owner-held.

## Development status — 2026-11-05

Canonical source inspected for this proposal: `91a03a858f50`. This is a dated source observation, not an installed or native acceptance claim.

Keep capture and SVG/icon modes aligned with reviewed App APIs and current supported native bindings.

Qualify genuine distributions and owned native capture/rendering separately; preserve archived source and existing input provenance.

## Repository and development

`src/` holds capture utilities; `examples/` shows their use; `tests/` covers offline behavior. `MIGRATION.json` records `legacy/source.tar.gz` at immutable Git revision `e74a8abc3888f2b829c2d3702f0b1f7fbeb6c0cb`; that path is historical, absent from the current tree and both distributions.

Run `uv venv --python cpython-3.11-macos-aarch64-none`, then `uv pip install -e ../fontlab-fontlabapp -e ".[test,svg]"`, then `./test.sh`. The wrapper uses `--no-sync`, so prepare the environment first. Build with `uv build`.

Keep runtime, ordinary installed artifacts, native workflows and published documentation as separate acceptance results. Track open checks in [TODO.md](https://github.com/fontlabcom/fontlab-grablab/blob/main/TODO.md), the implementation route in [PLAN.md](https://github.com/fontlabcom/fontlab-grablab/blob/main/PLAN.md), and dated evidence in [CHANGELOG.md](https://github.com/fontlabcom/fontlab-grablab/blob/main/CHANGELOG.md).

## Documentation source and build

The [GrabLab guide](index.md) uses fly-january 0.4.0 or later (remote theme assets) with the FontLab menu and footer. Build and test it from the repository root with Python 3.13:

```sh
uv venv --python 3.13 .local/docs-env
. .local/docs-env/bin/activate
uv pip install --require-hashes -r src_docs/requirements.txt
sh src_docs/build.sh
python -m unittest discover -s tests_docs -v
```

The strict build reads `src_docs/mkdocs.yml` and writes the tracked `docs/` site. Every main commit qualifies source/output identity and byte parity. Private Pages configuration and publication remain owner-held.
