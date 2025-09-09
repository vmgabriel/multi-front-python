from typing import Dict, Type, Callable
import os

from py_gui_everywhere.gui import base as base_gui, config as config_gui
from py_gui_everywhere.gui.ui import components as ui_components

from py_gui_everywhere.gui.web import factory as factory_web
from py_gui_everywhere.gui.gtk import factory as factory_gtk
from py_gui_everywhere.gui.qt import factory as factory_qt


GUI_FACTORIES: Dict[str, Type[base_gui.IGUIStrategy]] = {
    "qt": factory_qt.QtFactory,
    "gtk": factory_gtk.GtkFactory,
    "web": factory_web.WebFactory,
}


class GUIManager:
    def __init__(
        self,
        config: config_gui.GUIConfig,
        app: ui_components.App,
        factories: Dict[str, Type[base_gui.IGUIStrategy]] = None
    ) -> None:
        self.config = config
        self.app = app
        self.factories = factories or GUI_FACTORIES

    def _get_factory_by_preference(self, preferred: str) -> base_gui.IGUIStrategy | None:
        if not preferred:
            return None

        if preferred not in self.factories:
            raise RuntimeError(f"Backend GUI desconocido: '{preferred}'. Debe ser uno de: {list(self.factories.keys())}")

        factory_cls = self.factories[preferred]
        factory = factory_cls()

        if not factory.is_available():
            raise RuntimeError(
                f"Backend '{preferred}' no está disponible. "
                f"Asegúrate de instalar las dependencias: pip install .[{preferred}]"
            )

        return factory


    def _auto_detect_factory(self) -> base_gui.IGUIStrategy | None:
        for name, factory_cls in self.factories.items():
            factory = factory_cls()
            if factory.is_available():
                print(f"[INFO] GUI: Backend '{name}' detectado automáticamente")
                return factory
        return None


    def get_runner(self) -> Callable[[], None]:
        preferred = os.getenv("GUI_BACKEND", "").lower().strip()

        # 1. Forzar por variable de entorno
        factory = self._get_factory_by_preference(preferred)
        if factory is not None:
            return factory.create_runner(self.config, self.app)

        # 2. Auto-detección
        factory = self._auto_detect_factory()
        if factory is not None:
            return factory.create_runner(self.config, self.app)

        # 3. Ninguno disponible
        options = "\n".join(f"  pip install .[{name}]" for name in self.factories)
        raise RuntimeError(
            "No se encontró ningún backend GUI disponible.\n"
            "Instala uno de los siguientes:\n" + options
        )

    def run(self) -> None:
        runner = self.get_runner()
        runner()