#FLM: GrabLab: Screengrab on F5/F6 Mac
# this_file: Scripts/GrabLab/grablab_on_f5_mac.py

from fly.ap import *
from grablab import Grab
from fly.ap.hotkey import HotkeyManager
import os, sys, time


def set_timestamp():
    os.environ["GRABLAB"] = str(time.time())


def get_timestamp():
    return float(os.environ.get("GRABLAB", 0))


def grab_start_all():
    delay = 2
    if get_timestamp() <= time.time() - delay:
        w = app.qapp.activeModalWidget()
        if w:
            grab = Grab()
            grab.newGrab()
            grab.grabWidget(w, "d", w.className().lower())
            grab.grabScreens([0])
        else:
            Grab().grabAll()
        set_timestamp()
    return False


def grab_start_canvas():
    delay = 2
    if get_timestamp() <= time.time() - delay:
        grab = Grab()
        grab.newGrab()
        if not grab.grabCanvas():
            # No active Glyph window canvas: drop the empty folder and say why.
            try:
                os.rmdir(grab.grab_folder)
            except OSError:
                pass
            print("GrabLab F6: open a Glyph window first; nothing was grabbed")
        set_timestamp()
    return False


def grab_stop():
    set_timestamp()
    return False


# Running the script again replaces the previous event tap instead of adding one.
previous = getattr(sys, "_grablab_hotkey", None)
if previous is not None:
    previous.stop()
hotkey = HotkeyManager()
set_timestamp()
hotkey.on("F5", grab_start_all, grab_stop)
hotkey.on("F6", grab_start_canvas, grab_stop)
hotkey.run()  # installs the tap on FontLab's running main loop and returns
sys._grablab_hotkey = hotkey
print("GrabLab is running: F5 grabs the UI, F6 grabs the canvas")
