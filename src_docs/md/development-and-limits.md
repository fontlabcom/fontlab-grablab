---
this_file: src_docs/md/development-and-limits.md
---

# Development and limits

Follow the [setup commands](index.md) and run `./test.sh` outside FontLab. It checks capture logic, SVG processing and the installer contract. Use FontLab to verify captures, menu commands and shortcuts. Installation, macOS Accessibility and Windows behavior require their own checks.

The source installer now delegates the complete declared requirements to uv, including versions, markers and extras; the no-uv fallback remains presence-only.

## Repository and development

`src/grablab/` holds the library. `Scripts/GrabLab/` holds the menu scripts. `examples/` contains the native smoke example and sample fonts. `tests/` covers offline behavior.

[MIGRATION.json](https://github.com/fontlabcom/fontlab-grablab/blob/main/MIGRATION.json) records the historical source archive and its recovery revision. The archive and the five inactive helpers are outside the current distributions.

## Documentation source and build

The guide uses fly-january 0.4.0 or later (remote theme assets) with the FontLab menu and footer. Build and test it from the repository root with Python 3.13:

```sh
uv venv --python 3.13 .local/docs-env
. .local/docs-env/bin/activate
uv pip install --require-hashes -r src_docs/requirements.txt
sh src_docs/build.sh
python -m unittest discover -s tests_docs -v
```

The strict ProperDocs build reads `src_docs/mkdocs.yml` and writes the tracked `docs/` site. The main workflow checks that the committed output matches a clean rebuild. The [GrabLab documentation](https://code.fontlab.com/fontlab-grablab/) is public.
