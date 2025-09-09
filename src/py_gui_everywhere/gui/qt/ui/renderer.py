from PyQt6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from py_gui_everywhere.gui.ui import renderer as ui_renderer, components as ui_components


class QtRenderer(ui_renderer.Renderer):
    def __init__(self):
        super().__init__()
        self._setup_registry()

    def _setup_registry(self):
        self.register(ui_components.Label, self._render_label)
        self.register(ui_components.Button, self._render_button)
        self.register(ui_components.Container, self._render_container)
        self.register(ui_components.App, self._render_app)

    def _render_label(self, renderer: ui_renderer.Renderer, component: ui_components.Label):
        return QLabel(component.text)

    def _render_button(self, renderer: ui_renderer.Renderer, component: ui_components.Button):
        btn = QPushButton(component.text)
        btn.clicked.connect(component.on_click)
        return btn

    def _render_container(self, renderer: ui_renderer.Renderer, component: ui_components.Container):
        widget = QWidget()
        layout = QVBoxLayout()
        for child in component.children:
            layout.addWidget(renderer.render(child))
        widget.setLayout(layout)
        return widget

    def _render_app(self, renderer: ui_renderer.Renderer, component: ui_components.App):
        def create_window():
            window = QWidget()
            window.setWindowTitle(component.title)
            window.resize(800, 600)
            # Renderiza el contenido raíz
            content_widget = renderer.render(component.root)
            # Si es un widget, úsalo como layout
            if hasattr(content_widget, 'layout'):
                # Aseguramos que no tenga padre
                content_widget.setParent(None)
                layout = QVBoxLayout()
                layout.addWidget(content_widget)
                window.setLayout(layout)
            else:
                # Es un layout
                window.setLayout(content_widget)
            return window

        return create_window