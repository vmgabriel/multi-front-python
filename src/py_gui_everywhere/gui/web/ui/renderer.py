from typing import List

from py_gui_everywhere.gui.ui import renderer as ui_renderer, components as ui_components


class WebRenderer(ui_renderer.Renderer):
    def __init__(self):
        super().__init__()
        self.scripts: List[str] = []
        self._setup_registry()

    def _setup_registry(self):
        self.register(ui_components.Label, self._render_label)
        self.register(ui_components.Button, self._render_button)
        self.register(ui_components.Container, self._render_container)
        self.register(ui_components.App, self._render_app)

    def _render_label(self, renderer: ui_renderer.Renderer, component: ui_components.Label):
        return f"<p>{component.text}</p>"

    def _render_button(self, renderer: ui_renderer.Renderer, component: ui_components.Button):
        import uuid
        btn_id = f"btn_{uuid.uuid4().hex[:8]}"
        script = f"""
        document.getElementById('{btn_id}').addEventListener('click', () => {{
            fetch('/api/click', {{ method: 'POST' }});
        }});
        """
        self.scripts.append(script)
        return f'<button id="{btn_id}">{component.text}</button>'

    def _render_container(self, renderer: ui_renderer.Renderer, component: ui_components.Container):
        children = "".join(renderer.render(child) for child in component.children)
        return f'<div class="container">{children}</div>'

    def _render_app(self, renderer: ui_renderer.Renderer, component: ui_components.App) -> str:
        """
        Renderiza el App como una página HTML completa.
        """
        # Renderizamos el contenido principal
        content = renderer.render(component.root)

        # Inyectamos scripts generados por botones, etc.
        scripts = "".join(f"<script>{script}</script>" for script in self.scripts)

        return f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
          <meta charset="UTF-8" />
          <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
          <title>{component.title}</title>
          <style>
            body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 40px; }}
            .container {{ max-width: 800px; margin: 0 auto; }}
          </style>
        </head>
        <body>
          <div class="container">
            <h1>{component.title}</h1>
            {content}
          </div>
          {scripts}
        </body>
        </html>
        """