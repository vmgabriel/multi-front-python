from typing import Callable
import threading
import webbrowser

from py_gui_everywhere.gui import config as config_gui, base as base_gui
from py_gui_everywhere.gui.ui import components as ui_components


class WebFactory(base_gui.GUIFactory):
    @property
    def name(self) -> str:
        return "web"

    def _import_dependencies(self) -> None:
        __import__("flask")

    def create_runner(self, config: config_gui.GUIConfig, app: ui_components.App) -> Callable[[], None]:
        def runner():
            from py_gui_everywhere.gui.web.ui import renderer
            from py_gui_everywhere.gui.web.web_ui import app as flask_app
            from py_gui_everywhere.gui.web.web_ui import set_page_content

            renderer = renderer.WebRenderer()
            html_content = renderer.render(app)

            set_page_content(html_content)

            def open_browser():
                import time
                time.sleep(1)
                webbrowser.open(f"http://{config.host}:{config.port}")

            threading.Thread(target=open_browser, daemon=True).start()
            flask_app.run(host=config.host, port=config.port, use_reloader=False, debug=False)

        return runner