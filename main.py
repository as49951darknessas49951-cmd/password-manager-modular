from nicegui import ui
from config.settings import APP_PORT
from database.db import init_db
from ui.app_ui import build_ui

init_db()
build_ui()
ui.run(host="0.0.0.0", port=APP_PORT, title="Gestor de Contraseñas", reload=False)
