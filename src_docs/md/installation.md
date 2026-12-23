---
this_file: src_docs/md/installation.md
---

# Installation and retained scripts

## Source installation and retained scripts

The source distribution includes the four `Scripts/GrabLab` scripts and
`install.vfpy`; the wheel installs only the library. The source installer declares
App >=1.2.44, Fly >=1.3.0 for the authored consumers, and
`pyobjc-framework-Quartz>=10; sys_platform == 'darwin'` for the macOS F5/F6 hotkey script. App's optional `hotkeys` extra remains available;
the linked installer metadata needs the explicit Quartz requirement. See
[DEPENDENCIES.md](https://github.com/fontlabcom/fontlab-grablab/blob/main/DEPENDENCIES.md) for its metadata boundary.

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

These helpers are inactive. Native verification and private Pages publication remain pending.

## Current script catalogue

The scripts declare these FontLab menu labels. Run **Screengrab Main Menu** to capture menus, **Screengrab All** for the configured capture set, or **Screengrab on Save** to capture when the Save action is triggered. On macOS, **Screengrab on F5/F6 Mac** registers F5 for screenshots and F6 for canvas export. The shortcuts still need live verification.

| Script | Public #FLM menu label |
| -------------------------------------- | -------------------------------- |
| `Scripts/GrabLab/grablab_menu.py` | GrabLab: Screengrab Main Menu |
| `Scripts/GrabLab/grablab_now.py` | GrabLab: Screengrab All |
| `Scripts/GrabLab/grablab_on_f5_mac.py` | GrabLab: Screengrab on F5/F6 Mac |
| `Scripts/GrabLab/grablab_on_save.py` | GrabLab: Screengrab on Save |
