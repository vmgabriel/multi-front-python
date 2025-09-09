from abc import ABC
from typing import List, Callable, Any, Optional


class UIComponent(ABC):
    pass


class Label(UIComponent):
    def __init__(self, text: str):
        self.text = text


class Button(UIComponent):
    def __init__(self, text: str, on_click: Callable[[], None]):
        self.text = text
        self.on_click = on_click


class Input(UIComponent):
    def __init__(self, placeholder: str = "", value: str = ""):
        self.placeholder = placeholder
        self.value = value


class Container(UIComponent):
    def __init__(self, *children: UIComponent):
        self.children: List[UIComponent] = list(children)

    def add(self, child: UIComponent):
        self.children.append(child)


class App(UIComponent):
    def __init__(self, root: Container, title: str = "App"):
        self.root = root
        self.title = title
