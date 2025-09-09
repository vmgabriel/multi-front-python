from typing import Callable

from py_gui_everywhere.gui import config as config_gui, base as base_gui
from py_gui_everywhere.gui.ui import components as ui_components


class QtFactory(base_gui.GUIFactory):
    @property
    def name(self) -> str:
        return "qt"

    def _import_dependencies(self) -> None:
        __import__("PyQt6")

    def create_runner(self, config: config_gui.GUIConfig, app: ui_components.App) -> Callable[[], None]:
        def runner():
            from PyQt6.QtWidgets import QApplication
            from py_gui_everywhere.gui.qt.ui import renderer
            import sys

            qapp = QApplication(sys.argv)
            renderer = renderer.QtRenderer()
            create_window = renderer.render(app)
            window = create_window()

            window.resize(config.width, config.height)
            if config.x is not None and config.y is not None:
                window.move(config.x, config.y)

            window.show()
            sys.exit(qapp.exec())

        return runner