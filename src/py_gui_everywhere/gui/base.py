from typing import Callable
from abc import ABC, abstractmethod

from py_gui_everywhere.gui import config as config_gui
from py_gui_everywhere.gui.ui import components as ui_components


class IGUIStrategy(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def is_available(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def run(self, config: config_gui.GUIConfig) -> None:
        raise NotImplementedError

    @abstractmethod
    def create_runner(
        self,
        config: config_gui.GUIConfig,
        app: ui_components.App
    ) -> Callable[[], None]:
        raise NotImplementedError



class GUIFactory(IGUIStrategy, ABC):
    @property
    def name(self) -> str:
        raise NotImplementedError

    def is_available(self) -> bool:
        try:
            self._import_dependencies()
            return True
        except ImportError:
            return False

    def _import_dependencies(self) -> None:
        raise NotImplementedError

    def create_runner(
        self,
        config: config_gui.GUIConfig,
        app: ui_components.App
    ) -> Callable[[], None]:
        raise NotImplementedError

    def run(self, config: config_gui.GUIConfig) -> None:
        runner = self.create_runner()
        runner()
