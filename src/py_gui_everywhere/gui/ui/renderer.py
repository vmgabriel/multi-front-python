from typing import Type, Callable, Any
from py_gui_everywhere.gui.ui import components as ui_components

class Renderer:
    def __init__(self):
        self._registry: dict[Type[ui_components.UIComponent], Callable[[Any, ui_components.UIComponent], Any]] = {}

    def register(self, component_type: Type[ui_components.UIComponent], handler: Callable):
        self._registry[component_type] = handler

    def render(self, component: ui_components.UIComponent) -> Any:
        handler = self._registry.get(type(component))
        if not handler:
            raise NotImplementedError(
                f"No hay renderizador para {type(component).__name__} "
                f"en este backend ({self.__class__.__name__})"
            )
        return handler(self, component)