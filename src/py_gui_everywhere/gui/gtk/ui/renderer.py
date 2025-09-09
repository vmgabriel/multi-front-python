from gi import require_version

require_version("Gtk", "4.0")
require_version("Gio", "2.0")

from gi.repository import Gtk

from py_gui_everywhere.gui.ui import renderer as ui_renderer, components as ui_components


class GtkRenderer(ui_renderer.Renderer):
    def __init__(self):
        super().__init__()
        self._setup_registry()

    def _setup_registry(self):
        self.register(ui_components.Label, self._render_label)
        self.register(ui_components.Button, self._render_button)
        self.register(ui_components.Container, self._render_container)
        self.register(ui_components.App, self._render_app)

    def _render_label(self, renderer: ui_renderer.Renderer, component: ui_components.Label):
        return Gtk.Label(label=component.text)

    def _render_button(self, renderer: ui_renderer.Renderer, component: ui_components.Button):
        btn = Gtk.Button(label=component.text)
        btn.connect("clicked", lambda b: component.on_click())
        return btn

    def _render_container(self, renderer: ui_renderer.Renderer, component: ui_components.Container):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        for child in component.children:
            box.append(renderer.render(child))
        return box

    def _render_app(self, renderer: ui_renderer.Renderer, component: ui_components.App):
        def on_activate(gtk_app):
            window = Gtk.ApplicationWindow(
                application=gtk_app,
                title=component.title
            )
            window.set_default_size(800, 600)
            # Aplicar configuración si está disponible
            # (podrías pasar config aquí si lo inyectas)
            widget = renderer.render(component.root)
            window.set_child(widget)
            window.present()

        return on_activate