def check_gtk4_available():
    try:
        from gi import require_version
        require_version("Gtk", "4.0")
        from gi.repository import Gtk
        return True, None
    except ImportError as e:
        return False, (
            "No se encontró el módulo 'gi'. "
            "Asegúrate de tener instalado 'PyGObject' y las dependencias del sistema.\n"
            "En Ubuntu/Debian: sudo apt install libgirepository1.0-dev\n"
            "Luego: pip install PyGObject"
        )
    except ValueError as e:
        return False, (
            "Versión de GTK no disponible. "
            "¿Tienes instalado libgtk-4-dev o gtk4-devel?\n"
            "Error: " + str(e)
        )
    except Exception as e:
        return False, f"Error desconocido al cargar GTK: {e}"