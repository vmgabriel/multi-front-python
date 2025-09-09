from flask import Flask, render_template_string
import webbrowser
import threading
import os


BASE_DIR = os.path.dirname(__file__)
TEMPLATE_FOLDER = os.path.join(BASE_DIR, "templates")
STATIC_FOLDER = os.path.join(BASE_DIR, "static")
_current_page = "<p>Vacío</p>"

app = Flask(
    __name__,
    template_folder=TEMPLATE_FOLDER,
    static_folder=STATIC_FOLDER,
)

def set_page_content(html: str):
    global _current_page
    _current_page = html

@app.route("/")
def index():
    return render_template_string(f"""
    <!DOCTYPE html>
    <html>
    <head><title>{{{{ title }}}}</title></head>
    <body style="font-family: sans-serif; padding: 40px;">
        <h1>{{{{ title }}}}</h1>
        {{{{ content | safe }}}}
    </body>
    </html>
    """, title="Web App", content=_current_page)

@app.route("/api/hello")
def hello():
    return {"message": "¡Hola desde Python (Flask)!"}


def run_app(config):
    def _run():
        def open_browser():
            import time
            time.sleep(1)
            webbrowser.open(f"http://{config.host}:{config.port}")

        threading.Thread(target=open_browser, daemon=True).start()
        app.run(host=config.host, port=config.port, use_reloader=False, debug=False)

    return _run