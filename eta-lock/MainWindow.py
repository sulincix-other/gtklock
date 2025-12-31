#!/usr/bin/env python3
import gi
import sys
import os
import threading
import subprocess

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GLib

try:
    import locale
    from locale import gettext as _

    # Translation Constants:
    APPNAME = "etap-lock"
    TRANSLATIONS_PATH = "/usr/share/locale"
    locale.bindtextdomain(APPNAME, TRANSLATIONS_PATH)
    locale.textdomain(APPNAME)
except:
    # locale load fallback
    def _(msg):
        return msg


## pam helper
def pam_auth(user, passwd):
    sp = subprocess.run(["eta-lock-helper", user, passwd])
    return sp.returncode == 0

class MainWindow:
    def __init__(self, application):
        self.builder = Gtk.Builder()

        # Import UI file:
        glade_file = (
            os.path.dirname(os.path.abspath(__file__)) + "/ui/MainWindow.ui"
        )

        self.builder.add_from_file(glade_file)
        self.application = application
        self.ui_window_main.set_application(application)

        # show main window
        self.ui_window_main.show()
        self.ui_window_main.fullscreen()
        self.ui_window_main.set_keep_above(True)
        self.ui_window_main.connect("delete-event",lambda x, y: True)
        self.ui_button_main.connect("clicked", self.control_auth)
        self.ui_window_main.connect("focus-out-event", self.on_focus_out)

        self.fail_count = 0
        self.ui_label_main.set_text("")

    def __getattr__(self, name):
        # return object if exists
        if self.builder.get_object(name):
            return self.builder.get_object(name)

    def on_focus_out(self, widget, event):
        self.ui_window_main.present()
        self.ui_window_main.grab_focus()
        return False

    def control_auth(self, widget):
        # fetch username and password
        username = os.environ["USER"]
        password = self.ui_entry_main.get_text()
        self.ui_box_main.set_sensitive(False)
        th = threading.Thread(target=self.control_auth_fn, args=(username, password))
        th.start()

    def control_auth_fn(self, username, password):
        if pam_auth(username, password):
            GLib.idle_add(self.application.quit)
        else:
            self.fail_count += 1
            GLib.idle_add(self.ui_label_main.set_text, "Authentication failed" + f"({self.fail_count})")
        self.ui_box_main.set_sensitive(True)
