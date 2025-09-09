from py_gui_everywhere.gui import manager as gui_manager, config as gui_config
from py_gui_everywhere.gui.ui.components import App, Container, Label, Button


def main():
    def on_click():
        print("¡Botón clickeado!")

    config = gui_config.GUIConfig(
        title="Mi Aplicación Multi-GUI",
        width=1024,
        height=768,
        x=200,
        y=100,
        port=3000,
    )

    app = App(
        root=Container(
            Label("Hola desde UI declarativa"),
            Button("Click me", on_click=on_click)
        ),
        title="App Multi-GUI"
    )

    manager = gui_manager.GUIManager(config, app)
    manager.run()

if __name__ == "__main__":
    main()