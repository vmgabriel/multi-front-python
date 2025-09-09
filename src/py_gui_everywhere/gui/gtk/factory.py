from typing import Callable

from py_gui_everywhere.gui import config as config_gui, base as base_gui
from py_gui_everywhere.gui.ui import components as ui_components


class GtkFactory(base_gui.GUIFactory):
    @property
    def name(self) -> str:
        return "gtk"

    def _import_dependencies(self) -> None:
        __import__("gi")
        gi = __import__("gi")
        gi.require_version("Gtk", "4.0")

    def create_runner(self, config: config_gui.GUIConfig, app: ui_components.App) -> Callable[[], None]:
        def runner():
            from gi.repository import Gtk
            from py_gui_everywhere.gui.gtk.ui import renderer

            renderer = renderer.GtkRenderer()
            on_activate = renderer.render(app)
            gtk_app = Gtk.Application()
            gtk_app.connect("activate", on_activate)
            gtk_app.run(None)

        return runner